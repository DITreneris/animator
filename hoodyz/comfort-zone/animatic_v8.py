"""Comfort Zone - animatic v8 (30 Nov), 480 frames (16.0 s). v3-v7 and tv_v3-v5 untouched (imported, changed at import here).
Structure C, Tomas (all a, "proceed"):
  - the opener is simple: his pose at the line, the slogan as the video's title (~1 s, with his voice), the foot comes down
    beyond the line. No room, no rewind, no chalked motto; the label COMFORT ZONE lives on the rug in every shot;
  - ONE medal: gold "1" on the sign; it flies to the robot (which has none before). The bar: HIS MEDAL -> ITS MEDAL when it lands;
  - the flight is 1.4 s (the lightning, then the flight, then Eva's reaction); the sofa shot 1.4 s; the wind 0.6 s; the wide 1.0 s;
  - the END is the room: Eva's photo (the hook empty) fills the frame, the camera pulls back - it is on a portrait TV; the robot
    on the sofa has the medal, the cat, the plaid, his slippers, the cup; Hoody stands beside it in socks, proud; he turns the
    remote on the TV and presses: the video starts again (the bar back to HIS MEDAL), the camera pushes into the TV = frame 0.
  python3 animatic_v8.py strips | mute DIR"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tv_v5 as T5                                    # (imports tv_v4 -> tv_v3 -> animatic_v7: v7's changes to v3 are in force)
T4, T3, V3, W6 = T5.T4, T5.T3, T5.V3, T5.W6
import animatic_v7 as V7
V5 = V7.V5
import world_v4 as W4, world_v5 as W5
from animatic_v3 import F, W, H, hx, ss, seg, lerp, RX, SEAT_Y, AS
KP, TL = V3.KP, V3.TL
T5.PTV = (676, 388, 282, 282 * 16 / 9.)                               # exactly 9:16, so the push-in lands on frame 0 pixel for pixel

# ---- the label on the rug in every shot; no chalked motto at the line
W4.label = lambda c, motto=0.0: W5.label(c, 0.0)

# ---- one medal: the robot has none until the gold one lands; then it hangs high on its chest, clear of the cat
def _medals(c, x, gy, s, n=1, glint=0.0):
    if n >= 2: W6.medal_on(c, x - 6, gy - 50, s * .9, glint)
W4.medals = _medals
LAND = (RX - 6, SEAT_Y + 40 - 66 - 280 * AS * .9 + 196 * AS * .9)
V3.FLY = V3.FLY[:-3] + [(212, (440, 1040)), (215, (350, 1040)), (218, LAND)]
V3.CATL = (RX + 14, SEAT_Y - 6)
V7.patch('cat_on_lap',
         ("p[1] - 110 * math.sin(math.pi * k)", "p[1] - 46 * math.sin(math.pi * k)"),
         (" * (1 if k < .5 else -1), 'awake'", ", 'awake'"),
         ("cat2(c, *CATL, s=-.72,", "cat2(c, *CATL, s=.72,"),
         ("CATL[1], -.72, 'snuggle'", "CATL[1], .72, 'snuggle'"))
V7.patch('eva', ("    elif n < 212: x, ex", "    elif n < 217: x, ex"))                  # her reaction after the flight
V7.patch('robot',                                                                       # v7's robot, minus the old medal's glint
      ("        if n < 60: x, kw = AX, dict(eye='happy', look=(16, -10))\n        elif n < 72: x, kw = lerp(AX, 600, seg(n, 60, 72)), dict(eye='happy', walk=n * .6, look=(14, -8))",
       "        if n < 60: x, kw = AX, dict(eye='happy', look=(16, -10))\n        elif n < 67: x, kw = AX, dict(eye='happy', look=(-22, 6))          # it eyes the empty sofa\n"
       "        elif n < 74: x, kw = lerp(AX, 600, seg(n, 67, 74)), dict(eye='happy', walk=n * .9, look=(14, -8))"),
      ("    k = ss(seg(n, 124, 132)); (pa, wa, ha, ra), (pb, wb, hb, rb) = PL_BACK, PL_LAP          # it pulls the plaid off the back onto its lap\n"
       "    pc = lerp2(pa, pb, k); pc = (pc[0], pc[1] - 40 * math.sin(math.pi * k))\n    plaid(c, pc[0], pc[1], lerp(wa, wb, k), lerp(ha, hb, k), lerp(ra, rb, k))",
       "    (pb, wb, hb, rb) = PL_LAP; k = ss(seg(n, 132, 140)); hh = lerp(16, hb, k); top = pb[1] - hb / 2\n"
       "    if n >= 132: plaid(c, pb[0], top + hh / 2, wb, hh, 0.)"),
      ("    for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, RX + q * 34, SEAT_Y + 66, AS * 1.15, q, 1.1)",
       "    ks = ss(seg(n, 122, 127))\n    for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, RX + q * lerp(26 * AS, 34, ks), lerp(SEAT_Y + 36, SEAT_Y + 66, ks), AS * 1.15, q, 1.1)"),
      ("    look = (0, 16) if (214 <= n < 226 or 131 <= n < 140)",
       "    look = (-8, -18) if 205 <= n < 216 else (0, 16) if (216 <= n < 226 or 131 <= n < 140)"),
      ("    eye = 'open' if 214 <= n < 222 else 'happy'", "    eye = 'open' if 205 <= n < 222 else 'happy'"),
      ("    A.myai(c, RX, gy, AS, eye=eye, arms=arms_, look=look, talk=talk)\n",
       "    if n < 132: plaid(c, *PL_BACK[0], PL_BACK[1], PL_BACK[2], PL_BACK[3])\n    A.myai(c, RX, gy, AS, eye=eye, arms=arms_, look=look, talk=talk)\n"),
      ("    if 132 <= n < 141:", "    if False:"))

# ---- the bar: HIS MEDAL -> ITS MEDAL when it lands
def _topbar(c, n):
    if 218 <= n < 230: KP.capsule_pop(c, 'ITS MEDAL', 1 + .35 * math.sin(math.pi * seg(n, 218, 230)))
    else: F.topbar(c, 'ITS MEDAL' if n >= 218 else 'HIS MEDAL')
V3.topbar = _topbar

# ---- the timeline
#            new a, b, v3 a, b
V5.SHOTS = [(0, 36, 0, 28),          # 1 the pose at the line, the title, the foot down beyond the line (1.2 s)
            (36, 66, 28, 48),        # 2 the wide: the island, Eva's phone; he raises the fist to her (1.0)
            (66, 93, 48, 62),        # 3 her phone: REC (0.9)
            (93, 132, 62, 98),       # 4 the robot eyes the sofa, steps into his slippers (1.3)
            (132, 150, 98, 112),     # 5 the wind (0.6)
            (150, 192, 112, 160),    # 6 the island: it sits, the cat, the plaid, "Comfy!" (1.4)
            (192, 249, 160, 199),    # 7 the sign: rain, the glint, hope, the reach, the lightning on the hook (1.9)
            (249, 291, 199, 218),    # 8 the flight: over his palm, across the dark, onto the robot (1.4)
            (291, 324, 218, 246),    # 9 ITS MEDAL; the selfie (1.1)
            (324, 351, 246, 266),    # 10 "...magic." (0.9)
            (351, 372, 266, 300),    # 11 the contrast, the sigh (0.7)
            (372, 408, 300, 312)]    # 12 her phone: he sees it, the hero face, the shutter (1.2)
V5.NF = 10 ** 6
E0 = 408                              # the shutter's white (4), the photo (8)
PB0, RM0, PR, PI0, NF = 420, 438, 458, 465, 480   # pull-back, the room, the press, the push-in

_C = {}
def photo():
    if 'p' not in _C: _C['p'] = T5.photo()
    return _C['p']
def first():
    if 'f' not in _C: _C['f'] = T5.frame0(bar=False)
    return _C['f']

def room(k, img, aim, label):
    """k 0: the TV's picture fills the frame; k 1: the room."""
    x0, y0, w, h = T5.PTV; z = lerp(W / float(w), 1., k); tx, ty = lerp(-x0 * W / float(w), 0, k), lerp(-y0 * W / float(w), 0, k)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    keep, cam = T3.screen, T4.CAM0
    T3.screen = lambda c_, *a, **kw: T5.ptv(c_, img); T4.CAM0 = (1.5, -40, 330)
    try:
        c.save(); c.translate(tx, ty); c.scale(z, z); T4.room(c, aim); c.restore()
    finally: T3.screen, T4.CAM0 = keep, cam
    F.topbar(c, label); return S

def draw(n, bubbles=True):
    if n == 0 or n == NF - 1:
        S = V5.draw(0, bubbles); T5.title(cairo.Context(S)); return S
    if n < E0:
        S = V5.draw(n, bubbles); o = V5.old(n)
        if o < 27: T5.title(cairo.Context(S), 1 - ss(seg(o, 20, 27)))
        return S
    if n < E0 + 4:                                                    # her shutter: to white
        S = V5.draw(E0 - 1, bubbles); c = cairo.Context(S); c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, (n - E0 + 1) / 4.); c.fill(); return S
    if n < PB0:                                                       # the photo, out of the white
        S = room(0., photo(), 0., 'ITS MEDAL'); a = 1 - seg(n, E0 + 4, E0 + 9)
        if a > 0: c = cairo.Context(S); c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, a); c.fill()
        return S
    if n < RM0: return room(ss(seg(n, PB0, RM0 - 1)), photo(), 0., 'ITS MEDAL')
    if n < PI0:                                                       # the room: he turns the remote on the TV and presses
        aim = ss(seg(n, RM0 + 10, RM0 + 17)); again = n >= PR
        return room(1., first() if again else photo(), aim, 'HIS MEDAL' if again else 'ITS MEDAL')
    return room(1 - ss(seg(n, PI0, NF - 2)), first(), 1., 'HIS MEDAL')

CUTS = [a for a, *_ in V5.SHOTS[1:]] + [E0, E0 + 4, PR]

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'strips'
    def img(S, w): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((w, int(w * H / W)))
    def grid(frames, path, cols, tw, mute=False):
        th = int(tw * H / W); out = Image.new('RGB', (cols * tw, ((len(frames) + cols - 1) // cols) * (th + 22)), (25, 25, 25)); d = ImageDraw.Draw(out)
        for i, f in enumerate(frames):
            x, y = (i % cols) * tw, (i // cols) * (th + 22); out.paste(img(draw(f, not mute), tw), (x, y + 22)); d.text((x + 4, y + 5), '%d F%d %.2fs' % (i + 1, f, f / 30), fill=(255, 255, 0))
        out.save(path)
    fr = list(range(0, NF, 8))
    if cmd == 'strips':
        grid(fr[:30], os.path.join(HERE, 'cz_an_v8_4fps_1.png'), 10, 196); grid(fr[30:], os.path.join(HERE, 'cz_an_v8_4fps_2.png'), 10, 196)
        grid(list(range(240, 296, 4)) + list(range(400, 480, 4)), os.path.join(HERE, 'cz_an_v8_detail.png'), 12, 180)
    elif cmd == 'mute':
        out = sys.argv[2]; grid(fr[:30], os.path.join(out, 'sheet_1.png'), 10, 196, True); grid(fr[30:], os.path.join(out, 'sheet_2.png'), 10, 196, True)
    print('ok')
