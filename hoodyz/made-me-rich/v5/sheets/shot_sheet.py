"""Scene sheet: one frame per shot from the animatic (the shot's last key), with camera, size, time and action.
Plus, for the street shots 5-9, the frames the next stage changes. Run after animatic.py."""
import os, json, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; R_ = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F1, F2, F3 = ImageFont.truetype(B, 30), ImageFont.truetype(B, 20), ImageFont.truetype(R_, 18)
cuts = json.load(open(os.path.join(HERE, 'stage8/cuts.json')))['cuts'] + [786]
SHOTS = [  # set, camera, size, action (from CONCEPT.md's shot list, 14 Dec)
    ('HOME', 'A', 'MED', 'Bill tug: robot pulls the $100 from the pig'),
    ('HOME', 'B', 'INSERT', 'Bill into the laptop: 777, $1,000,000'),
    ('HOME', 'A', 'MED', 'High five missed, laptop shut, OUR->ITS, robot walks out'),
    ('HOME', 'C', 'CU', 'His palm up in the empty room'),
    ('STREET', 'S1', 'WIDE', 'Hoody on the steps, cup, cat; a coin drops in'),
    ('STREET', 'S2', 'MED', 'The red car pulls up with a bounce'),
    ('STREET', 'S3', 'CU', 'Eva sees Hoody, looks at the robot (the robot fills the frame)'),
    ('STREET', 'S4', 'MED-WIDE', 'Coin pick M2: "Reinvesting."'),
    ('STREET', 'S4', 'MED-WIDE', 'The car pulls away to the casino, coin at its chest'),
    ('CASINO', 'K', 'INSERT', 'The coin into the slot: 777'),
    ('STREET', 'S1', 'WIDE', 'Casino: bills, the women take the robot in'),
    ('STREET', 'S5', 'CU', 'Eva holds the shades, looks across at Hoody'),
    ('STREET', 'S1', 'WIDE', 'Eva sits by him; a $100 drifts into the cup, ITS->OUR'),
    ('STREET', 'S6', 'MED steps', 'The robot pinches the bill: the loop'),
]
vid = os.path.join(HERE, 'stage8/mmr5_animatic.mp4'); tmp = '/tmp/ss_%02d.png'
tiles = []
for i, (st, cam, size, act) in enumerate(SHOTS):
    a, b = cuts[i], cuts[i + 1]; f = b - 2                                             # the shot's last state
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.3f' % (f / 30), '-i', vid, '-frames:v', '1', '-vf', 'scale=270:480', tmp % i], check=True)
    im = Image.open(tmp % i).convert('RGB')
    t = Image.new('RGB', (290, 640), 'white'); t.paste(im, (10, 52)); d = ImageDraw.Draw(t)
    col = {'HOME': (90, 120, 200), 'STREET': (220, 120, 40), 'CASINO': (170, 60, 140)}[st]
    d.rectangle((0, 0, 290, 44), fill=col); d.text((10, 6), '%d' % (i + 1), fill='white', font=F1); d.text((62, 12), '%s  cam %s' % (st, cam), fill='white', font=F2)
    d.text((10, 540), '%s  %.1f s' % (size, (b - a) / 30), fill=(0, 0, 0), font=F2); d.text((180, 543), 'F%d-%d' % (a, b - 1), fill=(110, 110, 110), font=F3)
    words, line, y = act.split(), '', 570
    for w in words:
        if d.textlength(line + ' ' + w, font=F3) > 270: d.text((10, y), line.strip(), fill=(40, 40, 40), font=F3); line, y = '', y + 22
        line += ' ' + w
    d.text((10, y), line.strip(), fill=(40, 40, 40), font=F3)
    tiles.append(t)
W = 7 * 290 + 8 * 10; sh = Image.new('RGB', (W, 2 * 640 + 3 * 10 + 60), (230, 230, 230)); d = ImageDraw.Draw(sh)
d.text((10, 14), 'MY AI MADE ME RICH v5: scene sheet (animatic, 15 Dec). 14 shots, 26.2 s. Street cameras S1-S6 are drawn on the plan sheet.', fill=(0, 0, 0), font=F2)
for i, t in enumerate(tiles): sh.paste(t, (10 + (i % 7) * 300, 60 + (i // 7) * 650))
sh.save(os.path.join(HERE, 'sheets/mmr5_scene_sheet.png')); print('ok')
