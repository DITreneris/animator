"""Sofía acts: the canon's painted expressions (uptimez library_v3/faces, by number) put on Tomas's own 32 poses, drawn crisp in his pictures' line; her hand on her heart; the tear; the coffee on her blouse.
  act(pose, face, hand=None|"heart", tear=0..1, stain=0..1) -> a key for oops_cuts.lay"""
import os, sys, cv2, numpy as np, cairo, math
if __name__ == "__main__": sys.argv = ["x", "/tmp/e07/mid"]
import oops_cuts as O
INK, WHITE, RED, DARK, SKIN = (.157, .106, .106), (1, 1, .98), (.878, .055, .129), (.29, .07, .11), (.886, .678, .533)
EX, EY = (635.5, 744.5), 705
# eye: (radius, upper lid 0..1 closed, look x, look y, pupil radius); brows: (inner y, outer y, lift of the middle) for each side; mouth: name + size. In brackets the canon face it follows
FACES = {
 "fake":    dict(eye=(50, 0, .0, -.62, 13), brow=((-88, -66, 12),) * 2, mouth=("o", 25, 31)),                         # [308, 339] innocence for the back row
 "fake2":   dict(eye=(50, 0, .0, -.62, 13), brow=((-88, -66, 12),) * 2, mouth=("o", 15, 12)),
 "leak":    dict(eye=(47, .0, -.72, .35, 14), brow=((-84, -64, 12),) * 2, mouth=("smirk", 40, 1)),                     # [302, 335] the smile gets out
 "flat":    dict(eye=(40, .46, 0, .25, 14), brow=((-52, -52, 0),) * 2, mouth=("line", 30, 0)),                        # [303]
 "disgust": dict(eye=(40, .46, -.5, .3, 14), brow=((-46, -56, 4), (-66, -76, 10)), mouth=("sneer", 34, 0)),           # [305]
 "freeze":  dict(eye=(48, 0, .78, -.2, 11), brow=((-84, -72, 6),) * 2, mouth=("line", 22, 0)),                        # [341]
 "watch":   dict(eye=(44, .22, .78, -.25, 14), brow=((-56, -58, 2), (-80, -70, 10)), mouth=("line", 18, 0)),          # [321, 365]
 "plead":   dict(eye=(50, 0, .0, -.10, 24), brow=((-86, -52, 2),) * 2, mouth=("quiver", 30, 0), wet=1),               # [333, 343]
 "plead_o": dict(eye=(50, 0, .0, -.10, 24), brow=((-88, -52, 2),) * 2, mouth=("o", 17, 13), wet=1),
 "plead_a": dict(eye=(47, .12, .0, -.05, 24), brow=((-90, -50, 2),) * 2, mouth=("frown_open", 28, 22), wet=1),
 "smug":    dict(eye=(42, .50, .72, .1, 14), brow=((-50, -54, 2), (-76, -72, 9)), mouth=("smirk", 44, 1)),            # [322, 335]
 "smug2":   dict(eye=(42, .50, -.1, .1, 14), brow=((-50, -54, 2), (-76, -72, 9)), mouth=("smirk", 44, 1)),
 "bliss":   dict(eye=(40, 1, 0, 0, 0), brow=((-60, -56, 9),) * 2, mouth=("smirk", 44, 1)),                          # [323, 370] eyes shut, so proud that she sees nobody
 "breath":  dict(eye=(40, 1, 0, 0, 0), brow=((-56, -56, 4),) * 2, mouth=("line", 24, 0)),                           # Tomas's pose 25: eyes shut, a breath in
 "hit":     dict(eye=(52, 0, 0, 0, 6), brow=((-92, -84, 6),) * 2, mouth=("teeth", 40, 22)),                          # [342]
 "down":    dict(eye=(46, .30, 0, .72, 14), brow=((-62, -58, 2),) * 2, mouth=("line", 26, 0)),                        # [336]
 "murder":  dict(eye=(44, .30, .72, .05, 11), brow=((-34, -72, -3),) * 2, mouth=("frown", 34, 0)),                    # [367, 326]
}
def _blank(n):
    """pose n with an empty face: everything inside the outline of her head becomes skin"""
    a = O.cut(n).copy(); s = np.abs(a[..., :3].astype(int) - np.array([136, 173, 226])).sum(2) < 26; q, L, st, _ = cv2.connectedComponentsWithStats(s[560:870].astype(np.uint8), connectivity=4); i = L[815 - 560, 690] or 1 + int(np.argmax(st[1:, 4])); m = (L == i).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); f = np.zeros_like(m); cv2.drawContours(f, cs, -1, 1, -1); f = cv2.erode(f, np.ones((3, 3), np.uint8)); b = a[560:870]; b[f > 0] = (*np.median(b[m > 0][:, :3], 0).astype(np.uint8), 255); return a, f
def _mouth(c, kind, w, h, x=690, y=790):
    c.set_line_cap(1); c.set_line_join(1)
    def line(col, lw): c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    if kind == "o": c.save(); c.translate(x, y); c.scale(w, h); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(*DARK); c.fill_preserve(); line(RED, 9)
    elif kind == "line": c.move_to(x - w, y); c.line_to(x + w, y); line(INK, 6)
    elif kind == "frown": c.move_to(x - w, y + 12); c.curve_to(x - w * .5, y - 12, x + w * .5, y - 12, x + w, y + 12); line(INK, 7)
    elif kind == "sneer": c.move_to(x - w, y + 9); c.curve_to(x - w * .4, y - 10, x + w * .3, y - 8, x + w, y - 12); c.line_to(x + w + 5, y - 20); line(INK, 7)
    elif kind == "smirk": c.move_to(x - w * .7, y + 2); c.curve_to(x - w * .1, y + 14, x + w * .6, y + 8, x + w, y - 16); line(INK, 6); c.move_to(x - w * .32, y + 8); c.curve_to(x, y + 1, x + w * .3, y + 2, x + w * .55, y + 2); c.curve_to(x + w * .3, y + 24, x - w * .1, y + 24, x - w * .32, y + 8); c.set_source_rgb(*RED); c.fill()
    elif kind == "quiver":
        p = [(x - w + i * w / 4, y + 9 * (abs(i - 4) / 4) ** 2 * 1.4 + (4.5 if i % 2 else -4.5)) for i in range(9)]; c.move_to(*p[0]); [c.curve_to((a[0] + b[0]) / 2, a[1], (a[0] + b[0]) / 2, b[1], *b) for a, b in zip(p, p[1:])]; line(RED, 8)
    elif kind == "frown_open": c.move_to(x - w, y + h * .8); c.curve_to(x - w * .7, y - h, x + w * .7, y - h, x + w, y + h * .8); c.curve_to(x + w * .4, y + h * .35, x - w * .4, y + h * .35, x - w, y + h * .8); c.close_path(); c.set_source_rgb(*DARK); c.fill_preserve(); line(RED, 8)
    elif kind == "teeth":
        r = 10; c.new_path(); [c.arc(x + sx * (w - r), y + sy * (h - r), r, a, a + math.pi / 2) for sx, sy, a in ((1, -1, -math.pi / 2), (1, 1, 0), (-1, 1, math.pi / 2), (-1, -1, math.pi))]; c.close_path(); c.set_source_rgb(*WHITE); c.fill_preserve(); line(RED, 8); c.move_to(x - w + 6, y); c.line_to(x + w - 6, y); [(c.move_to(x + i * w / 2.4, y - h + 6), c.line_to(x + i * w / 2.4, y + h - 6)) for i in (-1, 0, 1)]; line(INK, 3)
def _face(c, f, shake=0.0):
    r, lid, lx, ly, pr = f["eye"]
    for s, x in ((-1, EX[0]), (1, EX[1])):
        if lid >= 1:
            y = EY + shake + 8; c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(9); c.move_to(x - 36, y); c.curve_to(x - 18, y - 24, x + 18, y - 24, x + 36, y); c.stroke(); c.set_line_width(7); c.move_to(x + s * 36, y); c.line_to(x + s * 51, y - 8); c.stroke(); i, u, m = f["brow"][0 if s < 0 else 1]; c.set_line_width(12); c.move_to(x - s * 34, y + i); c.curve_to(x - s * 12, y + i - m, x + s * 12, y + (i + u) / 2 - m, x + s * 36, y + u); c.stroke(); continue
        y = EY + shake; c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); t = y - r + 2 * r * lid; c.rectangle(x - r - 9, t if lid else y - r - 9, 2 * r + 18, 2 * r + 18); c.clip(); c.set_source_rgb(*WHITE); c.paint(); g = r - pr - 5; c.arc(x + lx * g, y + ly * g, pr, 0, 7); c.set_source_rgb(*INK); c.fill()
        if f.get("wet"): c.set_source_rgb(1, 1, 1); c.arc(x + lx * g - 8, y + ly * g - 9, 8, 0, 7); c.fill(); c.arc(x + lx * g + 8, y + ly * g + 9, 4.5, 0, 7); c.fill(); c.set_source_rgba(.62, .82, .96, .75); c.save(); c.translate(x, y + r); c.scale(r, 15); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
        t = y - r + 2 * r * lid
        c.restore(); c.set_source_rgb(*INK); c.set_line_width(7); c.set_line_cap(1)
        if lid: a = math.asin(max(-1, min(1, (t - y) / r))); c.new_path(); c.arc(x, y, r, a, math.pi - a); c.stroke(); q = math.cos(a) * r; c.set_line_width(9); c.move_to(x - q - 4, t); c.line_to(x + q + 4, t); c.stroke(); o = (x + s * (q + 4), t)
        else: c.new_path(); c.arc(x, y, r, 0, 7); c.stroke(); o = (x + s * r * .80, y - r * .60)
        c.set_line_width(7); c.move_to(*o); c.line_to(o[0] + s * 17, o[1] - 17); c.stroke()
        i, u, m = f["brow"][0 if s < 0 else 1]; c.set_line_width(12); c.move_to(x - s * 34, y + i); c.curve_to(x - s * 12, y + i - m, x + s * 12, y + (i + u) / 2 - m, x + s * 36, y + u); c.stroke()
    _mouth(c, *f["mouth"])
def _tear(c, t):
    """t: 0..1 of its way from the lid to the chin; it draws its own wet track"""
    x = EX[1] + 14; y0, y1 = EY + 46, 826; y = y0 + (y1 - y0) * t; c.set_line_cap(1); c.set_source_rgba(.55, .80, .97, .8); c.set_line_width(7); c.move_to(x, y0); c.line_to(x, y); c.stroke()
    r = 15; c.move_to(x, y - 2.0 * r); c.curve_to(x + r * .3, y - r * .9, x + r, y - r * .4, x + r, y + r * .2); c.curve_to(x + r, y + r * 1.5, x - r, y + r * 1.5, x - r, y + r * .2); c.curve_to(x - r, y - r * .4, x - r * .3, y - r * .9, x, y - 2 * r); c.set_source_rgb(.55, .80, .97); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); c.set_source_rgb(1, 1, 1); c.arc(x - 3, y + 1, 3, 0, 7); c.fill()
def _stain(c, u):
    """coffee on the white blouse and the lapels, u: how far it has run"""
    B = (.33, .20, .10); P = [(690 + r * math.cos(a) * 1.0, 935 + r * math.sin(a) * .95) for r, a in ((q, 2 * math.pi * i / 18) for i, q in enumerate((62, 40, 58, 36, 50, 70, 42, 60, 38, 66, 44, 74, 40, 52, 34, 56, 38, 48)))]; mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    c.move_to(*mid(P[-1], P[0]))
    for i in range(len(P)): (x0, y0), (x1, y1), (x2, y2) = c.get_current_point(), P[i], mid(P[i], P[(i + 1) % len(P)]); c.curve_to(x0 + (x1 - x0) * .8, y0 + (y1 - y0) * .8, x2 + (x1 - x2) * .8, y2 + (y1 - y2) * .8, x2, y2)
    c.set_source_rgb(*B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    for x, l, w in ((672, 60, 11), (694, 105, 14), (716, 45, 10)): l *= u; c.set_line_cap(1); c.move_to(x, 960); c.line_to(x, 965 + l); c.set_source_rgb(*INK); c.set_line_width(w + 8); c.stroke(); c.move_to(x, 940); c.line_to(x, 965 + l); c.set_source_rgb(*B); c.set_line_width(w); c.stroke()
    for x, y, r in ((612, 880, 9), (768, 905, 8), (782, 985, 6), (628, 1040, 7), (752, 1070, 8), (600, 985, 5), (640, 838, 7), (745, 812, 8)): c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*B); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
def _forearm():
    """pose 13's own forearm and hand, the hair behind it out"""
    arm = O.cut(13).copy(); m = np.zeros(arm.shape[:2], np.uint8); cv2.fillPoly(m, [np.array([(884, 935), (930, 965), (1012, 860), (1040, 800), (1010, 640), (900, 640), (925, 740), (940, 800), (930, 850)], np.int32)], 1); b, g, r = (arm[..., i].astype(int) for i in range(3)); hair = (r > 215) & (g > 170) & (b < 190) & (r - b > 70) & (g - b > 45); m[cv2.dilate((hair & (m > 0)).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0] = 0; m[arm[..., 3] < 8] = 0
    q, L, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), connectivity=4); arm[L != 1 + int(np.argmax(st[1:, 4]))] = 0; return arm
SUIT = (0.200, 0.220, 0.286)
def _heart(a, press=0.0):
    """her free arm folded, the hand on her heart (poses with the arm hanging: 18-25, 29-31)"""
    a[843:850, 840:866] = 0; ys = np.arange(850, 1350); ex = np.interp(ys, (850, 1064, 1172, 1175, 1350), (806, 789, 786, 798, 798)); z = a[850:1350]; X = np.arange(1080)[None]; keep_tail = (X > 866) & (ys[:, None] < 940); z[(X > ex[:, None]) & ~keep_tail & (X < 1000)] = 0
    f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(f); c.set_source_rgb(*SUIT); [c.line_to(*p) for p in ((752, 860), (806, 860), (789, 1064), (785, 1170), (752, 1170))]; c.fill(); c.set_source_rgb(*INK); c.set_line_width(7); c.move_to(808, 850); c.line_to(789, 1064); c.line_to(785, 1172); c.stroke()
    e0, w0 = np.array((905., 950.)), np.array((975., 835.)); d = w0 - e0; t0 = math.atan2(d[1], d[0]); e1 = np.array((838., 1046.)); t1 = math.radians(-152 - 4 * press); k = .88; rot = lambda t: np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]); T = k * rot(t1) @ np.diag([1, -1]) @ rot(-t0); A = np.hstack([T, (e1 - T @ e0)[:, None]]); lay = cv2.warpAffine(_forearm(), A.astype(np.float32), (1080, 1920), flags=cv2.INTER_AREA)
    c.set_source_rgb(*SUIT); [c.line_to(*p) for p in ((770, 846), (821, 846), (832, 884), (780, 890))]; c.fill(); c.set_source_rgb(*INK); c.set_line_width(7); c.move_to(820, 842); c.line_to(831, 874); c.stroke()
    c.set_line_cap(0)
    for w, col, q in ((58, INK, 0), (45, SUIT, 6)): c.set_source_rgb(*col); c.set_line_width(w); c.move_to(800, 866 + q); c.line_to(838, 1072 - q); c.stroke()
    f.flush(); al = lay[..., 3:].astype(float) / 255; a[:] = (lay + a * (1 - al)).clip(0, 255).astype(np.uint8)
def _left(a, how, pose):
    """the spoon is in the cup: her other arm is free (all 32 poses hold the spoon in it). It is her own right arm turned over: "down" from pose 25, "out" (open palm) from pose 17"""
    b = O.cut({"down": 25, "out": 17}[how]).copy(); Y, X = np.mgrid[0:1920, 0:1080]; b[(Y < 940) & (X < 925) & (X > (866 if how == "down" else 848 + np.maximum(Y - 865, 0) * .57))] = 0; b[(X < 740) | (Y < (853 if how == "down" else 780)) | ((Y < 853) & (X < 925)) | ((Y < 862) & (X > 838) & (X < 931) & (how == "out"))] = 0
    b = cv2.warpAffine(b, np.float32([[-1, 0, 1380], [0, 1, 0]]), (1080, 1920)); low = 1352 if how == "down" else 1062; a[((Y >= (838 if pose == 25 else 853)) & (X < 552) & (Y < low)) | ((Y >= 853) & (X <= 640) & (Y < low)) | ((X < 490) & (Y > 600) & (Y < low))] = 0; al = b[..., 3:].astype(float) / 255; m = Y < low; b[~m] = 0; al[~m] = 0; a[:] = (b + a * (1 - al)).clip(0, 255).astype(np.uint8)
def act(pose, face, hand=None, tear=None, stain=None, shake=0.0, mouth=None, left=None):
    key = ("act", pose, face, hand, tear, stain, shake, mouth, left)
    if key not in O._C:
        a, _ = _blank(pose); f = FACES[face]
        if mouth: f = dict(f, mouth=mouth)
        a = np.ascontiguousarray(a)
        if left: _left(a, left, pose)
        if stain is not None: s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, 1080, 1920); _stain(cairo.Context(s), stain); s.flush()
        if hand == "heart": _heart(a)
        s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); _face(c, f, shake)
        if tear is not None: _tear(c, tear)
        s.flush(); O._C[key] = a
    return key
if __name__ == "__main__":
    OUT = os.environ.get("ACT_OUT", "act.png")
    Q = [("fake", 13), ("leak", 13), ("flat", 16), ("disgust", 18), ("freeze", 25), ("watch", 25), ("plead", 25, "heart"), ("plead_a", 25, "heart", .5), ("smug", 25, "heart"), ("hit", 17, None, None, .1), ("down", 25, None, None, .6), ("murder", 25, None, None, 1.)]; r = []
    for f, p, *k in Q: a = O._C[act(p, f, *k)][560:1360, 340:1060].astype(float); al = a[..., 3:] / 255; a = (a[..., :3] + np.array((206, 214, 222)) * (1 - al)).astype(np.uint8); a = cv2.resize(a, (432, 480), interpolation=3); cv2.putText(a, f, (8, 26), 0, .8, (0, 0, 200), 2); r.append(a)
    cv2.imwrite(OUT, np.vstack([np.hstack(r[i:i + 4]) for i in (0, 4, 8)]))
