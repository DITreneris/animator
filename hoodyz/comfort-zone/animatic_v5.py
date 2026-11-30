"""Comfort Zone - animatic v5 (29 Nov), 465 frames (15.5 s). animatic_v3.py / v4 untouched: v5 loads v3's drawing and changes
some of its functions and data at import, then retimes it like v4. Tomas's picks after the 3-viewer test of v4 (all a):
  1 the medal's handover is one unbroken flight: off the hook, over his palm, behind his head, then in an arc across the dark to
    the island, the camera easing from the sign to the sofa with it, and the robot (looking up) receives it - no exit at the
    frame's top and no second entrance (all three viewers called it a teleport);
  2 the ending breathes: her phone insert 1.2 s (he sees it, a beat, the smile), the flash and the card 1.0 s;
  3 the phone is hers: the insert is over her shoulder - her curls, ear and earring and shoulder in the foreground at the left
    edge, her arm from the shoulder with a real hand (palm behind the phone, thumb on the near edge, fingertips round the far one);
  4 small motion fixes: the hop onto the sofa 0.3 s; the cat's hop to the lap a low arc (not across the robot's face); in the
    wind the leaves and scraps fly past him from the right, not off him.
  python3 animatic_v5.py strips | mute DIR"""
import os, sys, math, inspect, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import animatic_v3 as V3
from animatic_v3 import TL, F, KP, W, H, txt, hx, ell, fs, rr, ss, seg, lerp, keyed   # noqa: F401
CV = V3.CV

def patch(fn_name, *pairs):
    """Re-define one of v3's functions in v3's own namespace with exact text replacements (each must match once)."""
    src = inspect.getsource(getattr(V3, fn_name))
    for a, b in pairs:
        assert src.count(a) == 1, (fn_name, a); src = src.replace(a, b)
    exec(compile(src, '<v5:%s>' % fn_name, 'exec'), V3.__dict__)

# ---- 1 one flight: the path runs on to the robot's lap, the camera eases sign -> island along with it
LAND = V3.LAND
V3.FLY = [(188, (V3.PRIZE_ON[0], V3.PRIZE_ON[1] + 74 * .62)), (191, (968, 918)), (194, (932, 908)), (197, (900, 910)), (199, (862, 918)),
          (201, (760, 900)), (204, (620, 820)), (208, (480, 780)), (212, (380, 860)), (215, (335, 1010)), (218, LAND)]
V3.CAMS = [(a, c_) for a, c_ in V3.CAMS if a not in (206, 212)]
V3.CAMS.insert([a for a, _ in V3.CAMS].index(166) + 1, (199, V3.CAMH)); V3.CAMS.insert([a for a, _ in V3.CAMS].index(199) + 1, (217, V3.CAMI))
patch('prize',
      ("    if 188 <= n < 208:\n        p = keyed(n, FLY); medal_at(c, p, lerp(.62, MK, seg(n, 188, 192)), .5 * math.sin((n - 188) * .5))\n        if n >= 199:",
       "    if 188 <= n < 218:\n        p = keyed(n, FLY); medal_at(c, p, lerp(.62, MK, seg(n, 188, 192)) + (.87 - MK) * seg(n, 208, 218), .5 * math.sin((n - 188) * .5) * (1 - seg(n, 210, 218)))\n        if 199 <= n < 209:"),
      ("    elif 210 <= n < 218:", "    elif False:"))
patch('robot', ("    look = (0, 16) if (214 <= n < 226 or 131 <= n < 140)",
                "    look = (-8, -18) if 205 <= n < 216 else (0, 16) if (216 <= n < 226 or 131 <= n < 140)"),          # it looks up at the medal coming, then down at it
                ("    eye = 'open' if 214 <= n < 222 else 'happy'", "    eye = 'open' if 205 <= n < 222 else 'happy'"))

# ---- 4 the cat's hop: a low arc onto the lap; the wind's debris flies past him from the right
patch('cat_on_lap', ("p[1] - 110 * math.sin(math.pi * k)", "p[1] - 46 * math.sin(math.pi * k)"))
patch('weather',
      ("            px, py = cx + r_.uniform(-40, 240), cy + r_.uniform(60, 520); ang = r_.uniform(0, 6.28)",
       "            px, py = cx + 560 - (r_.uniform(0, 900) + (n - 98) * 34) % 1100, cy + r_.uniform(140, 560); ang = r_.uniform(0, 6.28) + n * .3   # past him, right to left\n            if px < cx - 200: continue                                   # gone before the island"),
      ("    if 98 <= n < 160:\n        r_ = random.Random(n // 2)", "    if 98 <= n < 160:\n        r_ = random.Random(11)"))

# ---- 3 her phone, over her shoulder
EVA_HAIR, EVA_DRESS = hx('3a2417'), hx('f6c21b')
def _arm(c, pts, widths, col):
    for st, cl in ((None, (0, 0, 0)), (1, col)):
        for (a, b), (wa, wb) in zip(zip(pts, pts[1:]), zip(widths, widths[1:])):
            w_ = (wa + wb) / 2 + (0 if st else 14)
            c.move_to(*a); c.line_to(*b); c.set_source_rgb(*(V3.INK if not st else cl)); c.set_line_width(w_); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def insert(n, bubbles=True):
    S = V3.scene(n, bubbles, bar=False); c = cairo.Context(S)
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .04, .72); c.fill()
    hxp = 740 if n < 100 else 690
    view = V3.scene(n, False, camo=(2.3, hxp - 540 / 2.3, 600), plain=True)
    px0, py0, pw, ph = 330, 430, 540, 940; sx0, sy0, sw, sh = 352, 456, 496, 882      # the phone, right of centre
    SK = CV.SKIN_E
    _arm(c, [(120, 1890), (430, 1800), (590, 1450)], [130, 100, 80], SK)                # her arm from the shoulder (bottom left), the elbow bent low and out
    ell(c, 600, 1400, 92, 70); fs(c, SK, 7)                                             # her palm behind the phone
    rr(c, px0, py0, pw, ph, 58); fs(c, hx('1c1f26'), 8)
    c.save(); rr(c, sx0, sy0, sw, sh, 40); c.clip()
    c.save(); c.translate(sx0, sy0); c.scale(sw / W, sh / H); c.set_source_surface(view, 0, 0); c.paint(); c.restore()
    for (ax, ay, dx, dy) in ((sx0 + 36, sy0 + 140, 1, 1), (sx0 + sw - 36, sy0 + 140, -1, 1), (sx0 + 36, sy0 + sh - 150, 1, -1), (sx0 + sw - 36, sy0 + sh - 150, -1, -1)):
        c.move_to(ax, ay + dy * 54); c.line_to(ax, ay); c.line_to(ax + dx * 54, ay); c.set_source_rgba(1, 1, 1, .85); c.set_line_width(6); c.stroke()
    rr(c, sx0 + 28, sy0 + 36, 186, 72, 36); c.set_source_rgb(*hx('e53935')); c.fill()
    if (int(n) // 6) % 2 == 0: ell(c, sx0 + 68, sy0 + 72, 13, 13); c.set_source_rgb(1, 1, 1); c.fill()
    txt(c, 'REC', sx0 + 140, sy0 + 74, 42, (1, 1, 1), lw=0)
    ell(c, sx0 + sw / 2, sy0 + sh - 72, 42, 42); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(8); c.stroke()
    if n >= 309: c.rectangle(sx0, sy0, sw, sh); c.set_source_rgba(1, 1, 1, seg(n, 309, 312)); c.fill()
    c.restore()
    c.save(); c.translate(px0 + 2, 1150); c.rotate(.15); rr(c, -24, 0, 50, 120, 25); fs(c, SK, 7); c.restore()      # her thumb on the near edge
    for i in range(3): c.save(); c.translate(px0 + pw - 2, 1130 + i * 74); rr(c, -22, 0, 46, 60, 23); fs(c, SK, 7); c.restore()   # fingertips round the far edge
    # her, from behind, in the foreground at the left edge: the shoulder and the dress strap, her curls, ear and earring
    ell(c, 40, 1960, 300, 230); fs(c, SK, 8)
    c.move_to(150, 1740); c.curve_to(170, 1800, 190, 1880, 200, 1930); c.set_source_rgb(*EVA_DRESS); c.set_line_width(34); c.stroke()
    for cx_, cy_, r in ((-40, 1260, 170), (60, 1180, 120), (150, 1300, 110), (40, 1420, 150), (170, 1460, 96), (-30, 1560, 150), (120, 1600, 100)):
        ell(c, cx_, cy_, r, r); c.set_source_rgb(*EVA_HAIR); c.fill()
    for cx_, cy_, r in ((60, 1180, 120), (150, 1300, 110), (170, 1460, 96), (120, 1600, 100)):
        c.arc(cx_, cy_, r - 14, -1.2, .6); c.set_source_rgb(*hx('5a3a24')); c.set_line_width(10); c.stroke()             # curl highlights
    ell(c, 236, 1390, 30, 44); fs(c, SK, 6)                                             # her ear
    ell(c, 240, 1462, 16, 16); fs(c, F.GOLD, 5)                                         # the earring she always wears
    V3.topbar(c, n)
    return S
V3.insert = insert

# ---- 2 the timeline (as v4, with the flight shot and the longer end)
NF = 465
SHOTS = [(0, 36, 0, 28),             # 1 frame 0 close
         (36, 78, 28, 48),           # 2 the wide; he turns to her, the fist
         (78, 105, 48, 62),          # 3 her phone (over her shoulder): REC, he poses
         (105, 144, 62, 98),         # 4 the robot steps into his slippers
         (144, 171, 98, 112),        # 5 the wind
         (171, 225, 112, 160),       # 6 the island: the hop, the plaid, the cat, medal no. 1, "Comfy!" (1.8 s)
         (225, 282, 160, 199),       # 7 the sign: the glint, hope, the reach, the lightning on the hook, over his palm
         (282, 312, 199, 218),       # 8 one flight: behind his head, across the dark, onto the robot (the camera goes with it)
         (312, 345, 218, 246),       # 9 the island: IT WON x2, the selfie
         (345, 372, 246, 266),       # 10 the push-in: "...magic."
         (372, 399, 266, 300),       # 11 the contrast, the sigh
         (399, 435, 300, 312),       # 12 her phone again: he sees it, a beat, the hero face, the shutter (1.2 s)
         (435, 465, 312, 340)]       # 13 the flash, the photo card into frame 0 (1.0 s)
CUTS = [a for a, *_ in SHOTS[1:]]
def old(n):
    for a, b, oa, ob in SHOTS:
        if a <= n < b: return oa + (n - a) * (ob - oa) / float(b - a)
    return V3.NF - 1
def draw(n, bubbles=True):
    if n == NF - 1: return V3.draw(0, bubbles)
    return V3.draw(old(n), bubbles)

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'strips'
    def img(S, w): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((w, int(w * H / W)))
    def grid(frames, path, cols, tw, mute=False):
        th = int(tw * H / W); out = Image.new('RGB', (cols * tw, ((len(frames) + cols - 1) // cols) * (th + 22)), (25, 25, 25)); d = ImageDraw.Draw(out)
        for i, f in enumerate(frames):
            x, y = (i % cols) * tw, (i // cols) * (th + 22); out.paste(img(draw(f, not mute), tw), (x, y + 22)); d.text((x + 4, y + 5), '%d  %.2fs' % (i + 1, f / 30), fill=(255, 255, 0))
        out.save(path)
    fr = list(range(0, NF, 8))
    if cmd == 'strips':
        grid(fr[:30], os.path.join(HERE, 'cz_an_v5_4fps_1.png'), 10, 196); grid(fr[30:], os.path.join(HERE, 'cz_an_v5_4fps_2.png'), 10, 196)
        grid(list(range(78, 105, 9)) + list(range(270, 315, 3)) + list(range(399, 465, 6)), os.path.join(HERE, 'cz_an_v5_detail.png'), 10, 196)
    elif cmd == 'mute':
        out = sys.argv[2]; grid(fr[:30], os.path.join(out, 'sheet_1.png'), 10, 196, True); grid(fr[30:], os.path.join(out, 'sheet_2.png'), 10, 196, True)
    print('ok')
