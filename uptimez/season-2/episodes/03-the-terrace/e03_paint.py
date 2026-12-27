"""E03 v3: the cast as Tomas painted it (set_gemini/1_pour/A, 25 Dec), cut out and laid on our own terrace; Sofia from her painted turnaround.
Everything about people is in A units: the pixels of A at 1080x1920. A was painted on our camera (431, 388, 3.3), so our set lies under it 1:1.
Rule (Tomas, 25 Dec): a work frame has real anatomy before Gemini sees it. Arms are one soft limb; hands are his painted pixels or approved cuts."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cairo, cv2, numpy as np
import e03_board_v2 as B, e03_cast as K, e03_terrace_evening as E, kit, pt_room as R, speech, speech_gate
G = os.path.join(HERE, "set_gemini", "1_pour"); CANON = "/home/claude/ag/canon/the-blueprint/rough_work/pic_hands/"; NS = 1449 / 1080; CAM0 = (431, 388, 3.3); INK = E.INK
SKIN, DRESS, GREEN, CORD, SHIRT, CHAR = (.937, .690, .518), (.910, .820, .545), (.427, .478, .267), (.459, .286, .161), (.973, .965, .945), (.227, .247, .306)
SK_C, SK_S = (.918, .690, .522), (.882, .663, .518); C_ = {}
rgb = lambda A, x, y: tuple(float(v) / 255 for v in np.median(A[int(y * NS) - 3:int(y * NS) + 4, int(x * NS) - 3:int(x * NS) + 4].reshape(-1, 3), 0)[::-1])


def surf(a):
    """BGR + alpha (float) -> cairo surface"""
    al = a[..., 3:] / 255.; q = np.dstack([(a[..., :3] * al).astype(np.uint8), a[..., 3].astype(np.uint8)]); q = np.ascontiguousarray(q)
    return cairo.ImageSurface.create_for_data(bytearray(q.tobytes()), cairo.FORMAT_ARGB32, q.shape[1], q.shape[0], q.shape[1] * 4)


def lay(c, s, x0=0, y0=0, z=1 / NS):
    c.save(); c.translate(x0, y0); c.scale(z, z); p = cairo.SurfacePattern(s); p.set_filter(cairo.FILTER_BEST); c.set_source(p); c.paint(); c.restore()


def ground():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1449, 2576); c = cairo.Context(s); c.scale(1449 / 540, 1449 / 540); R.view(c, *CAM0); E.evening(c, True); E.table(c)
    return np.ndarray((2576, 1449, 4), np.uint8, s.get_data())[..., :3].copy()


def setup():
    if C_: return
    A = cv2.imread(os.path.join(G, "A_wide_cameraman.jpg")); bg = ground(); C_["A"], C_["bg"] = A, bg
    d = (np.abs(cv2.GaussianBlur(A, (3, 3), 0).astype(int) - cv2.GaussianBlur(bg, (3, 3), 0)).max(2) > 26).astype(np.uint8); C_["d"] = d

    def cut(polys, img=A, extra=None, close=11):
        P = np.zeros(d.shape, np.uint8); cv2.fillPoly(P, [np.int32(np.array(p) * NS) for p in polys], 1); m = cv2.morphologyEx(d & P, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8)) & P
        if extra is not None: m |= extra
        n, lb, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lb, [i for i in range(1, n) if st[i, 4] > 2500]).astype(np.uint8); cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, cs, -1, 1, -1)
        m = cv2.erode(m, np.ones((3, 3), np.uint8)); return surf(np.dstack([img, cv2.GaussianBlur(m * 255, (3, 3), 0)]))
    C_["cut"] = cut
    head = [(20, 190), (484, 190), (484, 592), (496, 640), (490, 654), (386, 686), (406, 692), (424, 748), (412, 802), (399, 866)]
    C_["ruby"] = [cut([head + [(242, 866), (206, 780), (199, 674), (106, 664), (96, 806), (20, 806)]])]                                     # no arms: head, hair, dress, both sleeves
    arm = [(106, 640), (200, 640), (200, 674), (214, 780), (250, 880), (262, 925), (385, 960), (385, 1015), (215, 1012), (180, 900), (120, 760)]
    C_["armL"] = cut([arm]); C_["hand"] = cut([[(258, 925), (385, 955), (385, 1016), (222, 1012), (218, 955), (236, 940)]])                     # her resting arm with the watch; the hand alone, wrist at (238, 962)
    C_["paw"] = cut([[(640, 940), (700, 930), (765, 950), (765, 1050), (630, 1050), (618, 1008)]])                                            # his resting hand, wrist at (640, 985)
    man = [(0, 1300), (225, 1318), (270, 1290), (560, 1290), (600, 1340), (675, 1345), (675, 1530), (590, 1535), (590, 1700), (540, 1919), (0, 1919)]; C_["man"] = cut([man], close=25); C_["lamp"] = cut([[(276, 1194), (560, 1194), (560, 1300), (276, 1300)]])
    A3 = A.copy(); z = A3[int(1270 * NS):int(1420 * NS), :int(700 * NS)].astype(np.float32); g = z.min(2, keepdims=True); f = np.clip((1420 - 1270 - np.arange(z.shape[0]) / NS) / 40, 0, 1)[:, None, None]; z[:] = z * (1 - f) + (g * [1.15, 1.02, 1.0]) * f; A3[int(1270 * NS):int(1420 * NS), :int(700 * NS)] = np.clip(z, 0, 255); C_["man_off"] = cut([man], A3, close=25)
    C_["client"] = client_clean(A, cut)
    s = cv2.imread(CANON + "sofia_gemini/library_v2/sofia_library_T_turn.png")[768 + 4:1024 - 4, 256 + 4:512 - 4]                              # Sofia, three-quarter to the right
    f = (np.abs(s.astype(int) - np.array([226, 212, 206])).max(2) < 24).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(f); fg = (~np.isin(lb, [i for i in range(1, n) if st[i, 4] > 40])).astype(np.float32)
    cm = lambda x, y: tuple(float(v) / 255 for v in np.median(s[int(y / 2.656) - 6:int(y / 2.656) - 2, int(x / 2.656) - 6:int(x / 2.656) - 2].reshape(-1, 3), 0)[::-1]); C_["sk_s"], C_["suit"] = cm(480, 400), cm(270, 620)
    U = 6; big = cv2.resize(s, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC); big = cv2.addWeighted(big, 1.7, cv2.GaussianBlur(big, (0, 0), 5), -.7, 0); al = np.clip((cv2.GaussianBlur(cv2.resize(fg, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC), (0, 0), 2.5) - .86) * 5 + .5, 0, 1)
    C_["sofia"] = surf(np.dstack([big, (al * 255).astype(np.uint8)]))


def ink(c, w=6.0): c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_join(1); c.set_line_cap(1); c.stroke()


def shape(c, P, col, w=6.0):
    c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve() if w else c.fill()
    if w: ink(c, w)


def client_clean(A, cut):
    """the Client of A with nothing before him: Ruby's arm, the bottle, the glass and the wine are painted over with his own colours; both hands rest."""
    H, W = A.shape[:2]; b = np.dstack([A, np.full((H, W), 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.scale(NS, NS); g, br, sh = rgb(A, 560, 720), rgb(A, 905, 700), rgb(A, 750, 720)
    c.new_path(); c.move_to(566, 688); c.curve_to(520, 720, 492, 800, 478, 880); [c.line_to(*p) for p in ((560, 884), (640, 890), (726, 900), (726, 690), (640, 668))]; c.close_path(); c.set_source_rgb(*g); c.fill()
    c.move_to(566, 688); c.curve_to(520, 720, 492, 800, 477, 882); ink(c); c.move_to(604, 712); c.curve_to(612, 760, 604, 830, 600, 890); ink(c, 5)
    shape(c, [(720, 752), (866, 752), (866, 934), (722, 902)], sh, 0); c.move_to(721, 752); c.line_to(723, 902); ink(c); c.move_to(866, 740); c.line_to(866, 934); ink(c)
    c.move_to(793, 770); c.line_to(793, 915); c.set_source_rgb(.80, .80, .80); c.set_line_width(5); c.stroke()
    for y in (828, 903): c.new_path(); c.arc(793, y, 8.5, 0, 7); c.set_source_rgb(.95, .95, .94); c.fill_preserve(); ink(c, 4)
    c.move_to(722, 738); c.line_to(793, 766); ink(c, 5); shape(c, [(638, 625), (642, 709), (706, 794), (717, 685), (700, 676)], br)
    shape(c, [(869, 890), (925, 905), (960, 925), (930, 950), (869, 934)], g, 0); s.flush(); C_["A2"] = b[..., :3].copy()
    P = np.zeros((H, W), np.uint8); cv2.fillPoly(P, [np.int32(np.array(q) * NS) for q in ([(566, 688), (512, 760), (478, 882), (600, 886), (726, 900), (866, 928), (930, 940), (930, 700), (700, 640)],)], 1)
    t = cairo.ImageSurface(cairo.FORMAT_A8, W, H); q = cairo.Context(t); q.scale(W / 540, W / 540); R.view(q, *CAM0); E.table(q); t.flush(); tb = np.ndarray((H, t.get_stride()), np.uint8, t.get_data())[:, :W] > 20; P[tb] = 0; cv2.fillPoly(P, [np.int32(np.array([(922, 962), (944, 936), (1006, 1008), (984, 1034), (962, 1032), (918, 984)]) * NS)], 1)
    body = [(472, 880), (484, 760), (570, 660), (630, 600), (628, 470), (660, 300), (965, 300), (980, 470), (1080, 640), (1080, 965), (1012, 1022), (985, 1038), (958, 1038), (912, 992), (904, 955), (925, 925), (760, 905), (668, 930), (606, 1016), (470, 950)]
    return cut([body], C_["A2"], P)


# ---- one arm
def limb(c, P, w0, w1, w2, col, lw=6.0, bend=.34, round0=False):
    """shoulder, elbow, wrist; a curve through the elbow, no corner (e03_pour_v3.limb, in A units)."""
    (sx, sy), (ex, ey), (hx, hy) = P; a = (ex + (sx - ex) * bend, ey + (sy - ey) * bend); b = (ex + (hx - ex) * bend, ey + (hy - ey) * bend); pts = []
    for i in range(12): t = i / 12; pts.append((sx + (a[0] - sx) * t, sy + (a[1] - sy) * t, w0 + (w1 - w0) * t))
    for i in range(18): t = i / 18; u = 1 - t; pts.append((u * u * a[0] + 2 * u * t * ex + t * t * b[0], u * u * a[1] + 2 * u * t * ey + t * t * b[1], w1))
    for i in range(13): t = i / 12; pts.append((b[0] + (hx - b[0]) * t, b[1] + (hy - b[1]) * t, w1 + (w2 - w1) * t))
    Q = []
    for i, (x, y, w) in enumerate(pts):
        p, q = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]; d = math.hypot(q[0] - p[0], q[1] - p[1]); Q.append((x, y, w / 2, -(q[1] - p[1]) / d, (q[0] - p[0]) / d))
    for grow, k in ((lw / 2, INK), (-lw / 2, col)):                                 # quads and discs, ink first: a sharp bend cannot cross itself
        c.set_source_rgb(*k)
        for i, (x, y, r, nx, ny) in enumerate(Q):
            r += grow
            if i: X, Y, r0, mx, my = Q[i - 1]; r0 += grow; c.new_path(); [c.line_to(*v) for v in ((X + mx * r0, Y + my * r0), (x + nx * r, y + ny * r), (x - nx * r, y - ny * r), (X - mx * r0, Y - my * r0))]; c.close_path(); c.fill_preserve(); c.set_line_width(.8); c.stroke()
            if (round0 or i > 3) and i < len(Q) - 6: c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
    return math.atan2(hy - ey, hx - ex)


def piece(c, name, pivot, at, rot=0.0, z=1.0, flip=1):
    """a cut of A: its own point `pivot` lands on `at`, turned by rot (radians), mirrored by flip -1."""
    c.save(); c.translate(*at); c.rotate(rot); c.scale(z * flip, z); c.translate(-pivot[0], -pivot[1]); lay(c, C_[name]); c.restore()


HAND_W, PAW_W = (238, 962), (642, 984)


def ruby(c, face=None, look=(0, 0), stain=0, left="rest", right=None, hand=None):
    """left "rest": her painted arm with the watch; else (elbow, wrist). right: None (hangs behind the table) or (elbow, wrist). hand: rotation of the painted hand there."""
    setup(); sk = rgb(C_["A"], 300, 450)
    for side, a, sh, w in ((1, right, (438, 640), (80, 68, 46)), (-1, left, (160, 640), (76, 66, 46))):
        if a in ("rest", "none", None): continue
        g = limb(c, (sh, a[0], a[1]), *w, sk); h = a[2] if len(a) > 2 else g - 1.13
        if h != "none":
            piece(c, "hand", HAND_W, a[1], g - math.pi + 1.13 if h == "mirror" else h, 1.0, -1 if h == "mirror" else 1)
        if side < 0: watch(c, a[0], a[1], .80)
    if left == "rest": lay(c, C_["armL"])
    shape(c, [(372, 676), (412, 688), (408, 726), (420, 752), (384, 760)], rgb(C_["A"], 250, 720), 0); lay(c, C_["ruby"][0])
    if stain: soak(c)
    if face: ruby_face(c, face, look)


def ruby_back(c, hang=True, left=False):
    """before the table: the dress runs on below its edge; hang: her screen-right arm goes down behind it."""
    setup(); shape(c, [(245, 840), (398, 840), (392, 960), (250, 960)], DRESS)
    if hang: limb(c, ((438, 640), (462, 800), (446, 960)), 80, 68, 62, rgb(C_["A"], 300, 450))


    if left: limb(c, ((160, 640), (150, 800), (172, 960)), 76, 66, 60, rgb(C_["A"], 300, 450))


def client_back(c): setup(); shape(c, [(560, 860), (1015, 860), (1015, 1010), (560, 1010)], rgb(C_["A"], 1000, 760), 0); shape(c, [(723, 860), (866, 860), (866, 1010), (723, 1010)], SHIRT)


def watch(c, e, w, t=.8):
    g = math.atan2(w[1] - e[1], w[0] - e[0]); c.save(); c.translate(e[0] + (w[0] - e[0]) * t, e[1] + (w[1] - e[1]) * t); c.rotate(g); shape(c, [(-9, -30), (9, -30), (9, 30), (-9, 30)], (.80, .60, .20), 4); E.ell(c, 0, 0, 22, 22); c.set_source_rgb(.88, .68, .25); c.fill_preserve(); ink(c, 4); E.ell(c, 0, 0, 14, 14); c.set_source_rgb(1, .99, .95); c.fill_preserve(); ink(c, 2.5); c.move_to(0, -9); c.line_to(0, 0); c.line_to(7, 2); ink(c, 2.5); c.restore()


SOAK = [(230, 704), (244, 678), (270, 688), (290, 662), (322, 656), (344, 676), (372, 664), (388, 690), (382, 722), (396, 746), (388, 776), (382, 802), (380, 834), (371, 838), (366, 802), (354, 786), (348, 814), (345, 856), (335, 860), (331, 816), (320, 792), (311, 804),
        (307, 842), (298, 844), (293, 804), (280, 788), (273, 812), (268, 830), (259, 828), (256, 798), (240, 772), (226, 740)]


def soak_path(c):
    """a splash with lobes above and round-ended runs below: a closed smooth curve through SOAK."""
    n = len(SOAK); c.new_path(); c.move_to(*SOAK[0])
    for i in range(n):
        a, b, d, e = SOAK[i - 1], SOAK[i], SOAK[(i + 1) % n], SOAK[(i + 2) % n]; k = 5.0; c.curve_to(b[0] + (d[0] - a[0]) / k, b[1] + (d[1] - a[1]) / k, d[0] - (e[0] - b[0]) / k, d[1] - (e[1] - b[1]) / k, *d)
    c.close_path()


def soak(c):
    """the dress changed by the wine: the whole front wet, runs down to the table (lesson 146); kept inside the dress."""
    c.save(); c.new_path(); [c.line_to(*p) for p in ((209, 600), (366, 600), (386, 684), (404, 690), (412, 748), (394, 866), (243, 866), (216, 790), (209, 676))]; c.close_path(); c.clip()
    soak_path(c); c.set_source_rgb(.45, .04, .19); c.fill_preserve(); ink(c, 5); c.move_to(252, 700); c.curve_to(246, 716, 248, 730, 256, 742); c.set_source_rgba(1, .72, .82, .45); c.set_line_width(9); c.set_line_cap(1); c.stroke(); c.restore()


def rig_layer(fn):
    """a rig drawn at A's camera, 1080x1920, on nothing."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); q = cairo.Context(s); q.scale(2, 2); R.view(q, *CAM0); fn(kit.Ctx(q, 0)); s.flush(); return np.ndarray((1920, 1080, 4), np.uint8, s.get_data()).copy()


def ruby_face(c, face, look):
    """another expression: the painted face came from her rig 1:1, so the rig's own eyes and mouth go back onto the painted skin."""
    key = ("rf", face, look)
    if key not in C_:
        a = rig_layer(lambda k: K.ruby(k, *B.RB, face=face, look=look)); sk = np.array([round(v * 255) for v in K.SKR][::-1]); m = np.zeros((1920, 1080), np.uint8); cv2.ellipse(m, (284, 440), (128, 112), 0, 0, 360, 1, -1); m[:334] = 0
        f = ((np.abs(a[..., :3].astype(int) - sk).max(2) > 16) & (m > 0)).astype(np.uint8) * 255; C_[key] = (surf(np.dstack([a[..., :3], cv2.GaussianBlur(f, (3, 3), 0)])))
    sk = rgb(C_["A"], 300, 450); c.save(); E.ell(c, 284, 440, 134, 119); c.clip(); c.rectangle(100, 333, 400, 300); c.set_source_rgb(*sk); c.fill(); c.restore(); lay(c, C_[key], 0, 0, 1)


def client(c, eyes=None, paws=True):
    """eyes: a gaze for the rig's own eyes, put into the painted lids."""
    setup(); g = rgb(C_["A"], 1000, 760); c.new_path(); c.move_to(1068, 738); c.curve_to(1100, 790, 1112, 860, 1104, 905); c.curve_to(1096, 940, 1075, 960, 1050, 975); c.line_to(1040, 900); c.close_path(); c.set_source_rgb(*g); c.fill()
    c.move_to(1066, 734); c.curve_to(1100, 790, 1112, 860, 1104, 905); c.curve_to(1096, 940, 1075, 960, 1046, 978); ink(c)
    if paws: piece(c, "paw", PAW_W, PAW_W); piece(c, "paw", PAW_W, (926, 992), 0, 1, -1)
    lay(c, C_["client"])
    if eyes is not None:
        key = ("ce", eyes)
        if key not in C_: C_[key] = surf(rig_layer(lambda k: K.client(k, *B.C, face="warm", look=eyes)))
        c.save(); [E.ell(c, x, y, 31, 24) for x, y in ((753, 508), (859, 514))]; c.clip(); lay(c, C_[key], 0, 0, 1); c.restore()


SX, SY, SZ = -130, 512, .97                                                      # Sofia's face centre and scale: her place at the table for the whole film
SP = lambda x, y: (SX + (x - 397) * SZ, SY + (y - 298) * SZ)                      # a point of her 680 px cell -> A units
SHO = SP(486, 538)                                                               # her screen-right shoulder


def sofia(c, face=None, look=None, arm=True):
    """the painted three-quarter head and jacket; the jacket runs on below the table's edge (draw the table after her)."""
    setup(); x0, y0 = SP(10.6, 10.6); a, b = SP(165, 660), SP(520, 660); q = SP(487, 660) if arm else b; shape(c, [a, q, (q[0] + 8, 1010), (a[0] - 8, 1010)], C_["suit"])
    c.save()
    if arm: c.new_path(); [c.line_to(*SP(*v)) for v in ((-20, -20), (700, -20), (700, 492), (479, 492), (487, 700), (-20, 700))]; c.close_path(); c.clip()      # her screen-right arm is drawn by the shot: the painted upper arm goes
    lay(c, C_["sofia"], x0, y0, SZ * 680 / 256 / 6); c.restore()
    if arm: c.move_to(*SP(479, 492)); c.line_to(*SP(487, 672)); ink(c)
    if face:
        P = dict(K.SF.FACES[face]); 
        if look is not None: P["look"] = look
        sk = C_["sk_s"]; c.save(); E.ell(c, *SP(378, 335), 155 * SZ, 138 * SZ); c.clip(); c.rectangle(*SP(200, 226), 360, 300); c.set_source_rgb(*sk); c.fill(); c.restore()
        x, y = SP(397, 298); c.save(); c.translate(x, y); c.scale(3.38 * SZ, 3.38 * SZ); K.SF.face(kit.Ctx(c, 0), 0, 0, P, 7); c.restore()


def sofia_arm(c, e, w, cut=None, src=None, z=1.0, rot=None, ang0=0.0, box=None, flip=-1, cuff=True, sh=None):
    """her sleeve as one soft limb, the white cuff, then an approved painted hand (order 13) with its wrist on the arm's end."""
    g = limb(c, (sh or SHO, e, w), 66, 60, 48, C_["suit"], round0=True)
    if sh is None: join(c)
    if cut:
        c.save(); c.translate(*w); c.rotate((g if rot is None else rot) - ang0); c.scale(flip * z, z); c.translate(-src[0], -src[1]); c.rectangle(*box); c.clip(); q = cairo.SurfacePattern(K._cut(cut)); q.set_filter(cairo.FILTER_BEST); c.set_source(q); c.paint(); c.restore()
    if cuff:
        d, n = (math.cos(g), math.sin(g)), (-math.sin(g), math.cos(g)); q = lambda t, h: (w[0] + d[0] * t + n[0] * h, w[1] + d[1] * t + n[1] * h); shape(c, [q(-30, -29), q(8, -27), q(8, 27), q(-30, 29)], (.985, .98, .97))
    return g


def join(c):
    """the sleeve grows out of the jacket: no line between them at the shoulder."""
    c.new_path(); c.arc(SHO[0] - 17, SHO[1] + 8, 21, 0, 7); c.set_source_rgb(*C_["suit"]); c.fill()


def nap_hand(c, e, w, z=.66): return sofia_arm(c, e, w, "W7_napkin", (240, 1412), z, 0.0, 0.0, (40, 1330, 205, 460))       # the napkin always hangs straight down
def palm_hand(c, e, w, z=.66): return sofia_arm(c, e, w, "W6_palm", (272, 1392), z * 1.2, 0.0, 0.0, (40, 1290, 232, 180))


class Shot:
    def __init__(s, cam):
        setup(); s.cam = cam; s.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); s.c = c = cairo.Context(s.surf); c.scale(2, 2); s.k = kit.Ctx(c, 0); c.save(); R.view(c, *cam); E.evening(c, True); c.restore()

    def world(s): s.c.save(); R.view(s.c, *s.cam); return s.c
    def paint(s):                                                                  # A units
        c = s.c; cx, cy, z = s.cam; c.save(); c.scale(.5, .5); c.translate(540 + (431 - cx) * z * 2, 960 + (388 - cy) * z * 2); c.scale(z / 3.3, z / 3.3); c.translate(-540, -960); return c
    def px(s, x, y): cx, cy, z = s.cam; return 540 + (431 - cx) * z * 2 + (x - 540) * z / 3.3, 960 + (388 - cy) * z * 2 + (y - 960) * z / 3.3
    def table(s): c = s.world(); E.table(c); c.restore()
    def save(s, p): s.surf.flush(); s.surf.write_to_png(p); return s


def W(x, y): return 431 + (x - 540) / 6.6, 388 + (y - 960) / 6.6                    # A units -> the set's world
def prop(c, fn, x, y, *a, **k):
    """a prop of e03_terrace_evening at A point (x, y), same size as beside the rigs."""
    c.save(); c.translate(x, y); c.scale(6.6, 6.6); fn(c, 0, 0, *a, **k); c.restore()
def glass(c, x, y, wine=.5, ang=0): prop(c, E.shadow, x, y, 8); prop(c, E.glass, x, y, 1.05, wine, ang)
