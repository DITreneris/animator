"""MONEY RECORDING (S2, straight after E05 Mentioned): the board's stills. No film here.
Everything drawn comes from E05's own stills module (rigs, Gemini hands and faces, the hall) and E02's recording; this file adds only cameras and staging.
  UPTIMEZ_CANON=<uptimez checkout> python3 money_stills_v2.py <out dir> [name ...]      1080x1920 PNGs"""
import json, math, os, sys
os.environ["E05_MASTER"] = "1"                                                                     # 15 drawings a second
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); _a, sys.argv = sys.argv, ["x"]; sys.path.insert(0, os.path.join(HERE, "../../../reusable/e05-cut-shots"))
import e05_cut_shots as X
sys.argv = _a
S, SP, GA, TV, NOTV, W, H, np, cv2, F = X.S, X.SP, X.GA, X.TV, X.NOTV, X.W, X.H, X.np, X.cv2, X.S.F; cairo, kit, DS, BS = S.cairo, S.kit, S.DS, S.BS
CYAN = (.72, .98, 1.0); TWO = (217, 337, 3.0); DX = 167; RX, RF, RS = 256, 490, S.CU.ROBOT[2]; ANT = 490 - 312 * .48;          # he touches it, so both stand on Don's floor line
R24 = DS.HEAD_R * .60


# ---- the recording: E02's room and its look, the camera a little higher so that the bag stands clear of the app's bottom zone
SC, OY = .92, -118


def cctv(u, seed=None, fps=10, dot=True, pulse=0.0):                                                          # seed: the noise and the rolling bar go on while the picture stands
    from PIL import Image, ImageDraw, ImageFont
    q, a = BS.motion(int(u * fps + 1e-6) / fps + .10); im = BS.room(q, a).clip(0, 255).astype(np.uint8); g = np.random.default_rng(int(u * 24) if seed is None else 900 + seed); D = lambda p: (p[0] * SC + 6, p[1] * SC + OY)
    M = cv2.getPerspectiveTransform(np.float32([(0, 420), (1080, 420), (1080, 1760), (0, 1760)]), np.float32([(-90, 288), (1046, 238), (962, 1532), (4, 1472)])); im = cv2.warpPerspective(im, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    y = cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (0, 0), 1.6).astype(np.float32); y = np.clip((y - 90) * 1.25 + 108, 0, 255); yy, xx = np.mgrid[0:H, 0:W]; y *= 1 - .42 * (((xx - 540) / 760) ** 2 + ((yy - 860) / 1250) ** 2)
    y += g.normal(0, 9, (960, 540)).repeat(2, 0).repeat(2, 1); y[::6] *= .80; y[1::6] *= .80; b = int(H * (((u if seed is None else seed / 15) * .55) % 1)); y[b:b + 90] *= 1.14; y[1640:] = 14; y[1634:1640] = 120
    o = np.dstack([y * .86, y * 1.02, y * .80]).clip(0, 255).astype(np.uint8); P = Image.fromarray(o[..., ::-1]); d = ImageDraw.Draw(P); f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 50); w = (235, 245, 235)
    d.text((60, 262), "CAM 06  OFFICE", font=f, fill=w); dot and d.ellipse((760, 270, 802, 312), fill=(235, 40, 40)); d.text((818, 262), "REC", font=f, fill=w); d.text((60, 1680), "06:59:%02d" % (41 + int(u)), font=f, fill=w)
    if u > .95:
        (x0, y0), (x1, y1) = cv2.perspectiveTransform(np.float32([[(300, 1330), (846, 1640)]]), M)[0]; z = 1 + .22 * max(0, 1 - (u - .95) / .15) + pulse; cx, cy, hw, hh = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 * z, (y1 - y0) / 2 * z
        for sx in (-1, 1):
            for sy in (-1, 1): d.line([(cx + sx * hw, cy + sy * (hh - 66)), (cx + sx * hw, cy + sy * hh), (cx + sx * (hw - 66), cy + sy * hh)], fill=w, width=10)
    return np.array(P)[..., ::-1].copy()


LOG = []                                                                                           # what this still drew, in its own pixels: (name, x0, y0, x1, y1); arms: ("arm", shoulder, elbow, wrist, bone)
def log(c, name, x0, y0, x1, y1): q = [c.user_to_device(x, y) for x in (x0, x1) for y in (y0, y1)]; LOG.append((name, min(a for a, _ in q), min(b for _, b in q), max(a for a, _ in q), max(b for _, b in q)))
PIC = {}
def pic(u):
    if u not in PIC:
        if len(PIC) > 12: PIC.clear()
        PIC[u] = cctv(*u) if isinstance(u, tuple) else cctv(u)
    return PIC[u]


# ---- the robot: E05's (GA.robot, Gemini's arms), a squash about its wheel, a lean, a turned head; its screen carries the recording, or eyes pressed shut
def robot(x=RX, f=RF, s=RS, pose="rest", look=(-1, 0), rec=None, at=(540, 900), zoom=1.0, sq=1.0, lean=0.0, head_rot=0.0, head_dx=0.0, eyes=None, whip=0.0, turn=(0, 0), dot=True, glow=0.0, dim=1.0):
    def layer(k):
        c = k.c; SP.R.contact(k, x, f, 26 * s / .48); c.save(); c.translate(x, f); c.rotate(lean); c.scale(1 + (1 - sq) * .55, sq); c.translate(-x, -f); wk = sys.modules["waiter_kit"]; keep = wk.ANT_DX[0]; wk.ANT_DX[0] = whip
        try:
            with GA.armless(): o = GA.RM.robot(k, x, f, s, (0.0, 0, 0, (-8, 0), (8, 0)), "eager", look, 1, badge=False, head_rot=head_rot, head_dx=head_dx)
        finally: wk.ANT_DX[0] = keep
        GA.lay(k, "robot", pose, x, f, s, turn); sx, sy = o["screen"]; r = 50 * s; c.save(); c.translate(sx, sy); c.rotate(head_rot)
        if eyes or rec is not None:
            c.save(); c.scale(1, .86); c.arc(0, 0, r * 1.02 if rec is not None else r * .80, 0, 7); c.restore(); c.set_source_rgb(*((.10, .08, .07) if rec is not None else (.09, .14, .27))); c.fill()
        if eyes == "shut":                                                                          # both eyes pressed shut: > <
            c.set_source_rgb(*CYAN); c.set_line_width(.105 * r); c.set_line_cap(1); c.set_line_join(1)
            for g in (-1, 1): c.move_to(g * .52 * r, -.24 * r); c.line_to(g * .22 * r, -.04 * r); c.line_to(g * .52 * r, .16 * r); c.stroke()
            c.move_to(-.16 * r, .40 * r); c.curve_to(-.08 * r, .30 * r, .08 * r, .50 * r, .16 * r, .40 * r); c.stroke()
        if eyes == "wide":
            c.set_source_rgb(*CYAN)
            for g in (-1, 1): c.new_path(); c.arc(g * .38 * r, -.10 * r, .22 * r, 0, 7); c.fill()
            c.new_path(); c.arc(0, .40 * r, .10 * r, 0, 7); c.fill()
        if eyes == "blink":
            c.set_source_rgb(*CYAN); c.set_line_width(.09 * r); c.set_line_cap(1)
            for g in (-1, 1): c.move_to((g * .30 - .14 + .12 * look[0]) * r, (-.06 + .08 * look[1]) * r); c.rel_line_to(.28 * r, 0); c.stroke()
            c.set_line_width(.07 * r); c.new_path(); c.arc(0, .20 * r, .22 * r, .2 * math.pi, .8 * math.pi); c.stroke()
        if eyes == "up":                                                                            # wide, looking up at the finger
            c.set_source_rgb(*CYAN)
            for g in (-1, 1): c.new_path(); c.arc(g * .34 * r, -.26 * r, .21 * r, 0, 7); c.fill()
            c.set_line_width(.075 * r); c.set_line_cap(1); c.move_to(-.16 * r, .36 * r); c.curve_to(-.08 * r, .27 * r, .08 * r, .45 * r, .16 * r, .36 * r); c.stroke()
        if isinstance(eyes, tuple):                                                                 # the face slid to the side by the braking
            c.save(); c.scale(1, .86); c.arc(0, 0, r * .80, 0, 7); c.restore(); c.clip(); c.set_source_rgb(*CYAN); dx = eyes[0] * r
            for g in (-1, 1): c.save(); c.translate(dx + g * .36 * r, -.08 * r); c.scale(1.5, 1); c.new_path(); c.arc(0, 0, .15 * r, 0, 7); c.restore(); c.fill()
            c.set_line_width(.07 * r); c.set_line_cap(1); c.new_path(); c.arc(dx, .22 * r, .16 * r, .3, math.pi - .3); c.stroke()
        if rec is not None:
            p = pic(rec); a = np.dstack([p, np.full(p.shape[:2], 255, np.uint8)]).copy(); im = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, W, H); c.save(); c.scale(1, .86); c.arc(0, 0, r * .98, 0, 7); c.restore(); c.clip(); z = 2 * r / 1080 * zoom; c.scale(z, z); c.set_source_surface(im, -at[0], -at[1]); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.set_source_rgba(*((0, 0, 0, 1 - dim) if dim < 1 else (.75, 1, .8, dim - 1))); c.paint()
            log(c, "bag", *[v - at[i % 2] for i, v in enumerate(BAGBOX)])
            c.scale(1 / z, 1 / z)
            if dot: c.set_source_rgb(1, .22, .2); c.new_path(); c.arc(-.50 * r, -.55 * r, .055 * r, 0, 7); c.fill()
        log(c, "robot screen", -.8 * r, -.69 * r, .8 * r, .69 * r); c.restore()
        if glow > .02:                                                                              # its lamp burns with the voice
            g = cairo.RadialGradient(sx + whip * s, sy - 62 * s, 1, sx + whip * s, sy - 62 * s, 30 * s); g.add_color_stop_rgba(0, 1, .95, .45, .95 * glow); g.add_color_stop_rgba(.35, 1, .82, .20, .60 * glow); g.add_color_stop_rgba(1, 1, .82, .25, 0); c.set_source(g); c.new_path(); c.arc(sx + whip * s, sy - 62 * s, 30 * s, 0, 7); c.fill()
            c.set_source_rgb(1, .82 + .16 * glow, .25 + .55 * glow); c.new_path(); c.arc(sx + whip * s, sy - 62 * s, 4.6 * s, 0, 7); c.fill()
        c.restore(); h_ = (f - sy + 74 * s) * sq; S.HEAD["antenna"] = (sx + h_ * math.sin(lean), f - h_ * math.cos(lean))
    return layer


BAGBOX = (290, 1035, 742, 1292)                                                                     # the brackets in the recording
BAG = dict(at=(536, 1190), zoom=1.55)                                                              # the frozen close view: the fists, the note, the lion


# ---- Don's finger: his own Gemini hand (library D, "down": the index pointing down), on E05's two-bone sleeve
def finger(k, tip, ang, s):
    (two, (cx, cf, cs), _) = GA.arms("don", "down"); a = two[1].copy(); al = a[..., 3] > 128; ys, xs = np.nonzero(al); ty = ys.max(); tx = xs[ys > ty - 24].mean(); im = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); z = s / cs; c = k.c
    c.save(); c.translate(*tip); c.rotate(ang); c.scale(z, z); c.rectangle(-260, -FL * 8, 520, FL * 8 + 20); c.clip(); c.set_source_surface(im, -tx, -ty); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()


FL, WX = 63, 11.3                                                                                            # fingertip to cuff, and the wrist's middle beside the finger's line, in the cell's pixels
def don(face, x=DX, feet=500, s=.60, lean=0.0, sq=1.0, tip=None, ang=0.0, bend=1, pose="rest", say=None, wink=False, turn=(0, 0)):
    """tip: the fingertip of his screen-right hand in the room's units; None: the library's pose"""
    def layer(k):
        c = k.c; c.save(); c.translate(x, feet); c.rotate(lean); c.scale(2 - sq, sq); c.translate(-x, -feet); S.don(face, x=x, feet=feet, s=s, pose=pose if tip is None else pose.split("/")[0] + "/none", mark=MARKS[0], say=say, wink=wink, turn=turn)(k)
        hx, hy, r_ = S.HEAD["at"]; log(c, "Don face", hx - r_, hy - r_, hx + r_, hy + r_); log(c, "MENTIONED", hx - .55 * r_, hy - .90 * r_, hx + .55 * r_, hy - .58 * r_)
        if tip is not None:
            m = c.get_matrix(); inv = cairo.Matrix(1, 0, 0, 1, 0, 0); inv.translate(x, feet); inv.rotate(lean); inv.scale(2 - sq, sq); inv.translate(-x, -feet); inv.invert(); T = inv.transform_point(*tip); a_ = ang - lean; cs = GA.arms("don", "down")[1][2] / 8; L, B = (FL + 1) * s / cs, WX * s / cs; Wr = (T[0] + L * math.sin(a_) + B * math.cos(a_), T[1] - L * math.cos(a_) + B * math.sin(a_)); Sh = (x + 40 * s, feet - 238 * s); ln = 52 * s
            vx, vy = Wr[0] - Sh[0], Wr[1] - Sh[1]; D = math.hypot(vx, vy); REACH.append(round(D / (2 * ln), 2)); D = min(D, 2 * ln - .3); base = math.atan2(vy, vx); q = math.acos(D / (2 * ln)) * bend; E = (Sh[0] + ln * math.cos(base - q), Sh[1] + ln * math.sin(base - q))
            for w, col in ((21.5, kit.INK), (17.5, (.98, .985, .96))): c.set_line_width(w * s); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(*col); c.move_to(*Sh); c.line_to(*E); c.line_to(*Wr); c.stroke()
            finger(k, T, a_, s); LOG.append(("arm", c.user_to_device(*Sh), c.user_to_device(*E), c.user_to_device(*Wr), D / (2 * ln))); log(c, "fingertip", T[0] - 1, T[1] - 1, T[0] + 1, T[1] + 1)
        c.restore()
    return layer


REACH = []; MARKS = [1]                                                                         # MARKS[0] = 2: the forehead as E05 leaves it (two blows)
def chin(cam, x=DX, lean=0.0): return S.to540((x + 142 * .6 * 2 * lean, 318.8 + .90 * R24), cam)
def lines(im, pts, w=9, col=(.16, .11, .09)):
    s, c = F.surf(); c.set_line_cap(1); c.set_line_width(w); c.set_source_rgb(*col)
    for a, b in pts: c.move_to(*a); c.line_to(*b); c.stroke()
    s.flush(); return F.over(im, s)
def rays(cx, cy, r0, r1, a0, a1, n): return [((cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a))) for a in np.linspace(a0, a1, n)]
def px(p, cam=TWO): q = S.to540(p, cam); return q[0] * 2, q[1] * 2


# ---- lines: measured mouths (money_align.py, E05's aligner) and the gate on every bubble
R = X.R; AT = {"1": 0, "2": 1.0, "3": 2.0, "4": 3.0, "5": 5.0, "6": 7.0, "7": 8.0, "8": 8 + 53 / 15}; R.SAY.update({"10a_don": 1.13, "10c_don": 5.4, "10d_robot": 8.2}); R.PHON.update(json.load(open(os.path.join(HERE, "phones.json")))); GATE = []
def bubble(im, line, tip, faces, row="below", dx=0, fix=None):          # fix: the box measured once and held; only the tail follows the mouth
    import speech_gate as G
    mono = row == "antenna"; sf = lambda q: (lambda a: (cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, W, H), a))(np.dstack([q, np.full((H, W), 255, np.uint8)]).copy()); keep = S.speech._paint; got = []
    S.speech._paint = lambda k, box, tp, *a, **kw: (got.append((fix or box, tp)), keep(k, fix or box, tp, *a, **kw))[1]
    try: out = S.bubble(im, line, tip, row, dx)
    finally: S.speech._paint = keep
    b, _b = sf(im); a, _a = sf(out); a.set_device_scale(2, 2); b.set_device_scale(2, 2); box, tp = got[0]; bf = G.snapshot(b); fill = S.speech.TINT if mono else None
    msg = G.check(a, box, tp, faces, above=tip if mono else None, before=bf, fill=fill); ln = G.measured_tip(a, box, bf, fill); GATE.append((line, [round(v) for v in box], round(ln[1], 1) if ln else None, msg)); LOG.append(("bubble", *[v * 2 for v in box])); return out
def face540(): return [((q[1] + q[3]) / 4, (q[2] + q[4]) / 4, (q[3] - q[1]) / 4) for q in LOG if q[0] == "Don face"]


# ---- the film, opening A: the robot's antenna is a button, and he wants more
def ball(sq): return RF - (RF - ANT) * sq
UP = dict(tip=(233, 306), ang=math.pi + .10, bend=-1)                                              # the finger up ("one more"): the elbow low and out, as in E05's shot 7
def first(i):                                                                                      # the first second: drawings 0, 2, 5, 7, 9, 12 of 15
    P = [dict(sq=.90, eyes="wide"), dict(sq=.75, eyes="shut"), dict(sq=.80, eyes="shut"), dict(sq=1.16, eyes="wide", whip=9), dict(sq=.95, eyes="wide", whip=-6), dict(sq=1.0)][i]; y = ball(P["sq"]) + 4
    A = [dict(face=96, lean=.055, sq=.995, tip=(RX - 1, y), ang=-.55), dict(face=96, lean=.075, sq=.985, tip=(RX - 1, y), ang=-.40), dict(face=81, lean=.07, sq=.985, tip=(RX - 1, y), ang=-.40), dict(face=98, lean=.01, sq=1.012, tip=(243, 322), ang=-2.72, bend=-1), dict(face=98, lean=-.02, sq=1.0, tip=(232, 303), ang=math.pi + .22, bend=-1), dict(face=96, **UP)][i]
    im = SP.render(TWO, NOTV, [robot(**P), don(A.pop("face"), **A)]); x, y = px((RX, ball(P["sq"]))); return lines(im, rays(x, y, 58, 100, -1.30, .10, 4)) if i == 1 else im
SAYT = {"02": 1 + 8 / 15, "05": 5 + 14 / 15}                                                      # the drawing each board tile shows
def s2(t=None): t = t or SAYT["02"]; im = SP.render(TWO, NOTV, [robot(), don(96, say=R.lips("10a_don", t), **UP)]); return bubble(im, "Any more?", chin(TWO), face540(), dx=-16)
ONE = (RX, 400, 4.6)
def s3a(): return SP.render(ONE, NOTV, [robot(look=(.7, -.9), pose="count/rest")])                 # the robot alone: one moment, it looks it up
def s3b(): return SP.render(ONE, NOTV, [robot(rec=.4)])                                            # and has something
def s4(u=1.4): LOG.append(("bag", *BAGBOX)); return pic(u)
def s5(t=None): t = t or SAYT["05"]; im = SP.render(TWO, NOTV, [robot(rec=1.5, at=(500, 975)), don(99, x=DX + 4, say=R.lips("10c_don", t))]); return bubble(im, "Great lighting.", chin(TWO, DX + 4), face540())
def green(im, cx, cy, r, a=.42):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); m = a * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / r ** 2)[..., None]; f = im.astype(np.float32); return (f * (1 - m) + (f / 255 * np.float32([170, 250, 160]) + np.float32([10, 24, 8])) * m).clip(0, 255).astype(np.uint8)
def s6(): return green(SP.render((180, 352, 4.5), TV, [don(96, pose="thumb/rest")]), 1080, 900, 760)          # he likes how it falls on him
def s7():
    C = (RX, 392, 3.95); im = SP.render(C, NOTV, [robot(rec=1.6, pose="shrug", **BAG)]); hy = S.to540((RX, RF - 235 * .48), C); return bubble(im, "Recipient: unknown.", S.to540(S.HEAD["antenna"], C), [(hy[0], hy[1], 50 * .48 * 3.95)], "antenna")
def s7b():                                                                                         # for the viewer only: the picture stands still on the bag
    C = (RX + 3, 385, 8.8); im = SP.render(C, NOTV, [robot(rec=1.6, dot=False, **BAG)]); s, c = F.surf(); c.set_source_rgb(.92, .97, .92)
    for x in (300, 340): c.rectangle(x, 560, 22, 72); c.fill()
    s.flush(); return F.over(im, s)
def s8a(): return SP.render(TWO, NOTV, [robot(rec=1.6, look=(0, 0), **BAG), don(98, pose="heart/rest")])
def s8b(): return SP.render(TWO, NOTV, [robot(rec=1.6, **BAG), don(96, lean=.075, tip=(RX - 1, ANT + 4), ang=-.71)])


# ---- opening B: the robot's screen is his mirror. Seen from inside it: his face is flat on the glass
def palm(im, x, y, z, flip=False, ang=0.0):
    (two, (cx, cf, cs), _) = GA.arms("don", "wave"); a = two[0]; al = a[..., 3] > 128; ys, xs = np.nonzero(al); t = ys.min(); h = int(100 * 8); skin = (a[..., 2].astype(int) - a[..., 0] > 40) & al; sy, sx = np.nonzero(skin); b = a[sy.min() - 24:sy.max() + 6, sx.min() - 24:sx.max() + 24].copy(); s, c = F.surf(); src = cairo.ImageSurface.create_for_data(np.ascontiguousarray(b), cairo.FORMAT_ARGB32, b.shape[1], b.shape[0])
    c.translate(x, y); c.rotate(ang); c.scale(-z if flip else z, z); c.set_source_surface(src, -b.shape[1] / 2, -b.shape[0] / 2); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); s.flush(); return F.over(im, s)
def lens(im, k=.32, cx=540, cy=800, r=760):                                                        # the bulge of the glass
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r; q = 1 - k * np.clip(1 - d, 0, 1) ** 1.2; return cv2.remap(im, (cx + (x - cx) * q).astype(np.float32), (cy + (y - cy) * q).astype(np.float32), cv2.INTER_CUBIC)
def inside(im, tint=.10):                                                                          # the edge of the robot's round screen, from within
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = ((x - 540) / 600) ** 6 + ((y - 860) / 900) ** 6; m = np.clip((d - .82) / .06, 0, 1)[..., None]; f = im * (1 - tint) + np.float32([70, 40, 20]) * tint; return (f * (1 - m) + np.float32([58, 32, 20]) * m).clip(0, 255).astype(np.uint8)
def b1():
    im = lens(SP.render((171, 326, 8.6), TV, [don(49)]), .34, 540, 760); g = np.full_like(im, 255); y, x = np.mgrid[0:H, 0:W]; m = (.60 * np.exp(-(((x - 540) / 230) ** 2 + ((y - 1190) / 120) ** 2)))[..., None]; im = (im * (1 - m) + g * m).astype(np.uint8)
    im = palm(im, 205, 1270, .95, False, .12); im = palm(im, 860, 1270, .95, True, -.12); im = inside(im); return lines(im, rays(540, 760, 470, 540, -2.9, -.25, 9), 11, (.95, .98, 1))
def b2(): return SP.render(TWO, NOTV, [robot(eyes="wide", lean=.13, whip=6), don(98, lean=.085, pose="rest")])
def b9():
    im = lens(SP.render((171, 330, 6.2), TV, [don(96)]), .22, 540, 760); p = cv2.warpAffine(pic(1.6), np.float32([[1.35, 0, -190], [0, 1.35, -620]]), (W, H)); p[:850] = 0; p[1400:] = 0; im = np.clip(im * .80 + np.clip(p.astype(int) - 120, 0, 255) * .55, 0, 255).astype(np.uint8); return inside(im, 0)


# ---- opening C: it comes so fast that its face arrives after it
def c1():
    im = SP.render(TWO, NOTV, [robot(x=RX - 2, lean=.24, eyes=(-.62,), whip=-16, head_rot=-.10, head_dx=-10), don(37, lean=-.055, x=DX - 1)]); return lines(im, [((1000, y), (1080, y + 3)) for y in (860, 1010, 1160)] + [((860, y), (1080, y + 3)) for y in (1762, 1786)], 10)
def c2(): return SP.render(TWO, NOTV, [robot(eyes=(.12,), whip=10, lean=-.05), don(96, lean=.01)])
def c9(): return lines(SP.render(TWO, NOTV, [robot(x=RX + 26, lean=.26, look=(1, 0), whip=-12), don(96, pose="rest/~point", turn=(0, .12))]), [((560, y), (640, y)) for y in (860, 1130)], 10)


ALL = {**{"01_%d" % n: (lambda n=n: first(n)) for n in range(6)}, "02": s2, "03a": s3a, "03b": s3b, "04": s4, "05": s5, "06": s6, "07a": s7, "07b": s7b, "08a": s8a, "08b": s8b}
def zones(q):
    """the app's zones at 1080x1920: which of the measured things enter one, and by how much"""
    n, x0, y0, x1, y1 = q; o = []
    if y0 < 240: o.append("top %d" % (240 - y0))
    if x1 > 940 and y1 > 760 and y0 < 1720: o.append("right %d" % (x1 - 940))
    if y1 > 1440: o.append("bottom %d" % (y1 - 1440))
    return o
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); import da_hand_gate as HG; ang = lambda s, e, w: math.degrees(math.acos(max(-1, min(1, ((s[0] - e[0]) * (w[0] - e[0]) + (s[1] - e[1]) * (w[1] - e[1])) / (math.dist(s, e) * math.dist(w, e))))))
    for n in sys.argv[2:] or ALL:
        LOG.clear(); cv2.imwrite(os.path.join(out, n + ".png"), ALL[n]()); print("==", n, flush=True)
        for q in LOG:
            if q[0] == "arm":
                _, s, e, w, d = q; print("   arm: bones %.1f %.1f units, elbow %d deg, reach %.2f, elbow over shoulder %d%% of a bone" % (math.dist(s, e) / 6, math.dist(e, w) / 6, ang(s, e, w), d, 100 * (s[1] - e[1]) / math.dist(s, e)))
                a1 = math.degrees(math.atan2(e[0] - s[0], e[1] - s[1])); a2 = math.degrees(math.atan2(w[0] - e[0], w[1] - e[1])) - a1; g = lambda p: (p[0] / 2, p[1] / 2); HG.ARMS[:] = [dict(s=g(s), e=g(e), h=g(w), a1=a1, a2=(a2 + 180) % 360 - 180, robot=False)]; HG.ARM_RULES[0] = True; HG.NO_HANDS[0] = True; print("   da_hand_gate:", HG.check() or "pass")
            else: print("   %-12s x %d-%d y %d-%d  %s" % (q[0], q[1], q[3], q[2], q[4], ", ".join(zones(q)) or "clear"))
        for g in GATE: print("   speech_gate:", g)
        GATE.clear()
    for n in ("10a_don", "10c_don", "10d_robot"): print("mouths", n, {k: v for k, v in sorted(R.visemes(n).items())})
