"""MMR v6 (21 Dec, Tomas: "abiejuose sužiūrime uodegų kryptis ... dead zones, TikTok ir YouTube"): every bubble on every
frame of both parts: its box against the apps' dead zones, its tail against its speaker's face.

Dead zones at 1080x1920 (the series' combined rule, CLAUDE.md): text inside x 60-960, y 210-1600. Per app, for the
overlay sheet: TikTok (top 0-210, right rail x > 960 at y 640-1560, caption y > 1560), YouTube Shorts (top 0-190, right
rail x > 950 at y 780-1620, title y > 1620).
Tails (CLAUDE.md): Hoody's ends beside his ear at mouth height; MY AI's from the side to its face screen. Measured: the
tip's distance from the speaker's face (screen px) and that it sits on the bubble's side of the face.
  python3 safe_tails.py      -> numbers per bubble, board/bubbles_full.png (each bubble at full size, first/mid/last frame),
                                board/deadzones_<part>.png (the keys with both apps' zones drawn)"""
import os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', 'v5')
for p in (V5, os.path.join(V5, 'stage9'), os.path.join(V5, 'stage6'), os.path.join(HERE, 'gemini_hands'), os.path.join(HERE, 'part1'), os.path.join(HERE, 'part2')):
    sys.path.insert(0, p)
import g4
from PIL import Image, ImageDraw

LOG = []
_bubble = g4.bubble


def bubble(c, text, size, tip, cx, cy):
    box = _bubble(c, text, size, tip, cx, cy); LOG.append(dict(text=text, tip=tuple(tip), box=box)); return box


def load(name, rel):
    sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, rel)); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m


def faces_render():
    """Also record each render's faces through its camera (the speaker's screen position)."""
    old = g4.render
    def r(shot):
        z = g4.clamp_cam(*shot[3]); FACES[0] = {k: g4.cam(v, *z) for k, v in shot[5].items()}; return old(shot)
    g4.render = r


FACES = [{}]


def run():
    g4.bubble = bubble; faces_render()
    import h1, g2
    P8 = load('p2_shot8', 'part2/shot8.py'); P14 = load('p2_shot14', 'part2/shot14.py')
    g2.PREV_POSE[0] = None; g4.master(lambda: g2.panel_A('slot')); cam0 = g4.seam_cam(g2.CLAW0[0])
    jobs = [('P1 shot 1', 60, lambda f: h1.shot1_frame(f, cam0)[0]), ('P2 shot 8', P8.N, lambda f: P8.render(f)[0]), ('P2 shot 14', P14.N, lambda f: P14.render(f)[0])]   # round 2-3 lengths
    rows, bad = [], []
    for name, n, fn in jobs:
        for f in range(n):
            LOG.clear(); S = fn(f)
            for b in LOG:
                spk = 'MY AI' if b['text'] in ('Trust me.', 'Reinvesting.') or b['text'].startswith('You said') else 'Hoody'
                face = FACES[0].get(spk) or FACES[0].get(spk + ' (its line)')
                x0, y0, x1, y1 = b['box']; safe = x0 >= 60 and x1 <= 960 and y0 >= 210 and y1 <= 1600
                d = ((b['tip'][0] - face[0]) ** 2 + (b['tip'][1] - face[1]) ** 2) ** .5 if face else -1
                side_ok = face is None or ((b['tip'][0] - face[0]) * (((x0 + x1) / 2) - face[0]) >= 0)
                rows.append((name, f, b['text'], spk, tuple(int(v) for v in b['box']), safe, int(d), side_ok, S, b))
                if not safe or not side_ok: bad.append((name, f, b['text'], tuple(int(v) for v in b['box']), safe, side_ok))
    return rows, bad


def sheets(rows):
    by = {}
    for r in rows: by.setdefault((r[0], r[2]), []).append(r)
    picks = []
    for k, rs in by.items():
        for r in (rs[0], rs[len(rs) // 2], rs[-1]): picks.append(r)
    tiles = []
    for name, f, text, spk, box, safe, d, side_ok, S, b in picks:
        S.write_to_png('/tmp/sb.png'); im = Image.open('/tmp/sb.png').convert('RGB')
        x0, y0, x1, y1 = box; tx, ty = b['tip']
        cx0, cy0 = max(0, min(x0, tx) - 40), max(0, min(y0, ty) - 40); cx1, cy1 = min(1080, max(x1, tx) + 120), min(1920, max(y1, ty) + 120)
        c = im.crop((int(cx0), int(cy0), int(cx1), int(cy1))); c.thumbnail((520, 420))
        tiles.append(('%s F%d %s  tip-face %dpx%s' % (name, f, spk, d, '' if safe else ' SAFE!'), c))
    W_ = 540; H_ = 450; cols = 3; rows_n = (len(tiles) + cols - 1) // cols
    sh = Image.new('RGB', (cols * W_, rows_n * H_), 'white'); dr = ImageDraw.Draw(sh)
    for i, (t, c) in enumerate(tiles):
        x, y = (i % cols) * W_, (i // cols) * H_; sh.paste(c, (x + 10, y + 24)); dr.text((x + 10, y + 6), t, fill='black')
    sh.save(os.path.join(HERE, 'board', 'bubbles_full.png'))


ZONES = {'TikTok': [(0, 0, 1080, 210), (960, 640, 1080, 1560), (0, 1560, 1080, 1920)],
         'YouTube': [(0, 0, 1080, 190), (950, 780, 1080, 1620), (0, 1620, 1080, 1920)]}


def deadzones(part, keys):
    tiles = []
    for f in keys:
        im = Image.open('/tmp/mmr6/%s/%04d.png' % (part, f)).convert('RGBA').resize((270, 480))
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for (x0, y0, x1, y1) in ZONES['TikTok']: d.rectangle((x0 / 4, y0 / 4, x1 / 4, y1 / 4), fill=(255, 0, 80, 60))
        for (x0, y0, x1, y1) in ZONES['YouTube']: d.rectangle((x0 / 4, y0 / 4, x1 / 4, y1 / 4), outline=(0, 120, 255, 255), width=2)
        d.rectangle((60 / 4, 210 / 4, 960 / 4, 1600 / 4), outline=(0, 170, 0, 255), width=1)
        tiles.append((f, Image.alpha_composite(im, ov).convert('RGB')))
    sh = Image.new('RGB', (len(tiles) * 274, 500), 'white'); dr = ImageDraw.Draw(sh)
    for i, (f, t) in enumerate(tiles): sh.paste(t, (i * 274, 18)); dr.text((i * 274 + 4, 3), '%s F%d %.1fs' % (part, f, f / 30), fill='black')
    sh.save(os.path.join(HERE, 'board', 'deadzones_%s.png' % part))


if __name__ == '__main__':
    rows, bad = run()
    seen = {}
    for name, f, text, spk, box, safe, d, side_ok, S, b in rows:
        k = (name, text); s = seen.setdefault(k, dict(n=0, unsafe=0, wrong_side=0, dmin=9e9, dmax=0, f0=f))
        s['n'] += 1; s['unsafe'] += not safe; s['wrong_side'] += not side_ok; s['dmin'] = min(s['dmin'], d); s['dmax'] = max(s['dmax'], d); s['f1'] = f
    for (name, text), s in seen.items():
        print('%-11s %-28s F%d-%d  frames %d  outside safe %d  tail on the wrong side %d  tip-face %d-%d px' % (name, text, s['f0'], s['f1'], s['n'], s['unsafe'], s['wrong_side'], s['dmin'], s['dmax']))
    sheets(rows)
    deadzones('p1', [0, 45, 80, 150, 205, 250, 290, 330, 360, 400, 419])                      # round 3 cut
    deadzones('p2', [0, 30, 61, 120, 170, 200, 222, 260, 330, 380, 420, 440])
