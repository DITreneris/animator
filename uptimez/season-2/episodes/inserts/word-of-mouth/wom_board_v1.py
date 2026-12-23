"""Word of Mouth, board v1: seven stills on the existing plates (rough: cut-outs from the Gemini sheets, no hands
rows yet). Each still 1080x1920; a board sheet at 270 px tiles.  python3 wom_board_v1.py -> board/ (not committed)"""
import os, sys
import cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(H, "..", "..", "..")
for p in ("fx", "split", os.path.join("location-pack", "dentist")):
    sys.path.insert(0, os.path.join(S2, p))
sys.path.insert(0, os.path.join(S2, "..", "src"))
import sparkle, s2_tv
import bld_rooms as R
from dentist_props_on_plate_v1 import put, P, clear_old_tv
import front_room_props_v1 as FR

OUT = os.path.join(H, "board"); os.makedirs(OUT, exist_ok=True)
W, HH = 1080, 1920
DENT = os.path.join(S2, "location-pack", "dentist")
CH = os.path.join(S2, "characters")


# ------------------------------------------------------------------ cut-outs
def cell(sheet, rows, cols, idx, inset=8):
    """one cell of a plain-ground pose sheet as BGRA, ground flood-filled away, the figure's largest blob kept."""
    im = cv2.imread(sheet); h, w = im.shape[:2]
    r, c = divmod(idx, cols)
    y0, y1 = int(r * h / rows) + inset, int((r + 1) * h / rows) - inset
    x0, x1 = int(c * w / cols) + inset, int((c + 1) * w / cols) - inset
    cimg = im[y0:y1, x0:x1].copy()
    ff = np.zeros((cimg.shape[0] + 2, cimg.shape[1] + 2), np.uint8)
    for sx, sy in ((2, 2), (cimg.shape[1] - 3, 2), (2, cimg.shape[0] // 2), (cimg.shape[1] - 3, cimg.shape[0] // 2)):
        cv2.floodFill(cimg.copy(), ff, (sx, sy), 0, (14, 14, 14), (14, 14, 14), cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
    fig = (ff[1:-1, 1:-1] == 0).astype(np.uint8) * 255
    n, lab, st, _ = cv2.connectedComponentsWithStats(fig)
    big = st[1:, 4].max()
    keep = [i for i in range(1, n) if st[i, 4] > 0.04 * big and not (st[i, 0] < 90 and st[i, 1] < 90 and st[i, 4] < 0.1 * big)]
    fig = np.isin(lab, keep).astype(np.uint8) * 255                  # the figure (not the cell's corner number)
    bgc = np.median(np.concatenate([cimg[:6].reshape(-1, 3), cimg[:, :6].reshape(-1, 3)]), 0)
    near = (np.abs(cimg.astype(int) - bgc).max(2) < 12).astype(np.uint8)   # ground enclosed by arms
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(near)
    for i in range(1, n2):
        if st2[i, 4] > 250:
            fig[lab2 == i] = 0
    x, y, ww, hh = cv2.boundingRect(fig)
    a = cv2.GaussianBlur(fig, (3, 3), 0)
    return np.dstack([cimg, a])[y:y + hh, x:x + ww]


def paste(base, rgba, x, y, h=None, w=None, anchor="bottom"):
    """paste an RGBA cut-out with its bottom-centre (or top-left) at x, y, scaled to height h."""
    if h:
        k = h / rgba.shape[0]; rgba = cv2.resize(rgba, (int(rgba.shape[1] * k), int(h)), interpolation=cv2.INTER_AREA)
    ph, pw = rgba.shape[:2]
    x0, y0 = (int(x - pw / 2), int(y - ph)) if anchor == "bottom" else (int(x), int(y))
    bx0, by0 = max(0, x0), max(0, y0); bx1, by1 = min(base.shape[1], x0 + pw), min(base.shape[0], y0 + ph)
    if bx1 <= bx0 or by1 <= by0:
        return base
    src = rgba[by0 - y0:by1 - y0, bx0 - x0:bx1 - x0]; a = src[..., 3:4] / 255.0
    base[by0:by1, bx0:bx1] = (src[..., :3] * a + base[by0:by1, bx0:bx1] * (1 - a)).astype(np.uint8)
    return base


def stand(base, rgba, scr, foot, tall=1.78, frac=0.62):
    """stand a cut-out figure (head to where the sheet cuts it, frac of the body) on the set at its foot point, at the
    set's own scale (the camera's projection): the cut edge sits at height tall*(1-frac)."""
    x, y, _ = foot
    top = scr((x, y, tall)); cut = scr((x, y, tall * (1 - frac)))
    h = cut[1] - top[1]
    return paste(base, rgba, top[0], cut[1], h=h)


def head(rgba, frac):
    """the top frac of a figure (its head), faded out at the bottom so a sheet or a collar can take it."""
    hh = int(rgba.shape[0] * frac); out = rgba[:hh].copy()
    ramp = np.clip((hh - np.arange(hh)) / (hh * 0.18), 0, 1)[:, None]
    out[..., 3] = (out[..., 3] * ramp).astype(np.uint8)
    return out


OTTO = os.path.join(CH, "new_faces_library", "bodies_v2", "otto_01-08.jpg")
VALE = os.path.join(CH, "new_faces_library", "bodies_v2", "vale_01-08.jpg")
CLIENT = os.path.join(S2, "gemini-orders", "s2-cast-sheets", "23a_client_D_basic.png")
RUBY = lambda n: cv2.imread(os.path.join(CH, "ruby_library", f"ruby_{n}.png"))

# ------------------------------------------------------------------ plates
SURG_CAM = R.Cam(-7.6, 3.85, (0, 1))


def surg_scr(p, Wp=1512):
    x, y = SURG_CAM.scr(p); k = Wp / 540; return x * k, y * k


def surgery(patient_head=None, jar=None, tv_pic=None, people=()):
    """the 27c plate at 1080: the patient's slots filled (head from a cut-out; shoes plain), the season TV."""
    base = cv2.imread(os.path.join(DENT, "gemini", "27c_surgery_patient.jpg"))
    empty = cv2.imread(os.path.join(DENT, "gemini", "27d2_surgery_empty.jpg"))
    clear_old_tv(base); clear_old_tv(empty)
    hx, hy = 316, 1486; sx, sy = 1321, 1705     # the slots as Gemini painted them on 27c (measured: grey discs)
    for (cx, cy, r) in ((hx, hy, 84), (sx, sy, 48)):                    # the grey slots → the empty chair under them
        m = np.zeros(base.shape[:2], np.uint8); cv2.circle(m, (int(cx), int(cy)), int(r), 255, -1)
        base[m > 0] = empty[m > 0]
    for dx in (-14, 14):                                                # plain dark shoes, toes up
        cv2.ellipse(base, (int(sx + dx), int(sy - 8)), (13, 26), -15, 0, 360, (40, 34, 32), -1)
    for rgba, foot, frac in people:                                    # behind the chair: before the head
        stand(base, rgba, surg_scr, foot, frac=frac)
    if patient_head is not None:
        paste(base, patient_head, hx + 6, hy + 80, h=200)
    if tv_pic is not None:
        base = s2_tv.on_plate(base, tv_pic, hang=True)
    return cv2.resize(base, (W, HH), interpolation=cv2.INTER_AREA), (hx / 1.4, hy / 1.4)


def front(jar="full", people=()):
    b = FR.build(cv2.imread(os.path.join(DENT, "gemini", "27b_front_room.jpg")), jar)
    for rgba, foot, frac in sorted(people, key=lambda p: p[1][0]):      # far (more west) first
        stand(b, rgba, FR.scr, foot, frac=frac)
    return cv2.resize(b, (W, HH), interpolation=cv2.INTER_AREA)


def label(img, text):
    cv2.rectangle(img, (0, 0), (W, 70), (30, 30, 30), -1)
    cv2.putText(img, text, (20, 48), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (255, 255, 255), 2)
    return img


# ------------------------------------------------------------------ stills
def s1():
    """0-2 s: Ruby in the chair, Otto steps back, her smile flashes (0:01 physical)."""
    rh = head(cell_ruby("R24"), 0.34)
    img, (hx, hy) = surgery(patient_head=rh, tv_pic=cv2.imread(os.path.join(DENT, "tv", "tv_ruby_mention.png")),
                            people=[(cell(OTTO, 2, 4, 1), (-7.85, 7.15, 0), 0.62)])   # hands on hips: done
    return sparkle.draw(img, int(hx + 30), int(hy + 76), 26, 0.5), "1  Ruby's new smile"


def cell_ruby(n):
    """Ruby from the library frame (studio ground) by GrabCut inside a box round her."""
    im = RUBY(n); h, w = im.shape[:2]
    mask = np.zeros((h, w), np.uint8); rect = (int(w * 0.05), 5, int(w * 0.9), h - 10)
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    small = cv2.resize(im, (w // 3, h // 3)); ms = np.zeros(small.shape[:2], np.uint8)
    cv2.grabCut(small, ms, (rect[0] // 3, rect[1] // 3, rect[2] // 3, rect[3] // 3), bg, fg, 4, cv2.GC_INIT_WITH_RECT)
    m = np.where((ms == 1) | (ms == 3), 255, 0).astype(np.uint8)
    m = cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR)
    n_, lab, st, _ = cv2.connectedComponentsWithStats((m > 127).astype(np.uint8))
    k = 1 + int(np.argmax(st[1:, 4])); m = ((lab == k) * 255).astype(np.uint8)
    x, y, ww, hh = cv2.boundingRect(m)
    return np.dstack([im, cv2.GaussianBlur(m, (5, 5), 0)])[y:y + hh, x:x + ww]


def s2():
    """2-4 s: Ruby calls Vale (split): she smiles ✨, he touches his chin, the idea."""
    top = RUBY("R17")[60:1020]                                         # head, the phone, the hand on the hip
    bot = np.full((960, W, 3), (196, 206, 214), np.uint8)
    paste(bot, cell(VALE, 2, 4, 3), W // 2, 1500, h=1400)               # Vale, chin in hand: the idea forming
    img = np.vstack([top, bot]); cv2.line(img, (0, 960), (W, 960), (30, 30, 30), 8)
    return sparkle.draw(img, 520, 500, 38, 0.5), "2  Ruby tells Vale"


def s3():
    """4-6 s: the front room: Vale shows Otto the ad on his tablet; Otto's own ✨. Jar half."""
    img = front("half", people=[(cell(VALE, 2, 4, 4), (-2.3, 5.1, 0), 0.92), (cell(OTTO, 2, 4, 0), (-2.0, 6.2, 0), 0.62)])
    return sparkle.draw(img, 655, 830, 30, 0.5), "3  Vale sells Otto the ad"


def s4():
    """6-8.5 s: the ad inside Ruby's show: Ruby presents, Otto beside her waves, two sparkles."""
    img = RUBY("R04").copy()
    paste(img, cell(OTTO, 2, 4, 3), 860, 1720, h=1250)
    img = sparkle.draw(img, 505, 545, 36, 0.45)
    return sparkle.draw(img, 950, 760, 40, 0.55), "4  the ad on Ruby's show"


def s5():
    """8.5-10 s: the Client watches it on the office TV and decides (an idea finger)."""
    img = np.full((HH, W, 3), (178, 196, 214), np.uint8)
    pic = cv2.resize(s4()[0][300:1400], (1080, 608))
    img = s2_tv.on_plate(img, pic)
    paste(img, cell(CLIENT, 4, 4, 10), W // 2, HH - 60, h=1050)
    return img, "5  the Client sees it"


def s6():
    """10-11 s: the front room: the Client walks past the counter; the jar has one sweet left."""
    img = front("empty", people=[(cell(CLIENT, 4, 4, 0), (-2.9, 6.2, 0), 0.6)])
    return img, "6  the last sweet"


def s7():
    """11-12 s: the chair: the Client's head in the slot, Otto beside him beaming; "Sell him." → E05."""
    ch = head(cell(CLIENT, 4, 4, 0), 0.42)
    img, (hx, hy) = surgery(patient_head=ch, tv_pic=cv2.imread(os.path.join(DENT, "tv", "tv_ruby_don.png")),
                            people=[(cell(OTTO, 2, 4, 0), (-7.85, 7.15, 0), 0.62)])
    return img, "7  \"Sell him.\""


if __name__ == "__main__":
    tiles = []
    for f in (s1, s2, s3, s4, s5, s6, s7):
        img, lab = f()
        cv2.imwrite(os.path.join(OUT, f"wom_v1_{f.__name__}.jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 88])
        t = cv2.resize(img, (270, 480), interpolation=cv2.INTER_AREA)
        t = np.vstack([np.full((34, 270, 3), 255, np.uint8), t])
        cv2.putText(t, lab, (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)
        tiles.append(t)
    sheet = np.hstack([np.hstack([t, np.full((t.shape[0], 8, 3), 255, np.uint8)]) for t in tiles])
    cv2.imwrite(os.path.join(OUT, "wom_board_v1.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 88])
