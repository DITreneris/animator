"""New cameras for E09 (2 Jan 11:07, Tomas: from 0:24 it lacks pace; low, high, dutch angles). fig() lays a whole drawing with a camera's foreshortening: top, bot = how wide his top and his bottom are. Stills: python3 angles.py -> st/ang_*.png"""
import where as WH
import sys; sys.path.insert(0, WH.E); sys.argv = ["x"]
import film as F, stills6 as T, stills4 as S, don_sheet as D, donclip as DC, key as Q, say as Y, client_still, tv_asset as TV, cv2, cairo, numpy as np
from functools import lru_cache
W, H = 1080, 1920
def lay(o, q, P):
    a = q[..., 3:].astype(np.float32) / 255; w = cv2.warpPerspective(np.dstack([q[..., :3] * a, a]), P, (W, H), flags=cv2.INTER_AREA if abs(np.linalg.det(P[:2, :2])) < .6 else cv2.INTER_CUBIC); al = np.clip(w[..., 3:], 0, 1); return np.uint8(np.clip(o * (1 - al) + w[..., :3], 0, 255))
def quad(q, cx, yb, h, top, bot, rot=0., ax=None):
    y0, y1, x0, x1 = T.box(q); k = h / float(y1 - y0); ax = (x0 + x1) / 2. if ax is None else ax; r = np.radians(rot); R = np.float64([[np.cos(r), -np.sin(r)], [np.sin(r), np.cos(r)]]); d = [R @ np.float64(((x - ax) * k * s, y)) + (cx, yb) for x, y, s in ((x0, -h, top), (x1, -h, top), (x1, 0, bot), (x0, 0, bot))]; return cv2.getPerspectiveTransform(np.float32([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), np.float32(d))
def fig(o, q, cx, yb, h, top=1., bot=1., rot=0., ax=None): return lay(o, q, quad(q, cx, yb, h, top, bot, rot, ax))
def turn(o, a, z=None, c=(540, 860)):
    """a dutch angle: the whole picture leans; z big enough that no edge shows"""
    r = abs(np.radians(a)); z = z or 1.02 * (np.cos(r) + np.sin(r) * .62); return cv2.warpAffine(o, cv2.getRotationMatrix2D(c, a, z), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def shade(o, cx, y, w, h, a=.28): return S.shadow(o, T.I, cx, y, w, h, a)
@lru_cache(None)
def below(x0=40, x1=1080, y0=330, y1=1915, pinch=150, wall=True):
    """the hall from the floor: the walls run together upward"""
    r = Q.hall().copy()
    if wall: n = 515; r[650:, 560 - n:560] = r[650:, 561:561 + n][:, ::-1]; r[650:, :560 - n] = r[650:, 560 - n:561 - n]; z = np.zeros((H, W), np.uint8); z[1465:, 548:574] = 255; r = cv2.inpaint(r, z, 5, cv2.INPAINT_TELEA)          # the camera looks past the window: wall only
    P = cv2.getPerspectiveTransform(np.float32([(x0, y0), (x1, y0), (x1 - pinch, y1), (x0 + pinch, y1)]), np.float32([(0, 0), (W, 0), (W, H), (0, H)])); return cv2.warpPerspective(r, P, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
@lru_cache(None)
def above(wall=250):
    """the hall from under its ceiling: nearly all floor, the boards run together downward, a strip of wall far up"""
    r = Q.hall(); col = np.median(r[1700:1800, 700:900].reshape(-1, 3), 0); yy = np.linspace(1.05, .93, H)[:, None, None]; o = np.uint8(np.clip(np.ones((H, W, 3)) * col * yy, 0, 255)); ln = tuple(int(v * .78) for v in col)
    for x in range(-900, 2300, 330): cv2.line(o, (x, wall), (int(540 + (x - 540) * .46), H), ln, 4, cv2.LINE_AA)
    o[:wall] = np.median(r[1300:1400, 700:900].reshape(-1, 3), 0); cv2.rectangle(o, (-10, wall - 34), (W + 10, wall), tuple(int(v) for v in np.median(r[1442:1462, 700:900].reshape(-1, 3), 0)), -1); cv2.line(o, (0, wall), (W, wall), (26, 30, 40), 8); cv2.line(o, (0, wall - 36), (W, wall - 36), (26, 30, 40), 5); b = np.median(r[1530:1590, 60:200].reshape(-1, 3), 0); cv2.fillPoly(o, [np.int32([(-20, wall - 120), (470, wall - 120), (440, wall + 90), (-20, wall + 90)])], tuple(int(v) for v in b)); cv2.polylines(o, [np.int32([(-20, wall - 120), (470, wall - 120), (440, wall + 90), (-20, wall + 90)])], True, (26, 30, 40), 8, cv2.LINE_AA); return o
@lru_cache(None)
def heap():
    h = S.heap(540, 900, 260, 126); return np.dstack([np.uint8(np.clip(h[..., :3] / np.maximum(h[..., 3:] / 255., 1e-3), 0, 255)), h[..., 3:]])
@lru_cache(None)
def sad(let): q = D.cut(4); sk = tuple(int(v) for v in np.median(q[330:338, 290:310, :3].reshape(-1, 3), 0)); return F.lips(q, (286, 312), 46, let, (34, 20), sk, 18) if let else q
def k6a():
    """HIGH: he is small, the floor is big"""
    o = above(); o = shade(o, 640, 1120, 210, 40); o = shade(o, 300, 1130, 150, 26); o = fig(o, heap(), 300, 1150, 130); return fig(o, D.cut(3), 640, 1130, 640, 1.12, .80, 0)
def k7a():
    """HIGH, near: what Father sees. Who did this?"""
    o = above(150); o = shade(o, 600, 1500, 330, 60); o = fig(o, heap(), 210, 1500, 200); o = fig(o, sad(("O", .8)), 600, 1560, 1130, 1.18, .74); return o
def k7b(a=33, b=58, d=("front", 1.), say=False):
    """LOW: what Don sees from his knees; they lean over him"""
    o = below(); yb = 1420
    for x, w in ((170, 200), (540, 210), (910, 200)): o = shade(o, x, yb, w, 16)
    o = fig(o, T.smoked_turn(a, -1), 185, yb - 30, 1130, .80, 1.16, 2.5); o = fig(o, T.smoked_turn(b, 1), 895, yb - 30, 1130, .80, 1.16, -2.5); o = fig(o, F.dadn(*d), 540, yb + 10, 1000, .84, 1.16); return fig(o, heap(), 540, yb + 190, 330, .9, 1.25)
def k7c():
    """EXTREME CLOSE, dutch: only his eyes, they go to the ceiling"""
    c, o = T.room(3.0, 560, 1120, 540, 760); q = T.dadq("up"); k = 2.35; return turn(fig(o, q, 540, 2900, (T.box(q)[1] - T.box(q)[0]) * k), -6, 1.1)
def k8a():
    """HIGH, close: he looks up at his father"""
    o = above(0); return fig(o, D.cut(4), 560, 2130, 1900, 1.16, .72)
def k8b(n="soft"):
    """LOW, close: Father over us, the ceiling behind him"""
    o = below(330, 1060, 0, 900, 110, False); q = T.dadq(n); return fig(o, q, 540, 2000, 1560, .86, 1.20, 3)
def k9a():
    """DUTCH, insert: a hand, a ring, money"""
    return turn(F.near(F.s9a(.9), 1.62, 540, 1180), 9, 1.25, (540, 1000))
def k9b():
    """LOW from the floor: the new one lands right in front of us"""
    o = below(); yb = 1480; b = Q.border(Q.clean(Q.smiling())); g = T.gw(1, -1, False); o = shade(o, 130, 1390, 170, 14); o = shade(o, 950, 1390, 170, 14); o = fig(o, g, 150, 1390, 1020, .80, 1.14, 2); o = fig(o, T.gw(1, 1, False), 930, 1390, 1020, .80, 1.14, -2); o = shade(o, 540, yb + 10, 300, 20, .35); base = Q.cairo_base(W, H, 540, 1362); bb = T.box(base); o = fig(o, base, 540, yb + 46, (bb[1] - bb[0]) * 560 / (bb[3] - bb[2]), .9, 1.2); return fig(o, b, 540, yb, 1230, .78, 1.20)
def k3a2():
    """LOW: the TV from the floor. The quiet one."""
    p = F.dadtv("v_E", .9, .10, 3., 0.); r = TV.on_hall(p); P = cv2.getPerspectiveTransform(np.float32([(150, 20), (1000, 20), (910, 960), (240, 960)]), np.float32([(0, 120), (W, 120), (W, 1300), (0, 1300)])); o = cv2.warpPerspective(r, P, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return turn(o, 5, 1.1)
def k4b(): return turn(T.s4b(), -11)
def k10g(): return turn(F.pair(1, ("O", .8)), 6, 1.14)

# ---- in motion (2 Jan 11:36); every shot's name is its name in film.SH
import motion as M, move7 as M7
ease, near = F.ease, F.near
def m_3q(t):
    """he opens his eyes, leans to us: the sentence"""
    r = "v_13.5" if t < .09 else "v_6.5"; k = F.key("5_dad", "3q", t, r, lean=ease(t, (.02, .03), (.42, .14)), ang=ease(t, (.02, 0), (.42, 3.2)), nod=ease(t, (.60, 0), (.80, 34), (1.05, 0))); p = F.dadtv(*k); q = TV.on_hall(p); P = cv2.getPerspectiveTransform(np.float32([(150, 20), (1000, 20), (910, 960), (240, 960)]), np.float32([(0, 120), (W, 120), (W, 1300), (0, 1300)])); o = turn(cv2.warpPerspective(q, P, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), 5, 1.1); o = near(o, ease(t, (.0, 1.), (1.5, 1.07)), 520, 640); return F.fade(o, Y.say(o, "The quiet one.", (262, 436), 290, 468, 38, 320), "5_dad", "3q", t) if F.spoken("5_dad", "3q", t) else o
def m_6a(t):
    o = above(); o = shade(o, 640, 1120, 210, 40); o = shade(o, 300, 1130, 150, 26); o = fig(o, heap(), 300, 1150, 130); o = fig(o, D.cut(3), 640, 1130, 640, 1.12, .80, ease(t, (.15, 4.), (.62, -5.))); return near(o, ease(t, (0, 1.), (1.1, 1.14)), 520, 960)
def m_7a(t):
    m = F.mouth_at("6_don", "7a", t); o = above(150); o = shade(o, 600, 1500, 330, 60); o = fig(o, heap(), 210, 1500, 200); o = fig(o, sad((m[0], round(m[1] * 8) / 8) if m else None), 600, 1560, 1130, 1.18, .74, ease(t, (0, -11.), (.34, 0.))); return F.fade(o, Y.say(o, "Who did this?", (262, 318), 128, 158, 32, 150), "6_don", "7a", t) if F.spoken("6_don", "7a", t) else o
@lru_cache(None)
def back7():
    o = below()
    for x, w in ((170, 200), (540, 210), (910, 200)): o = shade(o, x, 1420, w, 16)
    return o
def m_7f(t):
    """from his knees: three of them over the ash. A fan. Silence; both guards slowly turn to Father"""
    a = int(round(np.clip(21 + (t - 1.25) * 24, 21, 41))); b = int(round(np.clip(45 + (t - 1.45) * 24, 45, 66))); m = F.mouth_at("7_dad", "7f", t); d = ("f_" + {"O": "C"}.get(m[0], m[0]), round(m[1] * 12) / 12) if m else ("t_lev" if t > 2.25 else "front", 1.); o = back7().copy()
    o = lay(o, T.smoked_turn(a, -1), quad(T.smoked(-1), 185, 1390, 1130, .80, 1.16, 2.5)); o = lay(o, T.smoked_turn(b, 1), quad(T.smoked(1), 895, 1390, 1130, .80, 1.16, -2.5)); o = T.over(o, T.surf(lambda x: (M7.smoke(x, 210, 290, t, 130), M7.smoke(x, 850, 290, t + .9, 130)))); o = lay(o, F.dadn(*d), quad(F.dadn("front", 1.), 540, 1430, 1000, .84, 1.16, ease(t, (0, -3.), (.30, 0.)))); o = fig(o, heap(), 540, 1610, 330, .9, 1.25); o = near(o, ease(t, (.95, 1.), (2.5, 1.10)), 540, 690); return F.fade(o, Y.say(o, "A fan.", (272, 372), 272, 392, 38, 200), "7_dad", "7f", t) if F.spoken("7_dad", "7f", t, .25) else o
def m_7c(t):
    n = "t_lev"
    for a, k in ((.16, "t_left"), (.48, "t_up5"), (.53, "up")):
        if t >= a: n = k
    c, o = T.room(3.0, 560, 1120, 540, 760); q0 = T.dadq("front"); y = T.box(q0); return turn(lay(o, T.dadq(n), quad(q0, 540, 2900, (y[1] - y[0]) * 2.35, 1, 1)), -6, 1.1 + .05 * ez_(t / .85))
ez_ = F.ez
def m_8a(t): o = above(0); q = D.cut(4); return near(lay(o, q, quad(q, 560, 2130, 1900, 1.16, .72, ease(t, (.0, -2.), (.45, 1.5)))), ease(t, (0, 1.), (.7, 1.07)), 560, 900)
def m_8b(t):
    n = "down"
    for a, k in ((.34, "d_mid"), (.42, "d_shut"), (.58, "d_mid"), (.66, "soft")):
        if t >= a: n = k
    u = ease(t, (.24, 0), (.84, 1)); q0 = T.dadq("down"); return near(lay(below(330, 1060, 0, 900, 110, False), T.dadq(n), quad(q0, 540, 2000 + 70 * u, 1560, .86 + .05 * u, 1.20, -2 + 7 * u)), 1 + .10 * u, 540, 900)
def m_9a(t): return turn(near(F.s9a(min(t + .16, .95)), 1.55 + .07 * ez_((t - .20) / .08), 540, 1180), 9, 1.25, (540, 1000))
def over4(a, b):
    """two see-through pictures, b on a"""
    fa, fb = a[..., 3:] / 255., b[..., 3:] / 255.; o = fb + fa * (1 - fb); return np.uint8(np.clip(np.dstack([(b[..., :3] * fb + a[..., :3] * fa * (1 - fb)) / np.maximum(o, 1e-3), o * 255]), 0, 255))
def put4(q, x, y, k):
    a = q[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([q[..., :3] * a, a]), np.float32([[k, 0, x], [0, k, y]]), (1400, H), flags=cv2.INTER_AREA); return np.uint8(np.clip(np.dstack([w[..., :3] / np.maximum(w[..., 3:], 1e-3), w[..., 3:] * 255]), 0, 255))
@lru_cache(None)
def bring(dy):
    """carry_v1's two guards set the new cardboard down, as in 9b of draft 2, see-through"""
    b, h = T.carriers(); k = .955; x, y = 700 - 657 * k, 1352 - T.box(b)[1] * k; kd = .76 * 1.10; X = 712; f = 1362 - dy; o = put4(b, x, y, k); o = over4(o, put4(Q.cairo_base(W, H, 540, 1362), X - 540, -dy, 1)); o = over4(o, put4(Q.border(Q.clean(Q.smiling())), X - 368 * kd, f - 1060 * kd, kd)); return over4(o, put4(h, x, y, k))
def m_9b(t):
    """from the floor: it comes down right in front of us"""
    dy = int(round(96 * (1 - min(t / .25, 1) ** 2))); q0 = bring(0); j = 9 * np.exp(-14 * (t - .25)) * np.cos(70 * (t - .25)) if t >= .25 else 0; o = below().copy()
    for x in (160, 930): o = shade(o, x, 1420, 170, 14)
    o = shade(o, 540, 1440, 260, 18, .2 + .15 * min(t / .25, 1)); o = lay(o, bring(dy), quad(q0, 540, 1440, 1190, .80, 1.10)); return cv2.warpAffine(o, np.float32([[1, 0, 0], [0, 1, j]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
def m_10g(t):
    m = F.mouth_at("10_guard", "10g", t); o = turn(F.pair(int(np.clip(16 - t * 24 * 1.5, 1, 16)), (m[0], round(m[1] * 8) / 8) if m and t > .40 else None), 6, 1.08); return F.fade(o, M.bubble(o, "Which one did we burn?", (165, 400, 95), (208, 534), 330, below=True, chin=(205, 572), pin=(70, 600, 340, 690)), "10_guard", "10g", t) if F.spoken("10_guard", "10g", t) else o
if __name__ == "__main__":
    for n in "3a2 4b 6a 7a 7b 7c 8a 8b 9a 9b 10g".split(): cv2.imwrite((WH.E + "st/ang_%s.png") % n, globals()["k" + n]())
