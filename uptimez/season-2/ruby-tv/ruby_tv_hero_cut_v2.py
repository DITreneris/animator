"""GOOD MORNING, RUBY! — HERO SAVES TWO. Cut v2 (19 Dec grill): Ruby voices the report (voice C, four lines, TV-news
pauses), her mouth from phonemes (host_s2.TALK, voices/visemes_v2.json), the SADLY beat held for its line, the mic's edge
cleaned, 7a's smile trace covered (the whole face is the rig's on every talking frame). Cut v1 stays as it was.
Run: python3 ruby_tv_hero_cut_v2.py <dir with v1..v4.mp4> <runway dir> <out.mp4> [timing.json]"""
import sys, os, json, subprocess, cv2, numpy as np, cairo
import ruby_tv_hero_lib as L
from ruby_tv_hero_lib import W, H, INK, font, bgra, over, graphics, letterbox, screen_layer, ruby_wide, mic_hand

L.SRC, RW, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30
CR_NEWS = "EXPLOSION AT UPTIMEZ HQ  ·  TWO SAVED  ·  THRONE UNHARMED  ·  REVIEW STILL TOMORROW  ·  "
CR_MISS = "DON, CEO  ·  LAST SEEN NEAR THE COFFEE MACHINE  ·  "
VIS = json.load(open(os.path.join(HERE, "voices/visemes_v2.json")))
TAKES = json.load(open(os.path.join(HERE, "voices/takes_v2.json")))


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


IY = 420


def interview_frame(f):
    fh = int(W * f.shape[0] / f.shape[1])
    bg = np.zeros((H, W, 3), np.uint8); bg[:] = (int(L.RED_SH[2] * 255), int(L.RED_SH[1] * 255), int(L.RED_SH[0] * 255))
    bg[IY:IY + fh] = cv2.resize(f, (W, fh), interpolation=cv2.INTER_CUBIC)
    g = (int(L.GOLD[2] * 255), int(L.GOLD[1] * 255), int(L.GOLD[0] * 255))
    cv2.rectangle(bg, (0, IY + fh), (W, IY + fh + 5), g, -1)
    return bg


crop, cm = mic_hand()
cm = cv2.erode(cm, np.ones((5, 5), np.uint8))                    # v2: no cream rim round the flag
crop, cm = crop[:, ::-1], cm[:, ::-1].astype(np.float32) / 255


def lay_mic(img, k):
    h, w = cm.shape
    X = 800 + int(300 * max(0.0, 1 - k / 9) ** 2)
    Y = 1205
    xs, xe = max(0, X), min(W, X + w)
    if xe <= xs: return img
    a = cm[:, xs - X:xe - X][..., None]
    roi = img[Y:Y + h, xs:xe]
    img[Y:Y + h, xs:xe] = (roi * (1 - a) + crop[:, xs - X:xe - X] * a).astype(np.uint8)
    return img


def talking(rid, face, live=None, split=False):
    """{viseme: picture} for a still of Ruby. The base is board v1's (library + the rig's face patch); the mouth area is
    found by redrawing (lesson 349): every pixel any mouth changes against the rig's resting face, plus the ON AIR star
    smile (the library's own), dilated 7 px. Only that area takes the rig's speaking mouth; the mic and the rest stay."""
    spec = [sp for sp in L.Hs.R_POSES if sp[0] == rid][0]
    if live is not None:
        spec = list(spec); spec[7] = live; spec = tuple(spec)
    got = ruby_wide(rid, face=face, live=live, split=split)
    base, her = (got if split else (got, None))
    rig = {}
    for v in L.Hs.VISEMES:
        L.Hs.TALK[0] = None if v == "X" else v
        try:
            rig[v] = L._render(spec, face=face)
        finally:
            L.Hs.TALK[0] = None
    area = np.zeros(base.shape[:2], np.uint8)
    for v in L.Hs.VISEMES:
        area |= (cv2.absdiff(rig[v], rig["X"]).max(axis=2) > 8)
    if face != "onair":                                          # the library's star smile under another resting mouth
        L.Hs.TALK[0] = None
        area |= (cv2.absdiff(L._render(spec, face="onair"), rig["X"]).max(axis=2) > 8)
    area = cv2.dilate(area, np.ones((15, 15), np.uint8))
    other = cv2.dilate((cv2.absdiff(rig["X"], base).max(axis=2) > 30).astype(np.uint8), np.ones((5, 5), np.uint8))
    other &= ~cv2.dilate((cv2.absdiff(rig["A"], rig["X"]).max(axis=2) > 8).astype(np.uint8), np.ones((3, 3), np.uint8))
    area = (area & (1 - other)).astype(np.float32)               # not where the rig and the picture disagree (the mic)
    area = cv2.GaussianBlur(area, (0, 0), 1.5)[..., None]
    mic = None
    if any(p[1] in ("mic", "mic_low") for p in spec[8]):
        # The mic is in front of her chin. Where the rig drew ITS mic (a different shape) the rig is redrawn without it
        # (skin, chin, the same mouth); then the library's own mic goes on top, below her lips.
        lib = ruby_wide(rid, live=live)
        noprop = list(spec); noprop[8] = []; noprop = tuple(noprop)
        rig_mic = (cv2.absdiff(rig["X"], L._render(noprop, face=face)).max(axis=2) > 8).astype(np.uint8)
        rmd = cv2.dilate(rig_mic, np.ones((13, 13), np.uint8))
        top = np.zeros_like(rmd); top[:1000] = 1                   # above y 1000: her chin and mouth (the rig, bare)
        rm = cv2.GaussianBlur((rmd * top).astype(np.float32), (0, 0), 1.0)[..., None]
        hsv = cv2.cvtColor(lib, cv2.COLOR_BGR2HSV)
        lib_mic = ((hsv[..., 1] < 60) & ((hsv[..., 2] < 90) | (hsv[..., 2] > 170))).astype(np.uint8)
        band = np.zeros_like(lib_mic); band[985:1000, 355:515] = 1  # the mesh's top, just under her lips
        low = np.zeros_like(lib_mic); low[1000:1250, 330:540] = 1  # below: the library's mic, flag and hand, whole
        lm = (cv2.morphologyEx(lib_mic * band, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) | (low & (rmd | low)))
        lm = cv2.GaussianBlur(lm.astype(np.float32), (0, 0), 1.0)[..., None]
        mic = {}
        for v in L.Hs.VISEMES:
            L.Hs.TALK[0] = None if v == "X" else v
            try:
                bare = L._render(noprop, face=face)
            finally:
                L.Hs.TALK[0] = None
            mic[v] = (rm, bare, lm, lib)
    res = {}
    for v in L.Hs.VISEMES:
        pic = base if v == "X" and face == "onair" else (base * (1 - area) + rig[v] * area).astype(np.uint8)
        if mic is not None:
            rm, bare, lm, lib = mic[v]
            pic = pic * (1 - rm) + bare * rm
            pic = (pic * (1 - lm) + lib * lm).astype(np.uint8)
        res[v] = (pic, her) if split else pic
    return res


import soundfile as _sf
ENV = {}
for _n in ("r1", "r2", "r3", "r4"):
    _a, _sr = _sf.read(os.path.join(HERE, f"voices/ruby_{_n}.wav")); _h = _sr // FPS
    _e = np.array([np.sqrt(np.mean(_a[i * _h:(i + 1) * _h] ** 2)) for i in range(len(_a) // _h)])   # whole frames only
    ENV[_n] = _e / (_e.max() + 1e-9)                              # unsmoothed: the head follows the syllables
_a, _sr = _sf.read(os.path.join(HERE, "voices/pam_line.wav")); _h = _sr // FPS
_e = np.array([np.sqrt(np.mean(_a[i * _h:(i + 1) * _h] ** 2)) for i in range(len(_a) // _h)])
ENV["pam"] = _e / (_e.max() + 1e-9)
BOB = 0.014                      # lesson 1754: the talking bob, 1.4 % about the feet, from the take's loudness (M3)


def env_at(name, t):
    if name is None or t < 0:
        return 0.0
    e = ENV[name]; i = int(t * FPS)
    return float(e[i]) if i < len(e) else 0.0


def bob(pic, her, k, foot=(432, 1904)):
    """Ruby alone scaled by 1+k about her feet, laid over the same picture (she only grows, so she covers herself);
    the set and the camera do not move."""
    if k <= 1e-4:
        return pic
    M = cv2.getRotationMatrix2D(foot, 0, 1.0 + k)
    pw = cv2.warpAffine(pic, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    hw = cv2.warpAffine(her.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR)
    if hw.ndim == 2: hw = hw[..., None]
    return (pic * (1 - hw) + pw * hw).astype(np.uint8)


def mouth_at(name, t):
    """the viseme of take `name` at t seconds into the take ('X' outside it)."""
    if name is None or t < 0:
        return "X"
    seq = VIS[name]["seq"]
    i = int(t * VIS[name]["fps"])
    return seq[i] if i < len(seq) else "X"


# timing v2: (kind, source, in, seconds, layer kwargs, crawl, (take, its start in the shot) or None)
r3_parts = VIS["r3"]["parts"]
SAD_T0 = 0.20
SAD_EMP = SAD_T0 + r3_parts[0][1] + 0.12                          # FAKE EMPATHY until "...missing." ends
SAD_WX = SAD_T0 + r3_parts[2][0] - 0.05                           # the band turns at "Now, the weather."
SAD_LEN = round(SAD_T0 + TAKES["r3"]["len"] + 0.45, 2)
SHOTS = [
    ("open", "v4", 0.40, 3.3, dict(strap=""), CR_NEWS, ("r1", 0.55)),   # the sting first, then the anchor (in the mix
    # at 0.15 s "an explosion" was heard "in explosion" under the sting and the bed)
    ("clip", "v1", 1.50, 1.7, dict(strap="UPTIMEZ HQ · 6TH FLOOR"), CR_NEWS, None),
    ("clip", "v4", 0.50, 2.6, dict(strap="THE MOMENT OF THE BLAST"), CR_NEWS, None),
    ("clip", "v2", 0.20, 2.2, dict(strap="STAFF RESPONDS"), CR_NEWS, None),
    ("clip", "hero", 1.00, 3.0, dict(strap="HERO SAVES TWO"), CR_NEWS, ("r2", 0.15)),      # Ruby out of sight: no mouth
    ("clip", "v3", 0.80, 2.4, dict(strap="THE INVESTOR AND THE CLIENT: SAFE"), CR_NEWS, None),
    ("inter", "inter", 0.60, 4.0, dict(strap="\u201cSOME BLOW UP. OTHERS PUT OUT FIRES.\u201d", quote=True, by="PAM \u00b7 OFFICE MANAGER"), CR_NEWS, None),
    ("sad", "R01", 0, SAD_LEN, None, CR_MISS, ("r3", SAD_T0)),
    ("talk", "R09", 0, 2.0, dict(strap="SEE YOU ON GOOD MORNING, RUBY!", band="GOOD MORNING, RUBY!"), CR_NEWS, ("r4", 0.25)),
    ("still", "R16", 0, 1.2, dict(strap="", band="GOOD MORNING, RUBY!", live=False, off=True), CR_NEWS, None),
]
VOICE_AT = {}                                                      # take -> its start in the cut (for the mix)
t = 0.0
for sh in SHOTS:
    if sh[6]:
        VOICE_AT[sh[6][0]] = round(t + sh[6][1], 3)
    t += sh[3]
TIMING = dict(total=round(t, 3), voices=VOICE_AT, pam=round(sum(s[3] for s in SHOTS[:6]) + 0.30, 3),
              shots=[[s[0], s[1], s[3]] for s in SHOTS])

if __name__ == "__main__":
    if len(sys.argv) > 4:
        json.dump(TIMING, open(sys.argv[4], "w"), indent=1)
    open_v = talking("R06", "onair", split=True)                  # {v: (img, her)}
    miss = screen_layer("missing")
    sad_e, sad_o = talking("R01", "empathy", split=True), talking("R01", "onair", split=True)
    for d in (sad_e, sad_o):                                       # the MISSING screen behind her (as board v1)
        for v in d:
            img, her = d[v]
            d[v] = ((over(img, miss) * (1 - her) + img * her).astype(np.uint8), her)
    r09 = talking("R09", "onair", split=True)
    r16 = ruby_wide("R16", live=False)
    lay_sad = graphics(crawl=" ", strap="", band="SADLY...")
    lay_wx = graphics(crawl=" ", strap="", band="AND NOW: WEATHER!")

    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
    strips = {c: crawl_strip(c) for c in (CR_NEWS, CR_MISS)}
    n = 0
    for kind, src, tin, dur, kw, cr, voice in SHOTS:
        layer = graphics(crawl=" ", **kw) if kw is not None else None
        strip, tw = strips[cr]
        frames = int(round(dur * FPS))
        for i in range(frames):
            ts = i / FPS
            v = mouth_at(voice[0], ts - voice[1]) if voice else "X"
            k = BOB * env_at(voice[0], ts - voice[1]) if voice else 0.0
            if kind == "open":
                img, her = open_v[v]
                img = (over(img, screen_layer("blast", clips["v4"].at(tin + ts))) * (1 - her) + img * her).astype(np.uint8)
                img = bob(img, her, k)
            elif kind == "clip":
                img = full(clips[src].at(tin + ts))
            elif kind == "inter":
                img = interview_frame(clips["inter"].at(tin + ts))
                kp = 0.008 * env_at("pam", ts - (TIMING["pam"] - sum(x[3] for x in SHOTS[:6])))   # Pam's own take
                if kp > 1e-4:                                        # her talking bob, about the window's foot
                    M = cv2.getRotationMatrix2D((W * 0.42, 1440), 0, 1.0 + kp)          # window coordinates
                    img[IY:IY + 1440] = cv2.warpAffine(img[IY:IY + 1440].copy(), M, (W, 1440), borderMode=cv2.BORDER_REPLICATE)
                img = lay_mic(img, i)
            else:
                if kind == "sad":
                    pic = bob(*(sad_e if ts < SAD_EMP else sad_o)[v], k)
                    layer = lay_wx if ts >= SAD_WX else lay_sad
                elif kind == "talk":
                    pic = bob(*r09[v], k)
                else:
                    pic = r16
                z = 1.0 + 0.03 * i / frames
                M = cv2.getRotationMatrix2D((W * 0.40, H * 0.44), 0, z)
                img = cv2.warpAffine(pic, M, (W, H), flags=cv2.INTER_LINEAR)
            img = over(img, layer)
            off = (n * 6) % tw
            img[306:362] = strip[:, off:off + W]
            ff.stdin.write(img.tobytes()); n += 1
    ff.stdin.close(); ff.wait()
    print("frames", n, "seconds", n / FPS, json.dumps(TIMING["voices"]), "pam", TIMING["pam"])
