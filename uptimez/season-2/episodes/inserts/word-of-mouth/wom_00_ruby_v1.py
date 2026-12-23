"""Ruby on the phone (R17), speaking: our rig draws the same pose with each mouth and face, only the face goes onto the painted frame.
    python3 wom_00_ruby_v1.py -> board/ruby/<face>_<viseme>.png"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); UZ = os.path.abspath(os.path.join(H, "..", "..", "..", "..")); os.chdir(os.path.join(UZ, "src")); sys.path.insert(0, os.path.join(UZ, "src")); sys.path.insert(0, os.path.join(UZ, "..", "tools"))
import cv2, numpy as np, host_s2 as R
OUT = os.path.join(H, "board", "ruby"); os.makedirs(OUT, exist_ok=True); art = cv2.imread(os.path.join(UZ, "season-2", "characters", "ruby_library", "ruby_R17.png")); sp = [s for s in R.R_POSES if s[0] == "R17"][0]
def degloss(i):
    """the gloss bar the rig draws half off the lower lip goes."""
    m = np.zeros(i.shape[:2], np.uint8); m[560:640, 420:560] = (i[560:640, 420:560].min(2) > 168); n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    k = np.isin(lab, [q for q in range(1, n) if 30 < st[q, 2] < 75 and st[q, 3] < 16]).astype(np.uint8); return cv2.inpaint(i, cv2.dilate(k, np.ones((5, 5), np.uint8)), 4, cv2.INPAINT_TELEA) if k.any() else i
def shot(face, v, blink=None):
    R.TALK[0] = v; R.BLINK[0] = blink; s = list(sp); s[4] = face; s[2] = None; s[8] = [];                                  # no phone and no hand in the rig's picture: they are painted already
    p = "/tmp/_r.png"; R.r_frame(tuple(s), p); R.TALK[0] = R.BLINK[0] = None; i = cv2.imread(p); return degloss(i).astype(np.float32)
ref = shot("base", None); a, b = np.median(art[430:480, 440:520].reshape(-1, 3), 0), np.median(ref[430:480, 440:520].reshape(-1, 3), 0); print("skin", a, b)
def put(img, box, soft=9):
    m = np.zeros(art.shape[:2], np.float32); x0, y0, x1, y1 = box; m[y0:y1, x0:x1] = 1; return cv2.GaussianBlur(m, (0, 0), soft)[..., None]
for face, vs in (("base", ("X", "M", "A", "E", "O", "C")), ("onair", ("X", "M", "A", "E", "O", "C"))):
    for v in vs:
        r = shot(face, None if v == "X" else v); r = r * (a / b)[None, None] * 1.0; r = np.where(shot(face, None if v == "X" else v).min(2, keepdims=True) > 238, 255, np.clip(r, 0, 255)); o = art.astype(np.float32)
        if v != "X" or face == "onair":
            m = put(o, (346, 506, 606, 640), 2.5); o = o * (1 - m) + r * m
        if face == "onair":
            m = put(o, (288, 256, 668, 446), 2); o = o * (1 - m) + r * m
            q = np.clip(shot("base", None, 7) * (a / b)[None, None], 0, 255); m = put(o, (288, 254, 668, 326), 2); o = o * (1 - m) + q * m           # the raised brows whole, clear of the hair
        cv2.imwrite(os.path.join(OUT, "%s_%s.png" % (face, v)), o.astype(np.uint8))
r = shot("base", None, 7) * (a / b)[None, None]; m = put(r, (288, 256, 668, 446), 2); cv2.imwrite(os.path.join(OUT, "base_blink.png"), (art * (1 - m) + np.clip(r, 0, 255) * m).astype(np.uint8))
n = ["base_X", "base_blink", "base_A", "base_E", "onair_X", "onair_A", "onair_E", "onair_O"]; T = [cv2.imread(os.path.join(OUT, i + ".png"))[180:760, 180:800] for i in n]; cv2.imwrite("/tmp/g.png", np.vstack([np.hstack(T[:4]), np.hstack(T[4:])]))
