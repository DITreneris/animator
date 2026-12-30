"""Father's faces library v1 (24 Dec): cut Tomas's four Gemini sheets into cells, and the talk sheet's mouths into layers.
  sheets/sheet_A_expr_emoji.jpg  -> cut/FA01..FA16.png    (expressions; a rounder head than canon: see audit)
  sheets/sheet_B_expr_emoji.jpg  -> cut/FB01..FB16.png    (expressions, canon head)
  sheets/sheet_C_mouths_expr.png -> cut/FC01..FC16.png    (mouths and a few expressions, canon head)
  sheets/sheet_T_talk.jpg        -> cut/FT01..FT16.png    (talk mouths with collar, heads identical: mean diff < 5)
                                 -> layers/FT01..FT16_mouth.png  (the mouth alone, RGBA, cell coordinates)
  catalog_v1.png: every cell numbered."""
import os, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(HERE, *a)
SHEETS = {"FA": "sheet_A_expr_emoji.jpg", "FB": "sheet_B_expr_emoji.jpg", "FC": "sheet_C_mouths_expr.png", "FT": "sheet_T_talk.jpg"}
os.makedirs(P("cut"), exist_ok=True); os.makedirs(P("layers"), exist_ok=True)
cells = {}
for key, f in SHEETS.items():
    a = cv2.imread(P("sheets", f)); c = a.shape[1] // 4
    for i in range(16):
        r, k = divmod(i, 4); cell = a[r * c:(r + 1) * c, k * c:(k + 1) * c]
        cells["%s%02d" % (key, i + 1)] = cell; cv2.imwrite(P("cut", "%s%02d.png" % (key, i + 1)), cell)
# talk mouths: the difference from a mouthless neutral (FT01 with its line painted out in skin)
T = [cells["FT%02d" % i] for i in range(1, 17)]; c = T[0].shape[0]
MB = (int(c * .33), int(c * .62), int(c * .67), int(c * .86))            # x0, y0, x1, y1: the mouth box in a cell
x0, y0, x1, y1 = MB
skin = np.median(T[0][int(c * .62):int(c * .66), int(c * .45):int(c * .55)].reshape(-1, 3), 0)
neutral = T[0].copy()
line = (cv2.absdiff(T[0], np.full_like(T[0], skin)).max(2) > 40).astype(np.uint8)
line[:y0] = 0; line[y1:] = 0; line[:, :int(c * .42)] = 0; line[:, int(c * .58):] = 0   # FT01's mouth line only
neutral[cv2.dilate(line, np.ones((7, 7), np.uint8)) > 0] = skin
cv2.imwrite(P("layers", "FT_neutral_nomouth.png"), neutral)
for i, t in enumerate(T, 1):
    d = (cv2.absdiff(t, neutral).max(2) > 28).astype(np.uint8)
    m = np.zeros_like(d); m[y0:y1, x0:x1] = d[y0:y1, x0:x1]
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for j in range(1, n):                                               # the mouth only: near its middle, not a
        cxj, cyj = cen[j]                                               # wrinkle end or the chin line
        if st[j, 4] > 150 and abs(cxj - c * .5) < c * .13 and c * .66 < cyj < c * .82:
            keep[lab == j] = 1
    keep = cv2.dilate(keep, np.ones((5, 5), np.uint8))
    rgba = np.dstack([t, (cv2.GaussianBlur(keep.astype(np.float32), (5, 5), 0) * 255).astype(np.uint8)])
    cv2.imwrite(P("layers", "FT%02d_mouth.png" % i), rgba)
# catalog
tiles = []
for k in sorted(cells):
    t = cv2.resize(cells[k], (200, 200), interpolation=cv2.INTER_AREA).copy()
    cv2.rectangle(t, (0, 0), (54, 22), (0, 0, 0), -1); cv2.putText(t, k, (3, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
    tiles.append(t)
rows = [np.hstack(tiles[i:i + 16]) for i in range(0, 64, 16)]
cv2.imwrite(P("catalog_v1.png"), np.vstack(rows))
lay = [cv2.imread(P("layers", "FT%02d_mouth.png" % i), cv2.IMREAD_UNCHANGED) for i in range(1, 17)]
prev = []
for L in lay:
    a = L[..., 3:4].astype(np.float32) / 255
    prev.append((neutral * (1 - a) + L[..., :3] * a).astype(np.uint8)[y0 - 40:y1, x0:x1])
cv2.imwrite("/tmp/ft_layers.png", np.vstack([np.hstack(prev[:8]), np.hstack(prev[8:])]))
