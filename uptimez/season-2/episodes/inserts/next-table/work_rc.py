"""The Next Table: the start frame of Ruby and the Client (they stand to the right of the table and look down to the left at Mike), from their library sheets on the same terrace; and the couple's base with the bag.
python3 work_rc.py -> gemini/RC_work.png, gemini/MS_bag.png.  CLIENT_T: canon the-blueprint/rough_work/pic_hands/client_gemini/library_v2/client_library_T_turn.png"""
import os, cv2, numpy as np
import work_t1 as T
S2, HERE = T.S2, T.HERE; CT = os.environ.get("CLIENT_T", "/tmp/lib/client_library_T_turn.png")


def cell(path, c, r, pad=5):
    a = cv2.imread(path); w = a.shape[1] // 4; q = a[r * w + pad:(r + 1) * w - pad, c * w + pad:(c + 1) * w - pad]; k = 4; q = cv2.resize(q, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
    f = np.zeros((q.shape[0] + 2, q.shape[1] + 2), np.uint8); t = q.copy(); h, w = q.shape[:2]
    for x, y in [(8, 8), (w - 9, 8), (8, h - 9), (w - 9, h - 9), (w // 2, 8), (8, h // 2), (w - 9, h // 2)]: cv2.floodFill(t, f, (x, y), 0, (3,) * 3, (3,) * 3, 4 | (255 << 8) | cv2.FLOODFILL_MASK_ONLY)
    m = 255 - f[1:-1, 1:-1]; bgc = np.median(q[:20].reshape(-1, 3), 0); z = np.uint8(np.abs(q.astype(int) - bgc).max(2) < 9); n, l, st, _ = cv2.connectedComponentsWithStats(z)   # paper shut in between hair and arm
    for i in range(1, n):
        if st[i, 4] > 260: m[cv2.dilate(np.uint8(l == i), np.ones((7, 7), np.uint8)) > 0] = 0
    n, l, s, _ = cv2.connectedComponentsWithStats(m); m = np.uint8(l == 1 + np.argmax(s[1:, 4])) * 255; m = cv2.GaussianBlur(cv2.erode(m, np.ones((8, 8), np.uint8)), (0, 0), 1.2)
    ys, xs = np.where(m > 127); return np.dstack([q, m])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def main():
    bg = T.terrace(); ruby = cell(os.path.join(S2, "characters", "ruby_library_v2", "ruby_library_C_champagne.png"), 1, 0); cl = cell(CT, 0, 0); print(ruby.shape, cl.shape)
    v = cl[..., :3].astype(int); h, w = cl.shape[:2]; box = (slice(int(h * .38), int(h * .50)), slice(int(w * .60), int(w * .80)))                               # the VISITOR card off (D81): his jacket's green
    g = np.median(cl[int(h * .52):int(h * .56), int(w * .66):int(w * .78), :3].reshape(-1, 3), 0); p = cl[box]; d = np.abs(p[..., :3].astype(int) - g).max(2) > 26; d &= p[..., :3].astype(int).sum(2) > 330; p[..., :3][cv2.dilate(np.uint8(d), np.ones((9, 9), np.uint8)) > 0] = g
    im = T.G.put(bg, cl, 1000 / cl.shape[0], 700, 1450, cl.shape[1] / 2, cl.shape[0]); im = T.G.put(im, ruby, 930 / ruby.shape[0], 300, 1462, ruby.shape[1] / 2, ruby.shape[0]); cv2.imwrite(os.path.join(HERE, "gemini", "RC_work.png"), im)
    b = cv2.imread(os.path.join(HERE, "art", "base.png")); bag = cv2.imread(os.path.join(HERE, "art", "bag_jammed.png"), cv2.IMREAD_UNCHANGED); o = T.G.put(b, bag, .30, 1290, 1880, 600, 800); m = np.zeros(b.shape[:2], np.uint8); m[1590:1975, 900:1202] = 255
    o[m > 0] = b[m > 0]; cv2.imwrite(os.path.join(HERE, "gemini", "MS_bag.png"), o)                                                                             # his legs and the table's leg stay in front of it


main()
