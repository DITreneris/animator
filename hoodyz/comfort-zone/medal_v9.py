"""Comfort Zone V9 - motion test 3: the medal (shots 7-10, frames 248-355). Real physics, measured:
lightning hits the sign's right corner (bar 5, beat 3) -> the plate kicks on its brackets like a spring, a spark at the hook -> the medal is
flung up and out towards the zone and falls under gravity (a true parabola, 40 frames) -> it lands on its edge inside the zone and bounces
once (restitution 0.25) -> it rolls on its edge, its spin = distance / radius (rolling, never sliding), slowing to a stop under the slippers.
The robot's eyes follow it from the landing. The rain falls all through.
  python3 medal_v9.py -> cz9_medal.mp4 (three times over, not committed), cz9_medal_figure.png"""
import os, sys, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC, cam_v9 as CAM, g3_v9 as G, timing_v9 as T
from scene_v9 import W, H, FRONT, MID, B_X, RX, LINE_X, HOOK, MEDAL_K
R = 44 * MEDAL_K; FLOOR = FRONT + 4 - R                                 # the disc's centre when it stands on its edge on the FRONT lane
X0, Y0 = HOOK[0], HOOK[1] + 20 + 94 * MEDAL_K                           # the disc on the hook
HIT, DETACH, LAND = 270, 284, 305                                        # (cold, 4/4: "it floats") the blast swings it on its hook, the ribbon snaps, then it DROPS
LX = 590                                                                 # it lands inside the zone, fully in the ZONE frame
PIV = (X0, Y0 - 102); L_ = 102                                           # the hook: the medal swings from it like a pendulum (period ~1 s)
G_ = 2 * (FLOOR - Y0) / float((LAND - DETACH) ** 2)                      # real gravity at this scale (~1 m = 300 px -> 3.3 px/f^2): 21 frames to the floor
VX = (LX - X0) / float(LAND - DETACH)
VB = .25 * G_ * (LAND - DETACH); BOUNCE_END = LAND + int(round(2 * VB / G_))   # one bounce, restitution 0.25
STOP_X, STOP_AT = 470, 332
def seg(n, a, b): return min(1., max(0., (n - a) / float(b - a)))
def swing(n): return .55 * math.exp(-(n - HIT) / 12.) * math.sin((n - HIT) * .45)

def medal(n):
    """('hook') or ('free', cx, cy, spin, trail, limp, 'front')."""
    if n <= HIT: return 'hook'
    if n < DETACH:                                                       # it swings on its hook: the ribbon points back at the hook
        th = swing(n); cx, cy = PIV[0] + L_ * math.sin(th), PIV[1] + L_ * math.cos(th)
        return ('free', cx, cy, -th * .6, math.atan2(PIV[1] - cy, PIV[0] - cx), 0.0, 'front')
    if n <= LAND:
        t = n - DETACH; x, y = X0 + VX * t, Y0 + .5 * G_ * t * t
        return ('free', x, min(y, FLOOR), -.3 * t, -math.pi / 2 + .25 * math.sin(t * .7), .2, 'front')   # the ribbon streams up as it drops
    if n <= BOUNCE_END:
        t = n - LAND; x = LX + VX * .8 * t; y = FLOOR - (VB * t - .5 * G_ * t * t)
        return ('free', x, min(y, FLOOR), -.3 * (LAND - DETACH) - .3 * t, -math.pi / 2 + .6, .6, 'front')
    xb = LX + VX * .8 * (BOUNCE_END - LAND); spin0 = -.3 * (LAND - DETACH) - .3 * (BOUNCE_END - LAND)
    if n <= STOP_AT: u = seg(n, BOUNCE_END, STOP_AT); x = xb + (STOP_X - 4 - xb) * (1 - (1 - u) ** 2)     # it rolls and slows
    else: u = seg(n, STOP_AT, STOP_AT + 6); x = STOP_X - 4 + 4 * math.sin(u * math.pi / 2)             # ...rocks back a hair and stops
    return ('free', x, FLOOR, spin0 + (x - xb) / R, .1, 1.0, 'front')

def state(n):
    k = T  # noqa
    st = dict(weather=(1, n), slippers='robot', cat_='lap', plaid='lap')
    if n < HIT: st['hoody_'] = G.REACH
    elif n < 300: st['hoody_'] = dict(G.REACH, expr='shock') if n < 278 else G.SHOCK
    elif n < 325: st['hoody_'] = G.SHOCK
    else: st['hoody_'] = dict(G.SHOCK, expr='realise')
    m = medal(n); st['medal'] = m
    look, eye = (14, -4), 'happy'
    if isinstance(m, tuple) and n >= LAND - 2:                            # its eyes follow the medal once it lands in the zone
        look = (max(-24, min(24, (m[1] - RX) / 6.)), 26)   # (cold: 'it looks at the camera') the pupils go further down and toward it; eye = 'wide'
    st['robot'] = ('seat', dict(look=look, eye=eye, tilt=max(-14, min(14, -(m[1] - RX) / 12.)) if eye == 'wide' else 7))   # its head turns with its eyes
    fx = {}
    if HIT - 1 <= n < HIT + 5: fx['bolt'] = 1                            # (cold: nobody saw the cause) the bolt stays 6 frames, the sky lights up
    if n >= HIT: fx['jerk'] = .16 * math.exp(-(n - HIT) / 7.) * math.cos((n - HIT) * .55)       # the plate kicks and rings out on its brackets
    if HIT <= n < HIT + 6 or DETACH - 1 <= n < DETACH + 3: fx['spark'] = True   # a spark at the hook again when the ribbon snaps
    if LAND <= n < LAND + 3: fx['hit'] = (LX, FRONT + 6)
    st['fx'] = fx
    return st

def cam(n):
    for num, c, a, b, keys, what in T.SHOTS:
        if a <= n < b: return CAM.CAMS[c]
    return CAM.CAMS['WIDE']

if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 16)
    frames = range(248, 356); ims = {}
    out = os.path.join(HERE, 'cz9_medal.mp4'); tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '540x960', '-r', '30', '-i', '-', '-c:v', 'libx264',
                          '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for loop in range(2):
        for n in frames:
            if n not in ims: ims[n] = CAM.shot(state(n), cam(n), 'HIS MEDAL').resize((540, 960), Image.LANCZOS)
            p.stdin.write(ims[n].tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, out)
    pick = [266, 270, 273, 276, 279, 282, 285, 289, 293, 296, 299, 302, 305, 309, 320, 340]
    fig = Image.new('RGB', (8 * 270, 2 * 500), (20, 20, 20)); d = ImageDraw.Draw(fig)
    for i, n in enumerate(pick):
        x, y = (i % 8) * 270, (i // 8) * 500; fig.paste(ims[n].resize((260, 462)), (x, y + 20)); d.text((x + 4, y + 2), 'f %d' % n, fill=(255, 255, 0), font=font)
    fig.save(os.path.join(HERE, 'cz9_medal_figure.png'))
    m = medal(LAND); print('gravity %.2f px/f^2; drop %d frames; lands at x %.0f (the zone line is at %d: %s); bounce to f %d; stops at x %d by f %d' % (G_, LAND - DETACH, m[1], LINE_X, 'inside' if m[1] < LINE_X else 'OUTSIDE', BOUNCE_END, STOP_X, STOP_AT))
