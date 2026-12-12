"""One fused edit. The original captain artwork comes from gust.py."""
from gust import requests
import json,sys,subprocess
from pathlib import Path

create=requests[0]['create']|dict(id='seabreeze')
ops=[*requests[1]['ops'],['at','f1','captain'],*requests[2]['ops'],
     ['note','direction','Sunset at sea. Silver locks and beard catch a westerly gust.'],
     ['note','palette','Amber backlight, cool reflected sea light'],
     ['timeline',24,12],['tag','breeze','f1','f24','loop'],
     ['gust',180,960,640],['at','f1','locks']]
# Anchor ribbons of silver behind the head. Longer tufts lag the shorter fringe.
hair=[]
for i,(x,y,length,width,spring,drag,col) in enumerate([
    (31,13,19,6,74,14,1),(33,14,14,5,60,12,1),(31,12,17,5,74,14,3),
    (34,15,12,4,60,12,3),(33,14,9,3,68,14,4),(34,15,5,2,68,14,5)]):
    name=f'lock{i}'
    hair.extend([['anchor',name,x,y],['chain',name,length,width,spring,drag,col]])
ops.extend([['clip','silver',hair],['bake','silver'],['at','f1','beard']])
beard=[['pattern',11,30,['..132662233332','..143113344332','..155544443331']]]
for i,(x,length,width,col) in enumerate([(18,9,6,1),(18,8,5,3),(16,5,3,4),(16,3,2,5),(21,4,2,2)]):
    name=f'chin{i}'
    ops.extend([['anchor',name,x,32],['chain',name,length,width,152,23,col]])
ops.append(['clip','jaw',beard])
for i in range(1,25):
    ops.extend([['at',f'f{i}','beard'],['use','jaw']])
    if i in (6,7):
        ops.extend([['at',f'f{i}','breeze'],['rect',13,20,2,2,9],['rect',19,20,3,2,9],
                    ['rect',13,21,2,1,1],['rect',19,21,3,1,1]])
    if i in range(4,11):
        x=i*2-9
        ops.extend([['at',f'f{i}','breeze'],['line',x,9,x+4,9,6],['line',x+4,8,x+5,8,6]])
    # Width and position change together as the waves pass. Keep the horizon fixed.
    phase=(i-1)%12
    dx=[0,0,1,2,3,4,5,5,4,3,2,1][phase]
    ops.extend([['at',f'f{i}','base'],['rect',1+dx,31,3+dx//2,1,14],
                ['rect',39-dx,30,6-dx//2,1,13]])
# A one-frame glint on the rear lock is distracting at native scale.
ops.extend([['at','f11','locks'],['pixel',35,18,3]])
jobs=[dict(create=create),dict(doc='seabreeze',base=0,ops=ops,compact=True,
    observe=dict(mode='review',count=8,path='sea-review.png')),
    dict(save='sea.cel'),dict(tool='export',prefix='sea'),
    dict(tool='view',mode='full',frame='f9',scale=8,path='sea-close.png'),dict(tool='inspect',metrics=True)]
payload=''.join(json.dumps(q,separators=(',',':'))+'\n' for q in jobs)
if __name__=='__main__':
    proc=subprocess.run([sys.argv[1] if len(sys.argv)>1 else 'celforge'],input=payload,text=True,capture_output=True,check=True)
    for line in proc.stdout.splitlines():
        print(line)
        if 'error' in json.loads(line):
            raise RuntimeError(line)
