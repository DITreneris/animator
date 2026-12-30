"""E04 2.1 "Want to be found?" (picked by Tomas 23 Dec). Place: `overhead` (docs/rules-bubbles.md): Don is seen from
behind, his face is not in the frame, Benny's face is on the right; the tail touches Don's bare scalp.
Plate: the IC take (Don from behind, his phone up, Benny). speech.draw with series_look(), checked by speech_gate.
    python3 e04_want_found_v1.py <out dir>"""
import os, sys, cv2, numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, "..", "..", "..", "src"))
sys.path.insert(0, SRC); sys.path.insert(0, HERE)
import speech, speech_gate
from kit import Ctx
import e04_frames_v1 as F

PLATE = os.path.join(HERE, "set", "set_gemini", "ic", "39_take2.jpg")   # order 39: Don has lowered his phone
LINE = "Want to be found?"
DON_HEAD = (137, 571, 66)          # 540 space: Don's head from behind (centre, radius), measured on the plate grid
SCALP = (142, 512)                 # the tail's tip: on the top of his bald scalp
BENNY = (340, 432, 50)            # Benny's face
AVOID = [(48, 176, 286, 262),     # the BAGELS sign
         speech_gate.RAIL]


def frame():
    base = cv2.resize(cv2.imread(PLATE), (1080, 1920), interpolation=cv2.INTER_AREA)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); c.scale(2, 2)
    speech.series_look()
    speech.TOP_FIRST[0] = True          # `overhead`: the box over his scalp wins when it fits
    speech.MAX_W[0] = 200               # two rows, so the box clears Benny's face (type size unchanged)
    box, tip = speech.draw(Ctx(c, 0), LINE, DON_HEAD, above=SCALP, others=[BENNY], avoid=AVOID)
    a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).copy()
    al = a[..., 3:4].astype(np.uint16)
    out = (a[..., :3].astype(np.uint16) + base.astype(np.uint16) * (255 - al) // 255).clip(0, 255).astype(np.uint8)
    return out, box, tip


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    im, box, tip = frame()
    print("box", [round(v) for v in box], "tip", [round(v) for v in tip])
    cv2.imwrite(os.path.join(od, "21_want_found.png"), im)
    t5 = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
    t2 = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
    col = np.full((960, 270, 3), 255, np.uint8); col[:480] = t2
    cv2.imwrite(os.path.join(od, "21_check.jpg"), np.hstack([t5, F.mock(t5.copy()), col]))
    crop = cv2.resize(im[int(box[1] * 2) - 20:int(tip[1] * 2) + 120, max(0, int(box[0] * 2) - 40):int(box[2] * 2) + 40], None, fx=0.8, fy=0.8)
    cv2.imwrite(os.path.join(od, "21_tail_crop.jpg"), crop)
