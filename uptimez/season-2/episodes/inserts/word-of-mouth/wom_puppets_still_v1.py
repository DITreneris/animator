"""Dad with the two marionettes in the club, one trial still.   python3 wom_puppets_still_v1.py <clip 55b frames %04d.png> <frame> <out.png>"""
import sys, os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(H, "../../.."); sys.path.insert(0, S2 + "/gemini-orders/s2-puppets")
import frame_55a_dad_marionettes as F
def key(i, k):                                                                                        # the clip's dull green out, edges cleaned, enlarged
    i = cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4); f = i.astype(np.float32); g = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), 1.0); a = 1 - np.clip((g - 14) / 30, 0, 1)
    m = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2])); w = (a < 1) | (cv2.erode(a, np.ones((5, 5))) < 1); f[..., 1] = np.where(w, m, f[..., 1])
    n, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(a > .3)); a = a * np.isin(l, [j for j in range(1, n) if s[j, 4] > 3000]); return np.uint8(f.clip(0, 255)), a
def room():
    p = cv2.imread(H + "/../follow-the-money/club/club_plate_nofather.png"); t = p.copy()
    t[1230:1392, 310:430] = p[1230:1392, 470:590]; t[960:1392, 645:985] = t[960:1392, 165:505].copy(); return t      # the lamp, then the guard and the glasses out: the booth's own columns, every 160 px
if __name__ == "__main__":
    o = room(); tv = (152, 262, 930, 700)
    st = cv2.imread(H + "/wom_zoe/ruby_studio_plate.png"); w, h = tv[2] - tv[0], tv[3] - tv[1]; k = w / st.shape[1]; s = cv2.resize(st, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); s = s[(s.shape[0] - h) // 2 - 120:][:h].copy()
    if len(sys.argv) > 4: c = cv2.VideoCapture(sys.argv[4]); c.set(cv2.CAP_PROP_POS_FRAMES, int(sys.argv[5])); c = c.read()[1]; y0 = int(sys.argv[6]); hh = int(sys.argv[7]); c = c[y0:y0 + hh]; kk = h / hh; c = cv2.resize(c, None, fx=kk, fy=kk, interpolation=cv2.INTER_AREA)[:h]; s = cv2.GaussianBlur(cv2.resize(c, (w, h)), (0, 0), 28); q = (w - c.shape[1]) // 2; s[:, q:q + c.shape[1]] = c      # Sofia's own clip on the TV
    else: d, a = F.cut(F.cell(S2 + "/characters/gemini_hand_examples/don_D_basic.png", 2, 1, m=1), 1.5, pockets=True); a[:, :9] = 0; a[:9, :200] = 0; a[:9, 330:] = 0; a[:, -9:] = 0; F.put(s, d, a, w // 2 - d.shape[1] // 2, h - d.shape[0] + 48)
    o[tv[1]:tv[3], tv[0]:tv[2]] = s
    up = 150; o = np.vstack([o[up:], np.repeat(o[-1:], up, 0)]); table = o.copy(); T = 1372 - up
    i, a = key(cv2.imread(os.path.join(sys.argv[1], "%04d.png" % int(sys.argv[2]))), 1.29); x, y = 533 - int(640 * 1.29), 535; F.put(o, i, a, x, y)
    o[T:] = table[T:]; b = a.copy(); u, v = int(505 * 1.29), int(780 * 1.29); b[:, u:v] = 0; b[:T - y] = 0; F.put(o, i, b, x, y); cv2.imwrite(sys.argv[3], o)
