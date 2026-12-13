"""Photo Booth shot 3b: the third photo (the booth camera's frame, after the flash). MY AI alone on the bench, hands on hips;
MY AI has pulled the booth's side curtain across Hoody; out of the curtain's edge: only his thumb, a sliver of palm and of
his navy cuff (protect list 4: "only his thumb shows"; audit 12 Dec: the whole hand in photo 3 broke the joke).
The single source of photo 3: the strip (exterior.photo) and the magnifier (s6) draw this function.
  python3 shot3.py -> stills/s3b.png, s3b_sil.png (the hand black, no smiley), s3b_270.png"""
import os, math, importlib.util, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('f0', os.path.join(HERE, 'frame0.py')); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
from kit import INK, SKIN, W, H, fs, ell
import thumb_v4 as T4, thumb_v5 as T5

HAND = (440, 1250); HW = 180; TURN = 0.0        # v2 (Tomas A, 12 Dec): frame 0's thumbs-up, upright; only the forearm is behind the curtain                  # the wrist point and the hand's width (he is close to the lens, behind the curtain)
FOREARM = 25                                     # degrees above horizontal
def _ss(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def EDGE(y):
    """The curtain's edge: a soft wave; at his hand it lies just left of the fist, over his forearm, so the whole fist, the
    thumb and the navy cuff show (3 cold misreads of the thumb-only crop: a head, a boot, a foot)."""
    base = 330 + 70 * math.sin((y - 300) / 420)
    hy = HAND[1]
    k = _ss((y - (hy - 420)) / 120) * (1 - _ss((y - (hy + 60)) / 160))
    return base + (HAND[0] - .80 * HW - base) * k

TIP = []

def curtain(c):
    """The side curtain pulled across from the left: one drape, its edge a soft wave with a bulge where his hand pushes."""
    F.pleated(c, lambda y: -20, EDGE, 0, H + 30, 7, lw=8, hem=False)      # grill 12 Dec: pleats follow the edge

def booth3b(black=False, smiley=True, bold=1.0):
    F.BOXES.clear(); F.STORY.clear(); TIP.clear()
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    F.booth_set(c); F.bench(c)
    F.robot(c, 0, 0.0, 'happy')                                               # alone, hands on hips, beaming (shot 1's pose)
    hx, hy = HAND                                                             # the hand first, the curtain over its fist
    fa = math.radians(FOREARM); fd = (math.cos(fa), -math.sin(fa))            # A (Tomas, 12 Dec): the forearm rises 25 deg, as in k0
    wx, wy = hx, hy + .06 * HW; L = 300
    F.limb(c, [(wx - fd[0] * L, wy - fd[1] * L), (wx - fd[0] * 10, wy - fd[1] * 10)], 44 * F.S, F.NAVY)   # out of the curtain into the cuff
    c.save(); c.translate(hx, hy); c.rotate(TURN)
    (lx, ly), wt = T5.draw(c, 0, 0, HW, INK if black else SKIN, side=-1, d=fd, arm_w=44 * F.S, variant='b', lw=(.075 * HW * bold if bold != 1.0 else None))   # bold: the thumb's outline for small strips   # v5b (Tomas, 12 Dec)
    tx, ty = c.user_to_device(lx, ly); c.restore()
    TIP.append((tx, ty, wt))
    curtain(c)
    if smiley and not black: F.smiley_big(c, tx, ty + wt * .50, wt * .515 * .32 / .28)   # 12 % bigger (audit 12 Dec); v5b slimmer thumb: same size
    F.STORY.append(('thumb', tx - wt, ty - wt * .6, tx + wt, hy + 20))
    F.topbar(c, 'ITS PHOTO')
    return surf

if __name__ == '__main__':
    out = os.path.join(HERE, 'stills')
    booth3b().write_to_png(os.path.join(out, 's3b.png'))
    sil = booth3b(black=True, smiley=False); sil.write_to_png(os.path.join(out, 's3b_sil.png'))
    st = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 270 + 30, 480 + 20); c = cairo.Context(st); c.set_source_rgb(1, 1, 1); c.paint()
    for i, s in enumerate((cairo.ImageSurface.create_from_png(os.path.join(out, 's3b.png')), sil)):
        c.save(); c.translate(10 + i * 280, 10); c.scale(270 / W, 480 / H); c.set_source_surface(s); c.paint(); c.restore()
    st.write_to_png(os.path.join(out, 's3b_270.png'))
    tx, ty, wt = TIP[0]; print('thumb tip', round(tx), round(ty), 'tip width', round(wt), 'curtain edge at the hand', round(EDGE(HAND[1] - 60)))
