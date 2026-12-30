"""54a v2: Vale stands with a pen, whole, exactly as in the library (bodies/vale_E_office.jpg, cell 5): only enlarged, on its own plain background carried on upwards. Gemini changes the pen to his artist's brush.
v1 (an arm from 50c stuck on another pose) was rejected by Tomas, 29 Dec 10:00: too short, glued on."""
import os, sys; S2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); W = os.path.join(S2, "episodes", "inserts", "word-of-mouth"); sys.path.insert(0, W)
import cv2, numpy as np
c = cv2.imread(os.path.join(S2, "characters/new_faces_library/bodies/vale_E_office.jpg"))[514:1018, 4:506]; K = 2.62; bg = np.median(c[20:200, 420:490].reshape(-1, 3), 0)
big = cv2.resize(c, None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4).astype(float); h, w = big.shape[:2]; X = np.arange(w); f = np.clip(np.minimum(X, w - 1 - X) / 40., 0, 1)[None] * np.clip(np.arange(h) / 40., 0, 1)[:, None]
flat = np.abs(cv2.GaussianBlur(big, (0, 0), 2) - bg).max(2) < 16; f = np.where(flat | (np.arange(h)[:, None] < 40) & (np.abs(X - 590) > 235)[None], f, 1.)[..., None]; big = big * f + bg * (1 - f)
o = np.zeros((1920, 1080, 3)); o[:] = bg; x = 31; ww = min(w, 1080 - x); o[1920 - h:, x:x + ww] = big[:, :ww]; cv2.imwrite("/tmp/plan/Vale tapo.png", np.uint8(o.clip(0, 255)))
# the brush to copy: his own picked 50c, cell 3 (black paint, not pressed), as it is, in the empty corner
s = cv2.imread(os.path.join(S2, "gemini-orders/s2-wom04/results/50c_1_picked.jpg")); z = s.shape[0] / 1932.; q = lambda v: int(v * z); i = s[q(974 + 215):q(974 + 640), q(8 + 120):q(8 + 700)]
kk = 640 / i.shape[1]; i = cv2.resize(i, None, fx=kk, fy=kk, interpolation=cv2.INTER_AREA if kk < 1 else cv2.INTER_CUBIC); o = np.uint8(o.clip(0, 255)); h, w = i.shape[:2]; o[50:50 + h, 40:40 + w] = i; cv2.rectangle(o, (40, 50), (40 + w, 50 + h), (24, 20, 30), 8); cv2.imwrite("/tmp/plan/Vale tapo.png", o); print(50 + h)
