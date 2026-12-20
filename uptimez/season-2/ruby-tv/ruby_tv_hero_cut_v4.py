"""GOOD MORNING, RUBY! — HERO SAVES TWO, cut v2.3 (20 Dec, dead-zone check + "improve"): the show logo redrawn
under the platforms' top bar (y >= 130) and laid after the zooms; the interview mic out of the right rail (X 660, 90 %);
SADLY switches R01 -> R05 (one finger up, the gossip) on the "mafia" snap; a camera shake on the blast. Over cut v2.2 (19 Dec pacing grill + the outside review, "improve"). Over cut v2.1:
the fast takes (TV-news pauses 0.15/0.25/0.40), 23.4 s; the studio screen ~25 % bigger (inside the rail's dead zone:
bottom edge y 760); zooms sized by the beat (snaps and pushes, not one +8 %); SADLY in three moments (a push to her face,
a snap on "mafia", a pull back on the weather); Ruby blinks (host_s2.BLINK); her words as 2-5 word phrases in the strap's
place; the ticker at 44 px in a 64 px strip; two red-band wipes (studio <-> report); OFF AIR held 1.5 s.
Reuses cut v2's pieces (mouths, mic, bob, interview window). Run:
python3 ruby_tv_hero_cut_v3.py <dir with v1..v4.mp4> <runway dir> <out.mp4> [timing.json]"""
import sys, os, json, subprocess, cv2, numpy as np, cairo
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SRC_DIR, RW, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
TIMING_OUT = sys.argv[4] if len(sys.argv) > 4 else None
_argv = sys.argv
sys.argv = [_argv[0], SRC_DIR, RW, "/dev/null"]
import ruby_tv_hero_cut_v2 as C2                                   # (its main does not run on import)
sys.argv = _argv
import ruby_tv_hero_lib as L
from ruby_tv_hero_lib import W, H, INK, RED, GOLD, font, bgra, over, graphics, screen_layer, ruby_wide

FPS = 30
L.SCR = (556, 430, 384, 330)                                       # was (596, 560, 330, 300): +28 % area; x <= 940,
L.STRAP_DY[0] = 8                                                  # y <= 760 (the rail's dead zone starts below)
TAKES = json.load(open(os.path.join(HERE, "voices/takes_v2.json")))
VIS = json.load(open(os.path.join(HERE, "voices/visemes_v2.json")))
CR_NEWS = "EXPLOSION AT UPTIMEZ HQ  ·  TWO SAVED  ·  "
CR_MISS = "DON, CEO: MISSING  ·  LAST SEEN NEAR THE COFFEE MACHINE  ·  "

# ---- timing v3 (the fast takes) ------------------------------------------------------------------------------------
# kind, source, in, seconds, layer kwargs, crawl, (take, start in shot)
L1, L2, L3, L4 = (TAKES[k]["len"] for k in ("r1", "r2", "r3", "r4"))
SHOTS = [
    ("open", "v4", 0.40, round(0.55 + L1 + 0.10, 2), dict(strap=""), CR_NEWS, ("r1", 0.55)),
    ("clip", "v1", 1.60, 1.3, dict(strap="UPTIMEZ HQ · 6TH FLOOR"), CR_NEWS, None),
    ("clip", "v4", 0.60, 1.2, dict(strap="THE MOMENT OF THE BLAST"), CR_NEWS, None),
    # v2.2b (Tomas, 19 Dec: first the smoke falls on the people, then Pam leads them out): v3's smoke swallows the two
    ("clip", "v3", 2.00, 1.75, dict(strap="TWO TRAPPED IN THE SMOKE"), CR_NEWS, None),   # v2.4: 2.0 -> 1.75, no all-grey hold
    ("clip", "v2", 0.20, 1.65, dict(strap="STAFF RESPONDS"), CR_NEWS, None),  # v2.4: 1.1 -> 1.65, the VO and a snap to Pam
    ("clip", "hero", 1.00, round(0.10 + L2 + 0.15, 2), dict(strap=""), CR_NEWS, ("r2", 0.10)),
    ("inter", "inter", 0.60, round(0.20 + 2.89 + 0.20, 2),
     dict(strap="\u201cSOME BLOW UP. OTHERS PUT OUT FIRES.\u201d", quote=True, by="PAM \u00b7 OFFICE MANAGER"), CR_NEWS, None),
    ("sad", "R01", 0, round(0.15 + L3 + 0.20, 2), None, CR_MISS, ("r3", 0.15)),
    ("talk", "R09", 0, 1.6, dict(strap="", band="GOOD MORNING, RUBY!"), CR_NEWS, ("r4", 0.15)),
    ("still", "R16", 0, 1.5, dict(strap="", band="GOOD MORNING, RUBY!", live=False, off=True), CR_NEWS, None),
    # v2.5 loop (Tomas, 20 Dec, "gerai"; rules-loops 0.2 match cut, lessons 74/257): back on air on CAM 2, then CAM 1
    # lands on frame 0's picture minus the blast (the screen runs up to v4 0.40 s, frame 0's own)
    ("back", "R16", 0, 0.25, dict(strap="", band="BREAKING NEWS"), CR_NEWS, None),
    ("loop", "v4", 0.40, 0.50, dict(strap=""), CR_NEWS, None),
]
CUTS = list(np.cumsum([0] + [s[3] for s in SHOTS]))
TOTAL = float(CUTS[-1])
PAM_T = CUTS[6] + 0.20
VOICE_AT = {s[6][0]: round(CUTS[i] + s[6][1], 3) for i, s in enumerate(SHOTS) if s[6]}
WIPES = [CUTS[1], CUTS[7], CUTS[8]]   # v2.4: + the sign-off (Tomas: the mic vanished on a jump cut)
# v2.4 (Tomas, 20 Dec: 0:03-0:09 had no host voice): Ruby's voice-over across the report; her words replace the
# shot labels there (lesson 47: the words she says), as in the hero shot
VO_T = json.load(open(os.path.join(HERE, "voices/takes_vo.json")))
VO = {"vo1": round(CUTS[1] + 0.55, 3), "vo2": round(CUTS[3] + 0.55, 3)}   # "trapped" lands on the cut to Pam
VO_PH = {"vo1": ["THE COFFEE MACHINE", "ON THE 6TH FLOOR EXPLODED."], "vo2": ["OUR INVESTOR AND A CLIENT,", "TRAPPED IN THE SMOKE."]}


def vo_sub(tg):
    for k, t0 in VO.items():
        u = (tg - t0) / VO_T[k]["len"]
        if 0 <= u < 1:
            ph = VO_PH[k]; n = [len(x.split()) for x in ph]; acc = 0
            for x, m in zip(ph, n):
                acc += m
                if u < acc / sum(n): return x
    return None


def vo_shot(i):
    a, b = CUTS[i], CUTS[i + 1]
    return any(t0 < b and t0 + VO_T[k]["len"] > a for k, t0 in VO.items())                                         # studio -> report, report -> studio

# ---- Ruby's words as phrases (the caption's words; lesson 47), timed inside each part of the take -----------------
PHRASES = {"r1": [["BREAKING!"], ["AN EXPLOSION AT UPTIMEZ."]],
           "r2": [["OFFICE MANAGER PAM"], ["SAVED TWO LIVES."]],
           "r3": [["SADLY, OUR CEO IS MISSING."], ["RUMOR HAS IT", "HE'S THE SON OF A MAFIA BOSS."], ["NOW, THE WEATHER."]],
           "r4": [["SEE YOU ON GOOD MORNING, RUBY!"]]}


def phrase_at(take, t):
    """the phrase on screen t s into the take: each part's phrases share its span by word count; held to the next."""
    parts = VIS[take]["parts"]
    cur = None
    for (p0, p1), phs in zip(parts, PHRASES[take]):
        n = sum(len(p.split()) for p in phs); a = p0
        for p in phs:
            b = a + (p1 - p0) * len(p.split()) / n
            if t >= a - 0.05:
                cur = p
            a = b
    return cur if t <= parts[-1][1] + 0.35 else None


def mafia_time():
    p0, p1 = VIS["r3"]["parts"][1]
    w = "RUMOR HAS IT HE'S THE SON OF A MAFIA BOSS.".split()
    return p0 + (p1 - p0) * (w.index("MAFIA") / len(w))


# ---- zooms: (shot, at, amount, frames to reach it, centre) ----------------------------------------------------------
def zoom_for(kind, idx, ts):
    def ramp(t0, amt, n):
        u = min(1.0, max(0.0, (ts - t0) * FPS / n))
        return amt * (1 - (1 - u) ** 3)
    if kind == "open":                                             # v2.6: the snap is into the screen itself (snap_u)
        return 1.0, (W / 2, H / 2)
    if idx == 1:                                                   # v1: the machine blows (src 2.0 s): snap +10 %
        return 1 + ramp(0.40, 0.10, 4), (W / 2, H * 0.45)
    if idx == 2:                                                   # v2.4: the blast wide, now full frame: a slow push +5 %
        return 1 + 0.05 * ts / SHOTS[idx][3], (W / 2, H * 0.5)
    if idx == 4:                                                   # v2.4: STAFF RESPONDS: a snap +15 % to Pam
        return 1 + ramp(0.25, 0.15, 4), (740, 900)
    if kind == "clip" and SHOTS[idx][1] == "hero":                 # HERO SAVES TWO: a slow push +6 %
        return 1 + 0.06 * ts / SHOTS[idx][3], (W * 0.45, H * 0.45)
    if kind == "inter":                                            # the quote: a slow push +5 % into Pam
        return 1 + 0.05 * ts / SHOTS[idx][3], (W * 0.42, 1250)
    if kind == "sad":
        t0 = SHOTS[idx][6][1]
        p = VIS["r3"]["parts"]
        face = (432, 860)
        if ts < t0 + p[1][0]:                                      # "Sadly...": a slow push to her face +6 %
            return 1 + 0.06 * min(1, ts / (t0 + p[0][1])), face
        if ts < t0 + p[2][0] - 0.05:                               # "...mafia boss": a snap to +16 %
            return 1.06 + ramp(t0 + mafia_time(), 0.10, 4), face
        return 1 + max(0.0, 0.16 - ramp(t0 + p[2][0] - 0.05, 0.16, 5)), face   # the weather: back out, fast
    if kind == "talk":                                             # v2.4: a medium close (camera 1, tighter): chest up, the
        return 1.40 + 0.03 * ts / SHOTS[idx][3], (490, 30)         # wave in, the empty mic hand (y > 1400) out of frame
    if kind == "still":                                            # OFF AIR: a slow push to the mirror +8 %
        return 1 + 0.08 * ts / SHOTS[idx][3], (560, 860)
    return 1.0, (W / 2, H / 2)


def zoom(img, z, c):
    if abs(z - 1) < 1e-4:
        return img
    M = cv2.getRotationMatrix2D((float(c[0]), float(c[1])), 0, z)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


# ---- blinks (lesson 195: everyone blinks); lids on the 30 fps clock -------------------------------------------------
BLINK_SEQ = [-1.0, 5.0, 5.0, -1.0]
BLINKS = {"open": [1.9], "sad": [1.3, 4.6], "talk": [], "still": [0.35]}


def blink_at(kind, ts):
    for b in BLINKS.get(kind, []):
        f = int(round((ts - b) * FPS))
        if 0 <= f < len(BLINK_SEQ):
            return BLINK_SEQ[f]
    return None


def lids_pics(rid, face, live=None, split=False):
    """{lid: talking(...)} for the two blink lids; lid None = open eyes (the talking set itself)."""
    out = {}
    for lid in (-1.0, 5.0):
        L.Hs.BLINK[0] = lid
        try:
            out[lid] = C2.talking(rid, face, live=live, split=split)
        finally:
            L.Hs.BLINK[0] = None
    return out


# ---- the ticker at 44 px in a 64 px strip; the wipe ------------------------------------------------------------------
def crawl_strip(text):
    s0 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); c0 = cairo.Context(s0); font(c0, 44)
    tw = int(c0.text_extents(text).x_advance) + 1
    reps = W // tw + 2
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, tw * reps, 64); c = cairo.Context(s)
    c.set_source_rgb(1, 1, 1); c.paint(); font(c, 44); c.set_source_rgb(*INK)
    for k in range(reps):
        c.move_to(k * tw, 48); c.show_text(text)
    return bgra(s, tw * reps, 64)[..., :3], tw


def wipe_layer(u):
    """a red band with the sunrise sweeping left to right; u 0..1 over 6 frames; the picture swaps under it at 0.5."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    x = -W * 0.7 + u * W * 2.0
    c.set_source_rgb(*RED); c.move_to(x, 0); c.line_to(x + W * 0.6, 0); c.line_to(x + W * 0.4, H); c.line_to(x - W * 0.2, H)
    c.close_path(); c.fill()
    c.set_source_rgb(*GOLD); c.set_line_width(14); c.move_to(x + W * 0.6, 0); c.line_to(x + W * 0.4, H); c.stroke()
    L.sunrise(c, x + W * 0.2, H * 0.5, 90)
    return bgra(s)


def header_layer():
    """v2.3: the show's logo strip, drawn over the zoomed studio picture so no snap crops it; caps top y ~140, under
    TikTok's / Shorts' top bar (0-120). The tagline goes (the BREAKING band always covered half of it)."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(*RED); c.rectangle(0, 0, W, 196); c.fill()
    L.sunrise(c, 92, 180, 40)
    font(c, 64, "Lilita One", 0); t = "GOOD MORNING, RUBY!"
    e = c.text_extents(t); x = 150 + (W - 150 - e.x_advance) / 2 - 10
    c.move_to(x, 182); c.text_path(t)
    c.set_source_rgb(0.12, 0.08, 0.08); c.set_line_width(7); c.stroke_preserve()
    c.set_source_rgb(0.99, 0.94, 0.86); c.fill()
    return bgra(s)


MIC_X, MIC_Y, MIC_SC = 660, 1225, 0.90                            # v2.3: was X 800 (under the like/comment rail)
def build_mic_hand():
    """v2.4 (Tomas, 0:14: the hand hung in the air, badly cut): the hand and mic re-masked by the library's background
    colours (no cream halo, no gold strings, no shirt lines), and the forearm redrawn in cairo out past the frame edge."""
    c = C2.crop.copy(); m = C2.cm; h, w = m.shape
    coarse = cv2.dilate((m > 0.5).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    out = c[~coarse].reshape(-1, 3).astype(np.float32)
    _, lab, cen = cv2.kmeans(out, 8, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1), 3, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(lab.ravel(), minlength=8); cf = c.astype(np.float32)
    d = np.min(np.stack([np.linalg.norm(cf - k, axis=2) for k, n in zip(cen, cnt) if n > 0.03 * len(out) and k.mean() > 70]), axis=0)
    fg = coarse & (d > 26)
    fg[:, 348:] = False                                            # the forearm is redrawn
    yel = (c[..., 2] > 150) & (c[..., 1] > 120) & (c[..., 0] < 110)
    fg[40:200, 166:215] &= ~yel[40:200, 166:215]                     # the library's gold strings by the grill
    fg = cv2.morphologyEx(fg.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    n, cc = cv2.connectedComponents(fg); sz = np.bincount(cc.ravel()); sz[0] = 0; fg = cc == sz.argmax()
    fg = ndi.binary_fill_holes(fg)
    a = cv2.GaussianBlur(fg.astype(np.float32), (0, 0), 1.4); a = np.clip((a - 0.5) * 3 + 0.5, 0, 1)
    PAD = 220; W2 = w + PAD
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, h); g = cairo.Context(s)
    g.move_to(300, 286); g.line_to(W2 + 10, 306); g.line_to(W2 + 10, 400); g.line_to(300, 378); g.close_path()
    g.set_source_rgb(244 / 255, 176 / 255, 132 / 255); g.fill_preserve()
    g.set_source_rgb(0.14, 0.09, 0.10); g.set_line_width(7); g.set_line_join(cairo.LINE_JOIN_ROUND); g.stroke()
    arm = np.ndarray((h, W2, 4), np.uint8, s.get_data()).copy()
    aa = arm[..., 3:4].astype(np.float32) / 255
    rgb = np.zeros((h, W2, 3), np.float32); rgb[:] = arm[..., :3] / np.maximum(aa, 1e-3)  # unpremultiply (BGRA)
    al = aa[..., 0].copy()
    hand = np.zeros((h, W2, 3), np.float32); hand[:, :w] = c; ah = np.zeros((h, W2), np.float32); ah[:, :w] = a
    col = hand * ah[..., None] + rgb * al[..., None] * (1 - ah[..., None])
    A = ah + al * (1 - ah)
    col = col / np.maximum(A, 1e-3)[..., None]
    return np.clip(col, 0, 255).astype(np.uint8), A.astype(np.float32)


_c0, _a0 = build_mic_hand()
_mc = cv2.resize(_c0, None, fx=MIC_SC, fy=MIC_SC, interpolation=cv2.INTER_AREA)
_mm = cv2.resize(_a0, None, fx=MIC_SC, fy=MIC_SC, interpolation=cv2.INTER_AREA)


def lay_mic(img, k):
    h, w = _mm.shape
    X = MIC_X + int(300 * max(0.0, 1 - k / 9) ** 2)
    xs, xe = max(0, X), min(W, X + w)
    if xe <= xs: return img
    a = _mm[:, xs - X:xe - X][..., None]
    roi = img[MIC_Y:MIC_Y + h, xs:xe]
    img[MIC_Y:MIC_Y + h, xs:xe] = (roi * (1 - a) + _mc[:, xs - X:xe - X] * a).astype(np.uint8)
    return img


def shake(idx, ts):
    """v2.3: the blast (v1's machine, the music's hit at cut 1 + 0.4 s): 8 frames, 16 px, decaying."""
    if idx == 0:                                                   # v2.6: the studio takes the blast (4 frames, 14 px)
        f = int(round((ts - 0.95) * FPS))
        if not 0 <= f < 4: return 0, 0
        a = 22 * (1 - f / 4)
        return (a if f % 2 == 0 else -a), (-a * 0.7 if f % 2 == 0 else a * 0.7)
    if idx != 1: return 0, 0
    f = int(round((ts - 0.40) * FPS))
    if not 0 <= f < 8: return 0, 0
    a = 16 * (1 - f / 8)
    return (a if f % 2 == 0 else -a) * 0.8, (-a if f % 3 == 0 else a * 0.6)


def fill_wide(f):
    """v2.4: the 16:9 blast wide filled to the whole 9:16 frame (was a letterbox with a 200 px empty band at the
    bottom): a 405 px column round the chair, the files and the DON arrow."""
    x0 = 418
    return cv2.resize(f[:, x0:x0 + 405], (W, H), interpolation=cv2.INTER_CUBIC)


def cam2_layer():
    """v2.4: OFF AIR reads as the studio's second camera: viewfinder corners and a CAM 2 label (inside the safe area)."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgba(1, 1, 1, 0.85); c.set_line_width(6)
    x0, y0, x1, y1, k = 70, 430, 900, 1400, 70
    for (x, y, dx, dy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        c.move_to(x + dx * k, y); c.line_to(x, y); c.line_to(x, y + dy * k); c.stroke()
    font(c, 34, "Inter", 1); c.move_to(x0 + 26, y0 + 56); c.show_text("STUDIO CAM 2")
    return bgra(s)


def cam2(img, ts, dur):
    """tilted 3 degrees, a slow push, colour down 30 %: a different camera, after the show."""
    M = cv2.getRotationMatrix2D((560.0, 860.0), -3.0, 1.10 + 0.05 * ts / dur)
    img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV); hsv[..., 1] = (hsv[..., 1] * 0.7).astype(np.uint8)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)


# ---- v2.6 hook (grill 20 Dec, 1A/2A): a snap into the set screen on the blast, back to her unmoved smile, the studio shakes
SNAP_Z, SNAP_C, SNAP_T = 1.48, (748.0, 595.0), (754.8, 659.0)   # cold test 3/3: the half face read as a mistake;
# her whole head, the OK and the screen fit side by side (x 238..950 of the studio: her hair uncut; 1.7 cut the screen frame)


def snap_u(ts):
    def e(x): x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3
    if ts < 0.40 or ts >= 0.95: return 0.0
    if ts < 0.50: return e((ts - 0.40) / 0.10)
    if ts < 0.85: return 1.0
    return 1 - e((ts - 0.85) / 0.10)


def snap_M(u):
    z = 1 + u * (SNAP_Z - 1)
    tx = SNAP_C[0] + u * (SNAP_T[0] - SNAP_C[0]); ty = SNAP_C[1] + u * (SNAP_T[1] - SNAP_C[1])
    return z, np.float32([[z, 0, tx - z * SNAP_C[0]], [0, z, ty - z * SNAP_C[1]]])


def open_snap(img, her, u, still):
    """the studio picture zoomed by u, the screen redrawn sharp at its zoomed size, her (hair) in front again."""
    z, M = snap_M(u)
    img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    her = cv2.warpAffine(her.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR)
    if her.ndim == 2: her = her[..., None]
    x, y, w, h = L.SCR
    nx, ny = M[0, 0] * x + M[0, 2], M[1, 1] * y + M[1, 2]
    keep = L.SCR
    L.SCR = (int(round(nx)), int(round(ny)), int(round(w * z)), int(round(h * z)))
    try:
        lay = screen_layer("blast", still)
    finally:
        L.SCR = keep
    return (over(img, lay) * (1 - her) + img * her).astype(np.uint8)


def dust_layer(t):
    """dust and flakes from the ceiling for 0.8 s after the snap back; kept off her face (lesson: nothing over a face)."""
    rng = np.random.default_rng(7)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    fade = max(0.0, 1 - t / 0.8)
    for k in range(110):
        x0 = rng.uniform(20, W - 160); v = rng.uniform(500, 1100); r = rng.uniform(4.0, 10.0); d = rng.uniform(0, 0.25)
        tt = t - d
        if tt < 0: continue
        y = 372 + v * tt + 0.5 * 600 * tt * tt
        x = x0 + 14 * np.sin(6 * tt + k)
        if (x - 432) ** 2 / 170 ** 2 + (y - 860) ** 2 / 200 ** 2 < 1: continue
        if y > 1700: continue
        c.set_source_rgba(0.50, 0.44, 0.40, 0.9 * fade); c.arc(x, y, r, 0, 2 * np.pi); c.fill()
    for xs in (180, 700, 905):                                      # three trickles from the ceiling
        c.set_source_rgba(0.50, 0.44, 0.40, 0.6 * fade); c.rectangle(xs, 372, 9, min(480, 1400 * t)); c.fill()
    return bgra(s)


# ---- v2.8 (Tomas, 20 Dec, "A"): the lipstick stroke and the wave move. Second keys from Gemini's image model (via
# Runway) on the library frames; only the hand is taken from them (characters/ruby_library_b/, made by diff + mask)
LIB_B = os.path.join(HERE, "../characters/ruby_library_b/")


def with_lib_b(fn):
    keep = L.LIB; L.LIB = LIB_B
    try:
        return fn()
    finally:
        L.LIB = keep


def stroke_key(ts):
    """the lipstick: hold A 0.30 s, strokes A/B every 3 frames for 0.9 s, then A (the rig's "mm" lips would swap the
    library face for the rig's: dropped)."""
    if ts < 0.30: return "A"
    if ts < 1.20: return "B" if int((ts - 0.30) * FPS) // 3 % 2 == 0 else "A"
    return "M"


def sub_layer(text, base_kw):
    kw = dict(base_kw or {}); kw["strap"] = ""; kw["sub"] = text
    return graphics(crawl=" ", **kw)


if __name__ == "__main__":
    print("timing v3:", [(s[1], s[3]) for s in SHOTS], "total %.2f" % TOTAL, VOICE_AT, "pam %.2f" % PAM_T, flush=True)
    if TIMING_OUT:
        json.dump(dict(total=TOTAL, voices=VOICE_AT, pam=PAM_T, cuts=[float(c) for c in CUTS], wipes=[float(w) for w in WIPES],
                       mafia=VOICE_AT["r3"] + mafia_time(), weather=VOICE_AT["r3"] + VIS["r3"]["parts"][2][0],
                       shots=[[s[0], s[1], s[3]] for s in SHOTS], vo=VO,
                       loop=dict(on=float(CUTS[10]), cam1=float(CUTS[11]))), open(TIMING_OUT, "w"), indent=1)
    miss = screen_layer("missing")
    head = header_layer(); cam2_l = cam2_layer()
    open_v = C2.talking("R06", "onair", split=True); open_b = lids_pics("R06", "onair", split=True)
    sad_e = C2.talking("R01", "empathy", split=True); sad_o = C2.talking("R01", "onair", split=True)
    sad_eb = lids_pics("R01", "empathy", split=True); sad_ob = lids_pics("R01", "onair", split=True)
    sad_p = C2.talking("R05", "onair", split=True); sad_pb = lids_pics("R05", "onair", split=True)   # v2.3: finger up (R04 library frame is framed wider: a ghost head)
    for d in [sad_e, sad_o, sad_p] + list(sad_eb.values()) + list(sad_ob.values()) + list(sad_pb.values()):
        for v in d:
            img, her = d[v]
            d[v] = ((over(img, miss) * (1 - her) + img * her).astype(np.uint8), her)
    r09 = C2.talking("R09", "onair", split=True)
    r09b = with_lib_b(lambda: C2.talking("R09", "onair", split=True))
    r16 = ruby_wide("R16", live=False)
    L.Hs.BLINK[0] = 5.0; r16_c = C2.ruby_wide("R16", live=False, face="offair"); L.Hs.BLINK[0] = None
    L.Hs.BLINK[0] = -1.0; r16_h = C2.ruby_wide("R16", live=False, face="offair"); L.Hs.BLINK[0] = None
    r16_b = with_lib_b(lambda: C2.ruby_wide("R16", live=False))   # the library face, as A (the rig face broke the tip)
    for _l in (r16_c, r16_h):                                      # v2.8: a blink changes only the lid lines (the face
        _d = np.zeros(r16.shape[:2], np.uint8)                     # patch had redrawn over the lipstick: a ghost tip,
        _d[740:880] = (cv2.absdiff(_l, r16).max(axis=2)[740:880] > 40) # and its skin tone showed as a box)
        _m = cv2.GaussianBlur(cv2.dilate(_d * 255, np.ones((9, 9), np.uint8)).astype(np.float32) / 255, (0, 0), 2)[..., None]
        _l[:] = (_l * _m + r16 * (1 - _m)).astype(np.uint8)
    r16_m = r16
    strips = {c: crawl_strip(c) for c in (CR_NEWS, CR_MISS)}
    lay_cache = {}

    def layer_for(kw, sub=None, band=None):
        key = (json.dumps(kw, sort_keys=True), sub, band)
        if key not in lay_cache:
            k2 = dict(kw or {})
            if band: k2["band"] = band
            lay_cache[key] = sub_layer(sub, k2) if sub else graphics(crawl=" ", **k2)
        return lay_cache[key]

    PREVIEW = [int(x) % int(round(TOTAL * FPS)) for x in os.environ["HERO_FRAMES"].split(",")] if os.environ.get("HERO_FRAMES") else None
    ff = None if PREVIEW is not None else subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", OUT], stdin=subprocess.PIPE)
    n = 0
    total_frames = int(round(TOTAL * FPS))
    frames_per = [int(round(CUTS[i + 1] * FPS)) - int(round(CUTS[i] * FPS)) for i in range(len(SHOTS))]
    for idx, (kind, src, tin, dur, kw, cr, voice) in enumerate(SHOTS):
        strip, tw = strips[cr]
        for i in range(frames_per[idx]):
            ts = i / FPS
            v = C2.mouth_at(voice[0], ts - voice[1]) if voice else "X"
            k = C2.BOB * C2.env_at(voice[0], ts - voice[1]) if voice else 0.0
            lid = blink_at(kind, ts)
            sub = phrase_at(voice[0], ts - voice[1]) if voice and voice[0] in PHRASES and kind != "inter" else None
            kw_s = kw
            if kind == "clip" and vo_shot(idx):
                sub = sub or vo_sub(n / FPS)
                kw_s = dict(kw, strap="")
            band = None
            if kind == "open":
                img, her = (open_b[lid] if lid is not None else open_v)[v]
                u = snap_u(ts)
                if u > 0:
                    img = open_snap(img, her, u, C2.clips["v4"].at(tin + ts))
                else:
                    img = (over(img, screen_layer("blast", C2.clips["v4"].at(tin + ts))) * (1 - her) + img * her).astype(np.uint8)
                    img = C2.bob(img, her, k)
            elif kind == "clip" and idx == 2:
                img = fill_wide(C2.clips[src].at(tin + ts))
            elif kind == "clip":
                img = C2.full(C2.clips[src].at(tin + ts))
            elif kind == "inter":
                img = C2.interview_frame(C2.clips["inter"].at(tin + ts))
                kp = 0.010 * C2.env_at("pam", ts - 0.20)      # 0.8 % read 59 % on M3
                if kp > 1e-4:
                    M = cv2.getRotationMatrix2D((W * 0.42, 1440), 0, 1.0 + kp)
                    img[C2.IY:C2.IY + 1440] = cv2.warpAffine(img[C2.IY:C2.IY + 1440].copy(), M, (W, 1440),
                                                             borderMode=cv2.BORDER_REPLICATE)
                img = lay_mic(img, i)
            elif kind == "sad":
                t0 = voice[1]; p = VIS["r3"]["parts"]
                emp = ts < t0 + p[0][1] + 0.12
                palm = ts >= t0 + mafia_time()                     # the pose changes under the "mafia" snap
                if emp:
                    base = sad_eb[lid] if lid is not None else sad_e
                elif palm:
                    base = sad_pb[lid] if lid is not None else sad_p
                else:
                    base = sad_ob[lid] if lid is not None else sad_o
                img = C2.bob(*base[v], k)
                band = "AND NOW: WEATHER!" if ts >= t0 + p[2][0] - 0.05 else "SADLY..."
            elif kind == "talk":
                img = C2.bob(*(r09b if (i // 5) % 2 else r09)[v], k)   # v2.8: the wave, a swing every 5 frames
            elif kind == "loop":
                img, her = open_v["X"]
                tsrc = max(0.0, tin - (frames_per[idx] - i) / FPS)    # the last frame is v4 at 0.40 - 1/30: frame 0 next
                img = (over(img, screen_layer("blast", C2.clips["v4"].at(tsrc))) * (1 - her) + img * her).astype(np.uint8)
            else:
                img = r16_c if lid == 5.0 else (r16_h if lid == -1.0 else r16)
                if kind == "still" and lid is None:
                    img = {"A": img, "B": r16_b, "M": r16_m}[stroke_key(ts)]
            if kind == "still":
                img = cam2(img, ts, SHOTS[idx][3])
            elif kind == "back":
                img = cam2(img, SHOTS[idx - 1][3] + ts, SHOTS[idx - 1][3])
            else:
                z, ctr = zoom_for(kind, idx, ts)
                img = zoom(img, z, ctr)
            dx, dy = shake(idx, ts)
            if dx or dy:
                img = cv2.warpAffine(img, np.float32([[1.06, 0, dx - W * 0.03], [0, 1.06, dy - H * 0.03]]), (W, H),
                                     borderMode=cv2.BORDER_REPLICATE)
            if kind == "open" and 0.95 <= ts < 1.75:
                img = over(img, dust_layer(ts - 0.95))
            if kind in ("open", "sad", "talk", "still", "back", "loop"):
                img = over(img, head)
            img = over(img, layer_for(kw_s if kw_s is not None else dict(strap=""), sub, band))
            if kind == "back":
                img = over(img, cam2_l)
            if kind == "still":
                img = over(img, cam2_l)
                fl = 0.0                                           # cold test 2/3: the flash read as a glitch; the band says it
                if fl:
                    img = cv2.addWeighted(img, 1 - fl, np.full_like(img, 255), fl, 0)
            K = max(1, round(6 * total_frames / tw))               # v2.5: the crawl comes round exactly at the loop
            off = (n * K * tw // total_frames) % tw
            img[304:368] = strip[:, off:off + W]
            tg = n / FPS                                           # the wipes: 6 frames centred on the cut
            for wc in WIPES:
                u = (tg - (wc - 3 / FPS)) / (6 / FPS)
                if 0 <= u <= 1:
                    img = over(img, wipe_layer(u))
            if PREVIEW is None:
                ff.stdin.write(img.tobytes())
            elif n in PREVIEW:
                cv2.imwrite(f"/tmp/rv/preview_{n:04d}.png", img)
            n += 1
    if ff: ff.stdin.close(); ff.wait()
    print("frames", n, "seconds %.2f" % (n / FPS))
