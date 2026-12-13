"""Comfort Zone V9 - motion test 5: her phone swings back to him (end of shot 13 and shot 14, frames 466-510).
The selfie with the robot ends; she swings the phone down from high over them both to level at Hoody, in an arc with a small
overshoot (the arm has weight); she straightens up from the lean. Hoody sees the lens find him, dips (anticipation) and snaps into the
hero pose with a forced grin; the flash fires on the beat (492) and he holds the pose: the photo that becomes frame 0.
  python3 phone_v9.py -> cz9_phone.mp4 (three times over, not committed), cz9_phone_figure.png"""
import os, sys, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC, cam_v9 as CAM, g3_v9 as G, cast_cz2 as CV
from scene_v9 import HS
def ease(u): u = min(1., max(0., u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
def seg(n, a, b): return min(1., max(0., (n - a) / float(b - a)))
SW0, SW1, DIP, HIT, FLASH = 475, 489, 480, 483, 492      # (cold: the phone 'jumped') a 14-frame swing
S, Hm = ST.EVA_POSE['selfie'], ST.EVA_POSE['him']
EX = ST.EVA_X

def swing(n):
    """0 = the selfie, 1 = at him; an arc with a small overshoot that settles (back-ease)."""
    u = seg(n, SW0, SW1); k = 1.70158 * .6
    return 1 + (k + 1) * (u - 1) ** 3 + k * (u - 1) ** 2 if u > 0 else 0.

def mix_pose(w):
    a, head = S['a'] * (1 - w), S['head'] * (1 - w)
    def ph(x, hy, sh_y, waist_y, s):
        hs = (2 * EX - (x - 232 * s), sh_y - 30 * s)                    # 'him' on the set (the rig is mirrored)
        sx, sy = S['phone']
        arc = -70 * math.sin(math.pi * min(1, max(0, w)))                # the phone travels on an arc, not a straight line
        px, py = lerp(sx, hs[0], w), lerp(sy, hs[1], w) + arc
        return (ST.unlean((px, py), a), lerp(math.pi / 2 - S['tilt'] - S['a'], math.pi / 2, w), ((x + 70 * s, waist_y + 8 * s), -1, 'fist', -1))
    CV.EVA_PH['mix'] = ph
    ST.EVA_POSE['mix'] = dict(rig='mix', a=a, head=head, lens=(lerp(S['lens'][0], Hm['lens'][0], w), lerp(S['lens'][1], Hm['lens'][1], w)))

def hoody_(n):
    base = dict(G.SHOCK, expr='deadpan', wet=True)
    if n < 479: CV.ARM_MIX.clear(); return base
    CV.ARM_MIX.clear()
    if n < DIP: return dict(base, gaze=-30)                              # he sees the lens turn to him
    if n < HIT - 1: return dict(base, gaze=-30, crouch=16 * math.sin(math.pi / 2 * seg(n, DIP, HIT)))   # a dip before the pose
    u = seg(n, HIT - 1, HIT + 7); CV.ARM_MIX.clear()                    # (cold 2/2 twice: the pose 'popped') the arms travel 8 frames, fast out, slow in
    if u < 1:
        e = 1 - (1 - u) ** 3; CV.ARM_MIX.update({-1: (G.SHOCK['arms'][0], G.OUT['arms'][0], e), 1: (G.SHOCK['arms'][1], G.OUT['arms'][1], e)})
        return dict(G.OUT, wet=True, expr='forced' if u > 0 else 'deadpan', gaze=-30 if u == 0 else G.OUT.get('gaze', 14), arms=('mix', 'mix'), air=10 * math.sin(math.pi * seg(n, HIT, HIT + 6)))
    return dict(G.OUT, wet=True, expr='forced', air=10 * math.sin(math.pi * seg(n, HIT, HIT + 6)))   # the hero pose; a little hop up and settle

def state(n):
    w = swing(n); mix_pose(w)
    fl = max(0., 1 - (n - FLASH) / 4.) if FLASH <= n < FLASH + 4 else 0.
    gaze = lerp(14, 26, w)
    return dict(hoody_=hoody_(n), weather=(1, n), eva_=('laugh', 'mix', gaze, fl), medal='chest',
                robot=('seat', dict(look=(-10, -16), wave=n < 478)) if n < 482 else ('seat', dict(look=(lerp(-10, 14, seg(n, 482, 490)), -4))),
                cat_='lap', plaid='lap', slippers='robot')

if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 16)
    frames = range(466, 510); ims = {}; WIDE = CAM.CAMS['WIDE']
    out = os.path.join(HERE, 'cz9_phone.mp4'); tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '540x960', '-r', '30', '-i', '-', '-c:v', 'libx264',
                          '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for loop in range(3):
        for n in frames:
            if n not in ims: ims[n] = CAM.shot(state(n), WIDE, 'ITS MEDAL').resize((540, 960), Image.LANCZOS)
            p.stdin.write(ims[n].tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, out)
    pick = [470, 476, 478, 480, 482, 484, 486, 488, 490, 492, 494, 496, 500, 504, 507, 509]
    fig = Image.new('RGB', (8 * 270, 2 * 500), (20, 20, 20)); d = ImageDraw.Draw(fig)
    for i, n in enumerate(pick):
        x, y = (i % 8) * 270, (i // 8) * 500; fig.paste(ims[n].resize((260, 462)), (x, y + 20)); d.text((x + 4, y + 2), 'f %d' % n, fill=(255, 255, 0), font=font)
    fig.save(os.path.join(HERE, 'cz9_phone_figure.png')); print('swing peak %.3f (overshoot), flash at %d' % (max(swing(n) for n in frames), FLASH))
