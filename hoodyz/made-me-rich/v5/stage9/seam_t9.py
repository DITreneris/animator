"""T9 (stage 9, 20 Dec): shot 14, the seam. 96 frames (690-785).

  F0-22   MY AI walks in from the right along the step to its spot; Hoody: "I said make ME rich!" (F6)
  F22-40  its arm rises, the pincer open, to hang over the $100's top-right corner
  F40-50  down onto the corner, the pincer shuts (grip)
  F50-85  the approved key, exactly (g4.m_shot14): the seam's pose; MY AI: "You said 'make me rich'." (F66)
  F86-95  the camera eases onto the seam (g4.cam14e); no bubbles
From F50 every frame is drawn by g4.m_shot14 itself, so the end matches frame 0 as G5 measured it.
python3 stage9/seam_t9.py   key strip PNG at full size and 270 px
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.dirname(HERE)
sys.path.insert(0, V5); sys.path.insert(0, HERE)
import g2, g3, g4, props as P, scene as SC
from cast import AI, AS, CS
import cast as C
import bling as BL
from frame0 import ell

W, H = 1080, 1920
WALK_END, ARM_UP, GRIP, PUSH = 22, 40, 50, 86
SH14 = (1.1, 491, 1047)


def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)


_G = {}
def geom():
    """The key's geometry (computed once by drawing the key on a scratch surface): MY AI's spot, the contact, the pincer angle."""
    if _G: return _G
    import cairo
    c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8))
    g4.vector(g4.m_shot14)(c)
    step = (SC.STEPS_BOT - SC.STEPS_TOP) / 4; seat_y = SC.STEPS_TOP + step
    bt = g3.LAST_CUP[0]; k_ = g2.CUP_K_HELD
    top = (bt[0] + P.CUP_BILL_DX * k_, bt[1] - 150 * k_ - 110 * P.SEAM_BILL_K + 6)
    ang = g2.V2_ANG[0]; PL = P.PINCER_L * AS; contact = (top[0] + 16, top[1] + 2)
    _G.update(rgy=seat_y + 2, ang=ang, PL=PL, contact=contact, bt=bt, k_=k_, step=step, claw=g4.CLAW14[0])
    hand_t = (contact[0] - math.cos(ang) * PL, contact[1] - math.sin(ang) * PL)
    _G['rx'] = min(((x_, g3.solve_arm(x_, _G['rgy'], AS, -1, hand_t, -.06, bend=30)) for x_ in range(560, 760, 10)), key=lambda t: t[1][0])[0]
    rx = _G['rx']; _G['rx'] = min(((x_, g3.solve_arm(x_, _G['rgy'], AS, -1, hand_t, -.06, bend=30)) for x_ in range(rx - 8, rx + 9, 1)), key=lambda t: t[1][0])[0]
    return _G


def robot_pass(c, lf):
    """MY AI before the grip (F0-49): walking in, then the arm by IK to a moving target, the pincer opening and shutting."""
    G = geom(); rgy, rx_end = G['rgy'], G['rx']
    if lf < WALK_END: rx, rgy, walk = walk_in(lf, rx_end, rgy)
    else: rx = rx_end; walk = None
    rest = g3.ST_.hand_rot(rx, rgy, AS, -1, g2.ROBOT_REST, -.06, walk)
    hover = (G['contact'][0] - math.cos(G['ang']) * G['PL'], G['contact'][1] - math.sin(G['ang']) * G['PL'] - 34)
    grip = (hover[0], hover[1] + 34)
    if lf < WALK_END: tgt, a, opn = None, math.pi / 2, 0.0
    elif lf < ARM_UP: u = ease((lf - WALK_END) / (ARM_UP - WALK_END)); tgt = (rest[0] + (hover[0] - rest[0]) * u, rest[1] + (hover[1] - rest[1]) * u); a = math.pi / 2 + (G['ang'] - math.pi / 2) * u; opn = .9 * u
    else: u = ease((lf - ARM_UP) / (GRIP - ARM_UP)); tgt = (hover[0], hover[1] + 34 * u); a = G['ang']; opn = .9 * (1 - u)
    ell(c, rx, rgy + 2, 70, 11); c.set_source_rgba(.1, .12, .2, .28); c.fill()
    if tgt is None:
        AI.myai(c, rx, rgy, AS, eye='happy', arms=(g2.ROBOT_REST, g2.ROBOT_REST), rot=-.06, walk=walk, look=(-16, 6))
        BL.bling(c, rx, rgy, AS, arms=(g2.ROBOT_REST, g2.ROBOT_REST), rot=-.06, walk=walk, shades=False, bracelet=False)
        return
    b = g3.solve_arm(rx, rgy, AS, -1, tgt, -.06, bend=30); hd = b[2]
    AI.myai(c, rx, rgy, AS, eye='happy', arms=(None, g2.ROBOT_REST), rot=-.06, look=(-16, 6))
    BL.bling(c, rx, rgy, AS, arms=(b[1], g2.ROBOT_REST), rot=-.06, shades=False, bracelet=False)
    P.pincer(c, hd[0], hd[1], AS, a, 'back', opn)
    bt, k_ = G['bt'], G['k_']
    c.save(); c.translate(*bt); c.scale(k_, k_); c.rectangle(-400, -900, 800, 750 + 4); c.clip(); P.bill(c, P.CUP_BILL_DX, -150, P.SEAM_BILL_K / k_, math.pi / 2); c.restore()
    g2.robot_arm_v2(c, rx, rgy, b[1], -.06)
    c.save(); BL._frame(c, rx, rgy, AS, -.06, None, 0); BL.bracelet_local(c, b[1], -1); c.restore()
    P.pincer(c, hd[0], hd[1], AS, a, 'front', opn)


CLIMB_AT = 10                                                                         # on the street until F10, then three hops up the steps
def walk_in(lf, rx_end, rgy_end):
    """(x, feet y, walk phase): in from the right along the street (the steps end before the road), then three small hops,
    one per step, up to its spot on the first step (F10-21)."""
    step = (SC.STEPS_BOT - SC.STEPS_TOP) / 4; street = rgy_end + 3 * step
    x0, x1 = W + 140, rx_end + 150
    if lf < CLIMB_AT: return x0 + (x1 - x0) * lf / CLIMB_AT, street, lf * .55
    h = min(2.999, (lf - CLIMB_AT) / ((WALK_END - CLIMB_AT) / 3)); i, u = int(h), h - int(h)
    x = x1 + (rx_end - x1) * (h / 3); y = street - step * (i + ease(u)) - 26 * math.sin(math.pi * u)
    return x, y, None


def draw_pre(lf):
    def d(c):
        G = geom(); step = G['step']
        g4.bg(c, 'street'); g4.eva_on_steps(c, 'amused')
        g3.hoody_on_steps(c, 'bill', 'deflated')
        robot_pass(c, lf)
        C.ST.cat(c, SC.STREET_MARKS['cat'][0] + 40, SC.STEPS_TOP + 3 * step + 26 - 70, g4.CS, 'awake', look=1)
    return d


def camera(lf):
    if lf < PUSH: return SH14
    u = ease((lf - PUSH) / (95 - PUSH)); e = g4.cam14e if hasattr(g4, 'cam14e') else None
    if e is None:
        geom(); e = g4.seam_cam(g4.CLAW14[0])
    return tuple(SH14[i] + (e[i] - SH14[i]) * u for i in range(3))


def shot14(lf):
    """(vector draw, camera) for frame lf of shot 14."""
    M = g4.vector(g4.m_shot14) if lf >= GRIP else g4.vector(draw_pre(lf))
    return M, camera(lf)


def bubbles(lf, all_bub):
    """Hoody's bubble from his line until MY AI's; MY AI's from its line until the push; none in the push."""
    import timing as T
    at = {l[4]: l[3] - 690 for l in T.LINES if l[4]}
    if lf >= PUSH: return []
    ai = [t for t in all_bub if t[1] == 'MY AI' and at.get(t[0], 999) <= lf]
    return ai if ai else [t for t in all_bub if t[1] == 'Hoody' and at.get(t[0], 999) <= lf]


def still(path, frames=(0, 12, 22, 32, 40, 48, 60, 80, 95)):
    from PIL import Image, ImageDraw, ImageFont
    fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    sh = {s[0]: s for s in g4.shots()}[14]
    ims = []
    for f in frames:
        M, z = shot14(f); s, fails = g4.render((14, 'x', M, z, 'OUR MONEY', {}, bubbles(f, sh[6]), False)); s.write_to_png('/tmp/t9.png')
        ims.append((f, Image.open('/tmp/t9.png').convert('RGB'), fails))
    n = len(ims); out = Image.new('RGB', (n * 432, 808), 'white'); d = ImageDraw.Draw(out)
    ph = Image.new('RGB', (n * 270, 510), 'white'); d2 = ImageDraw.Draw(ph)
    for i, (f, im, fails) in enumerate(ims):
        out.paste(im.resize((432, 768)), (432 * i, 40)); d.text((432 * i + 6, 4), 'shot 14 F%d%s' % (f, '' if not fails else ' G4!'), fill=(200, 0, 0), font=fnt)
        ph.paste(im.resize((270, 480)), (270 * i, 30)); d2.text((270 * i + 4, 4), 'F%d' % f, fill=(200, 0, 0))
    out.save(path); ph.save(path.replace('.png', '_270.png'))
    big = Image.new('RGB', (5 * 540, 620), 'white')
    for i, f in enumerate((22, 32, 40, 48, 60)):
        im = [x for x in ims if x[0] == f][0][1]; big.paste(im.crop((380, 760, 920, 1380)), (540 * i, 0))
    big.save(path.replace('.png', '_hand.png'))


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 't9'), exist_ok=True)
    still(os.path.join(HERE, 't9', 't9_keys.png'))
