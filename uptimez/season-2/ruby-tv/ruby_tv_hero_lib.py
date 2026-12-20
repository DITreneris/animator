"""HERO SAVES TWO: shared drawing for the board and the cut (graphics, the Ruby WIDE composite, the set screen)."""
import sys, os, math, cv2, numpy as np, cairo

SRC = None                      # the dir with v1..v4.mp4; set by the caller
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../src"))
LIB = os.path.join(HERE, "../characters/ruby_library/")
W, H = 1080, 1920
RED, RED_SH, GOLD, CREAM, INK = (0.68, 0.07, 0.16), (0.46, 0.04, 0.11), (0.86, 0.72, 0.44), (0.97, 0.92, 0.84), (0.16, 0.10, 0.08)

import host_s2 as Hs
from kit import Ctx
import canon_enforce as ch
ch.setup()


def font(c, size, face="Inter", bold=1):
    c.select_font_face(face, 0, bold); c.set_font_size(size)


def bgra(s, w=W, h=H):
    return np.ndarray((h, w, 4), np.uint8, s.get_data(), 0, (s.get_stride(), 4, 1)).copy()


def over(base, layer):
    a = layer[..., 3:4].astype(np.float32) / 255.0
    return (base * (1 - a) + layer[..., :3]).astype(np.uint8)


def sunrise(c, x, y, r):
    c.save(); c.translate(x, y); c.set_source_rgb(*GOLD)
    for i in range(7):
        a = math.pi + math.pi * (i + 0.5) / 7
        c.move_to(r * 1.18 * math.cos(a), r * 1.18 * math.sin(a)); c.line_to(r * 1.6 * math.cos(a), r * 1.6 * math.sin(a))
        c.set_line_width(r * 0.16); c.stroke()
    c.arc(0, 0, r, math.pi, 2 * math.pi); c.close_path(); c.fill()
    c.set_source_rgb(*RED); c.arc(0, 0, r * 0.55, math.pi, 2 * math.pi); c.close_path(); c.fill()
    c.restore()


STRAP_DY = [0]                         # v2.2: the strap moves down under a taller (64 px) ticker


def graphics(strap, band="BREAKING NEWS", live=True, crawl=None, quote=False, by=None, off=False, sub=None):
    """The broadcast layer, as cut v2 (top, under the platforms' bar; the bottom quarter stays clear)."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    y0 = 196
    sd = STRAP_DY[0]
    if off:                                   # v2 (cold test 3/3: the grey LIVE did not read): the band itself goes off air
        band = "OFF AIR"
    c.set_source_rgb(*((0.22, 0.21, 0.23) if off else RED)); c.rectangle(0, y0, W, 100); c.fill()
    c.set_source_rgb(*GOLD); c.rectangle(0, y0 + 100, W, 6); c.fill()
    sunrise(c, 70, y0 + 66, 26)
    font(c, 54, "Lilita One", 0); c.set_source_rgb(1, 1, 1); c.move_to(124, y0 + 70); c.show_text(band)
    c.set_source_rgb(*((0.95, 0.20, 0.20) if live else (0.32, 0.30, 0.30))); c.rectangle(W - 232, y0 + 26, 104, 50); c.fill()
    font(c, 30); c.set_source_rgb(*((1, 1, 1) if live else (0.55, 0.53, 0.53))); c.move_to(W - 215, y0 + 62); c.show_text("LIVE")
    c.set_source_rgb(0.10, 0.10, 0.14); c.rectangle(W - 120, y0 + 26, 100, 50); c.fill()
    font(c, 28); c.set_source_rgb(1.0, 0.35, 0.35); c.move_to(W - 110, y0 + 61); c.show_text("07:00")
    c.set_source_rgb(1, 1, 1); c.rectangle(0, 306, W, 56 + sd); c.fill()
    font(c, 30); c.set_source_rgb(*INK); c.move_to(24, 345)
    c.show_text(crawl or "EXPLOSION AT UPTIMEZ HQ  ·  TWO SAVED  ·  THRONE UNHARMED  ·  REVIEW STILL TOMORROW")
    if strap:
        font(c, 40 if quote else 30, "Lilita One" if quote else "Inter", 0 if quote else 1)
        e = c.text_extents(strap); hgt = 70 if quote else 52
        c.set_source_rgba(*CREAM, 0.96); c.rectangle(24, y0 + 170 + sd, e.width + 40, hgt); c.fill()
        if quote:
            c.set_source_rgb(*RED); c.rectangle(24, y0 + 170 + sd, 8, hgt); c.fill()
        c.set_source_rgb(*INK); c.move_to(44, y0 + 170 + sd + (50 if quote else 36)); c.show_text(strap)
    if sub:                                   # v2.2: Ruby's words as she says them (the take's own text, lesson 47);
        font(c, 38, "Inter", 1)               # up to two rows, in the strap's place
        words, rows, row = sub.split(" "), [], ""
        for wd in words:
            if row and c.text_extents(row + " " + wd).width > W - 110:
                rows.append(row); row = wd
            else:
                row = (row + " " + wd).strip()
        rows.append(row)
        rows = rows[-2:]
        wmax = max(c.text_extents(r).width for r in rows)
        c.set_source_rgba(*CREAM, 0.97); c.rectangle(24, y0 + 168 + sd, wmax + 44, 14 + 50 * len(rows)); c.fill()
        c.set_source_rgb(*RED); c.rectangle(24, y0 + 168 + sd, 8, 14 + 50 * len(rows)); c.fill()
        c.set_source_rgb(*INK)
        for k, r in enumerate(rows):
            c.move_to(46, y0 + 168 + sd + 47 + 50 * k); c.show_text(r)
    if by:                                    # v2: who said it (cold test: the hero had no name on screen)
        font(c, 28, "Inter", 1); e = c.text_extents(by)
        yb = y0 + 170 + sd + (70 if quote else 52)
        c.set_source_rgb(*RED); c.rectangle(24, yb, e.width + 36, 44); c.fill()
        c.set_source_rgb(1, 1, 1); c.move_to(42, yb + 31); c.show_text(by)
    return bgra(s)


def letterbox(frame):
    bg = np.zeros((H, W, 3), np.uint8); bg[:] = (int(RED_SH[2] * 255), int(RED_SH[1] * 255), int(RED_SH[0] * 255))
    crop = frame[:, 250:1000]
    fh = int(W * crop.shape[0] / crop.shape[1]); y = 470
    bg[y:y + fh] = cv2.resize(crop, (W, fh), interpolation=cv2.INTER_CUBIC)
    g = (int(GOLD[2] * 255), int(GOLD[1] * 255), int(GOLD[0] * 255))
    cv2.rectangle(bg, (0, y - 6), (W, y - 1), g, -1); cv2.rectangle(bg, (0, y + fh), (W, y + fh + 5), g, -1)
    return bg


def src_frame(name, t):
    cap = cv2.VideoCapture(f"{SRC}/{name}.mp4"); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, f = cap.read()
    return f


def src_full(name, t):
    f = src_frame(name, t)
    return letterbox(f) if f.shape[1] > f.shape[0] else cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC)


# ---- the studio wall screen (a set layer behind Ruby, right of her; clear of the rail: x < 940) ----
SCR = (596, 560, 330, 300)            # x, y, w, h at 1080x1920


def don_portrait():
    import acts_ob
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 400, 800); c = cairo.Context(s)
    c.set_source_rgb(0.86, 0.88, 0.92); c.paint()
    acts_ob.don(Ctx(c, 0), 200, 780, 1.0)
    return bgra(s, 400, 800)[400:640, 80:320, :3]              # head and shoulders


def screen_layer(kind, still=None):
    x, y, w, h = SCR
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(*INK); c.rectangle(x - 10, y - 10, w + 20, h + 20); c.fill()
    c.set_source_rgb(*GOLD); c.rectangle(x - 6, y - 6, w + 12, h + 12); c.fill()
    lay = bgra(s)
    pic = np.zeros((h, w, 3), np.uint8)
    if kind == "missing":
        pic[:] = (60, 40, 36)
        p = cv2.resize(don_portrait(), (int(h * 0.74), int(h * 0.74)), interpolation=cv2.INTER_AREA)
        py, px = 10, (w - p.shape[1]) // 2
        pic[py:py + p.shape[0], px:px + p.shape[1]] = p
    else:
        pic[:] = cv2.resize(still, (w, h), interpolation=cv2.INTER_AREA)
    t = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); tc = cairo.Context(t)
    if kind == "missing":
        tc.set_source_rgb(*RED); tc.rectangle(0, h * 0.76, w, h * 0.24); tc.fill()
        font(tc, h * 0.15, "Lilita One", 0); e = tc.text_extents("MISSING")
        tc.set_source_rgb(1, 1, 1); tc.move_to((w - e.width) / 2, h * 0.94); tc.show_text("MISSING")
    else:
        tc.set_source_rgb(*RED); tc.rectangle(0, h * 0.80, w, h * 0.20); tc.fill()
        font(tc, h * 0.11, "Lilita One", 0); e = tc.text_extents("UPTIMEZ HQ")
        tc.set_source_rgb(1, 1, 1); tc.move_to((w - e.width) / 2, h * 0.95); tc.show_text("UPTIMEZ HQ")
    pic = over(pic, bgra(t, w, h))
    lay[y:y + h, x:x + w, :3] = pic; lay[y:y + h, x:x + w, 3] = 255
    return lay


# ---- Ruby WIDE: rig + library (as cut v2), a set screen behind her, an optional face from the rig ----
def _render(spec, ruby=True, face=None, shot=None):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf); k = Ctx(c, 0); c.scale(2, 2)
    if shot:
        fx, fy, z = shot; c.translate(270, 480); c.scale(z, z); c.translate(-fx, -fy)
    Hs.studio_ruby2(k, live=spec[7], screens=False)
    if ruby:
        sp = list(spec)
        if face: sp[4] = face
        Hs.draw_r_pose(k, Hs.RUBY_X, Hs.RUBY_FEET, Hs.RUBY_S, tuple(sp))
    return bgra(surf)[..., :3]


def ruby_wide(rid, screen=None, face=None, live=None, split=False):
    """split=True: return (picture without a screen, her mask) so a moving screen can be laid in per frame."""
    spec = list([sp for sp in Hs.R_POSES if sp[0] == rid][0])
    if live is not None: spec[7] = live
    spec = tuple(spec)
    fx, fy, z = (290, 606, 1.36) if rid in ("R02", "R04") else Hs.SHOTS["medium"]
    plain, base = _render(spec, ruby=False), _render(spec)
    lib = cv2.imread(LIB + "ruby_" + rid + ".png")
    M = np.float32([[1 / z, 0, 2 * fx - 540 / z], [0, 1 / z, 2 * fy - 960 / z]])
    warped = cv2.warpAffine(lib, M, (W, H), flags=cv2.INTER_AREA)
    x0, x1 = int(2 * fx - 540 / z), int(2 * fx + 540 / z); y0, y1 = int(2 * fy - 960 / z), int(2 * fy + 960 / z)
    box = np.zeros((H, W), np.float32); box[max(0, y0) + 12:min(H, y1) - 12, max(0, x0) + 12:min(W, x1) - 12] = 1
    box = cv2.GaussianBlur(box, (0, 0), 6)
    img = (base * (1 - box[..., None]) + warped * box[..., None]).astype(np.uint8)
    if face:                                               # the rig's face over the library's (same pose, same head)
        fb = _render(spec, face=face)
        cx, cy = int(2 * fx + (463 - 540) / z), int(2 * fy + (413 - 960) / z)
        fm = np.zeros((H, W), np.float32)
        cv2.ellipse(fm, (cx, cy - int(28 / z * 1.6)), (int(215 / z), int(225 / z)), 0, 0, 360, 1, -1)   # up: the brows inside, the mic out
        chin = np.zeros((H, W), np.float32)
        cv2.ellipse(chin, (cx, cy + int(56 / z * 1.6)), (int(150 / z), int(96 / z)), 0, 0, 360, 1, -1)   # the open smile's chin
        sat = cv2.cvtColor(warped, cv2.COLOR_BGR2HSV)[..., 1]
        chin *= (cv2.erode((sat > 70).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)           # not the mic (grey, black)
        fm = np.maximum(fm, chin)
        fm = cv2.GaussianBlur(fm, (0, 0), 4)[..., None]
        img = (img * (1 - fm) + fb * fm).astype(np.uint8)
    if screen is not None or split:                        # the set screen goes behind her: only where she is not
        pm = _render(spec, ruby=False, shot=(fx, fy, z))
        ml = (cv2.absdiff(lib, pm).max(axis=2) > 28).astype(np.uint8) * 255
        ml = cv2.morphologyEx(ml, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        ml = cv2.warpAffine(ml, M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255 * box
        mr = (cv2.absdiff(base, plain).max(axis=2) > 8).astype(np.uint8) * 255      # the rig's own silhouette (hair too)
        near = cv2.dilate(mr, np.ones((61, 61), np.uint8)).astype(np.float32) / 255   # Gemini's hands and props: near her
        mr = cv2.dilate(mr, np.ones((11, 11), np.uint8)).astype(np.float32) / 255
        her = cv2.GaussianBlur(np.maximum(ml * near, mr), (0, 0), 1.2)[..., None]  # Gemini's repainted sky is not her
        if split:
            return img, her
        img = (over(img, screen) * (1 - her) + img * her).astype(np.uint8)
    return img


def placeholder(title, lines, base=None):
    img = np.zeros((H, W, 3), np.uint8); img[:] = (52, 58, 66)
    if base is not None:
        img = (base * 0.35 + img * 0.65).astype(np.uint8)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(6); c.set_dash([24, 16]); c.rectangle(60, 470, W - 120, 1000); c.stroke()
    font(c, 64, "Lilita One", 0); c.set_source_rgb(1, 0.86, 0.5); c.move_to(100, 600); c.show_text(title)
    font(c, 38, "Inter", 0); c.set_source_rgb(1, 1, 1)
    for i, ln in enumerate(lines):
        c.move_to(100, 690 + i * 58); c.show_text(ln)
    return over(img, bgra(s))


def mic_hand():
    """Ruby's forearm, watch, ruby nails and mic from R02 (Gemini's hand, approved in the library), as a cut-out.
    A rough polygon around forearm, watch, hand and mic seeds GrabCut; the skyline and blouse stay out."""
    lib = cv2.imread(LIB + "ruby_R02.png")
    x0, y0, x1, y1 = 540, 560, 960, 1020
    crop = lib[y0:y1, x0:x1].copy()
    seed = np.full(crop.shape[:2], cv2.GC_BGD, np.uint8)
    poly = np.array([(0, 285), (85, 270), (150, 250), (195, 235), (205, 125), (240, 60), (290, 15), (350, 25),
                     (375, 80), (360, 140), (365, 250), (300, 250), (330, 300), (320, 395), (290, 400), (275, 440),
                     (200, 440), (190, 395), (150, 395), (125, 400), (85, 395), (0, 385)], np.int32)
    cv2.fillPoly(seed, [poly], cv2.GC_PR_FGD)
    core = np.zeros_like(seed); cv2.fillPoly(core, [poly], 1)
    seed[cv2.erode(core, np.ones((25, 25), np.uint8)) > 0] = cv2.GC_FGD
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(crop, seed, None, bg, fg, 5, cv2.GC_INIT_WITH_MASK)
    m = np.where((seed == cv2.GC_FGD) | (seed == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.GaussianBlur(m, (0, 0), 1.0)
    return crop, m


def interview(base=None):
    img = placeholder("TO GENERATE: PAM, THE INTERVIEW", ["Pam close, chest up, in the blown office:", "soot on her face, extinguisher on her",
                       "shoulder; throne + REVIEW TOMORROW and", "OUR FIRST CLIENT behind her (left half).",
                       "Faces x < 470 (540 scale), y < 720.", "Ruby's mic enters from the right edge."], base)
    crop, m = mic_hand()
    s = 1.6
    crop = cv2.resize(crop, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); m = cv2.resize(m, None, fx=s, fy=s)
    crop, m = crop[:, ::-1], m[:, ::-1]                     # flipped: from screen right, the mic toward Pam's mouth
    h, w = m.shape
    X, Y = W - w + 40, 880
    xs, ws = max(0, X), min(W, X + w) - max(0, X)
    roi = img[Y:Y + h, xs:xs + ws]; a = (m[:, xs - X:xs - X + ws].astype(np.float32) / 255)[..., None]
    img[Y:Y + h, xs:xs + ws] = (roi * (1 - a) + crop[:, xs - X:xs - X + ws] * a).astype(np.uint8)
    return img


