"""GOOD MORNING, RUBY! — HERO SAVES TWO. Rough cut v1 (19 Dec): Tomas's clips v1-v4, the two Runway clips (shot 4 the
rescue, shot 6 the interview) and the Ruby studio shots from board v1. 1080x1920, 30 fps, ~24 s, no sound.
Run: python3 ruby_tv_hero_cut_v1.py <dir with v1..v4.mp4> <dir with shot4_hero.mp4, shot6_interview.mp4> <out.mp4>"""
import sys, subprocess, cv2, numpy as np, cairo
import ruby_tv_hero_lib as L
from ruby_tv_hero_lib import W, H, INK, font, bgra, over, graphics, letterbox, screen_layer, ruby_wide, mic_hand

L.SRC, RW, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FPS = 30
CR_NEWS = "EXPLOSION AT UPTIMEZ HQ  ·  TWO SAVED  ·  THRONE UNHARMED  ·  REVIEW STILL TOMORROW  ·  "
CR_MISS = "DON, CEO  ·  LAST SEEN NEAR THE COFFEE MACHINE  ·  "


def crawl_strip(text):
    s0 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); c0 = cairo.Context(s0); font(c0, 30)
    tw = int(c0.text_extents(text).x_advance) + 1
    reps = W // tw + 2
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, tw * reps, 56); c = cairo.Context(s)
    c.set_source_rgb(1, 1, 1); c.paint(); font(c, 30); c.set_source_rgb(*INK)
    for k in range(reps):
        c.move_to(k * tw, 39); c.show_text(text)
    return bgra(s, tw * reps, 56)[..., :3], tw


class Clip:
    def __init__(self, path):
        cap = cv2.VideoCapture(path); self.fps = cap.get(cv2.CAP_PROP_FPS); self.f = []
        while True:
            ok, im = cap.read()
            if not ok: break
            self.f.append(im)

    def at(self, t):
        return self.f[min(len(self.f) - 1, int(round(t * self.fps)))]


clips = {n: Clip(f"{L.SRC}/{n}.mp4") for n in ("v1", "v2", "v3", "v4")}
clips["hero"] = Clip(f"{RW}/shot4_hero.mp4")
clips["inter"] = Clip(f"{RW}/shot6_interview.mp4")


def full(f):
    return letterbox(f) if f.shape[1] > f.shape[0] else cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC)


IY = 420                                          # the interview window: full width, under the band and strap


def interview_frame(f):
    """3:4 Runway clip as broadcast footage, the full width at y 420 on Ruby's red (as v4): her whole head and the
    extinguisher in, the portrait clear of the band, her mouth at y ~1340."""
    fh = int(W * f.shape[0] / f.shape[1])
    bg = np.zeros((H, W, 3), np.uint8); bg[:] = (int(L.RED_SH[2] * 255), int(L.RED_SH[1] * 255), int(L.RED_SH[0] * 255))
    bg[IY:IY + fh] = cv2.resize(f, (W, fh), interpolation=cv2.INTER_CUBIC)
    g = (int(L.GOLD[2] * 255), int(L.GOLD[1] * 255), int(L.GOLD[0] * 255))
    cv2.rectangle(bg, (0, IY + fh), (W, IY + fh + 5), g, -1)
    return bg


crop, cm = mic_hand()
sc = 1.0
crop = cv2.resize(crop, None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)[:, ::-1]
cm = cv2.resize(cm, None, fx=sc, fy=sc)[:, ::-1].astype(np.float32) / 255


def lay_mic(img, k):
    """Ruby's hand and mic slide in from the right edge over 0.3 s; the mic head stops right of Pam's mouth
    (x ~840-960, y ~1240-1350), clear of her face."""
    h, w = cm.shape
    X = 800 + int(300 * max(0.0, 1 - k / 9) ** 2)
    Y = 1205
    xs, xe = max(0, X), min(W, X + w)
    if xe <= xs: return img
    a = cm[:, xs - X:xe - X][..., None]
    roi = img[Y:Y + h, xs:xe]
    img[Y:Y + h, xs:xe] = (roi * (1 - a) + crop[:, xs - X:xe - X] * a).astype(np.uint8)
    return img


# Ruby stills (one render each); the opening screen plays v4 live, behind her
r06, her06 = ruby_wide("R06", split=True)
miss = screen_layer("missing")
r01e = ruby_wide("R01", miss, face="empathy")
r01 = ruby_wide("R01", miss)
r09 = ruby_wide("R09")
r16 = ruby_wide("R16", live=False)

# (kind, source, in, seconds, layer kwargs, crawl)
SHOTS = [
    ("open", "v4", 0.40, 2.0, dict(strap=""), CR_NEWS),
    ("clip", "v1", 1.50, 1.7, dict(strap="UPTIMEZ HQ · 6TH FLOOR"), CR_NEWS),
    ("clip", "v4", 0.50, 2.6, dict(strap="THE MOMENT OF THE BLAST"), CR_NEWS),
    ("clip", "v2", 0.20, 2.2, dict(strap="STAFF RESPONDS"), CR_NEWS),
    ("clip", "hero", 1.00, 3.0, dict(strap="HERO SAVES TWO"), CR_NEWS),
    ("clip", "v3", 0.80, 2.4, dict(strap="THE INVESTOR AND THE CLIENT: SAFE"), CR_NEWS),
    ("inter", "inter", 0.60, 4.0, dict(strap="\u201cSOME BLOW UP. OTHERS PUT OUT FIRES.\u201d", quote=True), CR_NEWS),
    ("still", r01e, 0, 1.2, dict(strap="", band="SADLY..."), CR_MISS),
    ("still", r01, 0, 1.6, dict(strap="", band="AND NOW: WEATHER!"), CR_MISS),
    ("still", r09, 0, 2.0, dict(strap="SEE YOU ON GOOD MORNING, RUBY!", band="GOOD MORNING, RUBY!"), CR_NEWS),
    ("still", r16, 0, 1.2, dict(strap="", band="GOOD MORNING, RUBY!", live=False), CR_NEWS),
]

ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
strips = {t: crawl_strip(t) for t in (CR_NEWS, CR_MISS)}
n = 0
for kind, src, tin, dur, kw, cr in SHOTS:
    layer = graphics(crawl=" ", **kw)
    strip, tw = strips[cr]
    frames = int(round(dur * FPS))
    for i in range(frames):
        t = tin + i / FPS
        if kind == "open":
            img = (over(r06, screen_layer("blast", clips["v4"].at(t))) * (1 - her06) + r06 * her06).astype(np.uint8)
        elif kind == "clip":
            img = full(clips[src].at(t))
        elif kind == "inter":
            img = lay_mic(interview_frame(clips["inter"].at(t)), i)
        else:
            z = 1.0 + 0.03 * i / frames
            M = cv2.getRotationMatrix2D((W * 0.40, H * 0.44), 0, z)
            img = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR)
        img = over(img, layer)
        off = (n * 6) % tw
        img[306:362] = strip[:, off:off + W]
        ff.stdin.write(img.tobytes()); n += 1
ff.stdin.close(); ff.wait()
print("frames", n, "seconds", n / FPS)
