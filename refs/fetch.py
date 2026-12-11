"""Opt-in publisher download, raw archives go outside the distribution."""
import argparse, http.cookiejar, json, re, urllib.request as net, urllib.parse
from pathlib import Path
PAGES=["https://kenney.nl/assets/1-bit-platformer-pack","https://kenney.nl/assets/tiny-town","https://pixelfrog-assets.itch.io/pixel-adventure-1","https://scrappystudio.itch.io/pixel-burst-fx-lite"]
from styles import SCENES, OGA, FILES
PAGES.extend('https://kenney.nl/assets/'+s for s in dict.fromkeys(row[0] for row in SCENES))
PAGES.extend(OGA+'sites/default/files/'+name for name in FILES)
def fetch(i,dest):
    site=PAGES[i]
    client=net.build_opener(net.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    def get(url, data=None, referer=site):
        return client.open(net.Request(url,data=data,headers={"Referer":referer,"User-Agent":"Cel.Forge reference fetch"}),timeout=30).read()
    if site.startswith(OGA):
        data=get(site)
        if not data.startswith(b'PK' if site.endswith('.zip') else b'\x89PNG'):
            raise ValueError('unexpected study format')
        dest.mkdir(parents=True,exist_ok=True)
        (dest/site.rsplit('/',1)[1]).write_bytes(data)
        return
    page=get(site).decode()
    if site.startswith('https://kenney.nl/'):
        key=re.search("data-download-id='(.*?)'",page)[1]
        url=json.loads(get('https://kenney.nl/download-link/'+key))['url']
    else:
        dl=json.loads(get(site+'/download_url',b''))['url']
        html=get(dl).decode()
        upload=re.search('data-upload_id="(\\d+)"',html)[1]
        token=re.search('name="csrf_token" content="([^"]+)',html)
        form=urllib.parse.urlencode(dict(csrf_token=token[1]) if token else {}).encode()
        url=json.loads(get(site+'/file/'+upload,form,dl))['url']
    data=get(url)
    if not data.startswith(b'PK'):raise ValueError("expected zip")
    dest.mkdir(parents=True,exist_ok=True)
    (dest/(site.rsplit('/',1)[1]+'.zip')).write_bytes(data)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('ids',type=int,nargs='*');a=p.parse_args()
    failed=False
    for i in a.ids or range(len(PAGES)):
        try:fetch(i,a.out);print("acquired",PAGES[i])
        except Exception as e:failed=True;print(PAGES[i],str(e))
    if failed:raise SystemExit(1)
