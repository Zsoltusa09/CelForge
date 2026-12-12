"""Additional individually indexed studies from the licensed source packs."""
from io import BytesIO
from zipfile import ZipFile
from hashlib import sha256
from PIL import Image,ImageDraw

# One visual observation per crop, matched to its source tile.
tiles={
'tiny-town':'''1 Grass|Short dark blades sit in scattered groups
3 Ochre fir|Wide roots anchor a narrow orange tip
4 Fir|Dark triangular steps stay readable on green
5 Round bush|A short dark base flattens the crown
17 Shoot|Two hanging leaves share one bent stalk
28 Evergreen|Vertical green patches describe a tapered crown
43 Path|Light slabs leave green seams at the corners
48 Slate roof|The eave shadow separates two blue roof bands
51 Window|Pale vertical sides frame a black opening
53 Clay roof|Alternating rounded tabs break a horizontal stripe
63 Gable|Diagonal strips frame a central pale triangle
67 Ridge|The bright lower triangle lifts the terracotta roof
72 Gate wall|The short dark seam is inset from the edge
78 Arch|The dark interior stays open to the bottom
83 Sign|Two bright planks share a narrow post
84 Crate|The inset rectangle makes a raised frame
85 Door|A dark brown inset leaves a narrow orange rim
93 Coin|A pale upper corner interrupts the dark rim
94 Pot|A bright belly sits below a horizontal lip
95 Banner|The light centre draws attention inside the red border
103 Ladder|Repeated bright rungs stop at dark rails
104 Well|Blue water contrasts with the timber top
106 Log|A round end cap interrupts the long horizontal grain
107 Barrel|Dark horizontal bands turn around the orange body
115 Pick|The narrow handle meets a broad curved head''',
'tiny-dungeon':'''7 Relief|Nested dark angles sink the central face
8 Split stone|A thin accent travels down the centre crack
9 Niche|A stepped top encloses a nearly black recess
12 Rubble|Unequal dark shapes overlap across a small footprint
19 Skull carving|Dark paired sockets sit above a tiny jaw
24 Chips|Small grey pieces cluster round a broken corner
29 Torch|A yellow core narrows inside the red edge
32 Lit pedestal|Cyan light sits on a dark blue stone base
42 Floor|Alternating warm squares interrupt a pale field
55 Altar|A dark middle band separates top and plinth
63 Shelves|Dark slots divide the boards
65 Gravestone|A pale top plane stops short of the dark engraving
66 Cask|Parallel hoops cross a rounded vertical body
72 Table|Dark feet project below a warm rectangular top
75 Cabinet|Horizontal dark handles mark the drawers
82 Shield|Pale bands wrap a warm oval
84 Mage|Purple clothing frames a small bright face
87 Guard|A dark visor divides the grey head
91 Coffer|A single clasp sits on the lid seam
96 Armor|A narrow dark visor holds the face in shadow
100 Elder|White hair forms a bright ring around the head
108 Slime|Two dark eye marks break the green dome
114 Flask|A thin neck leads into a broad green body
121 Skull|The eye cavities take up most of the pale face
126 Lantern|A small green light sits between dark caps''',
'tiny-ski':'''1 Tread|Two pale parallel channels give direction on snow
6 Pine|Snow bands split a narrow green triangle
7 Sprig|Orange tips fork from one dark root
8 Red pennant|A tiny red triangle is visible above the pole
9 Blue pennant|One strong blue wedge reads against snow
10 Red gate|Dark openings interrupt a bright web between poles
11 Blue gate|Tall light posts frame the cyan net
18 Winter tree|Two patches of green sit above a short trunk
19 Bare tree|Orange branches turn upward from the trunk
20 Course marker|The flag face has a dark notch beside the pole
29 Small pine|Pale flecks break the outer green edge
30 Stump|A small cream plane caps the split dark wood
35 Direction sign|Pale arrow steps sit inside a red field
42 Lift post|A narrow footing separates the support from the snow
47 Boulder|A light brown top sits on a darker stepped foot
55 Cabin|The wide window is split by a thin divider
57 Sled|Warm wood stands out against a pale runner
59 Skis|Long paired shafts bend near their tips
66 Board|The orange body is broken by small pale bindings
69 Snowman|A tiny dark hat separates head from background
70 Skier|The green jacket frames a dark centre
71 Raised arms|Bright hands extend beyond the green silhouette
78 Suit|A small warm centre breaks the cool grey mass
81 Rock|A pale plane interrupts the broad dark base
83 Racer|Orange goggles sit between pink and dark blue'''}
items={1:'Blade|A pale bevel runs down one diagonal',2:'Broad blade|The pale centre widens near the guard',3:'Water|A white streak turns over blue liquid',4:'Elixir|A pink highlight breaks the red fill',5:'Tonic|A warm stopper caps the green bottle',8:'Linen|A pale overlap cuts the brown outline',11:'Red robe|A hanging bright fold divides two pink panels',14:'Circlet|A large open centre keeps the rim light',17:'Violet wings|A short body joins four bright lobes',21:'Gold wings|Dark bronze at the joint anchors yellow tips',22:'Blue tunic|A central light stripe separates the sleeves',25:'Grey book|A gold edge separates cover from pages',28:'Red book|A dark hinge makes the tilted cover stand out',29:'Scroll|A diagonal shadow describes the rolled edge',33:'Key|A wide circular bow contrasts with a narrow shaft',34:'Tome|A pale corner catches light on a red cover',35:'Vial|A long thin neck contrasts with a broad foot',36:'Orb|A white arc sits above a dark lower rim',37:'Goblet|A flared lip balances the narrow stem',38:'Amulet|A purple edge wraps the warm centre',43:'Pail|A pale curved handle rises above the dark band',45:'Watch|A small knob interrupts a round gold contour',53:'Chest|A corner edge separates two brown planes',58:'Blue gem|A bright upper facet separates two dark triangles'}
def extend(entries,folder,out):
    sheet=Image.new('RGB',(800,16*44),'#36374a')
    draw=ImageDraw.Draw(sheet)
    def add(author,page,file,member,data,title,style,note,rect,action='still'):
        key=f'study-{len(entries)+1:02}'
        src=Image.open(BytesIO(data)).convert('RGBA')
        x,y,w,h=rect
        count=src.width//w if style=='character' else 1
        rects=[[x+i*w,y,w,h] for i in range(count)]
        im=src.crop((x,y,x+w*count,y+h))
        im.save(out/(key+'.png'))
        j=len(entries)-27
        if j<99:
            px,py=j%20*40,j//20*44
            tile=im.resize((32,32),0)
            sheet.paste(tile,(px,py),tile)
            draw.text((px,py+31),key[6:])
        else:
            px,py=(j-99)%3*264,220+(j-99)//3*56
            for i in range(min(count,7)):
                tile=im.crop((i*32,0,i*32+32,32))
                sheet.paste(tile,(px+i*32,py),tile)
            draw.text((px,py+33),key[6:]+' '+title)
        entries.append(dict(id=key,title=title,author=author,source_page=page,archive=file,members=[member],
            license='CC0-1.0',evidence=page,retrieved='2026-12-11',member_sha256=[sha256(data).hexdigest()],
            rects=rects,order=list(range(count)),durations_ms=[50]*count if count>1 else None,
            duration_source='Publisher specifies 50ms per frame.' if count>1 else None,
            subject={'character':'character','rpg':'inventory'}.get(style,'environment'),action=action,
            view={'character':'side','rpg':'front'}.get(style,'overhead'),scale=w,palette='limited',path=key+'.png',style=style,note=note))
    for pack,rows in tiles.items():
        with ZipFile(folder/(pack+'.zip')) as z:
            for row in rows.splitlines():
                n,desc=row.split(' ',1)
                name=f'Tiles/tile_{int(n):04}.png'
                add('Kenney','https://kenney.nl/assets/'+pack,pack+'.zip',name,z.read(name),desc.split('|')[0],pack,desc.split('|')[1],[0,0,16,16])
    for n,desc in items.items():
        add('Jetrel','https://opengameart.org/content/16x16-rpg-items','items.png','https://opengameart.org/sites/default/files/items.png',(folder/'items.png').read_bytes(),desc.split('|')[0],'rpg',desc.split('|')[1],[n%8*16,n//8*16,16,16])
    with ZipFile(folder/'pixel-adventure-1.zip') as z:
        for name in sorted(z.namelist()):
            if not name.startswith('Free/Main Characters/') or not name.endswith('(32x32).png'):continue
            who=name.split('/')[-2]
            action=name.split('/')[-1].split(' (')[0]
            if (who,action) in [('Mask Dude','Idle'),('Ninja Frog','Run'),('Pink Man','Fall'),('Virtual Guy','Fall')]:continue
            note={'Double Jump':'The outline rotates through a horizontal pose before returning upright.',
                  'Fall':'Compare the lowered feet with the tucked jump silhouette.',
                  'Hit':'Two bright silhouettes hold the outside shape before the palette returns.',
                  'Idle':'Small changes at the top preserve the planted base.',
                  'Jump':'Compare the short foot marks under the lifted body.',
                  'Run':'Alternating extensions beneath the body carry the stride.',
                  'Wall Jump':'A compact leading side leaves space behind the figure.'}[action]
            note+=' '+{'Mask Dude':'Turquoise feathers identify the head edge.',
                        'Ninja Frog':'Track the red headband against the green mass.',
                        'Pink Man':'The square white hood frames a much smaller pink centre.',
                        'Virtual Guy':'The warm horizontal visor cuts through the blue helmet.'}[who]
            add('Pixel Frog','https://pixelfrog-assets.itch.io/pixel-adventure-1','pixel-adventure-1.zip',name,z.read(name),who+' '+action,'character',note,[0,0,32,32],action.lower())
    # Secondary search terms stay outside the prompt until a specific lookup.
    for e in entries:
        terms=(e['title']+' '+e['note']).lower()
        tags={e['subject'],e['action'],e['style'],e['view']}
        for topic,words in {
            'lighting':'light shadow dusk contrast glow glint',
            'material':'grain metal timber wood glass stone blade gem',
            'anatomy':'head hand foot feet limbs',
            'hair':'hair beard',
            'weather':'snow winter rain',
            'effect':'spark slash hit torch',
            'plants':'tree grass fern crown leaf leaves foliage',
            'architecture':'roof door wall arch cabin gate',
        }.items():
            if any(w in terms.split() for w in words.split()):tags.add(topic)
        tags.add('micro' if e['scale']<=16 else 'sprite' if e['scale']<=64 else 'scene')
        e['tags']=sorted(tags)
    assert len(entries)==150
    sheet.save(out/'collection.png')
