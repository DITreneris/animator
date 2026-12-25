"""Word of Mouth #1, the Client in the chair: the work frame for Gemini, second try (Tomas, 25 Dec 09:20: "make the TV neutral, it does not generate"). The set's own chair and head rest (27c), his head from 39b, a plain screen that is swapped later.
    python3 wom_01_chair_key_v1.py -> gemini-orders/s2-wom01/39_client_chair_v2.png"""
import os, sys; sys.argv = sys.argv[:1]
import cv2, numpy as np, wom_01_board_v3 as V
B1, F = V.B1, V.F; ORD = os.path.join(F.S2, "gemini-orders", "s2-wom01")
def head():
    i = cv2.imread(os.path.join(ORD, "back", "39b_client_crack_A.jpg")); P = np.int32([(455, 610), (470, 555), (505, 462), (590, 416), (690, 396), (800, 402), (912, 452), (1008, 538), (1026, 600), (1026, 690), (1004, 762), (1034, 800), (1038, 850), (1018, 902), (985, 922), (950, 912), (948, 962), (928, 1032), (882, 1083), (800, 1111), (700, 1117), (600, 1108), (518, 1077), (463, 1030), (450, 1004), (398, 972), (381, 912), (392, 860), (438, 822), (444, 770), (438, 740), (452, 700)])
    m = np.zeros(i.shape[:2], np.uint8); cv2.fillPoly(m, [P], 255); m = cv2.dilate(m, np.ones((13, 13), np.uint8)); L = i.max(2); f = ((L > 95) & (m > 0)).astype(np.uint8); n, l, _, _ = cv2.connectedComponentsWithStats(f, connectivity=4); e = cv2.dilate((m == 0).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    for k in set(np.unique(l[e & (f > 0)])) - {0}: m[l == k] = 0
    n, l, st, _ = cv2.connectedComponentsWithStats((m > 0).astype(np.uint8)); m = cv2.morphologyEx(((l == 1 + np.argmax(st[1:, 4])) * 255).astype(np.uint8), cv2.MORPH_OPEN, np.ones((11, 11), np.uint8)); return np.dstack([i, cv2.GaussianBlur(m, (0, 0), 1.)])


def key():
    base = cv2.imread(os.path.join(V.DENT, "gemini", "27c_surgery_patient.jpg")); empty = cv2.imread(os.path.join(V.DENT, "gemini", "27d2_surgery_empty.jpg")); B1.clear_old_tv(base); B1.clear_old_tv(empty); m = np.zeros(base.shape[:2], np.uint8); cv2.circle(m, (316, 1486), 84, 255, -1); base[m > 0] = empty[m > 0]; im = V.zoom(base, 0, 640, 560)
    w = im[230:430, 700:900].reshape(-1, 3).mean(0); g = im[:330, 640:900].mean(1); im[:330, 905:] = g[:, None]                # the old tilted TV's corner: wall
    tv = np.full((608, 1080, 3), (238, 214, 172), np.uint8); im = F.V.s2_tv.on_plate(im, tv, hang=True); sheet = im.copy()
    h = head(); c, k, a = (710, 760), .485, 32; M = cv2.getRotationMatrix2D(c, a, k); M[:, 2] += np.float64((392, 938)) - c; q = h.astype(np.float32); al = q[..., 3:] / 255; r = cv2.warpAffine(q[..., :3] * al, M, (1080, 1920), flags=cv2.INTER_AREA); al = cv2.warpAffine(al, M, (1080, 1920), flags=cv2.INTER_AREA)[..., None]; im = np.clip(im * (1 - al) + r, 0, 255).astype(np.uint8)
    hs = cv2.cvtColor(sheet, cv2.COLOR_BGR2HSV); b = ((hs[..., 0] > 98) & (hs[..., 0] < 116) & (hs[..., 1] > 120)).astype(np.uint8); b[:800] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(b); b = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8); b = cv2.dilate(cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)), np.ones((11, 11), np.uint8)); im = np.where(b[..., None] > 0, sheet, im); return im


if __name__ == "__main__":
    cv2.imwrite(os.path.join(ORD, "39_client_chair_v2.png"), key())
