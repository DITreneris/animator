"""10b: Dad's hand (Tomas's picture, 12:17) straightens the real Don's curl, while Don looks into his phone. Same framing and gesture as 1b."""
import where as WH
import sys; sys.path.insert(0, WH.E); import don_curl as C, don_sheet as D, stills4 as S, key as Q, cv2, numpy as np
W, H = 1080, 1920
def hand():
    o = D.SRC; D.SRC = WH.E + "sheets/dad_hand_palm_not_used.jpg"; D.sheet.cache_clear(); q = D.sheet().copy(); D.SRC = o; D.sheet.cache_clear(); k, l, s, _ = cv2.connectedComponentsWithStats(np.uint8(q[..., 3] > 40)); q[..., 3] *= cv2.dilate(np.uint8(l == 1 + s[1:, 4].argmax()), np.ones((3, 3), np.uint8))
    f = q[..., :3].astype(np.float32); sk = np.clip((f.min(2) - 120) / 40., 0, 1)[..., None]; d = np.median(f[420:520, 600:680].reshape(-1, 3), 0); q[..., :3] = np.uint8(np.clip(f * (1 - sk) + f * (np.float32((168, 194, 236)) / d) * sk, 0, 255)); return q          # his own skin, not Don's
def close(m=1.06, deg=0, dx=0, dy=0):
    z = 4.4; kd = 790 / 1078.; k = kd * z; X = 592; r = D.raw(1); cx, cy = 247, 58; hx, hy = X - 258 * kd, 1768 - 1078 * kd; c = S.Cam(z, hx + cx * kd, hy + cy * kd, 486, 690)
    o = c.room(Q.hall()); f = cv2.GaussianBlur(o, (0, 0), 3).astype(np.float32); o = np.uint8(np.clip(o + 1.2 * (o - f), 0, 255)); I = S.Cam(1, 0, 0, 0, 0); o = I.put(o, C.big(r[:600], k), 520 - cx * k, 690 - cy * k, 1)
    s = .765 * m; M = cv2.getRotationMatrix2D((201, 577), deg, s); M[:, 2] += (520 + dx - 201, 690 + dy - 577); q = hand(); a = q[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([q[..., :3] * a, a]), np.float32(M), (W, H), flags=cv2.INTER_AREA); return np.uint8(np.clip(o * (1 - w[..., 3:]) + w[..., :3], 0, 255))
if __name__ == "__main__":
    g = np.full((H, 24, 3), 255, np.uint8); cv2.imwrite((WH.E + "E09_tas_pats_judesys.png"), cv2.resize(np.hstack([C.close(), g, C.ash(), g, close()]), None, fx=.6, fy=.6, interpolation=cv2.INTER_AREA))
