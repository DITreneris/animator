"""E04 4.2 (Tomas 23 Dec: face 11, "excited", picked over 21 which read as fright at frame size): Benny's MCU behind the counter, his eyes on the Sales Bubble's queue.
Body: cell 1 of bodies_v2 (arms down); head: face 21 of his face library laid over the body's own head (sized to its
width, cap top to cap top). Background: the kiosk plate, closer.
    python3 e04_benny_mcu_v1.py <out dir> [face]"""
import os, sys, cv2, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e04_frames_v1 as F
from e04_frames_v1 import surf, over, sign

S2 = os.path.normpath(os.path.join(HERE, "..", ".."))
W, H = 1080, 1920


def head_box(img, al):
    """The body's head: the top 30 % of its alpha, its widest rows."""
    hh = int(al.shape[0] * 0.30)
    ys, xs = np.nonzero(al[:hh] > 128)
    return xs.min(), ys.min(), xs.max(), int(al.shape[0] * 0.27)


def frame(face=11):
    base = cv2.resize(cv2.imread(F.PLATE), (W, H))
    s, c = surf(); sign(c); base = over(base, s)
    img, al = F.cell(F.BODIES, 0)
    # the face over the body's head, in the cell's own pixels
    fx0, fy0, fx1, fy1 = head_box(img, al)
    f = np.array(Image.open(os.path.join(S2, "characters/new_faces_library/benny", f"{face:02d}.png")).convert("RGBA"))
    bx = f[..., 3] > 128; ys, xs = np.nonzero(bx); f = f[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    sc = (fx1 - fx0) * 1.02 / f.shape[1]
    f = cv2.resize(f, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
    ox = (fx0 + fx1) // 2 - f.shape[1] // 2; oy = fy0 - 2
    a = f[..., 3:4] / 255.
    y0, y1, x0, x1 = max(0, oy), min(img.shape[0], oy + f.shape[0]), max(0, ox), min(img.shape[1], ox + f.shape[1])
    fa = f[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
    fa_ = fa[..., 3:4].astype(np.float32) / 255.
    img[y0:y1, x0:x1] = (fa[..., 2::-1].astype(np.float32) * fa_ + img[y0:y1, x0:x1] * (1 - fa_)).astype(np.uint8)
    al[y0:y1, x0:x1] = np.maximum(al[y0:y1, x0:x1], fa[..., 3])
    F.paste(base, img, al, 690, 735, 0.92, clip_below=1097)   # cut at the counter's BACK edge: he stands behind it
    # MCU: closer on Benny (his head and chest), the sign's corner still in
    z = 1.9; cx, cy = 650, 905
    x0 = int(cx - W / z / 2); y0 = int(cy - H / z / 2)
    return cv2.resize(base[y0:y0 + int(H / z), x0:x0 + int(W / z)], (W, H), interpolation=cv2.INTER_CUBIC)


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    face = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    im = frame(face)
    cv2.imwrite(os.path.join(od, f"42_benny_mcu_f{face}.png"), im)
    t5 = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
    t2 = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
    col = np.full((960, 270, 3), 255, np.uint8); col[:480] = t2
    cv2.imwrite(os.path.join(od, "42_check.jpg"), np.hstack([t5, F.mock(t5.copy()), col]))
