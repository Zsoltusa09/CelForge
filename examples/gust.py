"""Emit a layered Cel.Forge portrait. Run in an empty directory with the CLI on PATH."""
import json
import subprocess
import sys

colors = '172039 293557 455175 7084a1 b7dfdf fff2ca 9c4344 d96846 ffaf62 ffe19a 193c4e 25616a 469e98 84d5bc 642f45'.split()
palette = [[0]*4] + [list(bytes.fromhex(c))+[255] for c in colors]
requests = [dict(create=dict(id='gust', w=48,h=48,palette=palette))]
def edit(layer,ops,i=1):
    requests.append(dict(doc='gust',base=len(requests)-1,target=dict(frame=f'f{i}',layer=layer),ops=ops))

# Dusk at sea. Amber light from upper left, teal coat, silver locks.
edit('base',[
    ['rect',0,0,48,48,12],['ellipse',2,3,33,33,10],
    ['rect',0,28,48,20,11],['rect',2,30,10,1,13],['rect',4,32,12,1,12],
    ['rect',1,34,6,1,13],['rect',36,29,9,1,12],['rect',38,32,3,1,13],
    ['layer','locks'],['layer','captain'],['layer','beard'],['layer','breeze'],['pivot',23,47],['duration',100]])
edit('captain',[
    ['polygon',2,48,5,39,16,34,30,32,42,38,47,48,1],
    ['polygon',4,48,6,40,16,35,29,34,41,39,44,48,11],
    ['polygon',31,37,41,39,43,45,38,42,33,42,12],
    ['polygon',6,40,15,36,11,45,5,47,13],
    ['polygon',10,35,33,29,37,32,33,40,19,45,13,41,15],
    ['polygon',12,35,34,31,31,37,18,42,8],
    ['ellipse',31,38,6,6,1],['ellipse',32,38,4,4,9],['rect',33,39,2,1,6],
    ['ellipse',10,6,25,28,1],['ellipse',11,7,23,25,3],
    ['ellipse',11,12,19,20,7],['ellipse',11,13,16,17,8],
    ['polygon',13,14,24,14,23,19,20,24,12,22,9],
    ['pattern',10,5,[
        '...........11111.........',
        '.......111155555111......',
        '.....1156666555555511....',
        '....155555555554444451...',
        '...15665555444444444441..',
        '..1565555444455554444431.',
        '.15554444455544433333331.',
        '155544445544433333344331.',
        '144443334443333334444331.',
        '.13331111333444344433331.',
        '..11......11334443333331.',
        '............133444333231.',
        '.............13443333221.',
        '.............1343332221..',
        '..............13332221...',
        '..............1322221....']],
    ['rect',12,18,3,2,1],['rect',18,18,5,2,1],['line',19,17,23,17,5],
    ['line',12,17,14,17,5],['rect',13,20,2,2,1],['rect',19,20,3,2,1],
    ['pixel',19,20,6],['pixel',13,20,6],['rect',20,23,3,1,7],
    ['polygon',16,19,18,24,13,25,8],['rect',14,23,3,1,10],['rect',14,25,4,1,7],
    ['ellipse',26,19,5,7,7],['ellipse',26,19,4,5,9],['rect',27,21,2,2,8],
    ['oval',27,24,3,4,10],
    ['pattern',11,24,['..........3443','..33....344443','.3555335554433','35565555544433','15554334554433','.1331113344332','..132662233332']]])
edit('base',[['duplicate',f'f{i}','f1'] for i in range(2,10)]+[['tag','gust','f1','f9','loop']])
for i,(hair,chin) in enumerate(zip([0,2,4,4,2,0,-1,0,0],[0,0,1,2,2,1,0,-1,0]),1):
    # Bend three tapered locks. Roots stay tucked behind the scalp.
    x=36+hair
    y=28-max(0,hair)
    edit('locks',[
        ['polygon',27,8,34,10,x,14,x+4,y-4,x,y-6,x+2,y+2,x-3,y-1,x-4,y+4,28,26,1],
        ['polygon',28,9,34,11,x-1,14,x+2,y-6,x-2,y-8,x+1,y,x-4,y-4,x-5,y+2,29,25,3],
        ['polygon',30,10,34,11,x,15,x+2,y-6,x-2,y-9,4],
        ['line',32,11,x-2,14,5],
        ['polygon',32,15,x-2,17,x,y-2,x-4,y-7,4],
        ['line',32,20,x-4,y-3,2]],i)
    rows=['..132662233332','..143113344332','..155544443331','..155444333321',
          '...15443334321','...1443433321.','....143333321.','....13343221..',
          '.....133321...','......1321....','.......11.....']
    edit('beard',[['pattern',11+round(chin*j/10),30+j,[row]] for j,row in enumerate(rows)],i)
    breeze=[]
    if 2<=i<=6:
        t=2*(i-2)
        breeze=[['line',t,10,t+4,10,6],['pixel',t+5,9,6],['rect',31+t,4,4,1,14]]
    if i in (3,4):
        breeze += [['rect',13,20,2,2,9],['rect',19,20,3,2,9],['rect',13,21,2,1,1],['rect',19,21,3,1,1]]
    if breeze:
        edit('breeze',breeze,i)
requests.extend([dict(save='gust.cel'),dict(tool='export',prefix='gust'),
                 dict(tool='view',mode='sheet',path='poses.png')])
for frame in ['f1','f4']:
    requests.append(dict(tool='view',frame=frame,scale=8,path=frame+'.png'))
if __name__=="__main__":
    script=''.join(json.dumps(q,separators=(',',':'))+'\n' for q in requests)
    proc=subprocess.run([sys.argv[1] if len(sys.argv)>1 else 'celforge'],input=script,text=True,capture_output=True,check=True)
    results=[json.loads(line) for line in proc.stdout.splitlines()]
    assert len(results)==len(requests)
    for result in results:
        if 'error' in result:
            raise RuntimeError(result)
