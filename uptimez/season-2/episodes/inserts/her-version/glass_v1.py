"""Her glass travels: her own painted forearm, hand and glass, cut off Tomas's drawings, carried from one place to the next about the elbow; the body and face behind come from his other drawings."""
import cv2, numpy as np
from functools import lru_cache
import sheets_v1 as S, tween_v1 as T
POLY = {"sip": [(700, 1048), (767, 1097), (752, 1138), (733, 1167), (700, 1183), (668, 1187), (667, 1201), (652, 1209), (647, 1237), (622, 1264), (634, 1277), (624, 1300), (621, 1336), (627, 1409), (646, 1425), (634, 1451), (598, 1475), (571, 1461), (558, 1432), (556, 1395), (567, 1300), (563, 1277), (574, 1264), (545, 1234), (565, 1227), (561, 1205), (584, 1173), (611, 1156), (639, 1161), (636, 1132), (647, 1098)],
 "chest": [(704, 1191), (789, 1202), (797, 1253), (785, 1295), (758, 1317), (760, 1330), (754, 1365), (741, 1398), (767, 1428), (760, 1440), (684, 1444), (670, 1464), (650, 1505), (624, 1528), (598, 1512), (589, 1495), (596, 1468), (634, 1427), (635, 1403), (652, 1386), (667, 1361), (675, 1325), (699, 1314), (727, 1311), (695, 1283), (684, 1253)],
 "lips": [(699, 1069), (783, 1102), (777, 1148), (759, 1184), (718, 1203), (718, 1217), (704, 1249), (689, 1272), (701, 1311), (694, 1321), (659, 1320), (656, 1363), (646, 1433), (656, 1457), (641, 1480), (613, 1496), (588, 1486), (575, 1463), (577, 1422), (601, 1340), (598, 1311), (611, 1291), (620, 1281), (613, 1241), (622, 1204), (644, 1190), (680, 1191), (668, 1165), (665, 1142), (680, 1093)],
 "table": [(685, 1357), (773, 1360), (784, 1430), (773, 1462), (738, 1479), (738, 1500), (754, 1506), (753, 1535), (738, 1567), (767, 1585), (729, 1597), (680, 1590), (714, 1571), (677, 1571), (653, 1561), (624, 1541), (599, 1520), (592, 1500), (608, 1452), (671, 1454), (677, 1481), (710, 1481), (715, 1473), (683, 1450), (672, 1419)],
 "up": [(543, 1075), (619, 1076), (637, 1145), (622, 1187), (598, 1204), (607, 1209), (616, 1250), (609, 1285), (631, 1309), (616, 1329), (634, 1378), (650, 1445), (660, 1455), (657, 1480), (628, 1496), (597, 1486), (578, 1442), (569, 1384), (561, 1334), (540, 1316), (534, 1273), (534, 1238), (543, 1210), (567, 1204), (537, 1174), (527, 1139)]}
ELB = {"sip": (595, 1448), "chest": (622, 1495), "lips": (612, 1465), "table": (615, 1505), "up": (622, 1465)}; GRIP = {"sip": (612, 1215), "chest": (705, 1355), "lips": (660, 1250), "table": (715, 1515), "up": (572, 1240)}
AT = {"l1": "chest", "l2": "lips", "l3": "lips", "l4": "chest", "l5": "table", "l6": "table", "l8": "up", **{"m%d" % i: "up" for i in (1, 2, 3, 4, 5, 7, 8)}, "o1": "sip", "o2": "up", "m3c": "chest", "m4c": "chest", "m5c": "chest"}
FILL = {"l1": ("l2", "l8"), "l4": ("l2", "l8"), "l2": ("l1", "l8", "l5"), "l3": ("l4", "l8", "l5"), "l5": ("l2", "l8", "l1"), "l6": ("l2", "l8", "l1"), "l8": ("l2", "l1", "l5"), **{"m%d" % i: ("l2", "l1", "l5") for i in (1, 2, 3, 4, 5, 7, 8)}, "o1": ("m7", "l2", "l5"), "o2": ("l2", "l1", "l5")}
def pm(p, grow=0, soft=.9):
    m = np.zeros((1920, 1080), np.uint8); cv2.fillPoly(m, [np.int32(p)], 255, cv2.LINE_AA)
    if grow: m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (grow, grow)))
    return cv2.GaussianBlur(m, (0, 0), soft).astype(np.float32)[..., None] / 255
@lru_cache(None)
def plate(n):
    """the drawing with her glass arm gone"""
    if n[-1] == "c": return plate(n[:-1])
    im = S.frame(n).astype(np.float32); left = pm(poly(n), 11, 1.5)
    if AT[n] == "lips": left = np.maximum(left, pm([(735, 1066), (878, 1066), (872, 1126), (800, 1140), (735, 1134)], 0, 5))        # the whole mouth from one drawing
    if AT[n] == "sip": left = np.maximum(left, pm([(725, 1078), (838, 1078), (832, 1150), (735, 1150)], 0, 5))
    im0 = im.copy(); done = np.zeros_like(left)
    for f in FILL[n]:
        w = left * (1 - done) * (1 - pm(poly(f), 11, 1.5)); im0 = im0 * (1 - w) + S.frame(f) * w; done = done + w
    return im0.clip(0, 255).astype(np.uint8)
@lru_cache(None)
def off(n):
    """how far this drawing's glass stands from the drawing its polygon was read off"""
    r = {"l3": "l2", "l4": "l1", "l6": "l5", "o2": "l8", **{"m%d" % i: "l8" for i in (1, 2, 3, 4, 5, 7, 8)}}.get(n)
    if not r: return (0, 0)
    p = np.array(POLY[AT[n]]); x0, y0 = p.min(0) - 50; x1, y1 = p.max(0) + 50
    def wine(q):
        i = S.frame(q)[y0:y1, x0:x1].astype(int); m = ((i[..., 2] > 75) & (i[..., 2] < 135) & (i[..., 1] < 25) & (i[..., 0] < 60) & (i[..., 2] - i[..., 0] > 45)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); k, L, st, c = cv2.connectedComponentsWithStats(m); return c[1 + st[1:, 4].argmax()]
    d = wine(n) - wine(r); return int(round(d[0])), int(round(d[1]))
def poly(n): return np.array(POLY[AT[n]]) + off(n)
def lowered(n):
    """the same face with her glass at the chest: the arm is l1's own"""
    p, m = plate(n).astype(np.float32), pm(poly("l1")); return (p * (1 - m) + S.frame("l1") * m).clip(0, 255).astype(np.uint8)
S.VIRT.update({n + "c": (lambda n=n: lowered(n)) for n in ("m3", "m4", "m5")})
def moves(a, b): return a in AT and b in AT and AT[a] != AT[b]
VARM = [(296, 1300), (353, 1312), (363, 1320), (426, 1337), (431, 1365), (389, 1380), (364, 1408), (336, 1426), (298, 1431), (273, 1435), (172, 1501), (153, 1508), (123, 1503), (100, 1483), (93, 1459), (121, 1412), (179, 1375), (235, 1339), (246, 1330), (264, 1306)]
def vlift(deg):
    """Mr. Vale's own forearm with the remote (o2), deg below where it points; his coat under it from m7"""
    if abs(deg) < .5: return S.frame("o2")
    a = S.frame("o2"); i = a.astype(int); teal = cv2.dilate(((i[..., 0] - i[..., 2] > 40) & (i[..., 1] - i[..., 2] > 40)).astype(np.uint8), np.ones((3, 3), np.uint8)); m = pm(VARM, 3) * cv2.GaussianBlur((1 - teal).astype(np.float32), (0, 0), .7)[..., None]; h = pm(VARM, 9, 1.5); b = a * (1 - h) + S.frame("m7") * h; A = cv2.getRotationMatrix2D((125, 1462), -deg, 1.); w = cv2.warpAffine(a, A, (1080, 1920), flags=cv2.INTER_CUBIC).astype(np.float32); q = cv2.warpAffine(m, A, (1080, 1920))[..., None]; return (b * (1 - q) + w * q).clip(0, 255).astype(np.uint8)
TURN = ("m4", "m4c")                                                                             # a turned head is not bent half way: only near its two ends
def lay(im, n, e, g):
    """the arm of drawing n laid on im with the elbow at e and the grip at g"""
    src = AT[n]; e, g = np.float32(e), np.float32(g); y, x = np.mgrid[1000:1620, 440:880].astype(np.float32); u = g - e
    s = np.clip(((x - e[0]) * u[0] + (y - e[1]) * u[1]) / (u @ u), 0, 1); s = s * s * (3 - 2 * s); s = np.where(np.hypot(x - g[0], y - g[1]) < 60, np.maximum(s, .9), s); s = cv2.GaussianBlur(np.maximum(s, ((y < g[1] + 20) & (np.abs(x - g[0]) < 130) | (y < g[1] + 110) & (np.abs(x - g[0] - 40) < 80)).astype(np.float32)), (0, 0), 6); de, dg = np.float32(ELB[src]) - e, np.float32(GRIP[src]) + off(n) - g
    mx, my = (x + de[0] * (1 - s) + dg[0] * s).astype(np.float32), (y + de[1] * (1 - s) + dg[1] * s).astype(np.float32); w = cv2.remap(S.frame(n), mx, my, cv2.INTER_CUBIC).astype(np.float32); m = cv2.remap(pm(poly(n))[..., 0], mx, my, cv2.INTER_LINEAR)[..., None]; im = im.astype(np.float32); r = im[1000:1620, 440:880]; r[:] = r * (1 - m) + w * m; return im.clip(0, 255).astype(np.uint8)
def carry(a, b, t):
    A, B = AT[a], AT[b]; q = .55 if "table" in (A, B) else .75 if "up" in (A, B) else 1.; t = t * q if t < .5 else 1 - (1 - t) * q; n = a if t < .5 else b; lerp = lambda p, q: np.float32(p) * (1 - t) + np.float32(q) * t; G = lambda n: np.float32(GRIP[AT[n]]) + off(n)
    return lay(T.tween(a, b, t, plate), n, lerp(ELB[A], ELB[B]), lerp(G(a), G(b)))
def toast(n, u):
    """u: 0 as painted, 1 the glass held out and up, to him"""
    return S.frame(n) if abs(u) < .02 else lay(plate(n), n, np.float32(ELB[AT[n]]), np.float32(GRIP[AT[n]]) + off(n) + np.float32((-2, -56)) * u)
def turn(a, b, t): return T.tween(a, b, t * .4 if t < .5 else 1 - (1 - t) * .4)
if __name__ == "__main__":
    print({n: off(n) for n in AT}); r = [np.hstack([cv2.resize(S.frame(n)[740:1640], (430, 358), interpolation=3) for n in ("m1", "m2", "m3c", "m4c", "m5c", "m8")])]
    r.append(np.hstack([cv2.resize(p[740:1640], (430, 358), interpolation=3) for p in [carry("m2", "m3c", t) for t in (.2, .45, .7)] + [carry("m5c", "m7", t) for t in (.2, .55, .8)]])); cv2.imwrite("/tmp/cv/bt.jpg", np.vstack(r))
