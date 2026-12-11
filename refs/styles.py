"""Rebuild additional CC0 studies from publisher files, preserving source pixels."""
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from hashlib import sha256
from PIL import Image, ImageDraw

# Pack, sample suffix, crop origin, title, style, view, study note.
SCENES = [
    ('bit-pack','_fantasy',90,0,'Moated fort','limited','overhead','The unbroken blue moat encloses a dense wall pattern. Red roof tiles point to the single entrance.'),
    ('bit-pack','_interior',290,62,'Tavern','interior','overhead','Three identical stool tops establish scale. A gap between them and the pale walls keeps the floor open.'),
    ('bit-pack','_platformer',320,105,'Staggered ledges','minimal','side','The two bright figures contrast with dark empty air. Only the upper rim of each ledge stays continuous.'),
    ('bit-pack','_urban',404,0,'Brick road','night','overhead','Brickwork changes direction at the junction. The warm figure reads against a much darker version of the same hue.'),
    ('isometric-miniature-farm','',478,70,'Farm loft','isometric','isometric','Parallel grain follows each beam separately. Pale post collars punctuate the diagonal deck edge.'),
    ('micro-roguelike','',320,116,'Crypt','micro','overhead','Two highlights describe each small tree crown. A gold line aligns with the bright square on the dark floor.'),
    ('pixel-platformer','A',300,50,'Tree canopy','cartoon','side','Squared lobes overlap across a single green mass. Short lime marks skip most of the outline.'),
    ('pixel-platformer','B',125,190,'Distant hills','platformer','side','The misty tree silhouettes stop at a white cloud bank. The warm trunk cuts through both planes.'),
    ('roguelike-modern-city','',252,155,'Crosswalk','urban','overhead','Orange car and awning repeat across a cool grey street. The wheel shadows touch the road.'),
    ('tiny-battle','',300,105,'Road junction','strategy','overhead','Broken lane marks stop at the T. Small dark bases separate shrubs from the grass.'),
    ('tiny-dungeon','',235,85,'Stone doorway','dungeon','overhead','The bricks break at a dark arch. Two light crates stand out against a nearly plain floor.'),
    ('tiny-ski','',180,66,'Snow course','high-key','overhead','Blue flags stay legible on snow. Thin pale blue runs mark the trail without competing with the skiers.'),
]
OGA = 'https://opengameart.org/'
FILES = ['parallax_forest_pack.zip','parallax_mountain_pack.zip','items.png']
OUT = Path(__file__).parent

def extend(entries, folder):
    for e, style in zip(entries, ['one-bit']*4 + ['tile']*4 + ['chibi']*2 + ['vfx']*2, strict=True):
        e['style'] = style
    sheet = Image.new('RGB',(3*276,5*184),'#292637')
    pen = ImageDraw.Draw(sheet)
    def add(author,page,file,members,rect,title,style,view,note,palette='mixed'):
        data = (folder/file).read_bytes()
        files = [data]
        if file.endswith('.zip'):
            with ZipFile(BytesIO(data)) as z:
                files = [z.read(m) for m in members]
                notice = next(n for n in z.namelist() if n.lower().endswith('license.txt') and not n.startswith('__'))
                (OUT/(file[:-4]+'-license.txt')).write_bytes(z.read(notice))
        x,y,w,h = rect
        im = Image.new('RGBA',(w,h))
        for b in files:
            layer = Image.open(BytesIO(b)).convert('RGBA')
            assert x+w<=layer.width and y+h<=layer.height
            im.alpha_composite(layer.crop((x,y,x+w,y+h)))
        i = len(entries)
        key = f'study-{i+1:02}'
        im.save(OUT/(key+'.png'))
        entries.append(dict(id=key,title=title,author=author,source_page=page,archive=file,
            members=members,license='CC0-1.0',evidence=page,retrieved='2026-12-11',
            member_sha256=[sha256(b).hexdigest() for b in files],rects=[rect],order=[0],
            durations_ms=None,duration_source=None,subject='inventory' if style=='rpg' else 'environment',
            action='still',view=view,scale=w,palette=palette,path=key+'.png',style=style,note=note))
        X,Y=(i-12)%3*276,(i-12)//3*184
        sheet.paste(im,(X+2,Y),im)
        pen.text((X+3,Y+162),key+'   '+title+' / '+style)
    for pack,suffix,x,y,title,style,view,note in SCENES:
        add('Kenney','https://kenney.nl/assets/'+pack,pack+'.zip',['Sample'+suffix+'.png'],
            [x,y,272,160],title,style,view,note)
    for i,(name,slug,title,style,layers,note) in enumerate([
        ('forest','forest-background','Forest light','atmospheric',['back-trees','lights','middle-trees','front-trees'],'Trunks widen into joined shadow at ground level. Dither is concentrated where light filters between trees.'),
        ('mountain','mountain-at-dusk-background','Dusk','painterly',['bg','montain-far','mountains','trees','foreground-trees'],'The sun is interrupted by flat cloud strips. A single pink mountain plane sits between muted distant peaks and dark pines.')]):
        members = [f'parallax_{name}_pack/layers/parallax-{name}-{s}.png' for s in layers]
        add('Luis Zuno (ansimuz)',OGA+'content/'+slug,FILES[i],members,[0,0,272,160],title,style,'side',note)
    add('Jetrel',OGA+'content/16x16-rpg-items',FILES[2],[OGA+'sites/default/files/items.png'],
        [0,0,128,128],'Inventory materials','rpg','front','White bevels hug just one side of the sword blades. The book spines and gem facets use the same light in much shorter runs.')
    sheet.save(OUT/'styles.png')
