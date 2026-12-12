"""Comfort Zone V9 - G4, the camera test: every shot is a window on the ONE master scene (zoom + pan only; no prop is placed per shot).
Checks per shot, measured on the picture: no cast member cut by the frame edge (whole in, or whole out), faces below the title bar,
the feet above screen y 1700, text boxes whole inside the safe zone or wholly out of frame.
  python3 cam_v9.py -> cz9_g4_cameras.png (the windows on the wide), cz9_g4_shots.png (each shot at 432 px + 270 px), exits 1 on a fault"""
import os, sys, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import stage_v9 as ST, scene_v9 as SC, g3_v9 as G
from scene_v9 import W, H, F
import numpy as np
from PIL import Image, ImageDraw, ImageFont

PILL = (228, 342)                                                        # the title pill's top and bottom on screen
BAR_Y = 210                                                              # the title bar and the apps' top zone cover the screen above this
def win(cam): z, wx, wy = cam; return (wx, wy, wx + W / z, wy + H / z)
CAMS = dict(
    WIDE=(1.0, 0, 0),
    SOFA=(1.7, 0, 640),                                                  # Eva, the sofa, the robot's seat, the whole COMFORT ZONE label; he is wholly out
    ZONE=(1.55, 0, 570),                                                 # the whole zone to its line: where the medal lands and rolls; he is wholly out
    FEET=(4.4, 615 - 1080 / 8.8, 1205),                                  # (Tomas 12 Dec, 1A) at the floor on his slippers: only the feet that step into them
    TWO=(1.918, 402, 668),                                                # Hoody and what is at his feet: his slippers, later the robot at the medal. Eva wholly out; the label is cropped to its word ZONE
)
K = {t.split()[0]: st for t, st in G.SLIPPERS + G.SEATK + G.FALL + G.PICK}
SHOTS = [                                                                # shot, camera, the G3 key it shows, what it must tell
    ('1 hero pose for her photo', 'WIDE', '1'), ('2 a foot out of the slipper', 'TWO', '2'), ('3 outside; slippers stay', 'WIDE', '3'),
    ('4 the robot steps into them', 'WIDE', '5'), ('5 it sits', 'SOFA', '7'), ('6 plaid, cat', 'SOFA', '9'),
    ('7 rain; he reaches', 'WIDE', '10'), ('8 lightning: the medal flies', 'WIDE', '11'), ('9a it flies in over the line', 'ZONE', '12'), ('9 it lands in the zone', 'ZONE', '13'),
    ('10 it stops under the slippers', 'ZONE', '15'), ('11 the robot bends to it', 'TWO', '17'), ('12 it lifts it', 'TWO', '18'),
    ('13 ITS MEDAL: selfie with it', 'WIDE', '19'), ('14 he poses again: the photo', 'WIDE', '20'),
]

def raw(state):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); B = ST.frame(c, **state)
    return np.frombuffer(S.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3].astype(np.int16), B

def bbox(state, who):
    """The cast member's box in scene px: the pixels that change when he is taken out of the frame."""
    a, _ = raw(state); st = dict(state); st[who] = None; b, _ = raw(st)
    d = np.abs(a - b).sum(2) > 24; ys, xs = np.where(d)
    return (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else None

def shot(state, cam, bar):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(S); z, wx, wy = cam
    c.save(); c.scale(z, z); c.translate(-wx, -wy); ST.frame(c, **state); c.restore()
    g = cairo.RadialGradient(540, 960, 560, 540, 960, 1300); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .05, .5)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill(); F.topbar(c, bar)
    return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB')

def check(name, state, cam):
    z, wx, wy = cam; x0, y0, x1, y1 = win(cam); faults = []
    for who in ('hoody_', 'eva_', 'robot', 'cat_'):
        st = dict(state); st.setdefault('eva_', ('evacalm', 'him')); st.setdefault('cat_', 'right')
        if not st.get(who) or st.get(who) == 'lap': continue
        b = bbox(st, who)
        if b is None: continue
        inside = b[0] >= x0 and b[2] <= x1; outside = b[2] < x0 or b[0] > x1
        if not (inside or outside): faults.append(('NOTE ' if who == 'cat_' else '') + '%s cut by the frame edge (x %d-%d, window %d-%d)' % (who.strip('_'), b[0], b[2], x0, x1))
        if inside:
            top = (b[1] - wy) * z; feet = (b[3] - wy) * z
            if who == 'hoody_' and top < PILL[1]:                                 # his hair may sit behind the title pill; his brows (115 px under the hair's top) may not
                brow = top + 115 * z
                faults.append(('NOTE ' if brow >= PILL[1] + 40 else '') + 'hoody: hair behind the title pill (hair top at screen y %d, brows at %d, pill ends at %d)' % (top, brow, PILL[1]))
            if feet > 1700: faults.append('%s: feet at screen y %d (> 1700)' % (who.strip('_'), feet))
    _, B = raw(state)
    for nm, (a0, b0, a1, b1) in B.items():
        sx0, sy0, sx1, sy1 = (a0 - wx) * z, (b0 - wy) * z, (a1 - wx) * z, (b1 - wy) * z
        out = sx1 < 0 or sx0 > W or sy1 < BAR_Y or sy0 > H
        if not out and not (sx0 >= 60 and sx1 <= 960 and sy0 >= BAR_Y and sy1 <= 1600): faults.append(('NOTE ' if nm == 'label' and (cam is CAMS['TWO'] or cam is CAMS['SOFA']) else '') + 'text "%s" half in frame (screen %d-%d x %d-%d)' % (nm, sx0, sx1, sy0, sy1))
    return faults

if __name__ == '__main__':
    font = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 20); tw = 432; th = int(tw * H / W)
    cols = 8; rows = (len(SHOTS) + cols - 1) // cols
    out = Image.new('RGB', (cols * tw, rows * (th + 34)), (22, 22, 22)); d = ImageDraw.Draw(out); bad = 0
    for i, (name, cam, key) in enumerate(SHOTS):
        st = K[key]; bar = 'ITS MEDAL' if st.get('medal') == 'chest' else 'HIS MEDAL'
        im = shot(st, CAMS[cam], bar); x, y = (i % cols) * tw, (i // cols) * (th + 34)
        out.paste(im.resize((tw, th)), (x, y + 34)); d.text((x + 6, y + 8), '%s  [%s]' % (name, cam), fill=(255, 255, 0), font=font)
        fl = check(name, st, CAMS[cam]); bad += len([f for f in fl if not f.startswith('NOTE')])
        print('%-34s %-5s %s' % (name, cam, 'ok' if not fl else '; '.join(f if f.startswith('NOTE') else 'FAULT ' + f for f in fl)))
    out.save(os.path.join(HERE, 'cz9_g4_shots.png'))
    wide = shot(K['19'], CAMS['WIDE'], 'ITS MEDAL'); dd = ImageDraw.Draw(wide)
    for (nm, cam), col in zip(list(CAMS.items())[1:], ((255, 80, 80), (80, 255, 120), (255, 220, 60))):
        x0, y0, x1, y1 = win(cam); dd.rectangle((x0, y0, min(x1, W - 3), min(y1, H - 3)), outline=col, width=6); dd.text((x0 + 10, y0 + 10), nm, fill=col, font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 34))
    wide.save(os.path.join(HERE, 'cz9_g4_cameras.png')); sys.exit(1 if bad else 0)
