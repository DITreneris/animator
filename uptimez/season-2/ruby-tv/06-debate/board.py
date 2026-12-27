"""Ruby TV 6, The Debate: the board (stills only). 1080x1920.
python3 board.py <work dir> -> board.png and the frames. Everything is ours already: Cain (characters/politician), Ruby's library, the club's bag with his sticker (bag_yes.py), the show's header and approved caption."""
import os, sys, math, ast, cv2, cairo, numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.abspath(H_ + '/../..'); W, H = 1080, 1920; OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/debate'
sys.path.insert(0, S2 + '/runway/reusable/live-captions'); import rtvcap, zonegate as Z
INK, GOLD = (.16, .11, .09), (.86, .72, .42); BL, BLD, RD, RDD = (.36, .52, .80), (.16, .27, .52), (.84, .38, .38), (.55, .12, .15)
_n = dict(cairo=cairo, np=np, math=math, W=W, H=H, FAULTS=[])
for f in ast.parse(open(S2 + '/ruby-tv/02-suzan/film/ruby_tv_next_boards_v1.py').read()).body:
    if (isinstance(f, ast.FunctionDef) and f.name in ('ink', 'text', 'box', 'head', 'live')) or (isinstance(f, ast.Assign) and 'GOLD' in ast.dump(f.targets[0])): exec(compile(ast.Module([f], []), 'b', 'exec'), _n)
ink, text, box, head, live = (_n[k] for k in ('ink', 'text', 'box', 'head', 'live'))
rd = lambda p: cv2.imread(p, -1); C_ = S2 + '/characters/politician/'; cain = {k: rd(C_ + k + '.png') for k in [a + '_%02d' % i for a, m in (('turn', 8), ('smile_L', 6), ('smile_R', 6)) for i in range(1, m + 1)]}
BAG = {k: rd(H_ + '/art/bag_%s.png' % k) for k in ('closed', 'jammed')}; FLOOR = 1322                                                       # where everybody stands
def lay(im, q, k, x, y, ax, ay):
    """q's point (ax, ay) on (x, y), scale k."""
    m = np.float32([[k, 0, x - ax * k], [0, k, y - ay * k]]); a = q[..., 3:].astype(np.float32) / 255; p = cv2.warpAffine(np.dstack([q[..., :3] * a, q[..., 3:]]).astype(np.float32), m, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); w = (p[..., 3:] / 255).clip(0, 1); return (im * (1 - w) + p[..., :3]).clip(0, 255).astype(np.uint8)
def room(signs=True):
    """one stage, two corners, a gold line down the middle."""
    im = np.zeros((H, W, 3), np.uint8)
    def f(c):
        for x, wall, fl in ((0, BL, BLD), (540, RD, RDD)):
            c.rectangle(x, 236, 540, 984); c.set_source_rgb(*wall); c.fill(); c.rectangle(x, 1200, 540, 160); c.set_source_rgb(*fl); c.fill()
        c.set_source_rgba(0, 0, 0, .10)
        for x in range(90, 1080, 180): c.rectangle(x - 3, 236, 6, 964); c.fill()
        c.rectangle(0, 1192, W, 14); c.set_source_rgb(*INK); c.fill(); c.rectangle(530, 236, 20, 964); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        c.move_to(530, 1204); c.line_to(550, 1204); c.line_to(556, 1360); c.line_to(524, 1360); c.close_path(); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
        c.rectangle(0, 1354, W, H - 1354); c.set_source_rgb(.45, .04, .10); c.fill(); c.rectangle(0, 1354, W, 10); c.set_source_rgb(*GOLD); c.fill()
        for x in (270, 810):
            c.arc(x, 1690, 62, math.pi, 0); c.close_path(); c.set_source_rgba(.86, .72, .42, .30); c.fill()
            for a in range(5): q = math.pi + math.pi * (a + .5) / 5; c.move_to(x + 78 * math.cos(q), 1690 + 78 * math.sin(q)); c.line_to(x + 106 * math.cos(q), 1690 + 106 * math.sin(q)); c.set_source_rgba(.86, .72, .42, .30); c.set_line_width(13); c.stroke()
        if signs:
            for x, col, t in ((222, (.14, .32, .68), 'BLUE'), (578, (.86, .15, .17), 'RED')): box(c, x, 262, 280, 104, col, 8); text(c, t, x + 140, 342, 76)
    return ink(im, f)
ROOM = room(); WALL = room(False)
def cam(im, k, x, y): return cv2.warpAffine(im, np.float32([[k, 0, 540 - x * k], [0, k, 800 - y * k]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def man(im, n, x, k=1.36, y=FLOOR): return lay(im, cain[n], k, x, y, 320, 728)
def bag(im, x, y=FLOOR, k=.36, st='jammed'): return lay(im, BAG[st], k, x, y, 600, 800)
def air(im, who=None, s=None):
    if s: T.append((s, Z.capbox(who, s)))
    im = live(head(im)); return rtvcap.cap(im, who, s) if s else im
def ruby(n, k=1., x=0, y=238): r = cv2.imread(S2 + '/characters/ruby_library/ruby_%s.png' % n); return cv2.warpAffine(r, np.float32([[k, 0, x], [0, k, y]]), (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
T = []; PALM = rd(S2 + '/runway/reusable/ruby-otto-hero/ruby_palm.png')
def close(side, n, x=540, k=2.35):
    """one corner from nearer: the desk of the stage hides him from the waist."""
    im = cam(WALL, 1.9, 270 if side == 'b' else 810, 560); im = lay(im, cain[n], k, x, 330, 320, 40); im[1354:] = ROOM[1354:]; return im
def frames():
    F = []
    F.append(('0:00', 'Mėlynas koja stumia krepšį į raudoną kampą', air(bag(man(ROOM, 'smile_R_01', 285), 640))))
    F.append(('0:01', 'Krepšys jau pas raudoną. Šypsena, lyg nieko', air(man(bag(ROOM, 830), 'turn_02', 290))))
    F.append(('0:01,5', 'Pereina liniją: tas pats žmogus', air(man(bag(ROOM, 905), 'smile_R_04', 480))))
    F.append(('0:02', 'Dabar raudonas. Pamato krepšį, stumia atgal', air(bag(man(ROOM, 'smile_L_01', 795), 440))))
    F.append(('0:03', 'Ruby', air(ruby('R03'), None, 'Two candidates.|One debate!')))
    F.append(('0:05', 'Ruby už kadro: Lower taxes?', air(close('b', 'turn_01'), 'BLUE', 'Yes.')))
    F.append(('0:07', 'Ruby už kadro: Higher taxes?', air(close('r', 'turn_08'), 'RED', 'Yes!')))
    im = bag(cam(WALL, 2.3, 540, 1190), 540, 1330, .80); im[1354:] = ROOM[1354:]; F.append(('0:09', 'Krepšys ant linijos. Tyla', air(im, None, 'Is this your bag?')))
    F.append(('0:11', 'Pirmas „No.“ jo gyvenime', air(close('b', 'turn_02'), 'BLUE', 'No.')))
    F.append(('0:12', 'Šypsena dingo', air(close('r', 'turn_06'), 'RED', 'No!')))
    F.append(('0:13', 'Ruby tiesia delną', air(ruby('R04'), None, 'Can I have it?')))
    im = cam(WALL, 1.5, 540, 700); im = lay(im, cain['turn_04'], 2.2, 540, 330, 320, 40); im = bag(im, 540, 1240, .62); im[1354:] = ROOM[1354:]; F.append(('0:15', 'Burna sako taip, rankos nepaleidžia|GEMINI 1: apkabina krepšį abiem rankom', air(im, 'CAIN', 'Yes.')))
    im = cam(WALL, 1.25, 364, 720); im = lay(im, cain['turn_04'], 1.95, 760, 440, 320, 40); im = bag(im, 700, 1300, .55); im = lay(im, PALM, .78, 0, 1650, 0, 1919); im[1354:] = ROOM[1354:]; F.append(('0:16', 'Ruby traukia. Pusė mėlyna, pusė raudona|GEMINI 2: jos ranka ant rankenos', air(im, None, 'Finally! Both sides agree.')))
    F.append(('0:19', 'Ruby paleidžia, jis vėl stumia = 0:00', air(bag(man(ROOM, 'smile_R_01', 285), 640))))
    return F
if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(OUT, exist_ok=True); F = frames(); Z.check(T); w, h = 400, 711; cols = 7; S = Image.new('RGB', (cols * (w + 20) + 20, 2 * (h + 130) + 20), 'white'); d = ImageDraw.Draw(S); f1, f2 = (ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % b, z) for b, z in (('-Bold', 24), ('', 17)))
    for i, (t, s, im) in enumerate(F):
        cv2.imwrite(OUT + '/f%02d.png' % (i + 1), im); x, y = 20 + i % cols * (w + 20), 20 + i // cols * (h + 130); S.paste(Image.fromarray(cv2.cvtColor(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)), (x, y)); d.text((x, y + h + 8), '%d.  %s' % (i + 1, t), 'black', f1)
        for j, r in enumerate(s.split('|')): d.text((x, y + h + 42 + 26 * j), r, (190, 20, 30) if r.startswith('GEMINI') else (60, 60, 60), f2)
    S.save(OUT + '/board.png')
