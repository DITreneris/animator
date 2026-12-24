"""E04 2.1 with the Invisible Customer walk-by: the picked IC plate (Don shows Benny the phone, 30a4_ic_don_tilt)
and the waitress from the NPC walk library passing in the background, behind Don, eyes on her phone.
    python3 e04_ic_walkby_v1.py <out dir> [frame 1-4] [foot x at 1512 width]"""
import os, sys, cv2, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.normpath(os.path.join(HERE, "..", ".."))
PLATE = os.path.join(HERE, "set", "set_gemini", "ic", "30a4_ic_don_tilt.jpg")
WALK = os.path.join(S2, "characters", "npc_walkers", "waitress", "walk_L_{:02d}.png")
W, H = 1449, 2576       # the plate's own size
FOOT_Y = 2190            # the pavement just in front of the counter's base (counter front y 1530-2110)
SPRITE_BODY = 566        # the walk frames' body height in their 600-px canvas


def compose(frame=2, cx=990, person_px=1000, plate=None):
    """She stays right of Don's arm and phone (x > 300 at 540), so Don needs no mask; checks report rail and caption."""
    plate = cv2.imread(PLATE) if plate is None else plate
    w = cv2.cvtColor(np.array(Image.open(WALK.format(frame)).convert("RGBA")), cv2.COLOR_RGBA2BGRA)
    s = person_px / SPRITE_BODY
    w = cv2.resize(w, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    h, ww = w.shape[:2]; x0, y0 = cx - ww // 2, FOOT_Y - h
    out = plate.copy()
    # contact shadow on the pavement: a soft flat ellipse under the stride, darkened like the plate's own shadows
    sh = np.zeros((H, W), np.uint8)
    cv2.ellipse(sh, (cx, FOOT_Y - 8), (int(ww * 0.42), int(person_px * 0.03)), 0, 0, 360, 255, -1)
    sh = cv2.GaussianBlur(sh, (0, 0), 14)
    out = (out * (1 - sh[..., None] / 255. * 0.35)).astype(np.uint8)
    xs, ys = max(0, x0), max(0, y0); xe, ye = min(W, x0 + ww), min(H, y0 + h)
    a = w[ys - y0:ye - y0, xs - x0:xe - x0, 3:4].astype(np.float32) / 255.
    out[ys:ye, xs:xe] = (w[ys - y0:ye - y0, xs - x0:xe - x0, :3] * a + out[ys:ye, xs:xe] * (1 - a)).astype(np.uint8)
    al = np.zeros((H, W), np.uint8); al[ys:ye, xs:xe] = (a[..., 0] > .5)
    yy, xx = np.nonzero(al); k = 540 / W
    rep = dict(x540=(int(xx.min() * k), int(xx.max() * k)), y540=(int(yy.min() * k), int(yy.max() * k)),
               rail_px=int(al[int(380 / k):int(860 / k), int(470 / k):].sum()))
    return out, rep


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    variants = [("A", 2, 990, 1000), ("A_f4", 4, 990, 1000)]
    tiles = []
    for name, fr, cx, ph in variants:
        out, rep = compose(fr, cx, ph)
        cv2.imwrite(os.path.join(od, f"e04_ic_walkby_{name}.png"), out)
        print(name, rep)
        t5 = cv2.resize(out, (540, 960), interpolation=cv2.INTER_AREA)
        t2 = cv2.resize(out, (270, 480), interpolation=cv2.INTER_AREA)
        col = np.full((960, 270, 3), 255, np.uint8); col[:480] = t2
        cv2.putText(t5, name, (20, 60), 0, 1.6, (0, 0, 255), 3)
        tiles.append(np.hstack([t5, col]))
    cv2.imwrite(os.path.join(od, "e04_ic_walkby_sheet.jpg"), np.hstack(tiles))
