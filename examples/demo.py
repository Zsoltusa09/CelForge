"""Generate original projects through the public JSONL CLI. Use a fresh destination."""
import argparse, json, subprocess
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
class Artist:
    def __init__(self,out,name,size,colors):
        self.dest=out/name
        self.proc=subprocess.Popen([ROOT/'target/release/celforge'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
        self.name=name
        self.r=0
        self.send(create=dict(id=name,w=size,h=size,palette=[[0]*4]+[list(bytes.fromhex(c))+[255] for c in colors],colors={"brass":len(colors)}))
    def send(self,**request):
        print(json.dumps(request),file=self.proc.stdin,flush=True)
        r=json.loads(self.proc.stdout.readline())
        if "error" in r:raise RuntimeError((request,r))
        self.r=r["rev"]
        return r
    def draw(self,*ops,frame="f1",layer="base",**extra):
        return self.send(doc=self.name,base=self.r,target=dict(layer=layer,frame=frame),ops=ops,**extra)
    def finish(self):
        self.send(save=str(self.dest.with_suffix('.cel')))
        self.send(tool="export",prefix=str(self.dest))
        self.proc.stdin.close()
        assert self.proc.wait()==0
def courier(out):
    a=Artist(out,"courier",32,["202538","35475a","38615e","469b85","81c5a1","ae614b","efaa79","ffe1a0","814838","e89d37","ffcb4f","fff2a3"])
    # The upper silhouette is a bent peak, low forehead, projecting nose and short coat tail.
    head=["...111111.....","..13334441....",".1334444441...",".1333334441111","..12221111111.","..126677171...","...166777711..","...126777771..","....1667771...",".....16661...."]
    coat=["....155551..","...14444331.","..144444431.",".1334444331.",".133344331..","1333344331..","1333333331..",".111111111.."]
    bag=["..99999.",".9bbbbb9","9bbbbbb9","9aaaaaa9","9aaaabb9",".999999."]
    feet=[((13,25,9,28),(18,24,22,28)),((12,24,9,26),(18,25,19,28)),((17,23,20,25),(15,25,15,28)),((18,24,22,28),(13,25,9,28)),((18,25,19,28),(12,24,9,26)),((15,25,15,28),(17,23,20,25))]
    a.draw(["layer","coat"],["layer","satchel"],*[["frame",f"f{i}",100] for i in range(2,7)],["tag","walk","f1","f6","loop"])
    for i,(far,near) in enumerate(feet):
        frame=f"f{i+1}";dy=[0,1,-1,0,1,-1][i]
        ops=[["pivot",16,29],["duration",[95,85,110][i%3]]]
        for (kx,ky,fx,fy),color in [(far,2),(near,3)]:
            ops.extend([["polygon",14,20+dy,18,20+dy,kx+2,ky+1,fx+1,fy+1,fx-1,fy,kx-1,ky,color],["rect",fx-1,fy,4,2,1],["pixel",fx+2,fy,6]])
        a.draw(*ops,frame=frame)
        a.draw(["pattern",10,5+dy,head],["pattern",9,14+dy,coat],["line",18,16+dy,12,22+dy,9],["line",17,17+dy,19+(i%3),20+dy,5],["pixel",19+(i%3),21+dy,7],frame=frame,layer="coat")
        a.draw(["pattern",8,19+dy,bag],["pixel",12+(i==2),22+dy,12],frame=frame,layer="satchel")
    a.send(tool="view",mode="sheet",path=str(out/"courier-poses.png"))
    a.send(save=str(out/"courier-before.cel"))
    a.draw(["pixel",13,21,10],["pixel",12,21,"brass"],frame="f3",layer="satchel",key="buckle-3",observe={"mode":"crop","rect":[8,17,9,8],"scale":6,"path":str(out/"buckle.png")})
    a.finish()
    anim=Image.open(out/"courier.apng")
    floor_frames=[];durations=[]
    for i in range(anim.n_frames):
        anim.seek(i);im=anim.convert("RGBA");ground=Image.new("RGBA",(48,36),"#b7c8b7");ground.alpha_composite(im,(8,0))
        for x in range(48):
            ground.putpixel((x,30),(64,78,71,255))
            if (x+3*i)%9<2:ground.putpixel((x,31),(104,119,97,255))
        floor_frames.append(ground);durations.append(anim.info['duration'])
    floor_frames[0].save(out/"floor.apng",format="PNG",save_all=True,append_images=floor_frames[1:],duration=durations,loop=0,disposal=0,blend=0)
    im=Image.open(out/"courier.png").convert("RGBA");shadow=Image.new("RGBA",im.size,(33,37,48,255));shadow.putalpha(im.getchannel("A"));shadow.save(out/"courier-silhouette.png")
def tile(out):
    a=Artist(out,"tile",16,["345149","537459","79965a","acc371","515b60","848982","b2b299"])
    a.draw(["rect",0,0,16,16,2])
    for x,y,rows in [(0,1,[".7776.","766666","566665",".5555."]),(9,9,[".776.","76666","56665",".555."]),(5,5,[".3.4","3433","232."]),(14,14,["3.4.",".343","..3."]),(3,12,["4.3",".33"])]:
        for dx in [-16,0,16]:
            for dy in [-16,0,16]:a.draw(["pattern",x+dx,y+dy,rows])
    a.finish()
    im=Image.open(out/"tile.png");rep=Image.new("RGBA",(48,48))
    for j in range(3):
        for i in range(3):rep.paste(im,(16*i,16*j))
    rep.save(out/"tile-repeat.png")
def smoke(out):
    a=Artist(out,"smoke",32,["515567","777888","aba9a4","d7d0bc"])
    a.draw(["play","once"],*[["frame",f"f{i}",75] for i in range(2,8)],["tag","puff","f1","f7","once"])
    groups=[[(13,23,6,6)],[(10,19,8,9),(16,20,7,8)],[(6,15,10,10),(12,11,12,14),(20,17,8,9)],[(4,12,9,8),(10,6,12,12),(21,12,9,10)],[(3,9,6,6),(11,4,7,7),(23,10,7,6)],[(4,7,3,3),(13,2,3,3),(26,8,2,3)],[]]
    for i,blobs in enumerate(groups):
        ops=[["duration",[65,75,90,110,110,120,180][i]],["pivot",16,28]]
        for x,y,w,h in blobs:ops.extend([["ellipse",x,y,w,h,2 if i<4 else 3],["ellipse",x+1,y,w-2,max(1,h-3),3 if i<4 else 4]])
        a.draw(*ops,frame=f"f{i+1}")
    a.finish()
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);args=p.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    for demo in [courier,tile,smoke]:demo(args.out)
