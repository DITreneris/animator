"""Comfort Zone - animatic v7 (30 Nov), 501 frames (16.7 s). v3/v5/v6 untouched (imported, changed at import here).
After the v6 audit, Tomas (all a) - contacts and gaps made clear:
  1 the step: the line is the rug's dashed rim, and it ran under his feet (he stood straddling it in every shot). The rug's rim
    now ends at x 682 (was 752) so every place he stands is clearly outside; after the raised foot his front foot comes down
    beyond the line (in-between frames, the weight forward) and the pose holds 7 frames before the camera pulls back;
  2 the robot and the sofa: first it eyes the empty sofa (its motive), later three clear poses - seat on the cushion, the cat
    lands on its knees, then the plaid drapes over its lap from the back (never above the chest, its eyes always seen);
    its slippers stay on its feet as it settles;
  3 the medal: his eyes on it before it flies; at its closest a clear gap between his fingertips and the gold (the prize picks
    the sofa); its flight ends low, under the robot's face;
  4 "...magic.": four frames of his face first, then the bubble just over his head with a short tail to his ear, gone before
    the camera pulls back;
  5 the rewind: REW and two clear pictures (the robot with two medals, him in the rain), then a clean landing on his pose at the
    line; no IT WON x2 in the bar while it rewinds;
  6 the poster dominates: the TV bigger, the rug's label dimmed (still whole) in the TV room; at the loop's end the whole
    poster holds 5 frames before the camera pulls back out of the TV;
  (the contrast shot 7 frames shorter: her phone comes back sooner)
  python3 animatic_v7.py strips | mute DIR | stills"""
import os, sys, ast, math, random, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import animatic_v6 as V6
V5, V3, TV = V6.V5, V6.V3, V6.TV
import world_v3 as W3, world_v4 as W4, world_v5 as W5
from animatic_v3 import F, A, W, H, INK, hx, ell, fs, rr, txt, GL, HS, AS, ss, seg, lerp
TL, KP = V3.TL, V3.KP

_SRC = open(os.path.join(HERE, 'animatic_v3.py')).read()
def v3_source(name):
    for node in ast.parse(_SRC).body:
        if isinstance(node, ast.FunctionDef) and node.name == name: return ast.get_source_segment(_SRC, node)
    raise KeyError(name)
def patch(name, *pairs):
    """Re-define v3's function from v3's own file text with these exact replacements (each must match once)."""
    src = v3_source(name)
    for a, b in pairs:
        assert src.count(a) == 1, (name, a); src = src.replace(a, b)
    exec(compile(src, '<v7:%s>' % name, 'exec'), V3.__dict__)

# ---- 1 the line: the rug's rim ends at x 682 at the ground line; the step comes down beyond it and holds
cx, cy, rx, ry = W3.ISL; ISL7 = (cx, cy, 360, ry)
for m in (W3, W4, W5): m.ISL = ISL7
patch('hoody',
      ("    if n < 24 or n >= 306:\n        c.push_group(); FEET['mode'] = 'slippers' if n < 24 else 'socks';",
       "    if n < 16 or n >= 306:\n        c.push_group(); FEET['mode'] = 'slippers' if n < 16 else 'socks';"),
      ("    if n < 40: x = lerp(690, 740, ss(seg(n, 28, 40))); hoody_at(c, x, 'hero', arms(x, 'hip', 'pointfwd'), feet='socks', lean=.06, gaze=12); return",
       "    if n < 21:                                                          # the foot comes down beyond the line, the weight goes onto it\n"
       "        k_ = ss(seg(n, 16, 21)); x = lerp(712, 760, k_); hoody_at(c, x, 'hero', arms(x, 'hip', 'pointfwd'), feet='socks', lean=lerp(.16, .06, k_), gaze=12); return\n"
       "    if n < 40: hoody_at(c, 760, 'hero', arms(760, 'hip', 'pointfwd'), feet='socks', lean=.06, gaze=12); return   # held: both feet out"),
      ("        hoody_at(c, 740, 'hero', arms(740, ('hip', 'diag2', t), 'pointfwd'),", "        hoody_at(c, 760, 'hero', arms(760, ('hip', 'diag2', t), 'pointfwd'),"),
      ("    if n < 98: x = lerp(740, 760, ss(seg(n, 62, 80)));", "    if n < 98: x = 760;"),
      # 3 his eyes stay on the medal until it has passed his palm
      ("        if n < 198: expr, a, g = 'hopeful', ('reach', 'catch', seg(n, 190, 195)), lerp(34, 0, seg(n, 190, 198))",
       "        if n < 198: expr, a, g = 'hopeful', ('reach', 'catch', seg(n, 190, 195)), 34"),
      ("        hoody_at(c, x, expr, arms(x, 'hip', ('pointfwd', 'reach', seg(n, 170, 178))), feet='socks', gaze=lerp(4, 34, ss(seg(n, 168, 174))))",
       "        hoody_at(c, x, expr, arms(x, 'hip', ('pointfwd', 'reach', seg(n, 170, 178))), feet='socks', gaze=lerp(4, 40, ss(seg(n, 166, 172))))"))
patch('scene',
      ("    if 22 <= n < 34:\n        k_ = seg(n, 22, 34);", "    if 16 <= n < 28:\n        k_ = seg(n, 16, 28);"),       # the line flashes as the foot crosses it
      ("    if 24 <= n < 78:", "    if 16 <= n < 78:"),                                                          # the slippers stay behind, inside
      # 4 "...magic.": his face first, the bubble over his head, a short tail; gone before the pull-back
      ("        if 248 <= n < 270:\n            tip = scr(cam(n), K1.head_side(SX))\n            TL.bubble(c, ['...magic.'], n - 248, tip, cy=640, cx=250, size=54, bend=.05)",
       "        if 252 <= n < 266:\n            tip = scr(cam(n), K1.head_side(SX))\n            TL.bubble(c, ['...magic.'], n - 252, tip, cy=770, cx=300, size=54, bend=.05)"))
patch('target', ("            'catch': ((sh[0] + q * 150 * s, sh[1] + 44 * s), q, 'palm', -1),", "            'catch': ((sh[0] + q * 150 * s, sh[1] + 54 * s), q, 'palm', -1),"),
                ("            'grab': ((sh[0] + q * 150 * s, sh[1] + 44 * s), q, 'fist', -q)}[name]", "            'grab': ((sh[0] + q * 150 * s, sh[1] + 54 * s), q, 'fist', -q)}[name]"))

# ---- 2 the robot: eyes the empty sofa; seat, cat, then the plaid drapes; slippers stay on its feet (v5's look/eye changes kept)
patch('robot',
      ("        if n < 60: x, kw = AX, dict(eye='happy', look=(16, -10))\n        elif n < 72: x, kw = lerp(AX, 600, seg(n, 60, 72)), dict(eye='happy', walk=n * .6, look=(14, -8))",
       "        if n < 60: x, kw = AX, dict(eye='happy', look=(16, -10))\n        elif n < 67: x, kw = AX, dict(eye='happy', look=(-22, 6))          # it eyes the empty sofa\n"
       "        elif n < 74: x, kw = lerp(AX, 600, seg(n, 67, 74)), dict(eye='happy', walk=n * .9, look=(14, -8))"),
      ("    k = ss(seg(n, 124, 132)); (pa, wa, ha, ra), (pb, wb, hb, rb) = PL_BACK, PL_LAP          # it pulls the plaid off the back onto its lap\n"
       "    pc = lerp2(pa, pb, k); pc = (pc[0], pc[1] - 40 * math.sin(math.pi * k))\n    plaid(c, pc[0], pc[1], lerp(wa, wb, k), lerp(ha, hb, k), lerp(ra, rb, k))",
       "    (pb, wb, hb, rb) = PL_LAP; k = ss(seg(n, 132, 140)); hh = lerp(16, hb, k); top = pb[1] - hb / 2\n"
       "    if n >= 132: plaid(c, pb[0], top + hh / 2, wb, hh, 0.)              # after the cat: the plaid drapes down over its lap (its top under the chest)"),
      ("    for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, RX + q * 34, SEAT_Y + 66, AS * 1.15, q, 1.1)",
       "    ks = ss(seg(n, 122, 127))\n    for q in (-1, 1): FEET['mode'] = 'slippers'; CV.shoe(c, RX + q * lerp(26 * AS, 34, ks), lerp(SEAT_Y + 36, SEAT_Y + 66, ks), AS * 1.15, q, 1.1)"),
      ("    look = (0, 16) if (214 <= n < 226 or 131 <= n < 140)",
       "    look = (-8, -18) if 205 <= n < 216 else (0, 16) if (216 <= n < 226 or 131 <= n < 140)"),
      ("    eye = 'open' if 214 <= n < 222 else 'happy'", "    eye = 'open' if 205 <= n < 222 else 'happy'"),
      ("    A.myai(c, RX, gy, AS, eye=eye, arms=arms_, look=look, talk=talk)\n",
       "    if n < 132: plaid(c, *PL_BACK[0], PL_BACK[1], PL_BACK[2], PL_BACK[3])     # still on the sofa's back, behind it\n    A.myai(c, RX, gy, AS, eye=eye, arms=arms_, look=look, talk=talk)\n"))
# the v3 'robot' had v5's medal-no.1 glint added; keep it
assert 'medal no. 1 glints' in v3_source('robot')

# ---- 3 the flight: over his palm with a gap, ending low under the robot's face (v5's one-flight path otherwise)
V3.FLY = [(188, (V3.PRIZE_ON[0], V3.PRIZE_ON[1] + 74 * .62)), (191, (968, 918)), (194, (932, 906)), (197, (902, 906)), (199, (864, 910)),
          (201, (760, 900)), (204, (620, 860)), (208, (500, 960)), (212, (440, 1080)), (215, (370, 1120)), (218, V3.LAND)]

# ---- 6 the contrast shot shorter, her phone sooner (v5's timeline)
V5.SHOTS = V5.SHOTS[:10] + [(372, 392, 266, 300), (392, 428, 300, 312), (428, 458, 312, 340)]
V5.NF = 458

NA, NB = 24, 15
STORY0 = NA + NB
NC = 428
FL0 = STORY0 + NC
ZM0 = FL0 + 4
NZ = 30
NF = ZM0 + NZ                                    # 501
TVR = (512, 390, 480, 320)

def _dim_label(c, motto=0.0):
    c.push_group(); W5_label(c, motto); c.pop_group_to_source(); c.paint_with_alpha(.5)
W5_label = W5.label
def tvscene(c, k=0):
    V6.TVR = TVR; W5.label = _dim_label
    try: V6.tvscene(c, k)
    finally: W5.label = W5_label
# the TV's caption bigger (tv_v2's text, changed here)
_TSRC = open(os.path.join(HERE, 'tv_v2.py')).read()
for _node in ast.parse(_TSRC).body:
    if isinstance(_node, ast.FunctionDef) and _node.name == 'tv':
        _t = ast.get_source_segment(_TSRC, _node)
        for a_, b_ in (('cx_, y0 + h - 94, 46,', 'cx_, y0 + h - 104, 52,'), ('cx_, y0 + h - 42, 48,', 'cx_, y0 + h - 44, 56,')):
            assert _t.count(a_) == 1, a_; _t = _t.replace(a_, b_)
        exec(compile(_t, '<v7:tv>', 'exec'), TV.__dict__)

def frame_tv(n):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    tvscene(c, n); V3.topbar(c, 0)
    if n >= 18: V6.vhs_lines(c, n, seg(n, 18, NA))
    return S

REW_SRC = [318, 350, 0]                           # v5 frames: the robot with two medals, him in the rain, his pose at the line
def frame_rew(n, bubbles=True):
    i = n - NA; part = min(2, i // 5); src = REW_SRC[part]; k = (i % 5) / 4.
    top = V3.topbar; V3.topbar = lambda c, n_: top(c, 0)                         # no IT WON x2 while it rewinds
    try: S0 = V5.draw(src, src == 0)                                           # the landing keeps the chalked motto
    finally: V3.topbar = top
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    clean = part == 2 and i % 5 >= 2                                              # the landing: clean for its last frames
    r = random.Random(n * 13 + 1); y = 0
    while y < H:
        h = r.uniform(30, 160); dx = 0 if clean else r.uniform(-50, 50) * (1 - k)
        c.save(); c.rectangle(0, y, W, h); c.clip(); c.set_source_surface(S0, dx, 0); c.paint(); c.restore(); y += h
    if not clean:
        c.rectangle(0, 0, W, H); c.set_source_rgba(.25, .35, .6, .16); c.fill(); V6.vhs_lines(c, n, .8 - .5 * k)
        V6.rew_mark(c, 110, 450, 40, label=True)
    return S

def frame_zoom(n):
    """Out of her shutter's white the whole poster fills the frame and holds 5 frames, then the camera pulls back to frame 0."""
    x0, y0, w, h = TVR; cx_, cy_ = x0 + w / 2, y0 + h / 2
    k = ss(seg(n, ZM0 + 11, NF - 1))
    z = lerp(W / float(w) * .96, 1., k)
    tx, ty = lerp(W / 2 - cx_ * z, 0, k), lerp(H / 2 - cy_ * z, 0, k)
    if n >= NF - 1: tx, ty, z = 0, 0, 1
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S)
    c.save(); c.translate(tx, ty); c.scale(z, z); tvscene(c, 0); c.restore()
    V3.topbar(c, 0)
    a = 1 - seg(n, ZM0, ZM0 + 6)
    if a > 0: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, a); c.fill()
    return S

def draw(n, bubbles=True):
    if n == NF - 1 or n == 0: return frame_tv(0)
    if n < NA: return frame_tv(n)
    if n < STORY0: return frame_rew(n, bubbles)
    if n < FL0: return V5.draw(n - STORY0, bubbles)
    if n < ZM0: return V5.draw(NC + (n - FL0), bubbles)
    return frame_zoom(n)

CUTS = [NA, STORY0] + [STORY0 + a for a, *_ in V5.SHOTS[1:]] + [FL0, ZM0]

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
        grid([0] + list(range(24, 40, 2)) + list(range(48, 82, 3)), os.path.join(HERE, 'cz_an_v7_open.png'), 10, 196)
        sx = STORY0
        grid([sx + V5.SHOTS[3][0] + i for i in range(0, 39, 4)] + [sx + 171 + i for i in range(10, 54, 4)], os.path.join(HERE, 'cz_an_v7_robot.png'), 10, 196)
        grid([sx + 240 + i for i in range(30, 72, 3)] + [sx + 345 + i for i in range(0, 27, 3)], os.path.join(HERE, 'cz_an_v7_medal_magic.png'), 10, 196)
        grid(list(range(FL0 - 4, NF, 2)), os.path.join(HERE, 'cz_an_v7_end.png'), 10, 196)
    elif cmd == 'mute':
        out = sys.argv[2]; grid(fr[:32], os.path.join(out, 'sheet_1.png'), 11, 180, True); grid(fr[32:], os.path.join(out, 'sheet_2.png'), 11, 180, True)
    elif cmd == 'stills':
        for f in map(int, sys.argv[2:]): draw(f).write_to_png('/tmp/v7_f%d.png' % f)
    print('ok')
