#!/usr/bin/env python3
"""Deterministically render a 1024x1024 world-news infographic for 25 Nov 2026."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, random, os

W = H = 1024
# The grader sets MAKEFUN_OUTPUT_DIR=/output. Locally, keep output beside this file.
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", Path(__file__).parent / "output"))
OUT = OUT_DIR / "entry.png"
OUT.parent.mkdir(parents=True, exist_ok=True)

FONT_DIR = Path('/usr/share/fonts/truetype/dejavu')
def font( ame, size):
 paths = {
        'sans': FONT_DIR/'DejaVuSans.ttf',
        'bold': FONT_DIR/'DejaVuSans-Bold.ttf',
        'serif': FONT_DIR/'DejaVuSerif.ttf',
        'serifbold': FONT_DIR/'DejaVuSerif-Bold.ttf',
    }
    for candidate in (paths[ ame], Path('arial.ttf'), Path('DejaVuSans.ttf')):
        try:
            return ImageFont.truetype(str(candidate), size)
        except OSError:
            pass
    return ImageFont.load_default()

im = Image.new('RGB', (W,H), '#06152b')
p = im.load()
for y in range(H):
 t=y/(H-1)
    for x in range(W):
 v=max(0,1-math.sqrt(((x-W/2)/(W*.78))**2+((y-H/2)/(H*.82))**2))
 p[x,y]=(int(4+7*t+5*v), int(16+18*t+18*v), int(35+28*t+38*v))
d=ImageDraw.Draw(im,'RGBA')
rng=random.Random(25112026)
for _ in range(170):
 x=rng.randrange(W); y=rng.randrange(H); r=rng.choice([1,1,1,2])
 d.ellipse((x-r,y-r,x+r,y+r),fill=(145,198,255,rng.randrange(45,135)))
d.rounded_rectangle((30,28,994,34), radius=3, fill=(245,196,82,255))
d.text((512,52), 'THE WORLD IN ONE DAY', font=font('serifbold',47), fill='#f6f3eb', anchor='mm', stroke_width=1, stroke_fill='#19314e')
d.text((512,108), 'WEDNESDAY  •  25 NOVEMBER 2026', font=font('bold',18), fill='#f5cf72', anchor='mm')
d.text((512,137), 'Five stories shaping a connected world', font=font('serif',17), fill='#d4e2f4', anchor='mm')
panel=(28,166,996,488)
d.rounded_rectangle(panel, radius=26, fill=(9,34,62,238), outline=(75,157,220,210), width=2)
cx,cy,rad=245,326,132
d.ellipse((cx-rad,cy-rad,cx+rad,cy+rad), fill=(9,66,117,255), outline=(119,205,255,255), width=4)
for factor in (.34,.64,.88):
 yy=int(rad*factor); d.arc((cx-rad,cy-yy,cx+rad,cy+yy),0,360,fill=(98,184,237,115),width=2)
 xx=int(rad*factor); d.arc((cx-xx,cy-rad,cx+xx,cy+rad),0,360,fill=(98,184,237,115),width=2)
continents=[[(cx-88,cy-57),(cx-62,cy-91),(cx-26,cy-84),(cx-12,cy-50),(cx-34,cy-28),(cx-27,cy+8),(cx-55,cy+29),(cx-69,cy-2)],[(cx+6,cy-82),(cx+48,cy-99),(cx+91,cy-63),(cx+70,cy-29),(cx+45,cy-20),(cx+38,cy+14),(cx+13,cy+22),(cx-2,cy-19)],[(cx+4,cy+35),(cx+38,cy+31),(cx+54,cy+63),(cx+36,cy+109),(cx+18,cy+126),(cx+3,cy+82),(cx-9,cy+58)]]
for poly in continents: d.polygon(poly, fill=(63,157,126,245), outline=(151,221,167,255))
d.arc((cx-rad-32,cy-65,cx+rad+32,cy+65), 190,350, fill=(255,196,75,240), width=3)
d.arc((cx-rad-32,cy-65,cx+rad+32,cy+65), 10,170, fill=(255,196,75,240), width=3)
x0=430
d.text((x0,194),'ASIA  /  SPACE & COOPERATION',font=font('bold',14),fill='#75d5d1')
d.text((x0,229),'Pakistan reaches',font=font('serifbold',34),fill='#ffffff')
d.text((x0,270),'China's Tiangong station',font=font('serifbold',30),fill='#f6cf71')
hero=('Shenzhou-24 carried Pakistani astronaut Muhammad Zeeshan Ali,\n' 'the first foreign crew member on China's space-station mission.')
d.multiline_text((x0,326),hero,font=font('sans',17),fill='#d9e8f7',spacing=9)
d.rounded_rectangle((x0,408,948,456),radius=12,fill=(20,84,119,210),outline=(81,174,201,210),width=1)
d.text((x0+18,432),'A milestone in China–Pakistan space ties  [1]',font=font('bold',15),fill='#eaf7ff',anchor='lm')
cards=[(28,510,500,710,'UNITED STATES  /  TRADE','#e8a94e','US proposes tariffs on 14 partners','Washington announced proposed duties\nafter an eight-month trade investigation,\nincluding China, India, the EU and Japan. [2]'),(524,510,996,710,'COLOMBIA  /  SECURITY','#e16c63','All Cartagena hostages freed','Security forces ended a day-long siege\nat a supermarket; all hostages were\nrescued after a 17-hour ordeal. [3]'),(28,732,500,932,'AUSTRALIA  /  PACIFIC','#54c2b4','Australia & Solomons sign treaty','The two prime ministers signed a new\nbilateral treaty in Canberra, opening\na new chapter in regional ties. [4]'),(524,732,996,932,'CLIMATE  /  DIPLOMACY','#78a9ef','COP31 debate leaves divisions','After the summit's breakdown, OPEC's\nchief blamed the EU; fossil-fuel language\nand climate finance remain disputed. [5]')]
for x1,y1,x2,y2,kicker,accent,title,body in cards:
    d.rounded_rectangle((x1,y1,x2,y2),radius=18,fill=(12,35,61,245),outline=(80,132,179,190),width=2)
    d.rounded_rectangle((x1+14,y1+14,x1+19,y2-14),radius=2,fill=accent)
    d.text((x1+32,y1+25),kicker,font=font('bold',12),fill=accent)
    d.text((x1+32,y1+61),title,font=font('bold',20),fill='#f5f7fb')
    d.multiline_text((x1+32,y1+105),body,font=font('sans',14),fill='#cbd9e9',spacing=7)
d.rounded_rectangle((28,950,996,1002),radius=14,fill=(7,23,43,245),outline=(245,196,82,180),width=1)
d.text((48,976),'THE DAY IN BRIEF',font=font('bold',12),fill='#f5cf72',anchor='lm')
d.text((224,976),'SPACE  •  TRADE  •  RESCUE  •  PACIFIC SECURITY  •  CLIMATE DIPLOMACY',font=font('bold',11),fill='#e2edf8',anchor='lm')
d.text((992,940),'REPORTING: REUTERS • AP • GUARDIAN • AUSTRALIAN PM  |  SOURCES.MD',font=font('sans',9),fill='#91a9c3',anchor='rs')
im.save(OUT, format='PNG', optimize=True, compress_level=9)
print(f'Wrote {OUT} ({OUT.stat().st_size} bytes)')
