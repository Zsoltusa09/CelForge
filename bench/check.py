"""Independently decode project pixels, APNG and atlas for opaque/binary-alpha examples."""
import json, sys
from pathlib import Path
from PIL import Image
def verify(prefix):
    p=Path(prefix)
    doc=json.loads(p.with_suffix(".cel").read_text())["state"]
    atlas=Image.open(p.with_suffix(".sheet.png")).convert("RGBA")
    meta=json.loads(p.with_suffix(".json").read_text())
    anim=Image.open(p.with_suffix(".apng"))
    assert anim.n_frames==len(doc["frames"])==len(meta["frames"])
    for i,f in enumerate(doc["frames"]):
        expected=Image.new("RGBA",(doc["w"],doc["h"]))
        for l in doc["layers"]:
            if not l["visible"]: continue
            c=doc["cels"].get(f['id']+'/'+l['id'])
            if not c: continue
            im=Image.new("RGBA",expected.size)
            im.putdata([tuple(doc["palette"][k]) for k in doc["data"][str(c["data"])]])
            if l["opacity"]!=255: im.putalpha(im.getchannel('A').point(lambda a:(a*l["opacity"]+127)//255))
            expected.alpha_composite(im,tuple(c["offset"]))
        anim.seek(i)
        assert anim.convert("RGBA").tobytes()==expected.tobytes()
        assert round(anim.info["duration"])==f["ms"]
        m=meta["frames"][i]
        x,y,w,h=m["rect"]
        restored=Image.new("RGBA",expected.size)
        restored.paste(atlas.crop((x,y,x+w,y+h)),tuple(m["offset"]))
        assert restored.tobytes()==expected.tobytes()
        assert m["pivot"]==f["pivot"] and m["duration"]==f["ms"] and m["id"]==f["id"]
    assert meta["tags"]==doc["tags"]
    assert anim.info["loop"]==(1 if doc["play"]=="once" else 0)
if __name__=="__main__":
    for prefix in sys.argv[1:]: verify(prefix)
