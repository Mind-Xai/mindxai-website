# Generates 1200x630 social share images per page into src/assets/og-<page>.jpg
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(R, 'src', 'assets')
sys.path.insert(0, os.path.join(R, 'src'))
import more2, more3
F = '/usr/share/fonts/opentype/inter/'
fb = lambda s: ImageFont.truetype(F + 'InterDisplay-Bold.otf', s)
fm = lambda s: ImageFont.truetype(F + 'Inter-Medium.otf', s)
logo = Image.open(os.path.join(A, 'logo.png')).convert('RGBA').resize((64, 64))

def bg(name):
    im = Image.open(os.path.join(A, name)).convert('RGB')
    w, h = im.size; t = 1200 / 630
    if w / h > t: nw = int(h * t); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w / t); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = im.resize((1200, 630), Image.LANCZOS)
    ov = Image.new('RGBA', (1200, 630))
    d = ImageDraw.Draw(ov)
    for x in range(1200):
        a = int(235 - 150 * (x / 1200))
        d.line([(x, 0), (x, 630)], fill=(7, 8, 13, a))
    return Image.alpha_composite(im.convert('RGBA'), ov)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def make(slug, kicker, title, bgimg):
    im = bg(bgimg); d = ImageDraw.Draw(im)
    im.alpha_composite(logo, (64, 56)); d.text((142, 70), 'Mind XAI', font=fb(34), fill='#ffffff')
    d.text((64, 170), kicker.upper(), font=fm(24), fill='#2de2d0')
    size = 64
    while True:
        lines = wrap(d, title, fb(size), 900)
        if len(lines) <= 3 or size <= 44: break
        size -= 4
    y = 214
    for l in lines: d.text((64, y), l, font=fb(size), fill='#ffffff'); y += int(size * 1.12)
    d.rectangle([64, 540, 64 + 300, 546], fill='#e83cf5'); d.rectangle([364, 540, 664, 546], fill='#2de2d0')
    d.text((64, 562), 'mindxai.org', font=fm(26), fill='#cfd3df')
    im.convert('RGB').save(os.path.join(A, f'og-{slug}.jpg'), quality=84)

P = [('index', 'AI · Back office · Fleet AI', 'AI that works for your business, even where the internet doesn\'t', 'hero-home.jpg'),
     ('back-office', 'Back-office teams', 'Your back office, without the overhead. From HR to invoicing, on one secure platform', 'control-room.jpg'),
     ('services', 'Services & pricing', 'Back-office teams, AI automation, websites and fleet AI', 'hero-home.jpg'),
     ('fleet-ai', 'S-Node · Fleet AI', 'The AI rides inside the truck, even with no signal', 'snode-cab.jpg'),
     ('calculator', 'Free calculator', 'How much could you save on back-office work?', 'control-room.jpg'),
     ('industries', 'Industries', 'Back-office and AI support, set up for your industry', 'control-room.jpg'),
     ('compare', 'Compare options', 'In-house vs freelancers vs large BPO vs Mind XAI', 'control-room.jpg'),
     ('resources', 'Free downloads', 'Checklists and sample reports for back-office and AI', 'ai-brain.jpg'),
     ('about', 'About Mind XAI', 'Built by people who have run vehicles, not just code', 'hero-fleet.jpg'),
     ('contact', 'Get a fixed quote', 'Tell us what you need. Fixed quote within one business day', 'hero-home.jpg')]
for s, k, t, b in P: make(s, k, t, b)
for d in more2.IND + more3.IND_MORE:
    make('industry-' + d[0], 'Industry · ' + d[1].replace('&', 'and'), d[3], 'snode-cab.jpg' if d[2] == 'truck' else 'control-room.jpg')
print('ok', len(P) + len(more2.IND) + len(more3.IND_MORE))
