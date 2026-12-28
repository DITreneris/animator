"""Father and his coffee: the painted hands of library C, cells 1 (cup and saucer) and 2 (he sips), on his rig (Tomas 28 Dec 15:23: "let the old man come with a cup, we have that picture").
  cup_dad(x, feet, s, pose, ...)(k): pose "hold" | "sip"; tilt: the cup hand turned about the elbow; reach: moved toward her; full: coffee in the cup"""
import os, sys, cv2, numpy as np, math, cairo
import spoon_board_v1 as V; M = V.M; EN = M.EN; Q = 4; _C = {}
CELL = {"hold": 2, "sip": 315}
POLY = {"hold": [(150, 181), (192, 181), (197, 184), (210, 176), (235, 176), (256, 187), (269, 215), (268, 238), (257, 256), (246, 260), (234, 256), (224, 252), (213, 246), (208, 229), (201, 221), (199, 210), (190, 211), (186, 220), (165, 222), (152, 212)],
        "sip": [(131, 133), (177, 133), (182, 139), (195, 132), (210, 128), (236, 134), (251, 160), (254, 178), (250, 200), (240, 215), (228, 219), (214, 214), (204, 212), (198, 200), (189, 178), (188, 163), (180, 164), (173, 173), (160, 177), (142, 175), (133, 162)],
        "saucer": [(83, 262), (92, 248), (105, 242), (134, 246), (139, 252), (165, 251), (200, 254), (200, 264), (167, 281), (150, 301), (118, 307), (92, 303), (84, 298), (81, 280)]}
WRIST = {"hold": (243, 246), "sip": (231, 206)}
ELBOW = {"hold": (262, 284), "sip": (262, 262)}


def cut(name):
    if name not in _C:
        x = CELL.get(name, 2); a = cv2.imread(os.path.join(M.GA.PIC, "father_gemini/library_v1/father_library_C_personal.png"))[2:315, x:x + 311]; u = cv2.resize(a, None, fx=Q, fy=Q, interpolation=cv2.INTER_CUBIC); b = cv2.GaussianBlur(u, (0, 0), 1.6); u = cv2.addWeighted(u, 1.0, b, 0, 0); s = cv2.addWeighted(b, 1.45, cv2.GaussianBlur(b, (0, 0), 2.2), -.45, 0)
        t = b.astype(int); skin = cv2.GaussianBlur(((t[..., 2] > 200) & (t[..., 2] - t[..., 0] > 40) & (t[..., 1] > 130)).astype(np.float32), (0, 0), 2)[..., None]; r = np.array(EN.DC.SKIN_F[::-1]) * 255 / np.median(t[skin[..., 0] > .95], 0); s = (s * (1 - skin + skin * r)).clip(0, 255)
        m = np.zeros(u.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(POLY[name]) * Q], 255, cv2.LINE_AA); bg = np.median(a[4:40, 4:40].reshape(-1, 3), 0); near = (np.abs(b.astype(int) - bg).max(2) < 16).astype(np.uint8); f = np.pad(near | (m < 8), 1, constant_values=1).astype(np.uint8); ff = f.copy(); cv2.floodFill(ff, None, (0, 0), 2, flags=4); out = cv2.dilate((ff[1:-1, 1:-1] == 2).astype(np.uint8), np.ones((3, 3), np.uint8)); al = np.minimum(m, cv2.GaussianBlur((1 - out) * 255, (3, 3), 0)); g = al[..., None] / 255.
        _C[name] = np.ascontiguousarray(np.dstack([s * g, al]).clip(0, 255).astype(np.uint8))
    return _C[name]


def cup_dad(x, feet, s, pose="hold", tilt=0.0, reach=(0, 0), full=True, look=(-1.0, 0.0), lean=0.0, lips=None, out=None, lid=10.3):
    """out: a list that receives where the cup's rim is, on the set"""
    def f(k):
        c = k.c; q = 3 * s / 4.47; keep, EN.DC.RING_ON[0] = EN.DC.RING_ON[0], False; ol, EN.DC.FATHER_LID[0] = EN.DC.FATHER_LID[0], lid; c.save(); c.translate(x, feet); c.rotate(math.radians(lean)); c.translate(-x, -feet)
        try:
            with M.GA.armless(): hx, hy = EN.DC.father(k, x, feet, s, look=look)["head"]
            if lips is not None: import iwry_mouths as IM; c.save(); c.translate(hx, hy + 16.4 * s / EN.DAD["s"]); z = .37 * s / EN.DAD["s"]; c.scale(z, z); IM.mouth(k, 0, 0, lips, EN.DC.SKIN_F, erase=(23, 11)); c.restore()
            def lay(name, turn=0.0, dx=0, dy=0, about=(0, 0)):
                a = cut(name); c.save(); c.translate(hx - 152 * q + dx, hy - 95 * q + dy); c.scale(q, q); c.translate(*about); c.rotate(math.radians(turn)); c.translate(-about[0], -about[1]); r = c.get_matrix(); c.scale(1 / Q, 1 / Q); c.set_source_surface(cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore(); return r
            c.set_line_cap(1); c.set_line_join(1); P_ = lambda px, py: (hx + (px - 152) * q, hy + (py - 95) * q)
            for w, col in ((33, V.INK), (26, EN.DC.VELVET)): c.set_line_width(w * s); c.set_source_rgb(*col); c.move_to(hx - 40 * s, hy + 57 * s); c.line_to(*P_(53, 272)); c.line_to(*P_(90, 279)); c.stroke()
            lay("saucer")
            e, wr = ELBOW[pose], WRIST[pose]; tt = math.radians(tilt); E_ = P_(*e); E_ = (E_[0] + reach[0], E_[1] + reach[1]); d = ((wr[0] - e[0]) * q, (wr[1] - e[1]) * q); W_ = (E_[0] + d[0] * math.cos(tt) - d[1] * math.sin(tt), E_[1] + d[0] * math.sin(tt) + d[1] * math.cos(tt))
            for w, col in ((33, V.INK), (26, EN.DC.VELVET)): c.set_line_width(w * s); c.set_source_rgb(*col); c.move_to(hx + 40 * s, hy + 57 * s); c.line_to(*E_); c.line_to(*W_); c.stroke()
            r = lay(pose, tilt, *reach, about=ELBOW[pose])
            if pose == "hold" and not full: c.save(); c.set_matrix(r); c.translate(171, 188); c.scale(17, 3.2); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.90, .89, .87); c.fill()
            if out is not None: p = r.transform_point(158, 188); i = cairo.Matrix(*c.get_matrix()); c.save(); c.translate(x, feet); c.rotate(-math.radians(lean)); c.translate(-x, -feet); i = cairo.Matrix(*c.get_matrix()); c.restore(); i.invert(); out[:] = i.transform_point(*p)
        finally: EN.DC.RING_ON[0] = keep; EN.DC.FATHER_LID[0] = ol; c.restore()
    return f
