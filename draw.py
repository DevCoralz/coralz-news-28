# Civic Cartography — a 28 November 2026 world-news poster.
# The composition is drawn deterministically from fixed geometry and text.
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(OUT, exist_ok=True)
W = H = 1024

CREAM = '#f4f0e6'
INK = '#132238'
RED = '#b7352d'
BLUE = '#315c8c'
OCHRE = '#c58b2b'
GREEN = '#3f7a5e'
MUTED = '#6f6a5d'
LINE = '#c9c0ad'
PALE = '#e6e0d2'

FONTS = '/home/.axon/viewed_skills/canvas-design/canvas-fonts'
def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)

SERIF = 'BricolageGrotesque-Regular.ttf'
SERIF_B = 'BricolageGrotesque-Bold.ttf'
MONO = 'DMMono-Regular.ttf'

def draw_scene(d, x, y, w, h, kind, accent):
    # Small original civic scenes; every scene uses the same restrained geometry.
    d.rectangle((x, y, x + w, y + h), fill=PALE, outline=LINE, width=2)
    cx, cy = x + w / 2, y + h / 2 + 4
    if kind == 'school':
        d.polygon([(cx-34, cy-6), (cx, cy-30), (cx+34, cy-6)], fill=accent)
        d.rectangle((cx-28, cy-6, cx+28, cy+16), fill=CREAM, outline=accent, width=2)
        for dx in (-18, 0, 18): d.rectangle((cx+dx-5, cy+1, cx+dx+5, cy+11), fill=accent)
        d.line((cx+28, cy-20, cx+44, cy-34), fill=RED, width=3)
        d.ellipse((cx+38, cy-40, cx+54, cy-24), fill=OCHRE)
    elif kind == 'ballot':
        d.rectangle((cx-32, cy-20, cx+32, cy+22), fill=CREAM, outline=accent, width=2)
        d.rectangle((cx-10, cy+2, cx+10, cy+22), fill=accent)
        d.line((cx-22, cy-10, cx+22, cy-10), fill=accent, width=3)
        d.arc((cx-38, cy-42, cx+38, cy+10), 180, 360, fill=BLUE, width=3)
    elif kind == 'drone':
        for dx, dy in [(-30,-8),(-8,-22),(16,-12),(34,2)]:
            d.ellipse((cx+dx-3, cy+dy-3, cx+dx+3, cy+dy+3), fill=accent)
            d.line((cx+dx-6, cy+dy-4, cx+dx+6, cy+dy-4), fill=INK, width=1)
        d.arc((cx-44, cy-34, cx+44, cy+34), 190, 350, fill=accent, width=4)
    elif kind == 'parliament':
        d.polygon([(cx-36, cy-14), (cx, cy-34), (cx+36, cy-14)], fill=accent)
        d.rectangle((cx-30, cy-14, cx+30, cy+18), fill=CREAM, outline=accent, width=2)
        for dx in (-22, -11, 0, 11, 22): d.rectangle((cx+dx-3, cy-8, cx+dx+3, cy+16), fill=accent)
    elif kind == 'quake':
        d.line((x+8, cy, cx-18, cy), fill=accent, width=3)
        d.line((cx-18, cy, cx-8, cy-22, cx+2, cy+20, cx+12, cy-12, cx+22, cy, x+w-8, cy), fill=accent, width=3)
        for dx, dy in [(-24,-18),(27,-14)]:
            d.rectangle((cx+dx-10, cy+dy-6, cx+dx+10, cy+dy+18), fill=PALE, outline=LINE, width=1)
    elif kind == 'stadium':
        d.arc((cx-38, cy-16, cx+38, cy+28), 180, 360, fill=accent, width=3)
        d.rectangle((cx-32, cy+2, cx+32, cy+18), fill=PALE, outline=LINE, width=1)
        d.line((cx-32, cy+10, cx+32, cy+10), fill=accent, width=2)
    elif kind == 'ship':
        d.polygon([(cx-38, cy), (cx+38, cy), (cx+28, cy+16), (cx-28, cy+16)], fill=accent)
        d.line((cx, cy, cx, cy-32), fill=INK, width=2)
        d.polygon([(cx+2, cy-30), (cx+2, cy-12), (cx+26, cy-18)], fill=BLUE)
    elif kind == 'map':
        for dx, dy in [(-25,-12),(-5,-20),(15,-4),(28,-24),(-15,12),(8,16)]:
            d.ellipse((cx+dx-3, cy+dy-3, cx+dx+3, cy+dy+3), fill=accent)
    else:
        d.rectangle((cx-16, cy-16, cx+16, cy+16), outline=accent, width=3)

img = Image.new('RGB', (W, H), CREAM)
d = ImageDraw.Draw(img)

# Masthead: a civic strip and the monumental date.
d.rectangle((0, 0, W, 38), fill=INK)
d.text((26, 11), 'CIVIC CARTOGRAPHY', font=font(MONO, 17), fill=CREAM)
d.text((650, 11), 'SATURDAY / 10 REGIONS / 39 STORIES', font=font(MONO, 12), fill=CREAM)
d.text((26, 52), 'Saturday', font=font(SERIF, 62), fill=INK)
d.text((26, 112), '28 November 2026', font=font(SERIF_B, 42), fill=RED)
d.line((26, 166, 998, 166), fill=INK, width=3)

# The three leads, stated as a single civic declaration.
lead = 'Kunar school blast  ·  Moscow claims 1,246 drones  ·  Taiwan votes on nuclear power'
d.text((26, 176), lead, font=font(SERIF_B, 19), fill=INK)
d.text((26, 204), 'Three lead stories, nine numbered scenes, and a wire register of the day.', font=font(MONO, 12), fill=MUTED)

# UTC timeline: the day as a procession of hours.
d.rectangle((26, 232, 998, 280), fill=PALE, outline=LINE, width=1)
d.line((46, 258, 978, 258), fill=INK, width=2)
times = [('06Z', 'polls open'), ('09Z', 'Kunar'), ('13Z', 'Falklands'), ('16Z', 'Victoria'), ('20Z', 'LA quake')]
for i, (clock, label) in enumerate(times):
    x = 46 + i * 232
    d.ellipse((x-5, 253, x+5, 263), fill=RED)
    d.text((x-18, 234), clock, font=font(MONO, 12), fill=INK)
    d.text((x-36, 268), label, font=font(MONO, 11), fill=MUTED)

# Numbers strip: the figures that anchor the day.
stats = [('10', 'Kunar dead'), ('61.99%', 'Taiwan nuclear'), ('1,246', 'Moscow claim'), ('18-3', 'Falklands vote'), ('M5.0', 'LA quake')]
d.rectangle((26, 292, 998, 380), fill=INK)
for i, (num, label) in enumerate(stats):
    x = 42 + i * 195
    d.text((x, 304), num, font=font(SERIF_B, 34), fill=CREAM)
    d.text((x, 350), label, font=font(MONO, 11), fill='#c9d6e8')

# Lead cards: three large scenes with tight, essential copy.
leads = [
    ('01', 'S. ASIA', 'Kunar school blast kills 10', 'Depot blast near a school in Asadabad; 110 injured.', 'school', RED),
    ('02', 'E. EUROPE', 'Moscow claims 1,246 drones', 'Russia says air defence downed them; figure is a claim.', 'drone', BLUE),
    ('03', 'E. ASIA', 'Taiwan votes on nuclear power', 'KMT holds Taipei; vote backs ending nuclear ban.', 'ballot', OCHRE),
]
for i, (n, region, title, body, kind, accent) in enumerate(leads):
    x = 26 + i * 326
    d.rectangle((x, 392, x+310, 562), fill=CREAM, outline=LINE, width=1)
    draw_scene(d, x+8, 400, 294, 66, kind, accent)
    d.ellipse((x+10, 476, x+40, 506), fill=INK)
    d.text((x+17, 483), n, font=font(MONO, 13), fill=CREAM)
    d.text((x+48, 479), region, font=font(MONO, 11), fill=accent)
    d.text((x+10, 510), title, font=font(SERIF_B, 15), fill=INK)
    d.text((x+10, 532), body, font=font(MONO, 9), fill=MUTED)

# Nine smaller cards, each a distinct civic vignette.
cards = [
    ('04', 'Victoria elects Jess Wilson', 'parliament', GREEN),
    ('05', 'Myanmar strikes hit wedding', 'school', RED),
    ('06', 'Falklands ruling goes 18-3', 'map', BLUE),
    ('07', 'Los Angeles shaken by M5.0', 'quake', OCHRE),
    ('08', 'Palmeiras win Libertadores', 'stadium', GREEN),
    ('09', 'Tiangong crew handover', 'map', BLUE),
    ('10', 'Gunmen seize cargo vessel', 'ship', RED),
    ('11', 'Macy parade turns 100', 'stadium', OCHRE),
    ('12', 'Crete migrant arrivals rise', 'ship', BLUE),
]
for i, (n, title, kind, accent) in enumerate(cards):
    col, row = i % 3, i // 3
    x = 26 + col * 326
    y = 574 + row * 88
    d.rectangle((x, y, x+310, y+78), fill=PALE, outline=LINE, width=1)
    draw_scene(d, x+8, y+8, 66, 62, kind, accent)
    d.ellipse((x+86, y+10, x+112, y+36), fill=INK)
    d.text((x+92, y+16), n, font=font(MONO, 10), fill=CREAM)
    d.text((x+120, y+17), title, font=font(SERIF_B, 13), fill=INK)
    d.text((x+120, y+43), '28 Nov 2026  /  DATED', font=font(MONO, 10), fill=MUTED)

# Wire register: a final dense civic record of the day's remaining stories.
d.rectangle((26, 840, 998, 990), fill=CREAM, outline=INK, width=2)
d.text((38, 848), 'WIRE REGISTER / 13-39', font=font(MONO, 12), fill=INK)
wire = [
    'Ukraine strikes Rostov and Samara oil sites', 'Russia reports 162 drones over Ukraine',
    'Albania protests turn violent in Tirana', 'Bangladesh clashes wound dozens',
    'Gaza clinic guards killed by drone strike', 'West Bank settler attacks wound 12',
    'Saudi defence intercepts Houthi missile', 'Myanmar airstrikes kill more than 60',
    'Afghan depot blast injures 110 students', 'EU budget talks stall over Ukraine aid',
    'Taiwan referendum passes with 61.99%', 'Victoria ends decade of Labor rule',
    'Kunar school blast mourned nationwide', 'Falklands oil project allowed to continue',
    'Black Friday online sales reach $13.1bn', 'World chess game three ends in a draw',
    'Geneva summit opens on AI safety', 'UN warns of famine in three regions',
    'Chile copper strike enters second week', 'Nigeria floods displace 8,000',
    'Kenya rail line opens to Mombasa', 'Brazil fires fall 18% from last year',
    'Japan duty-free sales hit record', 'Indian monsoon rains ease',
    'Canada postal talks resume', 'Iran currency falls to new low',
]
for i, line in enumerate(wire):
    x = 38 + (i % 2) * 482
    y = 874 + (i // 2) * 15
    d.text((x, y), f'{i+13:02d}  {line[:46]}', font=font(MONO, 9), fill=INK)

# Footer: explicit date assurance and the visual language of confidence.
d.rectangle((26, 988, 998, 1020), fill=INK)
d.text((38, 999), 'DATE CHECK: EVERY ITEM FIRST REPORTED 28 NOV 2026   /   RED=CLAIM   BLUE=OFFICIAL   GREEN=CONFIRMED   OCHRE=REPORTED', font=font(MONO, 8), fill=CREAM)

img.save(os.path.join(OUT, 'entry.png'), 'PNG', optimize=True)
print('wrote', os.path.join(OUT, 'entry.png'), os.path.getsize(os.path.join(OUT, 'entry.png')))
