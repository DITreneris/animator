"""Comfort Zone V9 - motion test 1, attempt 3 (Tomas 12 Dec: "1" = change the gesture): Hoody LEAPS out of both slippers over the line.
The two walks before (attempts 1-2) read as "a sneak" three times: a front-facing rig walking sideways scissors its legs.
Anticipation (a deep crouch, the arms swing back) -> take-off (the legs straighten, both feet leave the slippers together) -> flight over
the line (a parabola, the knees tucked, the hero fist going up) -> landing at mark B (the knees absorb it) -> he rises into the hero pose.
The slippers stay on the rug. Fixed bones: the feet are IK targets in world px, checked against the legs' length.
  python3 walk_v9.py -> cz9_walk.mp4 (shots 2-3, three times over, not committed), cz9_walk_figure.png"""
import os, sys, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC, cam_v9 as CAM, g3_v9 as G
from scene_v9 import W, H, HS, MID, A_X, B_X, LINE_X
s = HS
def ease(u): u = min(1., max(0., u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
L0, R0 = A_X - 50 * s, A_X + 56 * s; L2, R2 = B_X - 50 * s, B_X + 56 * s
LEG = (146 + 140) * s
#        frame: body x, air (px up), crouch           the beats (Tomas 12 Dec, the physics notes: push-off, a parabola, legs that change, contact first)
KEYS = [(96,  A_X,       0,   0),                     # in his slippers, pointing
        (106, A_X - 10,  0,  50),                     # anticipation: down, back
        (110, A_X + 4,   0,   0),                     # push-off: the legs fully straight, up on his toes (the feet still on the floor)
        (124, B_X - 8,   0,   0),                     # contact: the feet touch first, the legs straight and reaching
        (128, B_X,       0,  56),                     # then the pelvis drops, the knees take the weight
        (140, B_X,       0,   0),                     # up into the hero pose
        (150, B_X,       0,   0)]
TAKEOFF, LAND = 110, 124                              # 14 frames in the air (was 17: too long for its height)
APEX = 64                                                                 # his hair must clear the raised medal (measured below)

def at(n):
    if TAKEOFF <= n <= LAND:                                              # in flight: x linear, height a true parabola
        f = (n - TAKEOFF) / float(LAND - TAKEOFF); return lerp(A_X + 4, B_X - 8, f), 4 * APEX * f * (1 - f), 0.
    for (a, xa, ya, ca), (b, xb, yb, cb) in zip(KEYS, KEYS[1:]):
        if a <= n <= b:
            u = (n - a) / float(b - a)
            e = 1 - (1 - u) ** 3 if a == LAND else ease(u)                # the landing drop is fast, then it slows: weight
            return lerp(xa, xb, e), lerp(ya, yb, e), lerp(ca, cb, e)
    return KEYS[-1][1], 0., 0.

def flight_feet(f, x, gy):
    """The legs in the air change all the time: they trail straight after the push, tuck at the top (the right knee higher), and reach
    down and forward for the floor at the end. Offsets in px from the body's x and its ground line."""
    def path(p0, p1, p2):
        a = 1 - f; return tuple(a * a * u0 + 2 * a * f * u1 + f * f * u2 for u0, u1, u2 in zip(p0, p1, p2))
    rx, ry = path((14, 0), (62, 74), (46, 0)); lx, ly = path((-64, 6), (-36, 44), (-40, 0))
    return {'R': (x + rx * s, gy - 22 * s - ry), 'L': (x + lx * s, gy - 22 * s - ly)}
def arm_target(pose, q, x, crouch, air):
    gy = MID - air; waist = gy - 300 * s + crouch * s; hy = waist - 326 * s; neck = hy + 150 * s; W_ = 92 * 1.1 * s; sh = (x + q * (W_ - 14 * s), neck + 18 * s)
    return {'hip': ((x + q * 100 * s, waist - 16 * s), -q, 'mitt', -q), 'pointfwd': ((sh[0] + q * 144 * s, sh[1] - 4 * s), q, 'point', -q),
            'diag2': ((sh[0] + q * 112 * s, sh[1] - 150 * s), q, 'fist', -q), 'back': ((x + q * 118 * s, waist + 22 * s), -q, 'mitt', q),
            'tuck': ((sh[0] + q * 30 * s, sh[1] + 40 * s), q, 'fist', -q),
            'pump': ((sh[0] + q * 104 * s, sh[1] - 112 * s), q, 'fist', -q)}[pose]          # swung back, the elbow bent (cold: straight hanging arms read as poles)

def arms(n, x, crouch, air):
    """(screen-left, screen-right) arm: left hip -> back (anticipation) -> the hero fist up through the flight; right: point -> back -> hip."""
    plan = {-1: [(96, 'hip'), (106, 'back'), (112, 'tuck'), (122, 'diag2'), (140, 'diag2'), (143, 'pump'), (146, 'diag2'), (148, 'pump'), (150, 'diag2')],
            1: [(96, 'pointfwd'), (106, 'back'), (130, 'hip'), (150, 'hip')]}   # left: the fist comes up close to the body (cold: a level arm over the chair), then pumps twice
    free = {}
    for q, ks in plan.items():
        for (a, pa), (b, pb) in zip(ks, ks[1:]):
            if a <= n <= b:
                k = ease((n - a) / float(b - a)); ta, tb = arm_target(pa, q, x, crouch, air), arm_target(pb, q, x, crouch, air)
                free[q] = ((lerp(ta[0][0], tb[0][0], k), lerp(ta[0][1], tb[0][1], k)),) + (tb if k > .5 else ta)[1:]; break
    return free

def state(n, report=None):
    x, air, crouch = at(n); gy = MID - air
    if n >= 140: crouch += 6 * (1 - math.cos(2 * math.pi * (n - 140) / 5.)) / 2 if n < 150 else 0   # a little dip with each fist pump
    tip = 0
    if n < TAKEOFF - 4: feet = {'L': (L0, MID - 22 * s), 'R': (R0, MID - 22 * s)}
    elif n < TAKEOFF:                                                     # the push: the heels come up out of the slippers, up on his toes
        tip = 4 * (n - TAKEOFF + 5); feet = {'L': (L0, MID - 22 * s - tip), 'R': (R0, MID - 22 * s - tip)}
    elif n <= LAND: feet = flight_feet((n - TAKEOFF) / float(LAND - TAKEOFF), x, gy)
    else: feet = {'L': (L2, MID - 22 * s), 'R': (R2, MID - 22 * s)}
    out = n >= TAKEOFF - 2
    if report is not None:
        waist = gy - 300 * s + crouch * s
        for f, q in (('L', -1), ('R', 1)):
            hip = (x + q * 38 * s, waist - 6 * s); report.append((n, f, math.hypot(feet[f][0] - hip[0], feet[f][1] - hip[1]) - LEG))
    # secondary motion, 2-3 frames behind the body: the head (with the hair) lags the push-off and the landing; the rig has no separate
    # hair or drawstring controls, so the head's tilt carries it
    lag = n - 3
    rot = (-.07 * math.sin(math.pi * min(1, max(0, (lag - TAKEOFF + 2) / 6.)))) + (.08 * math.sin(math.pi * min(1, max(0, (lag - LAND) / 7.))))
    h = dict(x=x, air=air + tip * 0, tiptoe=0, head=dict(rot=rot), expr='hero', arms=('free', 'free'), free=arms(n, x, crouch, air), feet='socks' if out else 'slippers', gaze=14,
             crouch=crouch, step=feet['R'], step_l=feet['L'])
    return dict(hoody_=h, robot=G.R0, slippers='floor' if out else 'hoody')

if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 18)
    cam = lambda n: CAM.CAMS['TWO'] if n < 122 else CAM.CAMS['WIDE']
    frames = range(96, 150); ims = {}
    out = os.path.join(HERE, 'cz9_walk.mp4'); tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '540x960', '-r', '30', '-i', '-', '-c:v', 'libx264',
                          '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for loop in range(3):
        for n in frames:
            if n not in ims: ims[n] = CAM.shot(state(n), cam(n), 'HIS MEDAL').resize((540, 960), Image.LANCZOS)
            p.stdin.write(ims[n].tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, out)
    pick = [96, 101, 104, 106, 108, 110, 113, 116, 119, 122, 125, 127, 129, 131, 135, 140]
    fig = Image.new('RGB', (8 * 260, 2 * 330), (20, 20, 20)); d = ImageDraw.Draw(fig)
    for i, n in enumerate(pick):
        im = CAM.shot(state(n), (1.0, 0, 0), 'HIS MEDAL').crop((460, 760, 1000, 1560)).resize((240, 356))
        x, y = (i % 8) * 260, (i // 8) * 330; fig.paste(im.crop((0, 0, 240, 310)) if False else im.resize((240, 310)), (x, y + 20)); d.text((x + 4, y + 2), 'f %d' % n, fill=(255, 255, 0), font=font)
    fig.save(os.path.join(HERE, 'cz9_walk_figure.png'))
    import numpy as np, cairo
    def gap(n):                                                           # his hair vs the hanging medal, measured on the picture
        st = state(n); a = CAM.shot(st, (1.0, 0, 0), 'HIS MEDAL'); st2 = dict(st); st2['hoody_'] = None; b = CAM.shot(st2, (1.0, 0, 0), 'HIS MEDAL')
        d = np.abs(np.asarray(a, np.int16) - np.asarray(b, np.int16)).sum(2) > 30; ys, xs = np.where(d[:, 690:780]); return ys.min() if len(ys) else 9999
    DISC = int(SC.HOOK[1] + 20 + 94 * SC.MEDAL_K + 44 * SC.MEDAL_K)
    top = min(gap(n) for n in range(104, 132)); print('his highest point under the medal: y %d; the disc ends at y %d -> gap %d px %s' % (top, DISC, top - DISC, '(clear)' if top - DISC >= 12 else '(TOO CLOSE)'))
    rep = []; [state(n, rep) for n in frames]; worst = max(rep, key=lambda r: r[2])
    print('reach: worst %.1f px over the legs (frame %d, %s foot) -> %s' % (worst[2], worst[0], worst[1], 'every foot reached' if worst[2] <= 0.5 else 'A FOOT STOPS SHORT'))
