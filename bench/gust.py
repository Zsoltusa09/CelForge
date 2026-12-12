"""Compare identical operations in one CLI process per replay. Run from repository root."""
from pathlib import Path
import tempfile, subprocess, statistics, time, sys, json, os, runpy
from PIL import Image

root=Path.cwd()
exe=root/'target/release/celforge'
source=root/'examples/gust.py'
with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp)
    sys.argv=[str(source),str(exe)]
    requests=runpy.run_path(str(source))['requests']
    expected=Path('gust.apng').read_bytes()
    with Image.open('gust.apng') as im:
        assert im.n_frames==9 and im.info['loop']==0
        frames=[]
        for i in range(9):
            im.seek(i)
            assert im.info['duration']==100
            frames.append(im.convert('RGBA'))
        assert frames[0].tobytes()==frames[-1].tobytes()
        for rect in [(11,14,24,17),(12,30,25,31),(0,42,48,48)]:
            assert len({im.crop(rect).tobytes() for im in frames})==1
        for rect in [(35,14,46,29),(11,34,26,41)]:
            assert len({im.crop(rect).tobytes() for im in frames})>=3

    # Discover revisions once because a no-op may leave the revision unchanged.
    bases=[]
    with subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as cli:
        print(json.dumps(requests[0]),file=cli.stdin,flush=True)
        rev=json.loads(cli.stdout.readline())['rev']
        for q in requests:
            for op in q.get('ops',[]):
                bases.append(rev)
                print(json.dumps(dict(q,ops=[op],base=rev)),file=cli.stdin,flush=True)
                rev=json.loads(cli.stdout.readline())['rev']
        cli.stdin.close()
    def replay(batch):
        stream=[]
        for q in requests:
            if 'save' in q:
                continue
            if 'ops' in q and not batch:
                for op in q['ops']:
                    stream.append(dict(q,ops=[op],base=bases[len(stream)-1]))
            else:
                stream.append(q)
        payload=''.join(json.dumps(q,separators=(',',':'))+'\n' for q in stream).encode()
        Path('gust.apng').unlink(missing_ok=True)
        start=time.perf_counter_ns()
        out=subprocess.check_output([exe],input=payload)
        ms=(time.perf_counter_ns()-start)/1e6
        assert len(out.splitlines())==len(stream) and b'"error"' not in out, [x for x in out.splitlines() if b'"error"' in x][:2]
        assert Path('gust.apng').read_bytes()==expected
        return dict(batch=batch,requests=len(stream),request_bytes=len(payload),reply_bytes=len(out),ms=ms)
    rows=[replay(b) for n in range(30) for b in (n%2==0,n%2!=0)]
    for b in [False,True]:
        group=[r for r in rows if r['batch']==b]
        print(group[0], 'median ms',statistics.median(r['ms'] for r in group))
    (root/'results/gust.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in rows))
