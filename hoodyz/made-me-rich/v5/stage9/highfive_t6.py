"""T6 (stage 9, 20 Dec): shot 3, the missed high five. 60 frames (105-164), first as key stills, two stagings.

  A  MY AI on the desk's right corner beside the open laptop (pick 17, as in shot 1), jumps down onto the sofa's seat
     (the 13 Dec key B) and walks out right. Its hand rises past his palm; while it stands there it hides the pig.
  B  MY AI already on the sofa's seat (the 13 Dec key B), the laptop at the desk's right end; the pig stays in view,
     but its hand never comes near his palm (reach 130 px from a shoulder 370 px off the palm) and nothing jumps.

  F0-12   its hand rises (A: to 45 px short of his palm, B: as high as it reaches), Hoody greedy
  F12-20  down onto the lid's top edge
  F20-30  pushes the lid shut, the hand on it to the slam; F30 the shut, OUR -> ITS MONEY
  F33     Hoody: doubt (the reaction after the cause)
  F30-38  grips the shut laptop, tucks it under the same arm
  F38-50  A: jumps down onto the sofa's seat; B: hops down to the floor
  F50-59  walks out right
python3 stage9/highfive_t6.py   key stills of both stagings
"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.dirname(HERE)
sys.path.insert(0, V5); sys.path.insert(0, HERE)
import cairo
import g2, g4, props as P, scene as SC
from cast import AI, AS
from frame0 import ell

W, H = 1080, 1920
RISE, DOWN, SHUT, TUCK, JUMP, END = 12, 20, 30, 38, 50, 59
D = SC.DESK
STAGE = {'A': dict(rx=735, gy=D['top'] + 4, lap=(600, .5), land=(880, 1402)),
         'B': dict(rx=880, gy=1402, lap=(700, .42), land=(980, SC.FLOOR_Y))}
PALM = (555, 975)


def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t


def solve(rx, gy, q, tgt, prev=None):
    """The arm pose whose hand is nearest the target (bones fixed, the film's bend rule); near the previous pose."""
    best = None
    for a1 in range(-30, 181, 3):
        for a2 in range(-150, 151, 3):
            if not g2.robot_pose_ok(q, (a1, a2)): continue
            hp = AI.hand_at(rx, gy, AS, q, (a1, a2)); d = math.hypot(hp[0] - tgt[0], hp[1] - tgt[1])
            if prev: d += .15 * (abs(a1 - prev[0]) + abs(a2 - prev[1]))
            if best is None or d < best[0]: best = (d, (a1, a2), hp)
    return best[1], best[2]


def laptop_folding(c, x, y, k, t):
    """The open laptop (lid back to camera) folding shut toward the camera: t 0 open, 1 shut."""
    if t >= 1: P.laptop(c, x, y, k, 'shut'); return
    c.save(); c.translate(x, y); c.scale(k, k)
    c.move_to(-196, 0); c.line_to(196, 0); c.line_to(170, -24); c.line_to(-170, -24); c.close_path(); P.fs(c, P.hx('aab4c4'), 6)
    h = 240 * math.cos(t * math.pi / 2); top = -24 - h
    P.rr(c, -170, top, 340, max(h, 8), 16 * max(.3, h / 240)); P.fs(c, P.hx('cfd6e0'), 6)
    if h > 30: ell(c, 0, top + h * .5, 22, 22 * h / 240); P.fs(c, P.hx('aab4c4'), 4)
    c.restore()


def laptop_carried(c, k, g):
    """The shut laptop lifted off the desk and turned to stand up at the hip, its lid's back to camera (the face seen on the
    desk, the round mark): g 0 the flat slab on the desk, 1 upright. (0, 0) = its bottom middle."""
    if g <= 0: P.laptop(c, 0, 0, k, 'shut'); return
    c.save(); c.scale(k, k); h = lerp(40, 240, g)
    P.rr(c, -170, -h, 340, h, 8 + 8 * g); P.fs(c, P.hx('cfd6e0'), 6)
    P.rr(c, -170, -14, 340, 14, 6); P.fs(c, P.hx('aab4c4'), 5)                      # the base's edge along the bottom
    if g > .5: ell(c, 0, -h * .55, 22, 22 * (g - .5) * 2); P.fs(c, P.hx('aab4c4'), 4)
    c.restore()


def lid_top(st, t):
    """Where the lid's top edge sits (screen) at fold t."""
    x, k = st['lap']; y = D['top'] + 24
    return (x, y - k * (24 + 240 * math.cos(t * math.pi / 2)))


# T6 v2 (20 Dec audit 7.4, Tomas "tvarkom"): a tuck, not a magnet; the late take; weight in the jump
HOLD, LIFT, CROUCH, LAND, OUT = 37, 43, 46, 54, 59


def face(f):
    """The late take: dollar eyes to the slam, the smile outlives them, then it drops, then his eyes go to the laptop."""
    if f < SHUT: return 'greedy', 0
    if f < SHUT + 3: return 'hopeful', 0
    if f < SHUT + 6: return 'realise', 0
    if f < LIFT + 1: return 'doubt', 6                                          # down-right at the desk (the kit's eyes move sideways only)
    return 'doubt', 12                                                          # after the laptop


def fold_at(f):
    """Slow at first, then the snap: shut on F30."""
    if f < DOWN: return 0
    t = min(1, (f - DOWN) / (SHUT - DOWN)); return t ** 2.2


def body_at(opt, f):
    """MY AI's feet, turn and squash: still on the desk, the crouch, the arc, the landing, the walk out."""
    st = STAGE[opt]; rx, gy = st['rx'], st['gy']; x1, y1 = st['land']
    if f < LIFT: return (rx, gy), 0, 1.0, None
    if f < CROUCH: e = ease((f - LIFT) / (CROUCH - LIFT)); return (rx, gy), .35 * e, 1 - .12 * e, None
    if f < LAND:
        e = (f - CROUCH) / (LAND - CROUCH); ee = ease(e)
        return (lerp(rx, x1, ee), lerp(gy, y1, e * e) - 90 * math.sin(math.pi * min(1, e * 1.1))), .35, 1.04, None
    if f < LAND + 3: return (x1, y1), .35, 1 - .1 * math.sin(math.pi * (f - LAND) / 3), None
    e = (f - LAND - 3) / (OUT - LAND - 3 + 1); return (x1 + 110 * e, y1), .35, 1.0, (f - LAND - 3) / 8


def ground_at(x):
    return D['top'] + 4 if x < D['x1'] - 10 else STAGE['A']['land'][1]


def tuck_spot(body, k):
    """The laptop's bottom middle when tucked: upright at its left side, its top under the shoulder, its near edge just behind
    the body and clear of the leg, the arm down its front to the mitt on its lower edge."""
    return (body[0] - 125, body[1] - 45)


def laptop_shadow(c, x, y, w):
    ell(c, x, y + 3, w, 7); c.set_source_rgba(.1, .12, .2, .28); c.fill()


def frame(opt, f):
    st = STAGE[opt]; rx, gy = st['rx'], st['gy']; q = -1
    lx, lk = st['lap']; ly = D['top'] + 24
    fold = fold_at(f); expr, gz = face(f)
    look = (-16, 8) if f < LIFT else (16, 0)
    body, turn, sq, walk = body_at(opt, f)
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); draw(c, opt, f); return S


def shot3(lf):
    """For the animatic and the arm gate: (draw, camera) of shot 3's local frame lf (staging A, Tomas 20 Dec)."""
    return (lambda c: draw(c, 'A', lf)), (1.0, 540, 960)


def label3(lf): return 'OUR MONEY' if lf < SHUT else 'ITS MONEY'


def draw(c, opt, f):
    st = STAGE[opt]; rx, gy = st['rx'], st['gy']; q = -1
    lx, lk = st['lap']; ly = D['top'] + 24
    fold = fold_at(f); expr, gz = face(f)
    look = (-16, 8) if f < LIFT else (16, 0)
    body, turn, sq, walk = body_at(opt, f)
    g4.m_home_highfive(c, robot=False, expr=expr, hoody_dy=leap(f), hoody_gaze=gz)
    # the laptop: on the desk (open, folding, shut), then lifted by its near-bottom corner into the tuck
    if f <= HOLD:
        laptop_shadow(c, lx, ly - 2, 100 * lk / .5); laptop_folding(c, lx, ly, lk, fold)
        lp = None
    else:
        g = ease((f - HOLD) / (LIFT - HOLD)); ts = tuck_spot(body, lk)
        sw = 0 if f < CROUCH else math.radians(5) * math.sin((f - CROUCH) * .55) * (1 if f < LAND else .6)
        lp = (lerp(lx, ts[0], g), lerp(ly, ts[1], g), lerp(0, -.08, g) + sw)
        c.save(); c.translate(*lp[:2]); c.rotate(lp[2]); laptop_carried(c, lk, g); c.restore()
    # where the mitt goes
    rest = AI.hand_at(rx, gy, AS, q, g2.ROBOT_REST)
    up = (PALM[0] + 45, PALM[1] + 30)
    if f <= RISE: tgt = (lerp(rest[0], up[0], ease(f / RISE)), lerp(rest[1], up[1], ease(f / RISE)))
    elif f <= DOWN:
        e = ease((f - RISE) / (DOWN - RISE)); lt = lid_top(st, 0); tgt = (lerp(up[0], lt[0] + 30, e), lerp(up[1], lt[1] - 4, e))
    elif f <= SHUT: lt = lid_top(st, fold); tgt = (lt[0] + 30, lt[1] - 4)
    elif f <= HOLD:                                                             # the stillness: the hand stays on the shut lid, then slides to its near corner
        e = ease((f - SHUT - 4) / (HOLD - SHUT - 4)) if f > SHUT + 4 else 0; lt = lid_top(st, 1)
        tgt = (lerp(lt[0] + 30, lx + 80 * lk / .5, e), lerp(lt[1] - 4, ly - 14, e))
    else:                                                                       # the grip point: the laptop's near-bottom corner, front face
        a = lp[2]; px, py = lerp(80 * lk / .5 * 1.06, 30, ease((f - HOLD) / (LIFT - HOLD))), -20
        tgt = (lp[0] + px * math.cos(a) - py * math.sin(a), lp[1] + px * math.sin(a) + py * math.cos(a))
    prev = _PREV.get((opt, f - 1)); pose, hp = solve(body[0], body[1], q, tgt, prev); _PREV[(opt, f)] = pose
    # MY AI, its shadow on whatever is under it, the squash at the feet
    gl = ground_at(body[0]); air = max(0, gl - body[1]); ell(c, body[0], gl + 4, 60 * max(.4, 1 - air / 200), 9)
    c.set_source_rgba(.1, .12, .2, .25 * max(.35, 1 - air / 200)); c.fill()
    c.save(); c.translate(body[0], body[1]); c.scale(2 - sq, sq); c.translate(-body[0], -body[1])
    AI.myai(c, body[0], body[1], AS, eye='happy', look=look, arms=(pose, g2.ROBOT_REST), turn=turn, walk=walk)
    c.restore()


_PREV = {}


def leap(f):
    """Hoody's leap onto his toes for the high five: up 34 px by F6, held while the hand passes, down after the shut."""
    if f <= 6: return 34 * ease(f / 6)
    if f <= 18: return 34
    if f <= SHUT: return lerp(34, 14, ease((f - 18) / (SHUT - 18)))
    return 14 * (1 - ease((f - SHUT) / 8))
def still(fs=(0, 12, 20, 28, 30, 33, 36, 40, 44, 49, 54, 59), opts='A'):
    from PIL import Image, ImageDraw
    out = os.path.join(HERE, 't6'); os.makedirs(out, exist_ok=True)
    rows = []
    for opt in opts:
        ims = []
        for f in fs:
            p = '/tmp/t6_%s_%02d.png' % (opt, f); frame(opt, f).write_to_png(p)
            ims.append(Image.open(p).convert('RGB').resize((270, 480)))
        rows.append(ims)
    sheet = Image.new('RGB', (270 * len(fs) + 40, len(opts) * 510 + 10), 'white'); d = ImageDraw.Draw(sheet)
    for r, (opt, ims) in enumerate(zip(opts, rows)):
        d.text((8, r * 510 + 250), opt, fill='black')
        for i, (f, im) in enumerate(zip(fs, ims)):
            sheet.paste(im, (40 + i * 270, r * 510 + 24)); d.text((44 + i * 270, r * 510 + 6), 'F%d' % f, fill='black')
    sheet.save(os.path.join(out, 't6_options.png' if len(opts) > 1 else 't6_keys.png'))


if __name__ == '__main__':
    still()
