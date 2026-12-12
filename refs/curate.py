"""Reproduce the curated crops and contact sheet from publisher archives."""
from fetch import PAGES
from PIL import Image,ImageDraw
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import hashlib,json,sys
OUT=Path(__file__).parent
packs=[ZipFile(Path(sys.argv[1])/(p.rsplit('/',1)[1]+'.zip')) for p in PAGES[:4]]
entries=[]
sheet=Image.new("RGB",(640,12*52),"#343640")
draw=ImageDraw.Draw(sheet)
def add(pack,title,subject,action,view,palette,members,rects=None,timing=None,source=None):
    files=[packs[pack].read(m) for m in members]
    ims=[Image.open(BytesIO(b)).convert('RGBA') for b in files]
    if rects is None:rects=[(0,0,*im.size) for im in ims]
    crops=[ims[min(i,len(ims)-1)].crop((x,y,x+w,y+h)) for i,(x,y,w,h) in enumerate(rects)]
    thumb=Image.new("RGBA",(sum(i.width for i in crops),max(i.height for i in crops)))
    x=0
    for im in crops:thumb.paste(im,(x,0));x+=im.width
    idx=len(entries);key=f'study-{idx+1:02}';thumb.save(OUT/(key+'.png'))
    for i,img in enumerate(crops[:12]):
        scale=min(3,44/img.height)
        im=img.resize((round(img.width*scale),round(img.height*scale)),Image.Resampling.NEAREST);sheet.paste(im,(80+i*(im.width+1),idx*52),im)
    draw.text((2,idx*52+12),key)
    entries.append(dict(id=key,title=title,author=['Kenney','Kenney','Pixel Frog','ScrappyStudio'][pack],source_page=PAGES[pack],members=members,license='CC0-1.0',evidence=PAGES[pack],retrieved='2026-12-11',member_sha256=[hashlib.sha256(b).hexdigest() for b in files],rects=rects,order=list(range(len(crops))),durations_ms=timing,duration_source=source,subject=subject,action=action,view=view,scale=crops[0].width,palette=palette,path=key+'.png'))
for n,title in [(201,'Braced post'),(203,'Twin spikes'),(216,'Sun disk')]:
    add(0,title,'icon','still','side','one-bit',[f'Tiles/Transparent/tile_{n:04}.png'])
add(0,'Two adjacent creature poses','creature','idle','side','one-bit',[f'Tiles/Transparent/tile_{n:04}.png' for n in (240,241)],timing=[140,140],source="Study inference from neighboring tiles. Publisher supplies neither an ordered clip nor exposures.")
for n,title in [(2,'Flower patch'),(15,'Autumn tree'),(29,'Mushroom pair'),(45,'Fence junction')]:
    add(1,title,'environment','tile','overhead','limited',[f'Tiles/tile_{n:04}.png'])
for char,act in [('Ninja Frog','Run'),('Mask Dude','Idle')]:
    m=f'Free/Main Characters/{char}/{act} (32x32).png';count=Image.open(BytesIO(packs[2].read(m))).width//32
    add(2,char+' '+act,'character',act.lower(),'side','limited',[m],[(i*32,0,32,32) for i in range(count)],[50]*count,'Publisher pack page specifies 50 ms per frame.')
for effect in ['hit_spark','slash']:
    prefix=f'PixelBurstFX_Lite/sheets/fire/{effect}_fire';meta=json.loads(packs[3].read(prefix+'.json'))['frames'].values()
    add(3,effect,'effect','burst','side','fire',[prefix+'.png'],[tuple(f['frame'][k] for k in ('x','y','w','h')) for f in meta],[f['duration'] for f in meta],prefix+'.json')
for i,name in [(0,'License.txt'),(1,'License.txt'),(3,'PixelBurstFX_Lite/LICENSE.txt'),(3,'PixelBurstFX_Lite/README.txt')]:
    (OUT/(str(i)+'-'+name.split('/')[-1])).write_bytes(packs[i].read(name))
notes=OUT/'notes.json'
if notes.exists():
    for e,n in zip(entries,json.loads(notes.read_text()),strict=True):e['note']=n
from styles import extend
extend(entries, Path(sys.argv[1]))
import collection
collection.extend(entries,Path(sys.argv[1]),OUT)
(OUT/'manifest.json').write_text(json.dumps(entries,indent=2)+'\n')
sheet.save(OUT/'contact.png')
