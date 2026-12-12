"""Comfort Zone V9 - motion test 4: the robot picks up the medal (shots 11-12, frames 355-420).
It sees it, hops down off the seat (a real projectile, gravity as the medal's: it drops 124 px from the seat), lands with a little squash,
bends, and closes its hand on the ribbon just above the disc; then it straightens and lifts. The disc is physics, not keyed: it stays on
the floor until the ribbon goes taut, then swings under the fist as a pendulum and settles (ribbon length = where it gripped, 58 px).
The cat hops to the left cushion as it leaves; the plaid stays on the seat.
  python3 pickup_v9.py -> cz9_pickup.mp4 (twice over, not committed), cz9_pickup_figure.png"""
import os, sys, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC, cam_v9 as CAM, g3_v9 as G, medal_v9 as M
from scene_v9 import AS, FRONT, RX
from keyposes import A as AI
def ease(u): u = min(1., max(0., u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
def seg(n, a, b): return min(1., max(0., (n - a) / float(b - a)))
def lerpp(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(a, b))

PX, FL, R = 620, G.fl, M.R                                               # where it bends (was G.PX 643: closer, the arm does not stretch)
D0 = M.medal(352)                                                        # where test 3 left it: (x, y, spin, trail)
DX, SPIN0 = D0[1], D0[3]
# (cold, three rounds: its hop off the seat 'floats' -> change the gesture, not the arc) it scoots to the cushion's edge, slips off it
# and DROPS feet first (from rest: gravity reads as a fall, never a float), lands with a squash, takes two steps to the medal
EDGE, SCOOT = 480, (355, 362)
SLIP, LANDF, STEP, BEND, GRIP, LIFT, TOP = 362, 371, 375, 383, 389, 391, 404      # a 13-frame lift
OVER, ON = 408, 413                                                      # (Tomas 12 Dec, 2A: no teleport at 420) it lifts the ribbon over its head and drops it round its neck
DROP_X = 600                                                             # lands clear of the medal (its left foot 30 px right of the disc)
GV = M.G_                                                                # the same gravity as the medal
REACH, LEAN = (10, 4), -.30                                              # bent: the hand closes near the ribbon's end
HOLD = (128, 24)                                                         # (key 18 was 95/30: the disc hung at its knees) held up by its head: a shiny thing!

def pose(n):
    """(x, gy, kw) of the standing robot, or None while it sits."""
    if n < SLIP: return None
    if n < LANDF:                                                        # it drops off the edge: a free fall from rest, drifting forward a little
        t = n - SLIP; gy = min(FRONT, ST.SEAT_GY + .5 * GV * t * t); u = seg(n, SLIP, LANDF)
        return lerp(EDGE + 10, DROP_X, u), gy, dict(eye='wide', look=(-6, 22), arms=('up', 'up') if u < .6 else ('wave', 'wave'), air=FRONT - gy)
    if n < STEP:                                                         # lands: a squash, the arms come down
        u = seg(n, LANDF, STEP); return DROP_X, FRONT, dict(eye='wide', look=(-14, 22), arms=(lerpp(AI.POSES['wave'], AI.POSES['down'], ease(u)),) * 2, bob=-8 * math.sin(math.pi * u))
    if n < BEND:                                                         # two quick steps to its spot by the medal, eyes on it
        u = ease(seg(n, STEP, BEND)); return lerp(DROP_X, PX, u), FRONT, dict(eye='wide', look=(-18, 22), walk=(n - STEP) * .8)
    if n < LIFT:                                                         # bends to it; the hand stays on it while it grips
        u = ease(seg(n, BEND, GRIP)); return PX, FRONT, dict(eye='wide', look=(-20, 24), arms=(lerpp(AI.POSES['down'], REACH, u), 'down'), rot=LEAN * u)
    if n < OVER:
        u = ease(seg(n, LIFT, TOP))                                      # straightens and lifts it, holds it up by its head: a shiny thing!
        return PX, FRONT, dict(eye='wide', look=lerpp((-20, 24), (-22, 8), u), arms=(lerpp(REACH, HOLD, u), 'down'), rot=LEAN * (1 - u), tilt=-8 * u)
    if n < ON:                                                           # up over its head...
        u = ease(seg(n, OVER, ON)); return PX, FRONT, dict(eye='wide', look=(-10, -14), arms=(lerpp(HOLD, AI.POSES['up'], u), 'down'), tilt=-8 * (1 - u))
    u = ease(seg(n, ON, ON + 6))                                         # ...and down round its neck: it pats it, delighted
    return PX, FRONT, dict(eye='happy', look=(0, 10), arms=(lerpp(AI.POSES['up'], AI.POSES['hold'], u), 'down'), tilt=6 * u, bob=-4 * math.sin(math.pi * u))

def hand(n):
    x, gy, kw = pose(n); rot = kw.get('rot', 0); hx, hy = AI.hand_at(0, 0, AS, -1, kw['arms'][0]); hy -= kw.get('bob', 0)
    return x + hx * math.cos(rot) - hy * math.sin(rot), gy + hx * math.sin(rot) + hy * math.cos(rot)

# the disc: verlet with a rope (slack allowed), the floor, rolling friction; 8 substeps a frame
ROPE = math.hypot(hand(GRIP)[0] - DX, hand(GRIP)[1] - FL)
SIM = {}
def simulate():
    p = [DX, FL]; q = list(p); spin = SPIN0; SUB = 8; g = GV / SUB ** 2
    for n in range(GRIP, ON + 1):
        h0, h1 = hand(n), hand(min(n + 1, ON))
        for k in range(SUB):
            hx_, hy_ = lerpp(h0, h1, k / float(SUB))
            vx, vy = (p[0] - q[0]) * .97, (p[1] - q[1]) * .97          # (cold: at a big swing it 'floats beside the fist') heavy drag: it hangs
            q = list(p); p = [p[0] + vx, p[1] + vy + g]
            dx, dy = p[0] - hx_, p[1] - hy_; d = math.hypot(dx, dy)
            if d > ROPE: p = [hx_ + dx * ROPE / d, hy_ + dy * ROPE / d]
            ang = math.atan2(p[0] - hx_, p[1] - hy_); CAP = math.radians(28)
            if p[1] < FL - 1 and abs(ang) > CAP:                       # the fist grips the ribbon stiffly: the disc swings at most 28 deg
                c_ = math.copysign(CAP, ang); L_ = min(ROPE, math.hypot(p[0] - hx_, p[1] - hy_)); p = [hx_ + L_ * math.sin(c_), hy_ + L_ * math.cos(c_)]; q = [p[0] - (p[0] - q[0]) * .3, p[1] - (p[1] - q[1]) * .3]
            if p[1] >= FL:
                p[1] = FL; q[1] = min(q[1], FL)
                spin += (p[0] - q[0]) / R; q[0] = p[0] - (p[0] - q[0]) * .8         # it rolls on the floor, friction
        hx_, hy_ = h1 if n < ON else h0
        d = math.hypot(p[0] - hx_, p[1] - hy_); trail = math.atan2(hy_ - p[1], hx_ - p[0])
        SIM[n] = (p[0], p[1], spin if p[1] >= FL - .5 else trail + math.pi / 2, trail, max(0., min(1., (ROPE - d) / ROPE * 4)))
simulate()

def medal(n):
    if n < GRIP: return ('free', DX, FL, SPIN0, D0[4], 1.0)
    if n >= ON: return 'chest'
    x, y, spin, trail, limp = SIM[n]; return ('free', x, y, spin, trail, limp)

def cat_(n):
    if n >= 355 + 12: return 'left'                                     # the cat hops off first, as it starts to move
    u = seg(n, 355, 355 + 12); a, b = ST.CAT_LAP, ST.CAT_AT['left']; return ('at', lerp(a[0], b[0], u), lerp(a[1], b[1], u) - 70 * math.sin(math.pi * u))

def state(n):
    p = pose(n)
    if p is None:                                                       # it scoots in two little shuffles to the cushion's edge, eyes on the medal
        u = seg(n, *SCOOT); xs = lerp(RX, EDGE, ease(min(1, u * 2)) * .5 + ease(max(0, u * 2 - 1)) * .5)
        rob = ('seat', dict(look=(16, 26), eye='wide', tilt=6 * seg(n, 355, 358), x=xs))
    else: rob = ('stand', p[0], p[1], p[2])
    return dict(hoody_=dict(G.SHOCK, expr='disbelief' if n < 385 else 'resent', head=dict(blink=1) if 384 <= n < 387 else None),   # a blink carries the face change (cold: it snapped)
                eva_=('evacalm', 'him') if n < 385 else ('charmed', 'him', 10),
                weather=(1, n), robot=rob, medal=medal(n), cat_=cat_(n), plaid='seat', slippers='robot')

if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 16)
    frames = range(355, 421); ims = {}; TWO = CAM.CAMS['TWO']
    out = os.path.join(HERE, 'cz9_pickup.mp4'); tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '540x960', '-r', '30', '-i', '-', '-c:v', 'libx264',
                          '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for loop in range(2):
        for n in frames:
            if n not in ims: ims[n] = CAM.shot(state(n), TWO, 'HIS MEDAL').resize((540, 960), Image.LANCZOS)
            p.stdin.write(ims[n].tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, out)
    pick = [356, 362, 368, 374, 380, 386, 390, 394, 398, 402, 406, 409, 411, 413, 416, 419]
    fig = Image.new('RGB', (8 * 270, 2 * 500), (20, 20, 20)); d = ImageDraw.Draw(fig)
    for i, n in enumerate(pick):
        x, y = (i % 8) * 270, (i // 8) * 500; fig.paste(ims[n].resize((260, 462)), (x, y + 20)); d.text((x + 4, y + 2), 'f %d' % n, fill=(255, 255, 0), font=font)
    fig.save(os.path.join(HERE, 'cz9_pickup_figure.png'))
    lift = min(n for n in SIM if SIM[n][1] < FL - 1)
    print('drop %d frames, rope %.0f px, the disc leaves the floor at f %d; round its neck at f %d' % (LANDF - SLIP, ROPE, lift, ON))
