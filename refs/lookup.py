import argparse,json
from pathlib import Path
p=argparse.ArgumentParser()
for key in ('subject','action','view','scale','palette','style'):p.add_argument('--'+key)
p.add_argument('--limit',type=int,default=2)
a=vars(p.parse_args());limit=a.pop('limit')
entries=json.loads(Path(__file__).with_name('manifest.json').read_text())
print(json.dumps([e for e in entries if all(v is None or str(e[k])==v for k,v in a.items())][:limit],indent=2))
