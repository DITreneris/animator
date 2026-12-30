"""E04 4.1 the Sales Bubble (row `pitch`, 23 Dec) on the 2.1 plate (Don from behind, his phone lowered): the box over
his scalp (his place is `overhead`), held still, four states; speech_gate.check on every state.
    python3 e04_sales_bubble_v1.py <out dir>"""
import os, sys, cv2, numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "split")))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "src")))
sys.path.insert(0, HERE)
import s2_sales_bubble as SB, speech, speech_gate
from kit import Ctx
import e04_want_found_v1 as WF
import e04_frames_v1 as F

SB.LETTERS, SB.LETTERS_DIR, SB.LETTER_H = "BAGELS", "bagels", 28.0     # Don promises: they will talk about your bagels (Tomas 30 Dec)
BOX = (42, 347, 242, 497)                 # 200 x 150, centred over the scalp, a 15-unit tail
TIMES = [("empty", 0.3), ("found", 1.0), ("hops", 2.0), ("word", 2.55), ("pop", 2.62)]


def frame(t):
    base = cv2.resize(cv2.imread(WF.PLATE), (1080, 1920), interpolation=cv2.INTER_AREA)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); c.scale(2, 2)
    speech.series_look()
    b = SB.draw(Ctx(c, 0), BOX, WF.SCALP, t)
    a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).copy(); al = a[..., 3:4].astype(np.uint16)
    out = (a[..., :3].astype(np.uint16) + base.astype(np.uint16) * (255 - al) // 255).clip(0, 255).astype(np.uint8)
    return out, b


def gate(im, b):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    arr = np.ndarray((960, 540, 4), np.uint8, s.get_data())
    arr[:] = cv2.cvtColor(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2BGRA); s.mark_dirty()
    return speech_gate.check(s, b, WF.SCALP, [WF.DON_HEAD, WF.BENNY], above=WF.SCALP, avoid=WF.AVOID)


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    tiles = []
    for name, t in TIMES:
        im, b = frame(t)
        print(name, "box", [round(v) for v in b], "gate", gate(im, b))
        cv2.imwrite(os.path.join(od, f"41_{name}.png"), im)
        t5 = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
        t2 = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
        cv2.putText(t5, f"{name} {t:.1f}s", (12, 40), 0, 1.0, (0, 0, 255), 2)
        tiles.append(np.vstack([t5, cv2.copyMakeBorder(t2, 0, 0, 0, 270, cv2.BORDER_CONSTANT, value=(255, 255, 255))]))
    cv2.imwrite(os.path.join(od, "41_sales_bubble_sheet.jpg"), np.hstack(tiles))
