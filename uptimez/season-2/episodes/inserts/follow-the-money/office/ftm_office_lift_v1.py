"""'Be polite.' (FTM-08 take 2): the Client sits ~70 px lower than in takes 1/5/8, a jump at the cut. Lift his head and
torso back up in code: a smooth vertical warp (70 px at the head, nothing at his hand on the desk), faded out
toward the handshake so the arm stays joined; the room behind him from the empty office plate.
  python3 ftm_office_lift_v1.py  ->  02_be_polite_lifted.png"""
import cv2, numpy as np
L = lambda f: cv2.resize(cv2.imread(f), (1080, 1920), interpolation=cv2.INTER_AREA)
t, pl = L("ftm08_take2.jpg"), L("office_v1_cain_tv_clean.png")
LIFT, Y_FULL, Y_ZERO, X0, X1 = 70, 1050, 1290, 390, 470     # full lift above Y_FULL; none below Y_ZERO / left of X0
H, W = t.shape[:2]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
fy = np.clip((Y_ZERO - yy) / (Y_ZERO - Y_FULL), 0, 1)
fx = np.clip((xx - X0) / (X1 - X0), 0, 1) * np.clip((800 - xx) / 40, 0, 1)
dy = LIFT * fy * fx
warped = cv2.remap(t, xx, yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
# the man in the take (differs from the empty plate) inside his area
m = (cv2.absdiff(t, pl).max(2) > 50).astype(np.uint8); area = np.zeros_like(m); area[780:Y_ZERO + 20, 380:790] = 1
m = cv2.morphologyEx(m * area, cv2.MORPH_CLOSE, np.ones((31, 31), np.uint8))
n_, lab, st, _ = cv2.connectedComponentsWithStats(m)
m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)          # the man only: the largest piece
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
mw = cv2.remap(m.astype(np.float32), xx, yy + dy, cv2.INTER_LINEAR)
old = cv2.GaussianBlur(cv2.dilate(m, np.ones((25, 25), np.uint8)).astype(np.float32), (9, 9), 0)[..., None] * fx[..., None] * (dy[..., None] > 0.5)
new = cv2.GaussianBlur(mw, (7, 7), 0)[..., None]
bg = (t * (1 - old) + pl * old).astype(np.float32)            # where he was: the empty room
out = (bg * (1 - new) + warped * new).astype(np.uint8)
cv2.imwrite("02_be_polite_lifted.png", out)
import os
if os.environ.get("DEBUG"):
    cv2.imwrite("/tmp/dbg.png", np.hstack([x[870:1150, 440:720] for x in (bg.astype(np.uint8), warped, (new * 255).repeat(3, 2).astype(np.uint8), (old * 255).repeat(3, 2).astype(np.uint8))]))
