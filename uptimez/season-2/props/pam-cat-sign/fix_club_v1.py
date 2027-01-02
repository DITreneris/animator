"""'C UB' fix (Tomas 2 Jan "tvarkom"): the crack in the fallen plates ran through the L. Erase the painted letters,
set the whole sign's own CLUB letters back as CL | UB on either side of the break."""
import numpy as np, cv2
from PIL import Image
def gold(a): return (a[..., 0] > 185) & (a[..., 1] > 125) & (a[..., 2] < 130)
W = np.array(Image.open("gem/hoop_whole.png")).astype(np.float32)
wb = (150, 626, 285, 678)                                   # the whole sign's CLUB letters (x0, y0, x1, y1)
wl = W[wb[1]:wb[3], wb[0]:wb[2]]; gm = gold(wl)
ys, xs = np.where(gm); wl = wl[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; gm = gm[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
cols = gm.any(0); runs = []                                 # letter columns: C, L, U, B
x = 0
while x < len(cols):
    if cols[x]:
        s = x
        while x < len(cols) and cols[x]: x += 1
        runs.append((s, x))
    else: x += 1
print("letter runs", runs)
split = (runs[1][1] + runs[2][0]) // 2                      # between L and U
soft = cv2.dilate(gm.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)    # keep the letters' dark rim
soft = cv2.GaussianBlur(soft, (3, 3), 0)
CL, UB = (wl[:, :split], soft[:, :split]), (wl[:, split:], soft[:, split:])
for name, lb, gap in (("fallen", (232, 204, 366, 256), (272, 296)), ("crest_off", (234, 190, 366, 240), (266, 292))):
    a = np.array(Image.open(f"gem/hoop_{name}.png")).astype(np.float32)
    box = a[lb[1]:lb[3], lb[0]:lb[2]]
    m = (gold(box) & (box[..., 3] > 200)).astype(np.uint8)
    ys_, xs_ = np.where(m); top = lb[1] + ys_.min(); hgt = ys_.max() - ys_.min() + 1
    m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    rgb = cv2.inpaint(box[..., :3].astype(np.uint8), m, 6, cv2.INPAINT_TELEA).astype(np.float32)
    keep_alpha = box[..., 3:4] > 128
    box[..., :3] = np.where(keep_alpha, rgb, box[..., :3]); a[lb[1]:lb[3], lb[0]:lb[2]] = box
    s = hgt / wl.shape[0]
    def put(part, x0):
        img, al = part; h2, w2 = int(round(img.shape[0] * s)), int(round(img.shape[1] * s))
        img = cv2.resize(img, (w2, h2), interpolation=cv2.INTER_AREA); al = cv2.resize(al, (w2, h2), interpolation=cv2.INTER_AREA)[..., None]
        reg = a[top:top + h2, x0:x0 + w2]; inside = reg[..., 3:4] > 128      # never paint letters into the gap
        mix = al * inside
        reg[..., :3] = reg[..., :3] * (1 - mix) + img[..., :3] * mix
    wcl = int(round(CL[0].shape[1] * s)); put(CL, gap[0] - 4 - wcl); put(UB, gap[1] + 4)
    Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA").save(f"gem/hoop_{name}.png")
    b = Image.new("RGBA", (a.shape[1], a.shape[0]), (60, 60, 80, 255)); b.alpha_composite(Image.fromarray(a.clip(0, 255).astype(np.uint8)))
    b.crop((lb[0] - 90, lb[1] - 30, lb[2] + 90, lb[3] + 20)).resize(((lb[2] - lb[0] + 180) * 3, (lb[3] - lb[1] + 50) * 3), Image.NEAREST).save(f"/tmp/club_{name}.png")
    print(name, "letters height", hgt, "scale", round(s, 2))
