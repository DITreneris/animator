"""Toothgate cover A2 (Tomas, 27 Dec 13:09 audit, 13:10-13:11 his word): A with the headline "WHOSE TOOTH?", a deep blue wall, the whole hand with the bagel and the tooth a quarter bigger TOGETHER (the tooth is his, so it keeps its proportion: no absurd tooth), the gap in his teeth plainer.
    RW=/tmp/rw E02_CUT=... KOKORO_DIR=... python3 cover_toothgate_v2.py -> covers/cover_toothgate_A_v2.png + checks, /tmp/Toothgate_virselis_A2.png"""
import os, cv2, numpy as np
import cover_toothgate_v1 as V
C, T, W, HH, OUT, O = V.C, V.T, V.W, V.HH, V.OUT, V.O
ARM = [(0, 600), (262, 600), (270, 690), (283, 742), (296, 768), (312, 800), (312, 850), (290, 900), (257, 916), (238, 941), (223, 971), (214, 1002), (212, 1030), (232, 1044), (243, 1100), (238, 1240), (0, 1240)]; K = 1.25; ANCHOR = (225, 700); MOVE = (30, 16)


def a2(col=(165, 88, 22)):
    g = V.client(); p = g[..., :3].copy(); cv2.fillPoly(p, [np.int32([(417, 689), (457, 692), (458, 719), (451, 728), (425, 728), (418, 718)])], V.BT.INK, cv2.LINE_AA); g = np.dstack([p, g[..., 3]])
    m = np.zeros((HH, W), np.uint8); cv2.fillPoly(m, [np.int32(ARM)], 255); arm = g.copy(); arm[..., 3] = np.minimum(g[..., 3], m); body = g.copy(); body[..., 3] = np.minimum(g[..., 3], 255 - m)
    cut = np.zeros((HH, W), np.uint8); cv2.fillPoly(cut, [np.int32([(150, 925), (262, 925), (262, 1250), (150, 1250)])], 255); body[..., 3][cut > 0] = 0                                  # his upper arm goes on behind the raised hand
    q = body[..., :3].copy(); a = body[..., 3].copy(); green = [int(v) for v in np.median(g[1000:1030, 268:278, :3].reshape(-1, 3), 0)]; edge = [(275, 921), (256, 942), (238, 970), (224, 1004), (212, 1050), (200, 1110), (190, 1250)]; u = np.zeros((HH, W), np.uint8); cv2.fillPoly(u, [np.int32(edge + [(264, 1250), (264, 926)])], 255, cv2.LINE_AA); cv2.polylines(u, [np.int32(edge)], False, 255, 11, cv2.LINE_AA); t = (u.astype(np.float32) / 255 * (cut > 0))[..., None]; lay = np.full_like(q, 0); lay[:] = green; cv2.polylines(lay, [np.int32(edge)], False, V.BT.INK, 11, cv2.LINE_AA); q = (q * (1 - t) + lay * t).astype(np.uint8); body = np.dstack([q, np.maximum(a, (t[..., 0] * 255).astype(np.uint8))])
    z, x, y = 1.38, 14, 276; B = O.at(1.34, 48, 288); A = O.at(z * K, x + z * (ANCHOR[0] + MOVE[0] - K * ANCHOR[0]), y + z * (ANCHOR[1] + MOVE[1] - K * ANCHOR[1]))
    cv2.fillPoly(body, [np.int32([(265, 1070), (265, 1107), (256, 1122), (249, 1136)])], V.BT.INK + (255,), cv2.LINE_AA); im = O.over(C.wall(col, dark=.16), body, B); skin = tuple(int(v) for v in im[1320, 550]); L = lambda q, c, w: cv2.polylines(im, [np.int32(q)], False, c, w, cv2.LINE_AA)
    L([(521, 1333), (530, 1343), (540, 1351)], skin, 11); L([(478, 1322), (494, 1334), (510, 1345), (526, 1355), (543, 1365), (560, 1376)], V.BT.INK, 14)                                     # one line from cheek to chin
    im = O.over(im, arm, A); L([(332, 1722), (339, 1775), (348, 1832)], V.BT.INK, 11); L([(371, 1856), (380, 1890), (388, 1925)], V.BT.INK, 13); return T(T(im, "WHOSE", size=205, y=400), "TOOTH?", size=205, y=590)


if __name__ == "__main__":
    im = a2(); cv2.imwrite(os.path.join(OUT, "cover_toothgate_A_v2.png"), im); C.HC.checks("toothgate_A_v2", im); old = cv2.imread(os.path.join(OUT, "cover_toothgate_A_v1.png")); o = np.full((1080, 1700, 3), 255, np.uint8)
    for i, (n, q) in enumerate((("A", old), ("A2", im))):
        o[20:980, 20 + i * 560:560 + i * 560] = cv2.resize(q, (540, 960), interpolation=cv2.INTER_AREA); o[20 + i * 460:446 + i * 460, 1180:1420] = cv2.resize(cv2.resize(q, (120, 213), interpolation=cv2.INTER_AREA), (240, 426), interpolation=cv2.INTER_NEAREST); o[20 + i * 460:233 + i * 460, 1450:1570] = cv2.resize(q, (120, 213), interpolation=cv2.INTER_AREA); cv2.putText(o, n, (20 + i * 560, 1045), 0, 1.8, (0, 0, 0), 5); cv2.putText(o, n, (1590, 60 + i * 460), 0, 1.2, (0, 0, 0), 3)
    cv2.imwrite("/tmp/Toothgate_virselis_A2.png", o)
