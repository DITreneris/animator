"""E04 board v2 (25 Dec): the shots the picked takes did not cover, built ONLY from existing art. Stills, no video.
  s13   1.3  Zoe walks past between Don and Benny, Don's phone down (shot list 1.3: "Don's phone not shown")
  s43   4.3  30b7 with the contract unsigned and the bagel guarantee seal (s2_guarantee_seal) in place of the wax seal
  s51b  5.1b the FIND sticker (E05's released design) pressed on the sign       NEEDS GEMINI: hand
  s53b  5.3b two passers-by: "Did you hear about UptimeZ?"
  s73   7.3  Don's fingertip on APPROVE                                         NEEDS GEMINI: hand
  s82   8.2  Don's sales sheet 0 -> 1
  s91   9.1  the office TV: Ruby and Dr. Otto (Ruby TV 1 hero, on main)
  s92   9.2  "Sell him."                                                        NEEDS GEMINI: pointing arm
  s101  10.1 Zoe again, Benny waves, the sticker on the sign (s101b: she is leaving, the wave is gone)
Hands: Don's press = gemini_hand_examples/don_D_basic r4c1, the Client's point = client_D_basic r2c2 (work-frame guides).
  python3 e04_new_shots_v2.py <out dir> [shot ...]"""
import math, os, sys
import cairo, cv2, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.normpath(os.path.join(HERE, "..", ".."))
for p in (os.path.join(S2, "split"), os.path.normpath(os.path.join(S2, "..", "src")), HERE): sys.path.insert(0, p)
import speech, speech_gate, s2_guarantee_seal as SEAL, s2_contract as K
from kit import Ctx
import e04_frames_v1 as F, e04_strip_exit_v1 as SX, e04_office_tv_v1 as OT
G = os.path.join(HERE, "set", "set_gemini"); W, H = 1080, 1920
HERO = os.environ.get("E04_HERO", "/home/claude/ag/e03/uptimez/season-2/ruby-tv/01-otto/film/ad/hero.png")  # on main
INK = (.15, .11, .10); HAND = os.path.join(S2, "characters/gemini_hand_examples")
rd = lambda p: cv2.resize(cv2.imread(os.path.join(G, p)), (W, H), interpolation=cv2.INTER_AREA)


def lay(base, rgba, x, y):
    h, w = rgba.shape[:2]; x, y = int(round(x)), int(round(y)); xs, ys, xe, ye = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if xe <= xs or ye <= ys: return base
    q = rgba[ys - y:ye - y, xs - x:xe - x].astype(np.float32); a = q[..., 3:] / 255
    base[ys:ye, xs:xe] = (q[..., :3] * a + base[ys:ye, xs:xe] * (1 - a)).astype(np.uint8); return base


def walker(base, who, frame, cx, h=680, feet=1632, front=None):
    """an NPC walk frame: 600-px canvas, 566-px body, feet on its bottom row; front: a mask that stays before it"""
    keep = base.copy(); z = cv2.cvtColor(np.array(Image.open(os.path.join(S2, "characters/npc_walkers", who, frame + ".png")).convert("RGBA")), cv2.COLOR_RGBA2BGRA)
    if who.startswith("crowd"):                                    # the crowd cut-outs carry a ragged white rim: eaten from the edge inwards, 5 px at most
        for _ in range(5):
            e = cv2.dilate((z[..., 3] < 60).astype(np.uint8), np.ones((3, 3), np.uint8)) & (z[..., 3] >= 60); e[int(z.shape[0] * .88):] = 0; z[..., 3][(e > 0) & (z[..., :3].min(2) > 150)] = 0
    s = h / 566; z[..., :3][z[..., 3] == 0] = 0; z[..., 3] = cv2.erode(z[..., 3], np.ones((3, 3), np.uint8)); pm = z.astype(np.float32); pm[..., :3] *= pm[..., 3:] / 255
    pm = cv2.resize(pm, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC).clip(0, 255); a = pm[..., 3:] / 255
    z = np.dstack([(pm[..., :3] / np.maximum(a, 1e-3)).clip(0, 255), pm[..., 3]]).astype(np.uint8)
    sh = np.zeros((H, W), np.uint8); cv2.ellipse(sh, (int(cx), feet - 6), (int(z.shape[1] * .42), int(h * .03)), 0, 0, 360, 255, -1)
    base[:] = (base * (1 - cv2.GaussianBlur(sh, (0, 0), 11)[..., None] / 255. * .35)).astype(np.uint8)
    lay(base, z, cx - z.shape[1] / 2, feet - z.shape[0])
    if front is not None: base[:] = (keep * front[..., None] + base * (1 - front[..., None])).astype(np.uint8)
    return base


def benny_waves(plate, box=(486, 696, 850, 1130), cx=690, empty=False):
    """Benny's body cell 9 (the wave) in place of the plate's Benny; behind him the empty kiosk, matched to the plate"""
    e = cv2.resize(cv2.imread(F.PLATE), (W, H)); e[1000:1130, 715:850] = e[1000:1130, 580:715]; x0, y0, x1, y1 = box; o = plate.astype(np.float32)
    k = np.zeros((H, W), np.float32); k[y0:y1, x0:x1] = 1; k = cv2.GaussianBlur(k, (15, 15), 0)[..., None]
    d = np.zeros((H, W, 3), np.float32)
    for ya, yb, ref in ((0, 1088, (slice(720, 1060), slice(455, 482))), (1088, H, (slice(1108, 1130), slice(440, 480)))):
        d[ya:yb] = o[ref].reshape(-1, 3).mean(0) - e[ref].reshape(-1, 3).mean(0)
    e2 = (e + d).clip(0, 255); out = (o * (1 - k) + e2 * k).astype(np.uint8)
    if empty: return out
    img, al = F.cell(os.path.join(S2, "characters/new_faces_library/bodies_v2/benny_09-16.jpg"), 0)
    img, al = img[:, ::-1].copy(), al[:, ::-1].copy()                 # mirrored: he waves with the hand of 1.1 (screen-left)
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]; pr = ((xx > 150) & (xx < 330) & (yy > 330)); wh = (pr & (img.min(2) > 236)).astype(np.uint8) * 255
    n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(wh, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))); wh = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
    img = cv2.inpaint(img, cv2.dilate(wh, np.ones((7, 7), np.uint8)), 4, cv2.INPAINT_TELEA)       # the apron's hand print off, as in 2.1 and 5.2 (D81)
    F.paste(out, img, al, cx - 36, 735, .92, clip_below=1097); return out


def find_sticker(c, x, y, r, rot=.14):
    """the FIND sticker as released in E05 (e05_stills_v1.otto, sticker=True), radius r"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(r / 47, r / 47)
    c.arc(5, 8, 47, 0, 7); c.set_source_rgba(.10, .08, .06, .35); c.fill()
    c.arc(0, 0, 47, 0, 7); c.set_source_rgb(.98, .80, .25); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4.5); c.stroke()
    c.arc(0, 0, 40, 0, 7); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(2); c.stroke()
    c.select_font_face("Lilita One"); c.set_font_size(34); e = c.text_extents("FIND"); c.move_to(-e.width / 2 - e.x_bearing, e.height / 2 - 5); c.set_source_rgb(*INK); c.show_text("FIND")
    c.set_source_rgb(.10, .62, .38); c.set_line_width(4); c.set_line_join(1); c.move_to(-24, 24); [c.line_to(*q) for q in ((-9, 24), (-4, 15), (3, 32), (8, 24), (24, 24))]; c.stroke()
    c.move_to(45, 13); c.line_to(13, 45); c.curve_to(14, 32, 18, 22, 22, 20); c.curve_to(28, 16, 36, 13, 45, 13); c.close_path(); c.set_source_rgb(1, .93, .66); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.4); c.stroke(); c.restore()


STICK = (572, 534, 58)          # on the sign's lower right corner: the bagel and the word stay clear


def stuck(img, lifted):
    s, c = F.surf(); find_sticker(c, STICK[0], STICK[1] - (SX.D * 2 if lifted else 0), STICK[2]); return F.over(img, s)


def hand_cell(sheet, box, up, bg=(222, 210, 205)):
    """a library hand cut from its flat ground, enlarged (a guide for the work frame, not a final hand)"""
    im = cv2.imread(os.path.join(HAND, sheet)); x0, y0, x1, y1 = box; im = cv2.resize(im[y0:y1, x0:x1], None, fx=up, fy=up, interpolation=cv2.INTER_CUBIC)
    im = cv2.bilateralFilter(im, 9, 40, 9); return im


def grab_skin(im, extra_white=False):
    """mask of the figure part: everything not ground, biggest piece, soft edge"""
    g = im[4, 4].astype(int); m = (np.abs(im.astype(int) - g).max(2) > 26).astype(np.uint8)
    n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + st[1:, 4].argmax()).astype(np.uint8) * 255
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m[:] = 0; cv2.drawContours(m, cs, -1, 255, -1); return cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)), (5, 5), 0)


def bubble(img, line, head, mouth, others, avoid, **kw):
    s, c = F.surf(); c.scale(2, 2); speech.series_look(); speech.TOP_FIRST[0] = False; box, tip = speech.draw(Ctx(c, 0), line, head, mouth, others=others, avoid=avoid + [speech_gate.RAIL], **kw); out = F.over(img, s)
    s5 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); arr = np.ndarray((960, 540, 4), np.uint8, s5.get_data()); arr[:] = cv2.cvtColor(cv2.resize(out, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2BGRA); s5.mark_dirty()
    print(line, "box", [round(v) for v in box], "tip", [round(v) for v in tip], "GATE", speech_gate.check(s5, box, tip, [head] + others, aim=kw.get("aim"), avoid=avoid)); return out


# ---------------------------------------------------------------- shots
def s13():
    p = rd("ic/39_take2.jpg"); q = rd("ic/43_take2.jpg")
    d = np.abs(cv2.GaussianBlur(p, (5, 5), 0).astype(int) - cv2.GaussianBlur(q, (5, 5), 0)).max(2); m = (d > 42).astype(np.uint8); m[:, 545:] = 0; m[:1000] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m[:] = 0; cv2.drawContours(m, cs, -1, 1, -1); don = cv2.GaussianBlur(m.astype(np.float32), (5, 5), 0)
    return walker(benny_waves(p), "waitress", "walk_L_02", 602, 660, front=don)


def s43():
    im = rd("frame0/30b7_frame0_bagels_wrap.jpg"); m = np.zeros((H, W), np.uint8); cv2.circle(m, (659, 1310), 47, 255, -1)
    g = im[1334:1394, 548:640]; dk = (cv2.cvtColor(g, cv2.COLOR_BGR2GRAY) < 215).astype(np.uint8); ln = np.zeros_like(dk)
    m[1334:1394, 548:640] = cv2.dilate(dk, np.ones((5, 5), np.uint8)) * 255; im = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
    s, c = F.surf(); c.set_source_rgb(*K.TEXT); c.set_line_width(4); c.move_to(566, 1391); c.line_to(632, 1354); c.stroke()
    c.set_source_rgb(*K.OUTLINE); c.set_line_width(4)
    c.save(); c.translate(659, 1308); c.rotate(-.35); SEAL.seal(c, 0, 0, 44, "bagel"); c.restore(); return F.over(im, s)


Z51 = 1.5


def s51b(hand=True):
    im = benny_waves(SX.load("43_take2.jpg"), empty=True); M = np.float32([[Z51, 0, 400 - 330 * Z51], [0, Z51, 740 - 440 * Z51]]); im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    x, y = M @ np.float32([STICK[0], STICK[1], 1]); s, c = F.surf(); find_sticker(c, x, y, STICK[2] * Z51 * 1.15); im = F.over(im, s)
    return don_press(im, x + 22, y + 52, -2.35, 6.0) if hand else im


def don_press(im, tx, ty, ang, up):
    """Don's pressing hand (don_D_basic r4c1), mirrored to come from the right; tip at (tx, ty); the sleeve runs out of frame"""
    # cell crop: his forearm, hand and index on the wall button, in sheet pixels; the button is masked out
    x0, y0 = 186, 1070; h = hand_cell("don_D_basic.png", (x0, y0, 292, 1142), up); hs = cv2.cvtColor(h, cv2.COLOR_BGR2HSV)
    skin = ((hs[..., 0] < 22) & (hs[..., 1] > 55) & (hs[..., 2] > 120)).astype(np.uint8)
    n, l, st, _ = cv2.connectedComponentsWithStats(skin); skin = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
    skin = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8)); body = cv2.dilate(skin, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))
    ys, xs = np.nonzero(skin); tip = (xs.max(), int(ys[xs == xs.max()].mean())); wy = ys[xs < xs.min() + 14]; wr = (xs.min(), float(wy.mean())); ax = math.atan2(tip[1] - wr[1], tip[0] - wr[0])
    # flat, clean guide: skin tone, its own dark lines, one ink edge
    g = cv2.cvtColor(h, cv2.COLOR_BGR2GRAY); flat = h.copy(); flat[body > 0] = (150, 192, 244); dark = ((g < 120) & (skin > 0)).astype(np.uint8); flat[dark > 0] = (24, 30, 40)
    edge = body - skin; flat[edge > 0] = (24, 30, 40); flat = cv2.GaussianBlur(flat, (5, 5), 0)
    a = cv2.GaussianBlur(body * 255, (5, 5), 0); R = np.float32([[1, 0], [0, -1]]); rot = lambda t: np.float32([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    L = rot(ang) @ R @ rot(-ax); T = np.float32([tx, ty]) - L @ np.float32(tip); M = np.hstack([L, T[:, None]]).astype(np.float32)
    wrist = L @ np.float32(wr) + T; u = np.float32([math.cos(ang), math.sin(ang)]); nrm = np.float32([-u[1], u[0]]); s, c = F.surf(); w0, w1 = 88, 128; far = wrist - u * 1300; p0 = wrist + u * 6
    pts = [p0 + nrm * w0, p0 - nrm * w0, far - nrm * w1, far + nrm * w1]; c.move_to(*map(float, pts[0])); [c.line_to(*map(float, p)) for p in pts[1:]]; c.close_path(); c.set_source_rgb(.97, .97, .95); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    q = p0 - u * 62; c.move_to(*map(float, q + nrm * (w0 + 4))); c.line_to(*map(float, q - nrm * (w0 + 4))); c.set_line_width(6); c.stroke()
    al = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_AREA)[..., None] / 255.; co = cv2.warpAffine(flat, M, (W, H), flags=cv2.INTER_AREA)
    im = (co * al + im * (1 - al)).astype(np.uint8); return F.over(im, s)


def s53b():
    im = stuck(SX.lift(SX.load("43_take2.jpg")), True); walker(im, "crowd/blonde_trench", "walk_L_04", 835, 650, 1475); walker(im, "crowd/cap_guy", "walk_L_02", 610, 680, 1500)
    return bubble(im, "Did you hear about UptimeZ?", (304, 496, 30), (292, 519), [(350, 337, 46), (404, 500, 34)], [(48, 96, 286, 185)], aim=(276, 516), pin=(22, 439, 257, 526))


def paper(c, x0, y0, x1, y1):
    c.save(); c.translate(10, 14); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgba(.1, .07, .05, .25); c.fill(); c.restore()
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgb(*K.FRONT); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()


def desk():
    im = rd("office/47_take2.jpg")[1318:1408, 30:640]; return cv2.GaussianBlur(cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 3)


def text(c, t, x, y, size, col, font="Inter", bold=1):
    c.select_font_face(font, 0, bold); c.set_font_size(size); e = c.text_extents(t); c.move_to(x - e.width / 2 - e.x_bearing, y); c.set_source_rgb(*col); c.show_text(t)


def s73(hand=True):
    im = desk(); s, c = F.surf(); paper(c, 110, 130, 900, 2000)
    import e04_sign_insert_v1 as SI_; SI_.head_word(c, 180, 246, 84, 5)
    for k, y in enumerate(range(376, 480, 44)): c.move_to(180, y); c.line_to(820 - (150 if k == 3 else 0), y); c.set_source_rgb(*K.TEXT); c.set_line_width(7); c.stroke()
    c.move_to(540, 684); c.line_to(600, 684); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); SEAL.seal(c, 760, 640, 82, "bagel")
    F.U.rr(c, 180, 830, 640, 210, 34); c.set_source_rgb(.10, .62, .38); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); text(c, "APPROVE", 500, 968, 104, (1, 1, 1))
    for y in (1140, 1184, 1228, 1272): c.move_to(180, y); c.line_to(820, y); c.set_source_rgb(*K.TEXT); c.set_line_width(7); c.stroke()
    im = F.over(im, s); src = rd("insert/49_take1.jpg"); f = src[840:1075, 190:640]            # his flourish, from the picked signing take
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); sk = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)[..., 1] > 80; a = ((205 - g.astype(np.float32)) / 90).clip(0, 1); a[sk] = 0; n, l, st, _ = cv2.connectedComponentsWithStats((a > .15).astype(np.uint8)); a[l != 1 + st[1:, 4].argmax()] = 0; a[:, 372:] = 0
    lay(im, np.dstack([np.full_like(f, 38), (a * 255).astype(np.uint8)]), 178, 545); return don_press(im, 610, 1006, -2.25, 9.5) if hand else im


def s82(n=1, new=True):
    im = desk(); s, c = F.surf(); F.U.rr(c, 130, 300, 780, 1080, 40); c.set_source_rgb(.55, .33, .18); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); paper(c, 175, 370, 865, 1330)
    F.U.rr(c, 390, 262, 260, 108, 26); c.set_source_rgb(.62, .64, .68); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    text(c, "SALES", 520, 535, 120, INK); c.new_path(); text(c, str(n), 520, 900, 400, (.82, .56, .06) if n else (.62, .58, .52))
    for k in range(5):
        x, y = 262 + k * 129, 1110
        if k >= n: F.U.rr(c, x - 50, y - 50, 100, 100, 14); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        else: c.new_path(); c.arc(x, y, 56, 0, 7); c.set_source_rgb(.98, .72, .10); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.set_line_width(13); c.set_line_cap(1); c.new_path(); c.move_to(x - 25, y + 2); c.line_to(x - 6, y + 22); c.line_to(x + 27, y - 22); c.set_source_rgb(1, 1, 1); c.stroke()
    for y in (1215, 1262): c.move_to(215, y); c.line_to(825, y); c.set_source_rgb(*K.TEXT); c.set_line_width(6); c.stroke()
    return F.over(im, s)


def strap(im, line, y):
    """the show's caption strap, row `strap` (cream, a red bar, Inter bold 44): Ruby is the host, so no name"""
    s, c = F.surf(); c.select_font_face("Inter", 0, 1); c.set_font_size(44); e = c.text_extents(line); w = e.width + 76; x = 470 - w / 2
    c.rectangle(x, y, w, 88); c.set_source_rgb(1, .97, .90); c.fill(); c.rectangle(x, y, 16, 88); c.set_source_rgb(.68, .06, .15); c.fill(); c.move_to(x + 40 - e.x_bearing, y + 60); c.set_source_rgb(*INK); c.show_text(line); return F.over(im, s)


def s91():
    im = cv2.imread(HERO); return im


def tv(img, pic):
    q = OT.screen_quad(img); h, w = pic.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q)
    a = cv2.GaussianBlur(cv2.warpPerspective(np.full((h, w), 255, np.uint8), M, (W, H)), (3, 3), 0)[..., None] / 255.; return (img * (1 - a) + cv2.warpPerspective(pic, M, (W, H), flags=cv2.INTER_AREA) * .94 * a).astype(np.uint8)


def s92(arm=True):
    im = rd("office/47_take2.jpg"); hero = cv2.imread(HERO); pic = tv_wide(hero); im = tv(im, pic)
    if arm: im = point_arm(im)
    if arm == "work": return im
    return bubble(im, "Sell him.", (268, 455, 52), (300, 477), [(407, 576, 40)], [(62, 100, 474, 360)], aim=(310, 480))


def tv_wide(hero):
    """the TV's 16:9: the hero in a gold-framed panel over the studio, as tv_stills_v1.tv_ruby_mention does it"""
    bg = cv2.resize(cv2.imread(os.path.join(S2, "split/studio_downtime_C_v3.png")), (W, H))[500:1108].copy(); z = 608 / 860.; p = cv2.resize(hero[320:1180], None, fx=z, fy=z, interpolation=cv2.INTER_AREA); x = (W - p.shape[1]) // 2
    bg[:, x:x + p.shape[1]] = p[:608]; cv2.rectangle(bg, (x - 4, -10), (x + p.shape[1] + 3, 620), (92, 184, 219), 9); return bg


def point_arm(im):
    """work-frame guide: his screen-left arm off the armrest and up, the index at the TV (hand: client_D_basic r2c2)"""
    wall = im[1230, 250].tolist(); poly = np.int32([(352, 1070), (372, 1040), (420, 1025), (446, 1100), (440, 1262), (352, 1262)]); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [poly], 255); im[m > 0] = wall
    s, c = F.surf(); C = lambda p, w, col: (c.set_source_rgb(*col), c.set_line_width(w), c.move_to(*p[0]), [c.line_to(*q) for q in p[1:]], c.stroke()); c.set_line_join(1); c.set_line_cap(0)
    c.rectangle(414, 1000, 36, 240); c.set_source_rgb(.20, .13, .10); c.fill(); c.rectangle(382, 1212, 22, 92); c.set_source_rgb(.42, .42, .45); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); F.U.rr(c, 347, 1174, 90, 38, 6); c.set_source_rgb(.10, .08, .08); c.fill()
    c.set_line_cap(1); shirt = tuple(float(v) / 255 for v in im[1120, 520, ::-1]); skin = (.90, .64, .49)
    c.move_to(470, 1022); c.curve_to(430, 1090, 432, 1170, 446, 1216); c.line_to(480, 1216); c.line_to(480, 1022); c.close_path(); c.set_source_rgb(*shirt); c.fill(); c.move_to(440, 1100); c.curve_to(430, 1150, 436, 1190, 446, 1216); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    el = (282, 1128); wr = (296, 985)
    c.move_to(el[0] - 38, el[1] + 8); c.line_to(wr[0] - 25, wr[1]); c.line_to(wr[0] + 25, wr[1]); c.line_to(el[0] + 40, el[1] - 36); c.line_to(el[0] + 44, el[1] + 34); c.curve_to(el[0], el[1] + 50, el[0] - 30, el[1] + 40, el[0] - 38, el[1] + 8); c.close_path(); c.set_source_rgb(*skin); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.move_to(478, 1014); c.curve_to(420, 1024, 380, 1050, 318, 1082); c.line_to(322, 1172); c.curve_to(380, 1168, 420, 1160, 446, 1140); c.set_source_rgb(*shirt); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); C([(346, 1070), (350, 1170)], 4, INK); im = F.over(im, s)
    h = hand_cell("client_D_basic.png", (316, 488, 364, 537), 6); a = grab_skin(h); hs = cv2.cvtColor(h, cv2.COLOR_BGR2HSV); z = 2.1 / 6
    th = math.radians(108); R = np.float32([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]]) * z; at = np.float32([h.shape[1] - 6, h.shape[0] * .56]); T = np.float32([wr[0], wr[1] + 6]) - R @ at; M = np.hstack([R, T[:, None]])
    al = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_AREA)[..., None] / 255.; return (cv2.warpAffine(h, M, (W, H), flags=cv2.INTER_AREA) * al + im * (1 - al)).astype(np.uint8)


def s101():
    return walker(stuck(SX.lift(benny_waves(SX.load("43_take2.jpg"))), True), "waitress", "cup_walk_L_02", 430, 660, 1480)


def s101b():
    return walker(stuck(SX.lift(SX.load("43_take2.jpg")), True), "waitress", "cup_walk_L_04", 120, 660, 1480)


ALL = dict(s13=s13, s43=s43, s51b=s51b, s51b_nohand=lambda: s51b(False), s53b=s53b, s73=s73, s82a=lambda: s82(0), s82=s82, s91=lambda: strap(s91(), "This man changed my life!", 1330), s92=s92, s101=s101, s101b=s101b)
if __name__ == "__main__":
    od = sys.argv[1]
    if sys.argv[2:] == ["work"]:                                     # the Gemini work frames (orders 51-53)
        for n, im in (("51_sticker_work", s51b()), ("52_approve_work", s73()), ("53_sell_him_work", s92("work"))): cv2.imwrite(os.path.join(od, n + ".png"), im)
        sys.exit()
    for n in sys.argv[2:] or ALL: cv2.imwrite(os.path.join(od, n + ".png"), ALL[n]())
