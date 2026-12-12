"""Comfort Zone V9 - motion test 2: the robot takes his slippers and his seat (shots 4-5, frames 150-222).
Three cold tests read its first walk as "following him" / "leaving": the gesture changes, not the path. It first SEES the slippers
(its eyes turn to hearts, its head tilts at them), walks with its eyes locked on them, stops, hops into them, wiggles with delight,
then walks back and hops up onto the seat. The cat makes room by hopping to the left cushion.
  python3 robot_v9.py -> cz9_robot.mp4 (the two shots three times over, not committed), cz9_robot_figure.png"""
import os, sys, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC, cam_v9 as CAM, g3_v9 as G
from scene_v9 import W, H, AS, MID, FRONT, A_X, B_X, RX, SEAT_Y
def ease(u): u = min(1., max(0., u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
def seg(n, a, b): return min(1., max(0., (n - a) / float(b - a)))
SX, SY = MARK = ST.MARKS['robot_start'] if hasattr(ST, 'MARKS') else (250, FRONT)
IN_X = A_X + 2                                                          # it stands where his feet were: the slippers are under its feet
CAT_R, CAT_L = ST.CAT_AT['right'], ST.CAT_AT['left']

def robot(n):
    if n < 156:                                                           # it notices them: the head tilts, the eyes turn to hearts
        u = seg(n, 150, 155); return ('stand', SX, SY, dict(eye='heart' if n >= 153 else 'happy', look=(lerp(16, 22, u), lerp(-6, 14, u)), tilt=lerp(0, 12, u)))
    if n < 172:                                                           # it walks to them, eyes locked on them
        u = ease(seg(n, 156, 172)); return ('stand', lerp(SX, IN_X, u), lerp(SY, MID, u), dict(eye='heart', look=(20, 16), tilt=8, walk=n * .65))
    if n < 176: return ('stand', IN_X, MID, dict(eye='heart', look=(0, 22), tilt=0))
    if n < 184:                                                           # a little hop into them
        u = seg(n, 176, 184); air = 34 * math.sin(math.pi * u); return ('stand', IN_X, MID - air, dict(eye='happy', look=(0, 16), arms=('wave', 'wave'), air=air))
    if n < 190:                                                           # delighted: a wiggle
        return ('stand', IN_X, MID, dict(eye='happy', look=(0, 10), tilt=10 * math.sin(2 * math.pi * (n - 184) / 6.)))
    if n < 203:                                                           # back to the sofa
        u = ease(seg(n, 190, 203)); return ('stand', lerp(IN_X, RX, u), lerp(MID, FRONT, u), dict(eye='happy', look=(-16, -4), walk=n * .65))
    if n < 211:                                                           # a hop up onto the seat (it is small: the seat is at its chest)
        u = seg(n, 203, 211); gy = lerp(FRONT, ST.SEAT_GY, ease(u)) - 22 * math.sin(math.pi * u)
        return ('stand', RX, gy, dict(eye='happy', look=(14, -4), arms=('hold', 'hold') if u < .25 else (('up', 'up') if u < .7 else ('hold', 'hold')), rot=-.06 if u < .25 else 0, air=FRONT - gy))   # a lean before it hops (cold: it floated up with no wind-up)
    return ('seat', dict(look=(14, -4)))

def cat_at(n):
    if n < 192: return 'right'
    if n >= 204: return 'left'
    u = seg(n, 192, 204); return ('at', lerp(CAT_R[0], CAT_L[0], u), CAT_R[1] - 38 * math.sin(math.pi * u))   # a real arc, 12 frames (cold: it 'teleported')

def state(n):
    h = dict(G.OUT) if n < 166 else dict(G.DOUBT)
    return dict(hoody_=h, robot=robot(n), cat_=cat_at(n), slippers='robot' if n >= 183 else 'floor')   # they go onto its feet only when its feet come down into them (cold: they popped on in the air)

if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 16)
    cam = lambda n: CAM.CAMS['WIDE'] if n < 195 else CAM.CAMS['SOFA']
    frames = range(150, 222); ims = {}
    out = os.path.join(HERE, 'cz9_robot.mp4'); tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '540x960', '-r', '30', '-i', '-', '-c:v', 'libx264',
                          '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for loop in range(3):
        for n in frames:
            if n not in ims: ims[n] = CAM.shot(state(n), cam(n), 'HIS MEDAL').resize((540, 960), Image.LANCZOS)
            p.stdin.write(ims[n].tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, out)
    pick = [150, 154, 158, 163, 168, 173, 178, 181, 186, 192, 198, 202, 205, 208, 212, 220]
    fig = Image.new('RGB', (8 * 270, 2 * 300), (20, 20, 20)); d = ImageDraw.Draw(fig)
    for i, n in enumerate(pick):
        im = CAM.shot(state(n), (1.0, 0, 0), 'HIS MEDAL').crop((60, 1060, 760, 1600)).resize((260, 200))
        x, y = (i % 8) * 270, (i // 8) * 300; fig.paste(im, (x, y + 20)); d.text((x + 4, y + 2), 'f %d' % n, fill=(255, 255, 0), font=font)
    fig.save(os.path.join(HERE, 'cz9_robot_figure.png')); print('ok')
