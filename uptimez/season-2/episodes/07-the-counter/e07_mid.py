"""E07 shots 4-5b, drawn (no Gemini): Father sees her finger through the glass; "How many people?"; the robot turns to Pam: "One person."
  python3 e07_mid.py <out dir>   -> the stills"""
import sys; OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e07/mid"; sys.argv = ["x"]
import e07_start_end as EN, cv2, os, numpy as np, cairo, math
P, GA, SP, S, HN = EN.P, EN.GA, EN.SP, EN.S, EN.HN; F, TV = EN.F, EN.TV; HERE = P.HERE; GREEN = (.10, .62, .38)
sys.path.insert(0, os.path.join(HERE, "../../reactions")); import reaction_library_v2 as RL, bp_set as bs
KW, KH = 1080, 1920


def mono(im, line, tip, dx=0): return S.bubble(im, line, tip, "antenna", dx)
def tall(im, line, tip, dx=0):
    """the robot's row (`antenna`) in two short lines: no wall for one long one beside her"""
    if S.MUTE[0]: return im
    a = np.dstack([im, np.full((KH, KW), 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, KW, KH); c = cairo.Context(f); c.scale(2, 2); k = P.kit.Ctx(c, 0); rows, size, font, bw, bh = S.speech._metrics(k, line.upper(), True, 130)
    x = max(20, tip[0] - bw / 2 + dx); y = tip[1] - 14 - bh; S.speech._paint(k, (x, y, x + bw, y + bh), tip, rows, size, font, True); f.flush(); return a[..., :3].copy()
def side(im, line, tip, x0, y0):
    """row `side`: a box on clear wall, the tail on his cheek"""
    if S.MUTE[0]: return im
    a = np.dstack([im, np.full((KH, KW), 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, KW, KH); c = cairo.Context(f); c.scale(2, 2); k = P.kit.Ctx(c, 0); rows, size, font, bw, bh = S.speech._metrics(k, line, False, 150)
    S.speech._paint(k, (x0 - bw, y0, x0, y0 + bh), tip, rows, size, font, False); f.flush(); return a[..., :3].copy()


def pam(k, face="stare", look=(.7, .6), x=None): GA.armless_only(k, "pam", x or EN.PAM, F, .62, face, look)


def shot4a(state="TO"):
    """the library's close-up, a little nearer (less wall over his head), its wall as cool as the office behind the glass"""
    im = RL.close("father", state); h = im.astype(int); w = (h[..., 2] - h[..., 0] > 5) & (h[..., 2] - h[..., 0] < 26) & (h[..., 1] > 130) & (h[..., 1] < 190); m = cv2.GaussianBlur(cv2.morphologyEx(w.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)).astype(np.float32), (3, 3), 0)[..., None]
    im = (im + m * np.array((21, -7, -17))).clip(0, 255).astype(np.uint8); z = 1.16; return cv2.warpAffine(im, np.float32([[z, 0, 540 * (1 - z)], [0, z, 1000 * (1 - z) - 90]]), (KW, KH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
PRESS = {"down": False, "pop": 1.0}          # what the button and the number do on this drawing (hit)
def hit(age):
    """age: seconds since the last touch -> the button in and lit for two drawings, the number jumps and settles"""
    PRESS.update(down=0 <= age < .16, pop=1.15 if 0 <= age < .08 else 1.07 if .08 <= age < .16 else 1.0)


RED, DARK = (.86, .13, .17), (.56, .05, .09)
def button(c, x, y, w, h, down=False, word="MENTION", dx=0.0):
    """the button on her screen (Tomas, 27 Dec 18:15: "what is she pressing? the screen?"): centre x, top y. down: pushed in, lit"""
    r = h * .28; d = h * .13; sh = lambda v: (c.new_path(), c.arc(x - w / 2 + r, v + r, r, math.pi, 1.5 * math.pi), c.arc(x + w / 2 - r, v + r, r, 1.5 * math.pi, 0), c.arc(x + w / 2 - r, v + h - r, r, 0, .5 * math.pi), c.arc(x - w / 2 + r, v + h - r, r, .5 * math.pi, math.pi), c.close_path())
    if not down: sh(y + d); c.set_source_rgb(*DARK); c.fill()
    v = y + (d if down else 0); sh(v); c.set_source_rgb(*((1, .36, .30) if down else RED)); c.fill(); c.select_font_face("Inter", 0, 1); c.set_font_size(h * .5); e = c.text_extents(word); z = min(1, w * (.86 - 2 * abs(dx)) / e.width); c.set_font_size(h * .5 * z); e = c.text_extents(word); c.move_to(x + dx * w - e.width / 2 - e.x_bearing, v + h / 2 - e.y_bearing - e.height / 2); c.set_source_rgb(1, 1, 1); c.show_text(word)


def count(im, n, cam, lap, z=13.0, dy=-5.0, dx=1.0, word=None, white=235):
    """her screen: the button under the fingers, the number below it; only on the white, so hands stay in front"""
    a = np.full((KH, KW, 4), 255, np.uint8); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, KW, KH); c = cairo.Context(f); u = lap[2] * cam[2]; x, y = S.to540((lap[0] + dx * lap[2], lap[1] + dy * lap[2]), cam); c.scale(2, 2); button(c, S.to540((lap[0], 0), cam)[0], S.to540((0, lap[1] - 31.2 * lap[2]), cam)[1], 40 * u, 12.2 * u, PRESS["down"], dx=.09)          # the word right of her fingertip
    c.select_font_face("Inter", 0, 1); c.set_font_size(z * u * PRESS["pop"]); e = c.text_extents(n); c.set_source_rgb(*GREEN); c.move_to(x - e.width / 2 - e.x_bearing, y); c.show_text(n); f.flush()
    m = im.min(2) > white; box = np.zeros_like(m); q = lambda px, py: [int(2 * v) for v in S.to540((px, py), cam)]; (x0, y0), (x1, y1) = q(lap[0] - 24 * lap[2], lap[1] - 33 * lap[2]), q(lap[0] + 24 * lap[2], lap[1] - 3 * lap[2]); box[max(0, y0):y1, max(0, x0):x1] = True; m = (cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & box; im = im.copy(); im[m] = np.minimum(im, a[..., :3])[m]; return im


CAMW = (762, 285, 2.6); EN.CAM = CAMW; EN.DAD["x"] = 826                 # one camera, one desk, one place for the laptop: every picture of shots 4 and 5a
GLASS_DAD = dict(x=760, head=239, s=.42); STACK = 206                    # in the window: his mark; the raised blinds' lower edge
GRIP = dict(crop=(626, 626), head=(422, 284), u=4.47, ring=(767, 325), poly=[(655, 185), (700, 166), (768, 168), (856, 232), (878, 290), (868, 420), (886, 436), (906, 640), (886, 744), (806, 806), (738, 800), (672, 750), (660, 690), (694, 560), (706, 440), (722, 398), (676, 390), (662, 330), (656, 250)])


def grip():
    """Father's left hand round a thin thing at head height: library C, cell 3,3 (his comb), the comb left out; flat, in the rig's colours, as EN.arm"""
    if "grip" not in EN._C:
        x, y = GRIP["crop"]; q = cv2.imread(os.path.join(GA.PIC, "father_gemini/library_v1/father_library_C_personal.png"))[y:y + 316, x:x + 316]; u = cv2.GaussianBlur(cv2.resize(q, None, fx=6, fy=6, interpolation=cv2.INTER_CUBIC), (0, 0), 1.9).astype(int); B, G, R = u[..., 0], u[..., 1], u[..., 2]
        m = np.zeros(u.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(GRIP["poly"]) * 2], 1); red = (R > 170) & (G < 90) & (m > 0); vel = (R > 84) & (R < 160) & (R - G > 58) & (G < 60) & (m > 0); skin = (R > 190) & (R - B > 34) & (G > 120) & (m > 0); E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
        skin = skin | (cv2.dilate(red.astype(np.uint8), E(17)) > 0) & (m > 0); fill = (skin | vel).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(fill); fill = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 900]).astype(np.uint8)
        reg = cv2.dilate(cv2.morphologyEx(np.pad(fill, 60), cv2.MORPH_CLOSE, E(31)), E(29))[60:-60, 60:-60]; sm = lambda a, z: np.clip((cv2.GaussianBlur(a.astype(np.float32), (0, 0), z) - .5) * 2.2 + .5, 0, 1); A, f, sk = sm(reg, 2.0)[..., None], sm(fill, 1.5)[..., None], (cv2.dilate((skin & (fill > 0)).astype(np.uint8), E(5)) > 0)[..., None]; col = lambda t: np.array(t[::-1]) * 255
        EN._C["grip"] = np.ascontiguousarray(np.dstack([(col(P.kit.INK) * (1 - f) + (col(EN.DC.SKIN_F) * sk + col(EN.DC.VELVET) * (1 - sk)) * f) * A, A * 255])).clip(0, 255).astype(np.uint8)
    return EN._C["grip"]


def in_window(k, state, hand=None):
    """Father inside the office, close to the glass, drawn after the pane so he keeps his colours; hand: None, or how far he has pulled the cord (0..1)"""
    import bp_set as bs; E = RL.E; who = dict(E.WHO["father"]); gx, gy, gw, gh = bs.OFFICE_GLASS; c = k.c; c.save(); c.rectangle(gx + 1, STACK, gw - 2, gy + gh - STACK - 1); c.clip(); E.WHO["father"].update(GLASS_DAD); s = GLASS_DAD["s"]
    try:
        with GA.armless(): ring, EN.DC.RING_ON[0] = EN.DC.RING_ON[0], False; hx, hy = E.watcher(k, "father", state, "b")["head"]; EN.DC.RING_ON[0] = ring
        big, EN.DAD["s"] = EN.DAD["s"], s; c.save(); c.translate(2 * hx, 0); c.scale(-1, 1); EN.lay(k, (hx, hy), "hang"); c.restore()
        if hand is None: EN.lay(k, (hx, hy), "hang")
        else:
            z = s / GRIP["u"]; at = lambda p: (hx + (p[0] - GRIP["head"][0]) * z, hy + (p[1] - GRIP["head"][1]) * z + 13 * hand); X, Y = at((668, 250)); c.set_line_width(1.5); c.set_source_rgb(.30, .30, .30); c.move_to(X, STACK - 4); c.line_to(X, Y + 26); c.stroke(); c.arc(X, Y + 28, 2.6, 0, 7); c.set_source_rgb(.55, .57, .60); c.fill_preserve(); c.set_source_rgb(*P.kit.INK); c.set_line_width(1); c.stroke()
            sh, el = (hx + 40 * s, hy + 57 * s), at((775, 720)); c.set_line_cap(1); c.set_line_width(33 * s); c.set_source_rgb(*P.kit.INK); c.move_to(*sh); c.line_to(*el); c.stroke(); c.set_line_width(26 * s); c.set_source_rgb(*EN.DC.VELVET); c.move_to(*sh); c.line_to(*el); c.stroke()          # the upper arm: from his shoulder to the elbow
            a = grip(); c.save(); c.translate(hx, hy + 13 * hand); c.scale(z / 2, z / 2); c.set_source_surface(cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]), -GRIP["head"][0] * 2, -GRIP["head"][1] * 2); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore(); EN.DC.ring(k, *at(GRIP["ring"]), .5 * s)
        EN.DAD["s"] = big
    finally: E.WHO["father"].update(who)
    c.rectangle(gx, gy, 802 - gx, gh); c.clip(); c.set_source_rgba(.80, .86, .92, .08); c.paint(); c.restore()


def shot4b(n="1,014", tap=0.0, state="ON", down=0.0, hand=None, word="MENTIONS", look=(.7, .6)):
    """where he is and what he watches, in one frame (eyes plan, 4 and 9: watcher and watched together; never a view he cannot have). down 0..1: the blinds he lets down; they are closed in every later shot"""
    import bp_set as bs; HN.left_points(); keep = bs.BLINDS[0], bs.INSIDE[0]; wall = lambda k: (k.c.set_source_rgb(.50, .54, .57), k.c.rectangle(*bs.OFFICE_GLASS), k.c.fill(), k.c.set_source_rgba(1, 1, 1, .20), k.c.move_to(790, 314), k.c.line_to(822, 314), k.c.line_to(852, 190), k.c.line_to(820, 190), k.c.close_path(), k.c.fill())
    draw = lambda who: SP.render(CAMW, TV, [lambda k: S.laptop(k.c, *EN.LAP, "", ""), lambda k: HN.mug(k, 722, S.DESK + 8), lambda k: GA.lay(k, "pam", "type/press", EN.PAM, F, .62, turn=(0, tap))], behind=who + [lambda k: pam(k, look=look)])
    try:
        im = None
        if down < 1: bs.BLINDS[0], bs.INSIDE[0] = "raised", wall; im = draw([lambda k: in_window(k, state, hand)])
        if down > 0:
            bs.BLINDS[0], bs.INSIDE[0] = keep; shut = draw([])
            if down >= 1: im = shut
            else: y0, y1 = (int(2 * S.to540((0, v), CAMW)[1]) for v in (STACK, 312)); y = int(y0 + (y1 - y0) * down); d = cv2.absdiff(im, shut).max(2) > 6; im[:y] = shut[:y]; ink = [int(v * 255) for v in P.kit.INK[::-1]]; bar = lambda a, b, v: im.__setitem__(np.s_[a:b], np.where(d[a:b, :, None], np.array(v, np.uint8), im[a:b])); bar(y - 20, y + 6, ink); bar(y - 15, y + 1, (196, 204, 204))
    finally: bs.BLINDS[0], bs.INSIDE[0] = keep
    return count(im, n, CAMW, EN.LAP, word=word)


def shot5a(n="1,015", look=(-1, .1), say=True, tap=0.0, plook=(.7, .6)):
    HN.left_points()
    def dad(k):
        with GA.armless():
            keep, EN.DC.RING_ON[0] = EN.DC.RING_ON[0], False
            try: EN.HEAD["at"] = EN.DC.father(k, EN.DAD["x"], EN.DAD["feet"], EN.DAD["s"], look=look)["head"]
            finally: EN.DC.RING_ON[0] = keep
        EN.lay(k, EN.HEAD["at"], "hang"); s = EN.DAD["s"]; hx, hy = EN.HEAD["at"]; EN.DC.ring(k, hx + 310 / EN.U * s, hy + 788 / EN.U * s, .5 * s); c = k.c; c.save(); c.translate(2 * hx, 0); c.scale(-1, 1); EN.lay(k, (hx, hy), "hang"); c.restore()
    im = SP.render(EN.CAM, TV, [lambda k: S.laptop(k.c, *EN.LAP, "", ""), lambda k: HN.mug(k, 722, S.DESK + 8), lambda k: GA.lay(k, "pam", "type/press", EN.PAM, F, .62, turn=(0, tap))], behind=[lambda k: pam(k, look=plook), dad])
    im = count(im, n, EN.CAM, EN.LAP)
    if not say: return im
    hx, hy = S.to540(EN.HEAD["at"], EN.CAM); return side(im, "How many people?", (hx - 67, hy + 30), hx - 80, hy - 16)


ROB = (620, F - 5, .56); CAM5 = (701, 294, 2.2)          # behind Don's mark: when he steps in, he hides it
def shoes(c, x):
    """Don's trousers end in shoes (the mute test: "a cardboard box")"""
    for sx in (-14, 14): c.save(); c.translate(x + sx, F + 5); c.scale(13.5, 5); c.arc(0, 0, 1, math.pi, 0); c.line_to(1.02, .55); c.line_to(-1.02, .55); c.close_path(); c.restore(); c.set_source_rgb(.13, .10, .10); c.fill_preserve(); c.set_source_rgb(*P.kit.INK); c.set_line_width(1.7); c.stroke()


def shot5b(look=(1, .1), lean=0.0, say=False, don=None, tap=0.0, plook=(.7, .6), point=None, n="1,016", roll=0.0):
    """the robot and Pam; don: x of Don stepping in front of the robot. look: the robot's eyes; lean: its whole body toward her, radians; roll: how far it has come to her; point: its far arm up, one finger, "one"; radians it still has to rise (None: at its side)"""
    HN.left_points(); keep = S.CU.ROBOT; at = (ROB[0] + roll, *ROB[1:]); S.CU.ROBOT = at; rb = S.robot(None, look, pose="none/rest" if point is not None else "rest/none" if don else "rest")
    def arm(k):
        if point is None: return
        c = k.c; c.save(); c.translate(at[0], at[1]); c.rotate(lean); c.translate(-at[0], -at[1]); GA.lay(k, "robot", "count/none", *at, turn=(point, 0)); c.restore()
    def robot(k): c = k.c; c.save(); c.translate(at[0], at[1]); c.rotate(lean); c.translate(-at[0], -at[1]); rb(k); c.restore()
    def boss(k):
        q = HN.DON["x"]; HN.DON["x"] = don
        try: HN.don(k); shoes(k.c, don)
        finally: HN.DON["x"] = q
    try: im = SP.render(CAM5, TV, [lambda k: S.laptop(k.c, 771, S.DESK + 2, .92, "", "", GREEN), lambda k: HN.mug(k, 719, S.DESK + 8), lambda k: GA.lay(k, "pam", "type/press", 696, F, .62, turn=(0, tap)), arm], behind=[lambda k: pam(k, x=696, look=plook), robot] + ([boss] if don else []))
    finally: S.CU.ROBOT = keep
    im = count(im, n, CAM5, (771, S.DESK + 2, .92), dx=1.5)
    if not say: return im
    r = 292 * ROB[2]; return tall(im, "One person.", S.to540((at[0] + r * math.sin(lean), ROB[1] - r * math.cos(lean)), CAM5), -22)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n, im in (("4a", shot4a()), ("4b", shot4b(word="MENTIONED.")), ("4c", shot4b(state="TO", hand=0.0, tap=-.10)), ("4d", shot4b("1,015", down=1, word="MENTIONED.")), ("5a", shot5a("1,015", look=(-.8, .9), tap=-.10, plook=(1, 0))), ("5a2", shot5a("1,016", look=(-.7, 1.1), say=False)),
                  ("5b1", shot5b((.2, -.2), -.03)), ("5b2", shot5b((1, .3), .09, True, point=0.0, roll=8)), ("5b3", shot5b((1, .3), 0, don=616))): cv2.imwrite("%s/%s.png" % (OUT, n), im)
