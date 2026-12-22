"""Cut the new faces' Gemini face sheets (6 x 4 heads on a transparent or white ground, Tomas 22 Dec) into a numbered library.
Each sheet's cells are found by the white gaps between heads (rows and columns of near-white pixels), so a sheet
that is not a perfect grid still cuts. Every head is saved with its white made transparent, on a square canvas,
centred by its bounding box: new_faces_library/<name>/<NN>.png, NN = sheet order then row by row (01-48).
  python3 new_faces_cut.py <name> <sheet1> [<sheet2> ...]"""
import os, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def runs(mask):
    """start/end of the runs of True in a 1-D bool array"""
    out, s = [], None
    for i, v in enumerate(mask):
        if v and s is None: s = i
        if not v and s is not None: out.append((s, i)); s = None
    if s is not None: out.append((s, len(mask)))
    return out


def cells(img):
    ink = img[..., 3] > 40 if img.shape[2] == 4 else (img.min(axis=2) < 225)
    rows = [r for r in runs(ink.sum(1) > 3) if r[1] - r[0] > 40]
    out = []
    for y0, y1 in rows:
        cols = [c for c in runs(ink[y0:y1].sum(0) > 3) if c[1] - c[0] > 40]
        out += [(x0, y0, x1, y1) for x0, x1 in cols]
    return out


def cut(name, sheets, size=320):
    d = os.path.join(HERE, "new_faces_library", name); os.makedirs(d, exist_ok=True)
    n = 0; report = []
    for sh in sheets:
        img = cv2.imread(sh, cv2.IMREAD_UNCHANGED)
        if img.shape[2] == 3:                                                   # a white sheet: make its white transparent
            a = np.clip((255 - img.min(axis=2).astype(int)) * 8, 0, 255).astype(np.uint8)
            img = np.dstack([img, a])
        cs = cells(img)
        report.append((os.path.basename(sh), len(cs)))
        for x0, y0, x1, y1 in cs:
            n += 1
            rgba = img[y0:y1, x0:x1].copy()
            rgba[rgba[..., 3] < 8] = 0
            h, w = rgba.shape[:2]; k = (size - 20) / max(h, w)
            rgba = cv2.resize(rgba, (int(w * k), int(h * k)), interpolation=cv2.INTER_AREA)
            can = np.zeros((size, size, 4), np.uint8)
            oy, ox = (size - rgba.shape[0]) // 2, (size - rgba.shape[1]) // 2
            can[oy:oy + rgba.shape[0], ox:ox + rgba.shape[1]] = rgba
            cv2.imwrite(os.path.join(d, "%02d.png" % n), can)
    return n, report


if __name__ == "__main__":
    print(cut(sys.argv[1], sys.argv[2:]))
