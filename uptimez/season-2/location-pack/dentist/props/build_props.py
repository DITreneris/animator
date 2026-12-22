"""Cut Dr. Otto's prop sheets (Gemini order 28) into transparent PNGs. python3 build_props.py"""
import cv2, numpy as np, os
H = os.path.dirname(os.path.abspath(__file__)); S = lambda f: os.path.join(H, "src", f)


def objects(img, min_area=15000, thr=20):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(int)
    border = np.concatenate([g[:40].ravel(), g[-40:].ravel()]); bg = np.median(border)
    m = (np.abs(g - bg) > thr).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    out = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if a < min_area:
            continue
        k = (lab == i).astype(np.uint8) * 255
        ff = k.copy(); cv2.floodFill(ff, None, (0, 0), 128)       # fill holes (glass jars)
        k = np.where(ff == 128, 0, 255).astype(np.uint8)
        out.append((x, y, w, h, k))
    return sorted(out, key=lambda o: (round(o[1] / 300), o[0]))


def save(img, o, name, pad=6):
    x, y, w, h, k = o
    x0, y0 = max(0, x - pad), max(0, y - pad); x1, y1 = x + w + pad, y + h + pad
    a = cv2.GaussianBlur(k[y0:y1, x0:x1], (3, 3), 0)
    rgba = np.dstack([img[y0:y1, x0:x1], a]); cv2.imwrite(os.path.join(H, name + ".png"), rgba)


def cracks(img, prefix):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cs, _ = cv2.findContours((g < 90).astype(np.uint8) * 255, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    bx = sorted(b for b in map(cv2.boundingRect, cs) if b[2] > 500 and b[3] > 500)
    for i, (x, y, w, h) in enumerate(bx, 1):
        c = img[y + 16:y + h - 16, x + 16:x + w - 16]; cg = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY).astype(int)
        bg = np.median(cg)
        a = np.clip((np.abs(cg - bg) - 6) * 6, 0, 255).astype(np.uint8)   # the crack and its crumbs, ceiling gone
        cv2.imwrite(os.path.join(H, f"{prefix}_{i}.png"), np.dstack([c, a]))


cracks(cv2.imread(S("28a_crack_grey.jpg")), "crack")
W = cv2.imread(S("28b_walls.jpg")); ow = [o for o in objects(W) if o[1] > 780]
for o, n in zip(ow, ["diploma", "frame_find_straight", "frame_find_tilted", "poster_tooth"]):
    save(W, o, n)
O = cv2.imread(S("28c_objects.jpg")); oo = objects(O)
for o, n in zip(oo, ["jar_full", "jar_half", "jar_empty", "tooth_model", "tooth_model_fallen", "forceps_flat",
                     "forceps_side"]):
    save(O, o, n)
X = cv2.imread(S("28c_extras.jpg")); ox = [o for o in objects(X) if not (o[1] < 500 and o[0] < 1500)]
for o, n in zip(ox, ["x_chattering_teeth", "x_floss_cool", "x_tooth_model_b", "x_tooth_model_b_fallen", "x_forceps_b",
                     "x_forceps_b_side", "x_stool_spring", "x_toothpaste_knot", "x_mirror", "x_hose", "x_tooth_clock",
                     "x_toothbrush_bent"]):
    save(X, o, n)
if __name__ == '__main__':
    print(len(ow), len(oo), len(ox))
