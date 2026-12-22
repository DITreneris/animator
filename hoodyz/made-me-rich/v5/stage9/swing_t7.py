"""T7 (stage 9, 20 Dec): shot 11, the swing. 75 frames (525-599).

The approved key (g4.m_shot11, option B 13 Dec) is phase 3: the two women apart at the casino door, MY AI lifted
between them by its hands. This adds the motion before it, with the women's feet fixed (one DA/DB for all frames):
  F0-8    bills burst out of the casino door; the women have its hands, MY AI still on the ground (phase 1)
  F8-36   the lift: phase 1 -> 2 -> 3, the women's contact elbows 145 -> 133 -> 120 (canon corridor 74-145)
  F36-74  held high, a small swing bob; Hoody's jaw drops at F34 ('resent' -> 'aghast')
One bill (the registry's 'bill2') flies out left, toward the steps: it drifts across in shot 13 and lands in the cup.
python3 stage9/swing_t7.py   key strip PNG (F0, F14, F28, F44, F74) at full size and 270 px
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.dirname(HERE)
sys.path.insert(0, V5); sys.path.insert(0, HERE)
import g3, g4, props as P, scene as SC
import silh_test as ST_
from cast import CV, AI, AS, ES
import bling as BL
import women as WM
from frame0 import ell

W, H = 1080, 1920
TGT = {1: 140, 2: 130, 3: 120}
POSES = {1: ((128, 36), -1.2), 2: ((122, 36), -1.2), 3: None}       # its arms bent 36 deg in every phase (ROBOT rule); silh_test's phases 1-2 were straight (0, -6)
def pose_of(v): return POSES[v] or ST_.POSE4[3]
FACE_AT = 34


def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)


_SOL = {}
def solve():
    """The women's distances from the approved phase-3 key; for phases 1 and 2 the lift that brings their elbows to TGT."""
    if _SOL: return _SOL
    rx, gy = g4.SWING11['rx'], H - 260
    s3 = g4.swing11(rx, gy); DA, DB = ST_.DAB
    _SOL[3] = s3[1]
    for v in (1, 2):
        pose, walk = pose_of(v); best = None
        for lift in range(0, 360, 2):
            hs = [ST_.hand_rot(rx, gy - lift, AS, q, pose, ST_.ROT, walk) for q in (-1, 1)]
            ea = ST_._contact(rx, gy, rx - DA, 'R', hs[0], ST_.LEAN4)[1]; eb = ST_._contact(rx, gy, rx + DB, 'L', hs[1], ST_.LEAN4)[1]
            if ea is None or eb is None: continue
            sc = max(abs(ea - TGT[v]), abs(eb - TGT[v]))
            if best is None or sc < best[0]: best = (sc, lift, round(ea), round(eb))
        _SOL[v] = best[1]
    _SOL['D'] = (DA, DB)
    return _SOL


def phase(f):
    """(pose, walk, lift) for frame f: the lift eased through the three solved phases, then a small bob."""
    S = solve(); u = ease((f - 8) / 28)
    if u < .5: a, b, t = 1, 2, u * 2
    else: a, b, t = 2, 3, (u - .5) * 2
    (pa, wa), (pb, wb) = pose_of(a), pose_of(b)
    pose = (pa[0] + (pb[0] - pa[0]) * t, pa[1] + (pb[1] - pa[1]) * t); walk = wa + (wb - wa) * t
    lift = S[a] + (S[b] - S[a]) * t
    walk += kick(f)                                                                  # B+ (Tomas 20 Dec): no swing up and down; it kicks its legs for joy
    return pose, walk, lift


def kick(f):
    """B+ (audit, Tomas 20 Dec): two alternating kicks F13-36, a smaller one F37-48, settled by F56; the walk phase drives its legs."""
    if f < 13 or f > 56: return 0.0
    amp = 1.3 if f <= 36 else (.7 if f <= 48 else .7 * (56 - f) / 8)
    return amp * math.sin((f - 13) / 12 * math.pi)


def fix_elbows():
    """Tomas 20 Dec (audit: the blonde's elbow flipped between F28 and F44): each woman's contact elbow keeps the side of the approved phase-3 key."""
    if WM.FIX_BD: return
    import cairo
    c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)); rx, gy = g4.SWING11['rx'], H - 260
    pose, walk = ST_.POSE4[3]; group(c, rx, gy, pose, walk, solve()[3])
    WM.FIX_BD.update({k: v for k, v in WM.BD.items() if k in (('A', 'R'), ('B', 'L'))})


def group(c, rx, gy, pose, walk, lift):
    """silh_test.lead4 with the pose and lift given per frame (the women's feet at the fixed DA/DB)."""
    DA, DB = solve()['D']
    hands = [ST_.hand_rot(rx, gy - lift, AS, q, pose, ST_.ROT, walk) for q in (-1, 1)]
    setup = []
    shA = (rx - DA - 72 * ES, gy - 548 * ES); gA = (shA[0] - .2 * 134 * ES, shA[1] + 134 * ES)
    for wx, key, side, hand, free in ((rx - DA, 'A', 'R', hands[0], {'L': (gA, 'fist', 'glass')}), (rx + DB, 'B', 'L', hands[1], {})):
        tg, e = ST_._contact(rx, gy, wx, side, hand, ST_.LEAN4); arms = dict(free); arms[side] = (tg, 'fist', None); setup.append((wx, key, side))
        c.save(); c.translate(wx, gy); c.rotate(ST_.LEAN4); c.translate(-wx, -gy); WM.woman(c, wx, gy, ES, key, arms=arms); c.restore()
    sh = max(.06, .2 - lift / 1500); ell(c, rx, gy + 4, 60, 10); c.set_source_rgba(0, 0, 0, sh); c.fill()
    AI.myai(c, rx, gy - lift, AS, eye='happy', arms=(pose, pose), walk=walk, rot=ST_.ROT)
    BL.bling(c, rx, gy - lift, AS, arms=(pose, pose), walk=walk, shades=False)
    for wx, key, side in setup:                                                       # the fist over its hand, as the key
        wr, d, hw, sk, ts, shape = WM.HANDS[(key, side)]
        c.save(); c.translate(wx, gy); c.rotate(ST_.LEAN4); c.translate(-wx, -gy); CV.mitt(c, 'fist', wr, d, hw, sk, ts, lw=5); c.restore()


BILLS = [(-2.2, -.3, .3), (-1.3, -.4, -.5), (.9, -.7, .8), (2.0, -.6, -.2), (-.4, -.55, .4), (1.5, -.75, -.9)]   # (vx, vy, spin): low arcs, under CASINO and the cross (audit 20 Dec)
def bills(c, f, layer='front'):
    """Bills burst out of the casino door (F0-30): up and out, falling back; 'bill2' flies left to the steps."""
    door = SC.STREET_MARKS['casino_door']; k = SC.CASINO_K
    ox, oy = door[0], door[1] - 330 * k                                          # the top of the door opening
    for i, (vx, vy, sp) in enumerate(BILLS):
        t = f - i * 1.5
        if t < 0 or t > 34: continue
        x = ox + vx * 26 * t; y = oy + vy * 34 * t + .9 * t * t
        if (layer == 'back') != (abs(x - ox) < 150): continue                         # behind the women while it is between them (F16: one covered the blonde's face)
        P.bill(c, x, y, .5 * (1.6 * k + .4), sp * t * .12)
    p = bill2(f)                                                                      # bill2: the one that comes back in shot 13
    if p and (layer == 'back') == (f < B2_FRONT):
        if P.BILL_V2[0]: P.bill_bent(c, *p)
        else: P.bill(c, *p[:4])


B2_T0, B2_T1, B2_FRONT = 12, 64, 20                                                  # bill2: out of the door at F12, in front of the women from F20, out of the frame at F64
B2_KEYS = [(12, (842, 905), .40), (24, (845, 750), .45), (38, (680, 690), .55), (50, (540, 850), .90), (55, (440, 905), 1.20),
           (60, (410, 895), 1.25), (64, (-140, 800), 1.55)]                         # (frame, master xy, scale); F55-60 the tease, F61-64 the gust
B2_BEND = [(12, 'flat', 0), (30, 's', .6), (44, 's', 1.0), (52, 'c', .5), (55, 'c', .3), (61, 's', 1.0)]   # paper states (audit 20 Dec), from each frame on
def bill2(f):
    """(x, y, k, rot, bend, amt) of bill2 (Tomas 20 Dec): it floats up out of the door, comes at the camera growing (nearer
    the lens), slows and hangs right by Hoody's face (the tease, F55-60, almost flat: the money shot), then a gust takes it
    out of the frame left. It flutters unevenly: bursts and short floating pauses. None off screen."""
    if not B2_T0 <= f <= B2_T1: return None
    for (fa, pa, ka), (fb, pb, kb) in zip(B2_KEYS, B2_KEYS[1:]):
        if fa <= f <= fb:
            u = (f - fa) / (fb - fa)
            t = u if fa < 38 else (1 - (1 - u) ** 2 if fa == 50 else (u * u if fa == 60 else ease(u)))   # into the tease: slowing; the gust: accelerating
            x = pa[0] + (pb[0] - pa[0]) * t; y = pa[1] + (pb[1] - pa[1]) * t; k = ka + (kb - ka) * t
            break
    env = 0.25 if 55 <= f <= 60 else (1.0 if 40 <= f <= 48 or f > 60 else .6)        # the flutter: strongest F40-48 and in the gust, nearly still in the tease
    if 20 <= f <= 24 or 33 <= f <= 35: env *= .2                                      # two short floating pauses
    x += 16 * k * env * math.sin(f * .45); y += 10 * k * env * math.sin(f * .9 + 1)
    if 55 <= f <= 60: y += 6 * math.sin((f - 55) / 5 * math.pi)                       # hanging in the air, a little bob
    rot = -.15 + env * (.45 * math.sin(f * .33) + .2 * math.sin(f * .71))
    if f > 60: rot = -.15 - .5 * (f - 60) / 4                                          # the gust (audit): its leading (left) edge goes first, the note tips into the wind
    bend = [b for b in B2_BEND if b[0] <= f][-1]
    return x, y, k, rot, bend[1], bend[2]


def hoody_act(f):
    """Shot 11, Hoody on the steps (ending A, Tomas 20 Dec). The camera is on the door F18-38 and lands on him by F52:
    resent -> jaw drop (the burst) -> hope as bill2 comes at him (held a little longer, audit) -> it flies past -> deadpan."""
    p = bill2(f - 2); gaze = 0 if p is None else max(-16, min(16, (p[0] - 360) / 25))   # his eyes follow it, 2 frames late (audit)
    if f < 10: return 'resent', 0
    if f < 40: return 'aghast', gaze
    if f < 63: return 'mmr_hopeful', gaze                                             # it comes at him and hangs there: hope, still smiling as it starts to go (audit: a late take)
    if f < 66: return 'disbelief', -16                                                # F63 the eyes, F66 the smile gone
    return 'deadpan', 0


CAM = [(0, (1.0, 540, 960)), (18, (1.0, 540, 960)), (38, (2.0, 810, 800)), (56, (1.7, 360, 1060)), (74, (1.75, 360, 1070))]   # 20 Dec: no figure cut at a held frame's edge (Hoody at the door, the blonde at his CU)
def camera(f):
    """Tomas 20 Dec: wide (the burst, the lift), in on the door (its joy), then it follows bill2 across the street to Hoody (his deadpan)."""
    for (fa, a), (fb, b) in zip(CAM, CAM[1:]):
        if fa <= f <= fb:
            t = ease((f - fa) / (fb - fa)); return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
    return CAM[-1][1]


def shot11(f):
    """(vector draw, camera) for frame f of shot 11."""
    face, gaze = hoody_act(f)
    def draw(c):
        S, c2 = g3.frame('street'); g3.hoody_on_steps(c2, 'empty', face, gaze=gaze)
        door = SC.STREET_MARKS['casino_door']; k = SC.CASINO_K
        rx, gy = g4.SWING11['rx'], H - 260
        fix_elbows(); pose, walk, lift = phase(f)
        bills(c2, f, 'back')                                                          # out of the door: behind the group first
        c2.save(); c2.translate(door[0], door[1]); c2.scale(k, k); c2.translate(-W / 2, -(H - 260))
        group(c2, rx, gy, pose, walk, lift); c2.restore()
        bills(c2, f, 'front')
    return g4.vector(draw), camera(f)


def still(path, frames=(0, 14, 28, 44, 74)):
    from PIL import Image, ImageDraw, ImageFont
    fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 28)
    ims = []
    for f in frames:
        M, z = shot11(f); s, fails = g4.render(('11', 'x', M, z, 'ITS MONEY', {}, [], False)); s.write_to_png('/tmp/t7.png')
        ims.append((f, Image.open('/tmp/t7.png').convert('RGB'), fails))
    n = len(ims); out = Image.new('RGB', (n * 540, 1000), 'white'); d = ImageDraw.Draw(out)
    ph = Image.new('RGB', (n * 270, 510), 'white'); d2 = ImageDraw.Draw(ph)
    for i, (f, im, fails) in enumerate(ims):
        out.paste(im.resize((540, 960)), (540 * i, 40)); d.text((540 * i + 8, 4), 'shot 11 F%d%s' % (f, '' if not fails else ' G4 ' + str(fails)), fill=(200, 0, 0), font=fnt)
        ph.paste(im.resize((270, 480)), (270 * i, 30)); d2.text((270 * i + 4, 4), 'F%d' % f, fill=(200, 0, 0))
    out.save(path); ph.save(path.replace('.png', '_270.png'))
    big = Image.new('RGB', (n * 540, 700), 'white')
    for i, (f, im, _) in enumerate(ims): big.paste(im.crop((500, 700, 1040, 1400)), (540 * i, 0))
    big.save(path.replace('.png', '_door.png'))
    print('lifts', {k: v for k, v in solve().items()})


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 't7'), exist_ok=True)
    still(os.path.join(HERE, 't7', 't7_keys.png'), frames=(0, 16, 30, 44, 52, 58, 70))
