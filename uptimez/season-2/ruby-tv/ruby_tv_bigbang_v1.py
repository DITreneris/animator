"""GOOD MORNING, RUBY! — BREAKING: the Big Bang. Rough TV cut v1 (19 Dec) from Tomas's four rough clips + the Ruby library.
Run: python3 ruby_tv_bigbang_v1.py <dir with v1..v4.mp4> <out.mp4>"""
import sys, math, subprocess, cv2, numpy as np, cairo

SRC, OUT = sys.argv[1], sys.argv[2]
LIB = "../characters/ruby_library/"
W, H, FPS = 1080, 1920, 30
RED, RED_SH, GOLD, CREAM, INK = (0.68, 0.07, 0.16), (0.46, 0.04, 0.11), (0.86, 0.72, 0.44), (0.97, 0.92, 0.84), (0.16, 0.10, 0.08)

# shot list: (source, in, out, strap) ; source "ruby:<id>" = a still from the Ruby library with a slow push
SHOTS = [
    ("v1", 1.50, 3.20, "UPTIMEZ HQ · 6TH FLOOR"),          # A 0:01 joke: the coffee machine blows (lands at 0:00.5)
    ("v4", 0.50, 3.10, "THE MOMENT OF THE BLAST"),          # B the wide, letterboxed as broadcast footage; smoke fills
    ("v2", 0.20, 2.60, "STAFF RESPONDS"),                   # C Pam and the extinguisher by the throne
    ("v3", 0.80, 4.70, "THE INVESTOR AND THE CLIENT LEAVE"),# D Father and the Client; smoke wipes the frame
    ("ruby:R05", 0, 1.8, ""),            # E Ruby, BREAKING face, finger up
    ("ruby:R06", 0, 2.4, ""),            # F Ruby, ON AIR smile, OK: chaos under a perfect smile
]
CRAWL = "EXPLOSION AT UPTIMEZ HQ  ·  COFFEE MACHINE: NO COMMENT  ·  THRONE UNHARMED  ·  REVIEW STILL TOMORROW  ·  "


def font(c, size, face="Inter", bold=1):
    c.select_font_face(face, 0, bold); c.set_font_size(size)


def sunrise(c, x, y, r):
    c.save(); c.translate(x, y)
    c.set_source_rgb(*GOLD)
    for i in range(7):
        a = math.pi + math.pi * (i + 0.5) / 7
        c.move_to(r * 1.18 * math.cos(a), r * 1.18 * math.sin(a)); c.line_to(r * 1.6 * math.cos(a), r * 1.6 * math.sin(a))
        c.set_line_width(r * 0.16); c.stroke()
    c.arc(0, 0, r, math.pi, 2 * math.pi); c.close_path(); c.fill()
    c.set_source_rgb(*RED); c.arc(0, 0, r * 0.55, math.pi, 2 * math.pi); c.close_path(); c.fill()
    c.restore()


def surface_to_bgra(s):
    a = np.ndarray((H, W, 4), np.uint8, s.get_data(), 0, (s.get_stride(), 4, 1)).copy()
    return a


def graphics(strap):
    """The static broadcast layer (top, under the platforms' title bar; the bottom quarter stays clear)."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    y0 = 196
    c.set_source_rgb(*RED); c.rectangle(0, y0, W, 100); c.fill()
    c.set_source_rgb(*GOLD); c.rectangle(0, y0 + 100, W, 6); c.fill()
    sunrise(c, 70, y0 + 66, 26)
    font(c, 54, "Lilita One", 0); c.set_source_rgb(1, 1, 1); c.move_to(124, y0 + 70); c.show_text("BREAKING NEWS")
    c.set_source_rgb(0.95, 0.20, 0.20); c.rectangle(W - 232, y0 + 26, 104, 50); c.fill()
    font(c, 30); c.set_source_rgb(1, 1, 1); c.move_to(W - 215, y0 + 62); c.show_text("LIVE")
    c.set_source_rgb(0.10, 0.10, 0.14); c.rectangle(W - 120, y0 + 26, 100, 50); c.fill()
    font(c, 28); c.set_source_rgb(1.0, 0.35, 0.35); c.move_to(W - 110, y0 + 61); c.show_text("06:59")
    if strap:
        font(c, 30); e = c.text_extents(strap)
        c.set_source_rgba(*CREAM, 0.96); c.rectangle(24, y0 + 170, e.width + 40, 52); c.fill()
        c.set_source_rgb(*INK); c.move_to(44, y0 + 206); c.show_text(strap)
    return surface_to_bgra(s)


def crawl_strip():
    font_s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); fc = cairo.Context(font_s); font(fc, 30)
    tw = int(fc.text_extents(CRAWL).x_advance) + 1
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, tw * 2, 56); c = cairo.Context(s)
    c.set_source_rgb(1, 1, 1); c.paint()
    font(c, 30); c.set_source_rgb(*INK)
    for k in range(2):
        c.move_to(k * tw, 39); c.show_text(CRAWL)
    a = np.ndarray((56, tw * 2, 4), np.uint8, s.get_data(), 0, (s.get_stride(), 4, 1)).copy()
    return a[..., :3], tw


def over(base, layer):
    a = layer[..., 3:4].astype(np.float32) / 255.0                   # cairo is premultiplied
    return (base * (1 - a) + layer[..., :3]).astype(np.uint8)


def letterbox(frame):
    """16:9 footage as a broadcast picture inside the 9:16 frame, on Ruby's red: cropped to the throne, the desk and the
    smoke's side (x 250-1000 of 1280), as big as the width allows."""
    bg = np.zeros((H, W, 3), np.uint8); bg[:] = (int(RED_SH[2] * 255), int(RED_SH[1] * 255), int(RED_SH[0] * 255))
    sx0, sx1 = 250, 1000
    crop = frame[:, sx0:sx1]
    fh = int(W * crop.shape[0] / crop.shape[1])
    y = 470
    bg[y:y + fh] = cv2.resize(crop, (W, fh), interpolation=cv2.INTER_CUBIC)
    g = (int(GOLD[2] * 255), int(GOLD[1] * 255), int(GOLD[0] * 255))
    cv2.rectangle(bg, (0, y - 6), (W, y - 1), g, -1)
    cv2.rectangle(bg, (0, y + fh), (W, y + fh + 5), g, -1)
    return bg


def ruby_wide(rid):
    """Ruby smaller in frame (Tomas 19 Dec): the library pose is a MEDIUM (z 1.6); the wide shot (z 1.0) is our rig in the
    same pose, same face, same studio, with the library's Gemini picture scaled 1/1.6 and laid over its own region (the
    hands and props are Gemini's; head top and legs, outside the medium, are the rig's)."""
    sys.path.insert(0, "../../src")
    import host_s2 as Hs
    from kit import Ctx
    import canon_enforce as ch
    ch.setup()
    spec = [sp for sp in Hs.R_POSES if sp[0] == rid][0]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf); k = Ctx(c, 0); c.scale(2, 2)
    Hs.studio_ruby2(k, live=spec[7], screens=False)
    Hs.draw_r_pose(k, Hs.RUBY_X, Hs.RUBY_FEET, Hs.RUBY_S, spec)
    base = np.ndarray((H, W, 4), np.uint8, surf.get_data(), 0, (surf.get_stride(), 4, 1))[..., :3].copy()
    lib = cv2.imread(LIB + "ruby_" + rid + ".png")
    M = np.float32([[1 / 1.6, 0, 142.5], [0, 1 / 1.6, 600.0]])     # medium (focus 240,600, z 1.6) -> wide (z 1.0)
    warped = cv2.warpAffine(lib, M, (W, H), flags=cv2.INTER_AREA)
    mask = np.zeros((H, W), np.float32)
    mask[600 + 12:min(H, 600 + 1200) - 12, 142 + 12:817 - 12] = 1.0
    mask = cv2.GaussianBlur(mask, (0, 0), 6)[..., None]
    return (base * (1 - mask) + warped * mask).astype(np.uint8)


caps = {}
def src_frame(name, t):
    if name not in caps:
        cap = cv2.VideoCapture(f"{SRC}/{name}.mp4")
        fr = []
        while True:
            ok, f = cap.read()
            if not ok: break
            fr.append(f)
        caps[name] = fr
    fr = caps[name]
    return fr[min(len(fr) - 1, int(round(t * 24)))]


crawl, tw = crawl_strip()
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
n = 0
for src, tin, tout, strap in SHOTS:
    layer = graphics(strap)
    still = None
    if src.startswith("ruby:"):
        still = ruby_wide(src[5:])
    frames = int(round((tout - tin) * FPS))
    for i in range(frames):
        t = tin + i / FPS
        if still is not None:
            z = 1.0 + 0.04 * i / frames                       # a slow push in, toward her face
            M = cv2.getRotationMatrix2D((W * 0.40, H * 0.42), 0, z)
            img = cv2.warpAffine(still, M, (W, H), flags=cv2.INTER_LINEAR)
        else:
            f = src_frame(src, t)
            img = letterbox(f) if f.shape[1] > f.shape[0] else cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC)
        img = over(img, layer)
        off = int(n * 6) % tw                              # the crawl, 180 px/s
        img[306:362] = crawl[:, off:off + W]
        ff.stdin.write(img.tobytes()); n += 1
ff.stdin.close(); ff.wait()
print("frames", n, "seconds", n / FPS)
