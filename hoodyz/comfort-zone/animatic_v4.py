"""Comfort Zone - animatic v4 (29 Nov), 462 frames (15.4 s). animatic_v3.py untouched. Tomas: "everything is so fast I can't
follow" -> the 12-shot timeline he picked (all a): no shot under 0.8 s, the two worlds' contrast (the island, 2.3 s) and the medal
beat at the sign (2.4 s) get the most time. Nothing is redrawn: each new shot samples v3's frames over a longer span (v3 is one
state per frame, so a fractional frame is an in-between), so every motion in a shot slows by the same factor.
  python3 animatic_v4.py strips | mute DIR"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import animatic_v3 as V3
from animatic_v3 import TL, F, KP, W, H, txt   # noqa: F401 (the gates reach these through this module)

NF = 462
#        new a, new b, v3 a, v3 b      shot
SHOTS = [(0, 36, 0, 28),             # 1 frame 0 close: the foot over the line, the motto, out of the slippers
         (36, 78, 28, 48),           # 2 the wide: the island revealed; he turns to her and raises the fist
         (78, 105, 48, 62),          # 3 her phone: REC, he poses
         (105, 144, 62, 98),         # 4 the robot at the line: into his slippers, the cup
         (144, 171, 98, 112),        # 5 the wind on him
         (171, 240, 112, 160),       # 6 the island: the hop onto the sofa, the plaid, the cat, medal no. 1, "Comfy!"
         (240, 312, 160, 206),       # 7 the sign: rain, the glint, hope, the reach, the lightning, over his palm
         (312, 360, 206, 246),       # 8 the island: the medal drops onto the robot, IT WON x2, the selfie
         (360, 387, 246, 266),       # 9 the push-in: "...magic."
         (387, 414, 266, 300),       # 10 the contrast, the sigh
         (414, 438, 300, 312),       # 11 her phone again: he sees it, the hero face, the shutter
         (438, 462, 312, 340)]       # 12 the flash, the photo card into frame 0
CUTS = [a for a, *_ in SHOTS[1:]]

def old(n):
    for a, b, oa, ob in SHOTS:
        if a <= n < b: return oa + (n - a) * (ob - oa) / float(b - a)
    return V3.NF - 1

def draw(n, bubbles=True):
    if n == NF - 1: return V3.draw(0, bubbles)                        # the loop: the last frame is frame 0
    return V3.draw(old(n), bubbles)

if __name__ == '__main__':
    from PIL import Image, ImageDraw
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'strips'
    def img(S, w): return Image.frombuffer('RGBA', (W, H), bytes(S.get_data()), 'raw', 'BGRA', 0, 1).convert('RGB').resize((w, int(w * H / W)))
    def grid(frames, path, cols, tw, mute=False):
        th = int(tw * H / W); out = Image.new('RGB', (cols * tw, ((len(frames) + cols - 1) // cols) * (th + 22)), (25, 25, 25)); d = ImageDraw.Draw(out)
        for i, f in enumerate(frames):
            x, y = (i % cols) * tw, (i // cols) * (th + 22); out.paste(img(draw(f, not mute), tw), (x, y + 22)); d.text((x + 4, y + 5), '%d  %.2fs' % (i + 1, f / 30), fill=(255, 255, 0))
        out.save(path)
    fr = list(range(0, NF, 8))
    if cmd == 'strips':
        grid(fr[:30], os.path.join(HERE, 'cz_an_v4_4fps_1.png'), 10, 196); grid(fr[30:], os.path.join(HERE, 'cz_an_v4_4fps_2.png'), 10, 196)
    elif cmd == 'mute':
        out = sys.argv[2]; grid(fr[:30], os.path.join(out, 'sheet_1.png'), 10, 196, True); grid(fr[30:], os.path.join(out, 'sheet_2.png'), 10, 196, True)
    print('ok')
