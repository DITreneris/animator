"""Follow the Money, beats 5/6: Father from the Gemini libraries instead of the rig (Tomas 24 Dec: "we have the gags,
Dad counts money and drinks", picked: counting -> wine glass).
  5  he counts banknotes (bloopers/dad_money/sheet_v1.jpg, 16 cells on magenta; Payday POV's dad_counts)
  6  "Good." and the wine glass (canon pic_hands father_gemini library_v1 C_personal, row 0 cell 2)
The plate is the locked warm club V1 with the v2 sheet's Gemini guard hands, the Cain ad on the TV, no left guard, no
Father (wrappers here; nothing shared is edited). Each cut-out is scaled so its hair matches the rig Father's hair in
club_5_work.png (same mark), and the table is laid back over him.
  python3 ftm_club_father_v1.py            -> club_5_count_<i>.png (i = 0, 4, 8, 12), club_6_glass.png"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.join(HERE, "..", "..", "..", "..")
STILL = os.path.join(HERE, "..", "office", "tv_still_cain.png")
sys.argv = [sys.argv[0], STILL, "/tmp/ftm_club"]
sys.path.insert(0, os.path.join(S2, "split")); sys.path.insert(0, os.path.join(S2, "..", "src"))
import cv2, numpy as np
import club_s2_v1 as CL
import s2_hands as SH
SH.install(); CL.GEMINI_FATHER[0] = True                   # the v2 sheet's glasses (330, 360); his paste is skipped
SH.paste_father = lambda *a, **kw: None
og = CL.dc.guard; n = [0]
def guard(*a, **kw):
    n[0] += 1
    return None if n[0] % 2 == 1 else og(*a, **kw)          # V1 draws the left guard first in each render
CL.dc.guard = guard
CL.dc.father = lambda *a, **kw: None
plate = CL.render("V1", "warm", cast=True, call=False)
lamp = CL.LAMP; CL.LAMP = (-500, lamp[1])                    # the same plate without the lamp: where they differ is the lamp
nolamp = CL.render("V1", "warm", cast=True, call=False); CL.LAMP = lamp
FRONT = (cv2.absdiff(plate, nolamp).max(2) > 8).astype(np.uint8)
for gx in (330, 360):                                        # the two glasses on the table (frame units x2)
    FRONT[int((CL.TABLE_Y - 32) * 2):int((CL.TABLE_Y + 3) * 2), int((gx - 11) * 2):int((gx + 11) * 2)] = 1
cv2.imwrite(os.path.join(HERE, "club_plate_nofather.png"), plate)
ref = cv2.imread(os.path.join(HERE, "club_5_work.png"))     # the rig Father on his mark: the size and place to match

def hair_box(img, x0, x1, y0, y1):
    h = cv2.cvtColor(img[y0:y1, x0:x1], cv2.COLOR_BGR2HSV)
    m = (h[..., 1] < 40) & (h[..., 2] > 120) & (h[..., 2] < 215)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n_, l, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(st[1:, 4])
    x, y, w, hh = st[k, :4]
    return x + x0, y + y0, w, hh

RX, RY, RW, RH = hair_box(ref, 380, 680, 900, 1150)          # the rig's hair in the frame
TABLE = 1386
SCALE = 0.82                                                 # the Gemini figure is broader than the rig at equal hair                                                 # the table's top edge (frame px): Father ends behind it

def cut_magenta(cell):
    g = cell.astype(np.float32); m = np.minimum(g[..., 0], g[..., 2]) - g[..., 1]
    a = 1 - np.clip((m - 45) / 130, 0, 1)
    f = np.clip(g - (1 - a[..., None]) * np.array([255, 0, 255], np.float32), 0, 255) / np.maximum(a, .05)[..., None]
    return np.clip(f, 0, 255).astype(np.uint8), a

def cut_grey(cell):
    bg = np.median(np.concatenate([cell[:6].reshape(-1, 3), cell[:, :6].reshape(-1, 3)]), 0)
    d = np.abs(cell.astype(int) - bg).sum(2) > 45
    d = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n_, l, st, _ = cv2.connectedComponentsWithStats(d); k = 1 + np.argmax(st[1:, 4]); m = (l == k).astype(np.uint8)
    return cell, cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0)

def face_box(rgb, a):
    """the face's skin (largest skin blob in the top 45 % of the figure): robust where grey hair meets a grey ground"""
    h = cv2.cvtColor(rgb, cv2.COLOR_BGR2HSV); H = rgb.shape[0]
    m = (h[..., 0] < 25) & (h[..., 1] > 50) & (h[..., 1] < 190) & (h[..., 2] > 170) & (a > .5)
    m[int(H * .45):] = False
    n_, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)))
    k = 1 + np.argmax(st[1:, 4]); return st[k, :4]

def place(rgb, a, s, ox, oy):
    rgb = cv2.resize(rgb, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); a = cv2.resize(a, None, fx=s, fy=s)
    out = plate.copy().astype(np.float32); H, W = out.shape[:2]
    y0, y1 = max(oy, 0), min(oy + rgb.shape[0], TABLE); x0, x1 = max(ox, 0), min(ox + rgb.shape[1], W)
    al = a[y0 - oy:y1 - oy, x0 - ox:x1 - ox, None]
    out[y0:y1, x0:x1] = rgb[y0 - oy:y1 - oy, x0 - ox:x1 - ox] * al + out[y0:y1, x0:x1] * (1 - al)
    out[FRONT > 0] = plate[FRONT > 0]                        # the lamp and the glasses stay in front of him
    return out.astype(np.uint8)

MS = cv2.imread(os.path.join(HERE, "dad_money_sheet_v1.jpg"))
cells = [MS[i // 4 * 512 + 3:i // 4 * 512 + 509, i % 4 * 512 + 3:i % 4 * 512 + 509] for i in range(16)]
rgb0, a0 = cut_magenta(cells[0])                             # one placement for the whole counting sheet (one grid)
fx, fy, fw, fh = face_box(rgb0, a0)
S0 = 0.85                                                    # by eye against the rig on the mark (club_5_work.png)
OX0, OY0 = int(RX + RW / 2 - (fx + fw / 2) * S0), TABLE + 6 - int(506 * S0)   # the cell's foot just behind the table
for i in (0, 4, 8, 12):
    cv2.imwrite(os.path.join(HERE, "club_5_count_%02d.png" % i), place(*cut_magenta(cells[i]), S0, OX0, OY0))
C = cv2.imread(os.path.join(HERE, "father_library_C_personal.png")); cs = C.shape[0] // 4
rgbG, aG = cut_grey(C[3:cs - 8, 2 * cs + 8:3 * cs - 8])
gx, gy, gw, gh = face_box(rgbG, aG); SG = S0 * fw / gw      # the same face width as in the counting cells
cv2.imwrite(os.path.join(HERE, "club_6_glass.png"),
            place(rgbG, aG, SG, int(OX0 + (fx + fw / 2) * S0 - (gx + gw / 2) * SG), int(OY0 + fy * S0 - gy * SG)))
print("ok", S0, SG, (fx, fy, fw, fh), (gx, gy, gw, gh))
