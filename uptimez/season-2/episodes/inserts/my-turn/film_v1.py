"""*My Turn*, the whole film as a moving draft (V02 lines, Tomas 31 Dec 09:29 "proceed"). 1080x1920, 30 fps, 51 beats of 94 BPM (+ 3 for Don's longer line: everything below after 9 counts without them) = 34.5 s, a loop.
  SONG=<Bugs.mp3> DUO=<the dance clip> BUGS_FILM=.. python3 film_v1.py film <out.mp4> | sheet <png> [seconds ..] | cuts <json>
beats (opening changed, Tomas 31 Dec 10:35: "atidarymui tinka Don ir Ruby, cia gi zvaigzdes"): 0 the two stars, sway in step with the giant TV of the end | 4 Vale before the TV | 6 Ruby asks | 9 Don answers | 11 "this one's for you" | 14 they dance | 19 his finger | 20 Sofía | 21 Dad | 22 the two of them | 28 "My turn." | 31 Dad's price | 35 "You pay per tap." | 37 tap, pile, twice | 41 Father's smoke: Vale coughs, his hand hits the table, and that is paid too, the most (Tomas, 31 Dec 11:43) | 45 "I said Sofía." | 49 one more tap, Don fills the picture | 51 = 0. With every payment Don grows on the TV, the TV and Ruby do not (audit, 31 Dec 12:29; Tomas "darom")"""
import os, sys, json, subprocess, wave, cv2, numpy as np
A = sys.argv[1:]; sys.argv = [sys.argv[0], "/tmp/mt/f"]
import flow3_stills_v1 as F, ending_v2 as E
from ending_v2 import S2, W, H, INK, T, B, FPS, size, put, draw, memo, vale_taps, ruby_talk, speech, don_sings, SX0, SX1, SY0, SY1
import lips, soundfile, cairo
if os.environ.get("MUTE"): F.rtvcap.cap = lambda im, *a, **k: im
HERE = os.path.dirname(os.path.abspath(__file__)); GAP = 3 * B; N = round(54 * B * FPS); DUO = os.environ.get("DUO", "/mnt/user-data/uploads/05a9d1db-gemini_generated_video_3164ee82.mp4"); PRE = 6 / FPS; CASH = os.environ.get("CASH", "/mnt/user-data/uploads/1d512c17-Dad_Cash_Perziura.mp4"); GROW = os.environ.get("GROW", "/mnt/user-data/uploads/c2f9cc4f-Dad_Cash_Growth.mp4"); CIGAR = os.environ.get("CIGAR", "/mnt/user-data/uploads/f00ec16c-gemini_generated_video_48114958.mp4")
SONG = ((0, 6, 12), (14, 38, 16), (38, 51, -1))                       # film beats from, to <- beat of the song's 28 s cut
SAYS = dict(secret=6 * B + .18, sing1=9 * B + .12, sing2=9 * B + 1.42, foryou=11 * B + .12, supposed=22 * B + .12, expensive=22 * B + 1.45, vale_turn=28.9 * B, howmuch=31 * B + .22, tap=35 * B + .10, said=45 * B + .36)
V = {n: soundfile.read(HERE + "/voices/%s.wav" % n)[0] for n in SAYS}; V["said"] = np.interp(np.arange(0, len(V["said"]), 1.0), np.arange(len(V["said"])), V["said"]); DUR = {n: len(v) / 24000 for n, v in V.items()}
CUTS = [("open", 0), ("vale", 4), ("ruby asks", 6), ("don", 9), ("ruby for you", 11), ("duo", 14), ("tap2", 19), ("sofia", 20), ("dad money", 21), ("two", 22), ("my turn", 28), ("dad", 31), ("pay per tap", 35), ("t1", 37), ("p1", 38), ("t2", 39), ("p2", 40), ("cough", 41), ("slam", 43), ("p3", 44), ("end", 45)]
OLD = [b * B - (PRE if n in ("p1", "p2", "p3", "slam") else 0) for n, b in CUTS]; START = [s + (GAP if s > 9.5 * B else 0) for s in OLD]


def song_at(t):
    b = t / B
    for a, z, s in SONG:
        if a <= b < z: return (s + b - a) * B - .042
    return (12 + b % 4) * B - .042


def lev(n, t):
    """how open the mouth is on line n at film second t: 0 shut, 1 half, 2 open; read off the take, 15 a second"""
    v = V[n]; u = np.floor((t - SAYS[n]) * 15 + 1e-6) / 15
    if not -.001 <= u < DUR[n] - .04: return 0
    r = memo(("lev", n), lambda: np.array([np.sqrt((v[i:i + 1600] ** 2).mean()) for i in range(0, len(v), 1600)])); x = r / np.percentile(r, 92); i = int(round(u * 15))
    if i >= len(x): return 0
    o = 0 if x[i] < .16 else 1 if x[i] < .62 else 2
    return 1 if o == 2 and i % 3 == 2 else o


# ---- the two of them from his clip
def clip(): return memo("clip", lambda: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", DUO, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, 720, 1280, 3)) if not os.path.exists("/tmp/mt/duo.npy") else memo("clip", lambda: np.load("/tmp/mt/duo.npy", mmap_mode="r"))


def cut(a):
    f = a.astype(np.float32); d = cv2.GaussianBlur(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), (0, 0), .8); q = 1 - np.clip((d - 22) / 100, 0, 1); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 2)
    n, l, st, _ = cv2.connectedComponentsWithStats((q > .4).astype(np.uint8)); keep = np.isin(l, [k for k in range(1, n) if st[k, 4] > 3000]); return np.dstack([f, 255 * q * cv2.dilate(keep.astype(np.uint8), np.ones((5, 5), np.uint8))]).clip(0, 255).astype(np.uint8)


def duo(k, m):
    """Don (with the song's mouth m) and Ruby from frame k, apart"""
    def d():
        a = clip()[k]; o = a[..., ::-1].astype(np.float32).copy(); P = lips.lenses(o, (270, 60, 520, 380), 38); assert P, k; o = lips.relip(o, P, m).clip(0, 255).astype(np.uint8)[..., ::-1]; q = cut(o); q[:, 707:] = 0; return q[:, :707]
    return memo(("duo d", k, m), d), memo(("duo r", k), lambda: badge(cut(clip()[k])[:, 707:]))


def badge(q):
    """the FIND sticker of E05 and E04 on Ruby: she has signed too. It holds to her shirt by the red flag of her microphone"""
    c = q[..., :3].astype(int); m = ((c[..., 2] > 130) & (c[..., 1] < 60) & (c[..., 0] < 75) & (q[..., 3] > 200)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(m); st = [k for k in st[1:] if .55 < k[3] / k[2] < .8 and k[4] > 600 and k[1] > .36 * q.shape[0]]
    if not st: return q
    k = max(st, key=lambda k: k[4]); w = k[2]; x, y, R = k[0] + w * (.5 + 1.38), k[1] + k[3] * .5 + w * 1.02, w * .64; L = int(R * 1.5); sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2 * L, 2 * L); find_sticker(cairo.Context(sf), L, L, R); a = np.ndarray((2 * L, 2 * L, 4), np.uint8, sf.get_data()).astype(np.float32); x0, y0 = int(x) - L, int(y) - L; q = q.copy(); z = q[y0:y0 + 2 * L, x0:x0 + 2 * L]; a = a[:z.shape[0], :z.shape[1]]; al = a[..., 3:] / 255 * (z[..., 3:] > 0)
    z[..., :3] = (z[..., :3] * (1 - al) + a[..., :3] * (al > 0)).clip(0, 255).astype(np.uint8); return q


def find_sticker(c, x, y, r, rot=.14):
    s = open(S2 + "/episodes/04-first-contract/e04_new_shots_v2.py").read(); s = s[s.index("def find_sticker"):]; ns = dict(INK=INK); exec(s[:s.index("\n\n\n")], ns); ns["find_sticker"](c, x, y, r, rot)


def step_of(b):
    """beat of the dance -> frame of the clip: Ruby's finger falls on every beat, and on the last one Vale's does"""
    x = np.interp(b, [0, .4, 1, 2, 3, 4, 5], [97, 104, 116, 132, 146, 159, 172])
    return int(round(x))


def sway(b): return int(round(np.interp(b % 2, [0, 1, 2], [20, 33, 46])))


def pair(im, k, m, s, dx, rx, foot):
    """s from the clip's 1280; dx, rx = where their heads stand"""
    d, r = duo(k, m); put(im, memo(("pd", k, m, s), lambda: size(d, int(720 * s))), int(dx - 382 * s), foot - int(720 * s)); put(im, memo(("pr", k, s), lambda: size(r, int(720 * s))), int(rx - (880 - 707) * s), foot - int(720 * s)); return im


def studio(w, h, y=0):
    bg = cv2.imread(S2 + "/episodes/inserts/word-of-mouth/wom_zoe/ruby_studio_plate.png"); k = max(w / bg.shape[1], h / bg.shape[0]); im = cv2.resize(bg, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); x = (im.shape[1] - w) // 2; return im[y:y + h, x:x + w].copy()


GROW_AT = ((38, 262), (40, 360), (44, 500), (44.5, 690))      # beat of the payment -> how wide Don's head is on the TV (206 before), its px


def don_width(t):
    w = 206.
    if t >= 49 * B: return 0                                  # he has come out of it: the studio is empty
    for b, to in GROW_AT:
        v = np.floor((t - b * B) * 15 + 1e-6) / 15
        if v >= 0: w += (to - w) * float(np.interp(v, [0, .07, .14, .21, .30], [.35, .8, 1.10, .97, 1.0]))
    return w


def big_don(m):
    """his face from the mirror take of Bugs Baby (1080p), mouth m of the song, out of the night behind him; his glasses' middle is (949, 630) and his head 650 wide"""
    def make():
        a = cv2.imread(don_sings.FILM + "/mz/%04d.png" % (13 + m))[130:945, 480:1420].copy(); f = a[:, ::-1]; f = np.roll(f, 940 - (a.shape[1] - 1), 1); mk = np.zeros(a.shape[:2], np.float32); mk[718:786, 574:696] = 1; mk = cv2.GaussianBlur(mk, (0, 0), 1.2)[..., None]; a = (a * (1 - mk) + f * mk).astype(np.uint8); bg = np.median(a[300:500, 10:60].reshape(-1, 3), 0); d = np.abs(a.astype(int) - bg).max(2); n, l, st, _ = cv2.connectedComponentsWithStats((d < 16).astype(np.uint8)); out = np.isin(l, [i for i in range(1, n) if st[i, 4] > 1500]); al = 255 * np.clip((cv2.GaussianBlur(1 - cv2.dilate(out.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 2.6) - .5) * 2.4 + .5, 0, 1); q = np.dstack([a, al]).astype(np.uint8); q = np.vstack([q, np.repeat(q[-4:-3], 900, 0)]); c = q[..., :3].astype(int); lens = np.zeros(q.shape[:2], np.uint8)
        for x in (331, 607): cv2.circle(lens, (x, 500), 98, 1, -1)
        teal = (lens > 0) & (((c[..., 1] > c[..., 2] + 30) & (c[..., 0] > c[..., 2] + 30)) | ((c[..., 2] > c[..., 1] + 45) & (c[..., 0] > c[..., 1] + 20))); teal = cv2.dilate(teal.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; q[teal, :3] = np.median(q[480:500, 325:337, :3].reshape(-1, 3), 0)
        fur = (np.abs(c - np.array((62, 160, 238))).max(2) < 40) & (np.arange(q.shape[0])[:, None] > 640); g = np.random.default_rng(7); sp = np.zeros(q.shape[:2], np.uint8)
        for y in range(780, q.shape[0], 74):
            for x in range(20 + (y // 74 % 2) * 40, 940, 82): cv2.ellipse(sp, (x + int(g.integers(-14, 14)), y + int(g.integers(-12, 12))), (int(g.integers(12, 19)), int(g.integers(8, 12))), float(g.integers(0, 180)), 0, 360, 255, -1, cv2.LINE_AA)
        k_ = (cv2.GaussianBlur(sp.astype(np.float32), (0, 0), .9) / 255 * cv2.GaussianBlur(cv2.erode(fur.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 1))[..., None]; q[..., :3] = (q[..., :3] * (1 - k_) + np.array((14, 20, 52)) * k_).astype(np.uint8); return q      # the end of his collar goes on below; the bow tie's crumb under his chin is the other side of it, turned round
    return memo(("big", m), make)


def head(im, m, w, cx, cy, t):
    """his big face, w wide, the middle of his glasses at cx, cy, down on the beat"""
    s = w / 650; q = big_don(m); M = np.float32([[s, 0, cx - 469 * s], [0, s, cy - 500 * s + don_sings.pose(song_at(t))[1] * s * .9]]); f = q.astype(np.float32); f[..., :3] *= f[..., 3:] / 255; f = cv2.warpAffine(f, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_CUBIC if s > .8 else cv2.INTER_AREA); a = np.clip(f[..., 3:] / 255, 0, 1); im[:] = (im * (1 - a) + np.clip(f[..., :3], 0, 255)).clip(0, 255).astype(np.uint8); return im


def tv(im, t, cx, cy, k):
    """Don and Ruby into im, whose TV has its middle at cx, cy and is k times its size in the room"""
    b = t / B; w = don_width(t); fr = sway(b) if b >= 14 else sway(b + 5) if b < 6 else 20; m = don_sings.mouth(song_at(t)) if not 6 <= b < 14 else 0; g = float(np.clip((w - 206) / 300, 0, 1)); X = lambda x: cx + (x - 465) * k; Y = lambda y: cy + (y - 263) * k
    if not w: return im
    if w < 500: rs = .92 * k; rr = memo(("tvr", fr, round(rs, 2)), lambda: size(duo(fr, m)[1], int(720 * rs))); put(im, rr, X(650 + 430 * g) - 173 * rs, Y(656) - 720 * rs)
    if w < 300: s = .92 * k * w / 206; d = memo(("tvd", fr, m, round(s, 2)), lambda: size(duo(fr, m)[0], int(720 * s))); put(im, d, X(255 + 90 * g) - 382 * s, Y(184 + 60 * g) - 207 * s)
    else:
        head(im, m, k * w, X(255 + 210 * min(1, g)), Y(200 + 63 * g), t)
    return im


def screen(t):
    """what the TV in his room shows: the show, live"""
    w, h = SX1 - SX0, SY1 - SY0; return (tv(memo("tv bg", lambda: studio(w, h, 60)).copy(), G["t"], 465, 263, 1.0) * .82).astype(np.uint8)


G = dict(t=0.); E.screen = screen


# ---- people
def vhead(face, o):
    """a face of his with a mouth of our voice: o 0 as drawn, 1 half, 2 open"""
    if not o: return E.face(face)

    def make():
        f = E.face(face).copy(); d = E.face({1: 23, 2: 24, 3: 36}[o]); m = np.zeros(f.shape[:2], np.float32); m[230:292, 92:232] = 1; m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; f[..., :3] = f[..., :3] * (1 - m) + d[..., :3] * m; return f
    return memo(("vh", face, o), make)


def man(im, i, face, o, cx, k, dy=0, turn=0):
    X, Y = cx - int(969 * E.K * k), T - int(873 * E.K * k); put(im, memo(("man", i, k), lambda: size(E.body(i), int(E.body(i).shape[0] * k))), X, Y); g = 1.756 * k

    def head():
        q = vhead(face, o)[4:314].astype(np.float32); m = cv2.getRotationMatrix2D((160.5, 296), -turn, g); L = int(440 * g); m[0, 2] += L / 2 - 160.5; m[1, 2] += L * .85 - 296; q[..., :3] *= q[..., 3:] / 255; f = cv2.warpAffine(q, m, (L, L), flags=cv2.INTER_AREA if g < 1 else cv2.INTER_CUBIC); a = np.clip(f[..., 3:], 0, 255); return np.dstack([np.clip(f[..., :3] / np.maximum(a / 255, 1e-3), 0, 255), a]).astype(np.uint8)
    q = memo(("mh", face, o, k, round(turn, 1)), head); put(im, q, cx - q.shape[1] // 2, Y + int(33.8 * E.K * k) - int(6 * g) + int(296 * g) - int(q.shape[0] * .85) + int(dy)); return im


def sofia(n):
    b = 300 + (n - 300) // 12 * 12
    if b == 348: return memo(("sof", n), lambda: F.sofia(n))

    def make():
        s = open(HERE + "/flow3_stills_v1.py").read(); s = s[s.index("def sofia"):s.index("def vale")].replace("faces_B_348-359", "faces_B_%d-%d" % (b, b + 11)).replace("n - 348", "n - %d" % b).replace("def sofia", "def sofia_any"); exec(s, F.__dict__); return F.sofia_any(n)
    return memo(("sof", n), make)


def sof(o):
    """the jealous one, 355; her mouth from 316 and 317, the skin put on hers"""
    if not o: return sofia(355)

    def make():
        f = sofia(355).copy(); d = sofia(316 if o == 1 else 317).astype(np.float32); y0, y1, x0, x1 = 515, 700, 380, 700; sk = lambda q: np.median(q[640:690, 460:500, :3].reshape(-1, 3).astype(np.float32), 0); d[..., :3] *= sk(f) / sk(d); m = np.zeros(f.shape[:2], np.float32); cv2.ellipse(m, (540, 612), (118, 74), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 6)[..., None]; dd = d[..., :3]; dd = np.roll(dd, 18, 0); f[..., :3] = (f[..., :3] * (1 - m) + dd * m).clip(0, 255); return f
    return memo(("sofm", o), make)


CELL = F.LIB + "father_gemini/money_count_v1/cells/count_%02d.png"
FT = S2 + "/gemini-orders/father-faces/layers/FT%02d_mouth.png"


def dad(c, o):
    """Father counts, one of 16 drawings; his painted mouth out, the talk sheet's in"""
    def make():
        q = cv2.imread(CELL % (c + 1), -1); q = q if q.shape[2] == 4 else F.magenta(CELL % (c + 1))
        if o:
            sk = np.median(q[205:216, 235:275, :3].reshape(-1, 3), 0); m = np.zeros(q.shape[:2], np.float32); m[220:244, 226:288] = 1; m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]; q[..., :3] = (q[..., :3] * (1 - m) + sk * m).astype(np.uint8)
            p = cv2.imread(FT % (4 if o == 1 else 8), -1); p[:, :196, 3] = 0; p[:, 330:, 3] = 0; y, x = np.where(p[..., 3] > 40); p = p[y.min():y.max() + 1, x.min():x.max() + 1]; p = cv2.resize(p, None, fx=.56, fy=.56, interpolation=cv2.INTER_AREA); a = p[..., 3:] / 255; y0, x0 = 232 - p.shape[0] // 2 + 2, 257 - p.shape[1] // 2; r = q[y0:y0 + p.shape[0], x0:x0 + p.shape[1]]; r[..., :3] = (r[..., :3] * (1 - a) + p[..., :3] * a).astype(np.uint8)
        return q
    return memo(("dad", c, o), make)


def father(im, t, o, cx, s, dy=0):
    """behind the table line T; twelve drawings a second"""
    c = int(t * 12) % 16; put(im, memo(("fa", c, o, s), lambda: size(dad(c, o), s)), cx - s // 2, T + 4 - s + int(dy)); return im


def cigar(k, o, s):
    """Tomas's clip of Father with the cigar, frame k, our voice's mouth o; the whole of him and his smoke, and apart the stack that stands on the table"""
    def raw():
        a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.4f" % (k / 24 - .001), "-i", CIGAR, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(720, 1280, 3).astype(np.float32)
        m = np.clip((np.minimum(a[..., 0], a[..., 2]) - a[..., 1] - 6) / 214, 0, 1); q = np.clip((1 - m - .10) / .90, 0, 1); m = 1 - q; f = np.dstack([np.clip((a - m[..., None] * np.array((230, 14, 245), np.float32)) / np.maximum(q, .05)[..., None], 0, 255), q * 255]).astype(np.uint8); st = np.zeros((720, 1280), np.uint8); x0, x1 = 520, 760
        for y in range(575, 720):
            x = np.where(a[y, 380:830, 1] > 125)[0]
            if len(x) > 150: x0, x1 = x.min() + 380, x.max() + 380
            st[y, x0 - 6:x1 + 7] = 1
        return f, st

    def make():
        f, st = memo(("cig", k), raw); f = f.copy()
        if o:
            w = f[222:262, 590:700, :3].max(2) < 70; y, x = np.where(w); cx, cy = (590 + int(np.median(x)), 222 + int(np.median(y))) if len(x) > 40 else (640, 240); G["mouth"] = (cx, cy); sk = np.median(f[cy + 16:cy + 24, cx - 25:cx + 25, :3].reshape(-1, 3), 0); m = np.zeros(f.shape[:2], np.float32); cv2.ellipse(m, (cx, cy), (45, 12), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]; f[..., :3] = (f[..., :3] * (1 - m) + sk * m).astype(np.uint8)
            p = cv2.imread(FT % (4 if o == 1 else 8), -1); p[:, :196, 3] = 0; p[:, 330:, 3] = 0; y, x = np.where(p[..., 3] > 40); p = p[y.min():y.max() + 1, x.min():x.max() + 1]; p = cv2.resize(p, None, fx=.62, fy=.62, interpolation=cv2.INTER_AREA); a = p[..., 3:] / 255; y0, x0 = cy - p.shape[0] // 2 + 3, cx - p.shape[1] // 2; r = f[y0:y0 + p.shape[0], x0:x0 + p.shape[1]]; r[..., :3] = (r[..., :3] * (1 - a) + p[..., :3] * a).astype(np.uint8)
        g = f.copy(); g[..., 3] = g[..., 3] * st; g[715:, :, :3] = INK_BGR; return size(f, int(720 * s)), size(g, int(720 * s))
    return memo(("cigar", k, o, s), make)


def smoker(im, k, o, cx, s, other=None):
    """him at the table line T, his stack in front of him on it"""
    f, g = cigar(k, o, s); X, Y = int(cx - 640 * s), int(T - 587 * s); put(im, f, X, Y); im = towers(im, ()); im = other(im) if other else im; return put(im, g, X, Y)      # other: Vale brings a piece of his own table, so he goes before the stack


def table(im, foot=0):
    def f(c):
        c.rectangle(0, T, W, 60 if not foot else H); c.set_source_rgb(*F.wood); c.fill(); c.set_source_rgb(*INK); c.set_line_width(9); c.move_to(0, T); c.line_to(W, T); c.stroke()
    return draw(im, f)


def say(im, text, head, **kw):
    if os.environ.get("MUTE"): return im                      # for the viewers who have never seen it: no words
    speech.series_look()

    def f(c): c.scale(2, 2); G["box"] = speech.draw(c, text, head, **kw)
    return draw(im, f)


def on(t): return vale_taps.on_beat((t / B % 1) * B + 1e-4, E.BPM)


def move(t, a, d=.34):
    u = E.step(t, a, d); return u * u * (3 - 2 * u)


# ---- the shots; u = seconds in the shot
def tap(t, u): return E.close((t / B % 1) * B)


def s_vale(t, u): im = E.world(t); return man(im, on(t), 37, 0, 540, 1.0, 30 * move(t, 4 * B + .25), 6 * move(t, 4 * B + .25))


def ruby(clip, t, name, a, b, h, x, y):
    k = int(round(np.interp(t, [SAYS[name] - .1, SAYS[name] + DUR[name] + .02, SAYS[name] + DUR[name] + .6], [a, b, b + 12]))); return memo(("ru", clip, k, h), lambda: size(badge(ruby_talk.frame(clip, k)), h)), x, y


def don_big(t, h, k, tb):
    don_sings.mouth, old = (lambda ts: k), don_sings.mouth
    try: q, dy = don_sings.don(0, tb)
    finally: don_sings.mouth = old
    y0, y1, x0, x1 = memo("db", lambda: (lambda y, x: (y.min() - 10, y.max() + 1, x.min(), x.max() + 1))(*np.where(don_sings.don(0, .5)[0][..., 3] > 40))); return memo(("dbg", id(q), h), lambda: size(q[y0:y1, x0:x1], h)), dy


def s_asks(t, u):
    im = memo("studio", lambda: studio(W, H)).copy(); q, dy = don_big(t, 1600, 0, B * float(np.interp(t - SAYS["secret"], [0, .15, .3, .5, .75, 1.0, 1.12, 1.25, 1.4, 1.65], [.5, .73, .9, 1.05, 1.5, 1.5, 1.73, 1.9, 2.05, 2.5]))); put(im, q, -110, 400 + dy); put(im, *ruby("who", t, "secret", 101, 146, 1560, 395, 440)); im = strap(im); return F.rtvcap.cap(im, "", "What’s your secret, Don?") if SAYS["secret"] - .05 <= t else im


def s_don(t, u):
    """close: "I sing." He waits. Then the two of them: "People sign and get mentioned.", and beside him stands one who has signed (Tomas, 31 Dec 12:04)"""
    MO = {0: lips.IDX["M"], 1: lips.IDX["E"], 2: lips.IDX["A"]}
    if t < SAYS["sing2"] - .06:
        im = memo("studio b", lambda: cv2.resize(studio(W, H)[300:1500, 200:875], (W, H), interpolation=cv2.INTER_CUBIC)).copy(); v = t - SAYS["sing1"]; tb = B * float(np.interp(v, [0, .2, .35, .5, .75], [.5, .73, .9, 1.05, 1.5])); q, dy = don_big(t, 2150, MO[lev("sing1", t)], tb); put(im, q, -150, 330 + int(dy * 1.6)); return F.rtvcap.cap(strap(im), "", "I sing.") if v > -.05 else strap(im)
    im = memo("studio", lambda: studio(W, H)).copy(); v = t - SAYS["sing2"]; tb = B * float(np.interp(v, [.3, .45, .6, .75, 1.05, 1.2, 1.35, 1.6], [.5, .73, .97, 1.5, 1.5, 1.73, 1.97, 2.5])); q, dy = don_big(t, 1600, MO[lev("sing2", t)], tb); put(im, q, -110, 400 + dy); k = int(np.interp(v, [0, 1.9], [146, 176])); fr = min(k, 166); put(im, memo(("ru", "who", fr, 1560), lambda: size(badge(ruby_talk.frame("who", fr)), 1560)), 395, 440); return F.rtvcap.cap(strap(im), "", "People sign and get mentioned.")


def s_foryou(t, u):
    im = memo("studio c", lambda: cv2.resize(studio(W, H)[260:1460, 380:1055], (W, H), interpolation=cv2.INTER_CUBIC)).copy(); put(im, *ruby("scandal", t, "foryou", 58, 106, 1900, 70, 330)); im = strap(im); return F.rtvcap.cap(im, "", "Mr. Vale, this one’s for you.") if t > SAYS["foryou"] - .05 else im


def strap(im):
    def f(c):
        for y, h, col in ((1560, 8, INK), (1568, 60, (.96, .91, .82)), (1628, 6, INK), (1634, 290, (.70, .05, .12))): c.rectangle(0, y, W, h); c.set_source_rgb(*col); c.fill()
        c.select_font_face("Inter", 0, 1); c.set_font_size(40); c.set_source_rgb(.70, .05, .12); c.arc(58, 1598, 12, 0, 7); c.fill(); c.move_to(84, 1612); c.show_text("LIVE"); c.set_source_rgb(*INK); c.move_to(200, 1612); c.show_text("RUBY TV")
    return draw(im, f)


def s_duo(t, u): im = memo("studio", lambda: studio(W, H)).copy(); return strap(pair(im, step_of(t / B - 14), don_sings.mouth(song_at(t)), 1.56, 190, 685, 1562))


def opening(b, m):
    """the two stars, b beats after the film's first frame (or before it)"""
    im = memo("studio", lambda: studio(W, H)).copy(); return strap(pair(im, sway(b + 5), m, 1.78, 243, 817, 1640))


def s_open(t, u): return opening(t / B, don_sings.mouth(song_at(t)))


def eyes_at(k):
    """the middle of Don's glasses in the opening when it shows frame k of the clip, and how wide his mirror head would be there"""
    def make():
        P = lips.lenses(clip()[k][..., ::-1].astype(np.float32).copy(), (270, 60, 520, 380), 38); (a, b), (c, d) = P; return ((a + c) / 2 - 382) * 1.78 + 243, ((b + d) / 2 - 720) * 1.78 + 1640, 650 * float(np.hypot(c - a, d - b)) * 1.78 / 275
    return memo(("eyes", k), make)


def pull_out(t):
    """out of his face into the first frame: one camera, so the last frame and the first are neighbours"""
    b = t / B; m = don_sings.mouth(song_at(t)); X, Y, w0 = eyes_at(sway(b - 51 + 5)); q = float(np.interp(b, [50.27, 51.0], [0, 1])); q = 1 - (1 - q) ** 2.2; z = float(np.exp(np.log(2550 / w0) * (1 - q))); o = opening(b - 51, m)
    if z < 1.004: return o
    x = min(540, z * X); x = max(x, W - z * (W - X)); y = min(1077 + (Y - 1077) * q, z * Y); y = max(y, H - z * (H - Y)); o = cv2.warpAffine(o, np.float32([[z, 0, x - z * X], [0, z, y - z * Y]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return head(o, m, w0 * z * 1.025, x, y, t) if z > 1.9 else o


def s_sofia(t, u):
    im = memo("room soft", lambda: cv2.GaussianBlur(cv2.resize(E.memo("plate", E.plate)[0][760:1360, 60:398], (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 2)).copy(); q = memo("sofbig", lambda: size(sofia(355), 1750)); put(im, q, 540 - int(.488 * q.shape[1]), 250 + int(26 * move(t, 20 * B, .2))); return im


def s_money(t, u): return smoker(E.world(t), 128 + int(u * 24), 0, 540, 1.35)


def towers(im, L, y=0):
    """L: x, foot, bundles, size, how high above its place"""
    table(im, 1)

    def f(c):
        for x, fy, n, s, up in L: c.save(); c.translate(x, fy - up); c.scale(s, s); F.MT.tower(c, 0, 0, n, seed=5 + n); c.restore()
        c.set_source_rgb(*INK); c.rectangle(0, 1764, W, 6); c.fill(); c.set_source_rgb(.72, .55, .26); c.rectangle(0, 1770, W, 14); c.fill(); c.set_source_rgb(.33, .20, .15); c.rectangle(0, 1784, W, 140); c.fill()
    return draw(im, f)


def s_two(t, u):
    im = E.world(t); sd = move(t, SAYS["supposed"] - .1); q = memo(("sf", lev("supposed", t)), lambda: size(sof(lev("supposed", t)), 730)); put(im, q, 428, T - 726 + int(18 * sd * (1 - move(t, SAYS["supposed"] + 1.2)))); im = table(im); o = lev("expensive", t); o = 3 if o == 2 and int(t * 5) % 2 else o
    man(im, on(t), 37 if t < SAYS["expensive"] - .1 or t > SAYS["expensive"] + DUR["expensive"] else 26, o, 306, .74, 16 * move(t, SAYS["expensive"] + 1.5), 0)
    if SAYS["supposed"] - .03 <= t < SAYS["supposed"] + DUR["supposed"] + .1: im = say(im, "That’s supposed to be me.", (398, 505, 48), below=True, chin=(400, 566), avoid=[(140, 560, 222, 690)])
    if SAYS["expensive"] - .03 <= t < SAYS["expensive"] + DUR["expensive"] + .1: im = say(im, "Stars are expensive, Sofía.", (153, 440, 48), below=True, chin=(153, 516), avoid=[(296, 500, 318, 580)])
    return im


def s_turn(t, u): G["et"] = t - 28 * B + 12.1 * B; return E.near(G["et"])


def s_dad(t, u):
    im = smoker(E.world(t), 60 + int(u * 13), lev("howmuch", t), 500, 1.35)
    return say(im, "How much for Sofía?", (250, 384, 76), aim=(182, 455), mouth=(250, 455), pin=(26, 398, 166, 512)) if SAYS["howmuch"] - .03 <= t < SAYS["howmuch"] + DUR["howmuch"] + .15 else im


def fumes(k):
    """only the smoke of his clip, frame k, right of him"""
    def make():
        f = memo(("cig", k), lambda: None) if ("cig", k) in E._c else None
        if f is None: E._c.pop(("cig", k), None); cigar(k, 0, .2); f = E._c[("cig", k)]
        q = f[0][:330, 770:].copy(); c = q[..., :3].astype(int); sm = ((c.max(2) - c.min(2) < 45) & (c.min(2) > 105) & (c.max(2) < 215)).astype(np.uint8); sm = cv2.morphologyEx(sm, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); q[..., 3] = (q[..., 3] * cv2.GaussianBlur(sm.astype(np.float32), (0, 0), 1)).astype(np.uint8); rp = lambda n, w: np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / w); q[..., 3] = (q[..., 3] * rp(q.shape[0], 40)[:, None] * rp(q.shape[1], 40)[None]).astype(np.uint8); return size(q[:, ::-1].copy(), 560)
    return memo(("fumes", k), make)


def s_cough(t, u):
    """the smoke reaches him; he holds it in, coughs, and the hand comes down on the table by itself"""
    a, b = 41.95 * B, 42.42 * B; im = E.world(t); i = 10; jerk = lambda c: float(np.clip(1 - max(0, np.floor((t - c) * 15) / 15) / .3, 0, 1)) if t >= c - .02 else 0
    n, o = (28, 0) if t < 41.35 * B else (15, 0) if t < a else (7, 21) if t < a + .17 else (15, 0) if t < b - .03 else (7, 40) if t < b + .26 else (26, 0); dy = 34 * jerk(a) + 62 * jerk(b) - (10 if n == 15 else 0)
    if o: E._c.setdefault(("vh", n, o), mouth_on(n, o))
    man(im, i, n, o, 540, 1.0, dy, 5 * jerk(b)); k = 84 + int(u * 14); q = fumes(min(k, 110)); x = 1060 - 900 * min(1, u / .75) - 60 * u; put(im, q, x, 745 - int(20 * u)); z = 1.28; x0, y0 = int(540 - 540 / z), 240; return cv2.resize(im[y0:y0 + int(H / z), x0:x0 + int(W / z)], (W, H), interpolation=cv2.INTER_CUBIC)


def s_slam(t, u):
    """the cough has thrown his hand on the table: the same finger from close, his smoke over it, the table jumps"""
    v = t - 43 * B; im = E.close(B - .001 + v if v < 0 else min(v, .4)); q = fumes(100 + int(u * 14)); put(im, q, 330 - int(120 * u), 60 - int(60 * u)); d = 0 if v < 0 else int(26 * (1 if v < .034 else -.6 if v < .1 else .3 if v < .134 else 0)); return cv2.warpAffine(im, np.float32([[1, 0, 0], [0, 1, d]]), (W, H), borderMode=cv2.BORDER_REPLICATE) if d else im


def mouth_on(n, m_):
    f = E.face(n).copy(); d = E.face(m_); m = np.zeros(f.shape[:2], np.float32); m[218:294, 88:236] = 1; m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; f[..., :3] = f[..., :3] * (1 - m) + d[..., :3] * m; return f


def s_pay(t, u):
    im = E.world(t); o = lev("tap", t); n = move(t, 35 * B + .02); man(im, 10 if t < 36.75 * B else on(t), 26 if o or t < SAYS["tap"] + DUR["tap"] else 32, 3 if o == 2 else o, 540, 1.0, 22 * n, 4 * n); z = 1.28; x0, y0 = int(540 - 540 / z), 240; im = cv2.resize(im[y0:y0 + int(H / z), x0:x0 + int(W / z)], (W, H), interpolation=cv2.INTER_CUBIC)
    if SAYS["tap"] - .03 <= t < SAYS["tap"] + DUR["tap"] + .15: mx, my = 540, (E.OY + 33.8 * E.K + 240 * 1.756 + 22 - y0) * z; im = say(im, "You pay per tap.", (mx / 2, my / 2 - 10, 62), aim=((mx - 184) / 2, my / 2))
    return im


def bank(n):
    """the stack that grows, out of Tomas's Dad Cash Growth clip: n = 1, 4, 7, 13 as he drew it; 23 = his 13 with ten of its own bundles more"""
    def make():
        if n == 29: q = bank(23); p = round((len(bank(13)) - len(bank(7))) / 6 * 6); c = len(q) - 60; return np.vstack([q[:c], q[c - p:]])
        if n == 23: q = bank(13); p = round((len(q) - len(bank(7))) / 6 * 10); c = len(q) - 60; return np.vstack([q[:c], q[c - p:]])
        a = memo("grow", lambda: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", GROW, "-vf", "crop=360:720:850:0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, 720, 360, 3))[{1: 22, 4: 38, 7: 52, 13: 75}[n]].astype(np.float32)
        m = np.clip((np.minimum(a[..., 0], a[..., 2]) - a[..., 1] - 60) / 130, 0, 1); q = 1 - m; f = np.clip((a - m[..., None] * np.array((255, 0, 255), np.float32)) / np.maximum(q, .05)[..., None], 0, 255); k, l, st, _ = cv2.connectedComponentsWithStats((q > .4).astype(np.uint8)); keep = cv2.dilate(np.isin(l, [i for i in range(1, k) if st[i, 4] > 4000 and st[i, 0] > 0]).astype(np.uint8), np.ones((3, 3), np.uint8)); f = np.dstack([f, 255 * q * keep]).astype(np.uint8); y, x = np.where(f[..., 3] > 40); f = f[y.min():, x.min():x.max() + 1]; f[-6:, :, :3] = INK_BGR; return size(f, int(len(f) * 1.35))
    return memo(("bank", n), make)


def cash(k):
    """Tomas's Dad Cash clip, frame k: Father, and apart from him the front of the stack that stands on the table"""
    def make():
        a = memo("cash", lambda: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", CASH, "-t", "1.3", "-vf", "crop=880:1080:560:0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, 1080, 880, 3))[k].astype(np.float32)
        bg = np.array((207, 212, 189), np.float32); d = np.abs(a - bg).max(2); n, l, st, _ = cv2.connectedComponentsWithStats((d < 14).astype(np.uint8)); out = np.isin(l, [i for i in range(1, n) if st[i, 4] > 1500]).astype(np.uint8); rim = cv2.dilate(out, np.ones((5, 5), np.uint8)) > 0
        q = np.where(out > 0, 0, np.where(rim, np.clip(d / 150, 0, 1), 1)); fg = np.clip((a - (1 - q[..., None]) * bg) / np.maximum(q, .05)[..., None], 0, 255); f = np.dstack([fg, q * 255]).astype(np.uint8); s = np.zeros((1080, 880), np.uint8)
        for y in range(850, 1080):
            x = np.where(a[y, 190:655, 1] > 125)[0]; x0, x1 = (x.min(), x.max()) if len(x) > 200 else (x0, x1); s[y, 190 + x0 - 9:190 + x1 + 10] = 1
        g = f.copy(); g[..., 3] = g[..., 3] * s; g[1071:, :, :3] = INK_BGR; return size(f, 972), size(g, 972)
    return memo(("cash", k), make)


INK_BGR = tuple(int(255 * c) for c in INK[::-1])


def s_pile(t, u, n):
    """a tap is a payment: Father's hand comes down on the beat and the stack beside him grows; the last time once more, over his head"""
    v = t - (38, 40, 44)[n - 1] * B; k = int(np.clip(round(11 + v * 24), 5, 20)); f, g = cash(k); X, Y, foot = -25, 592, 1564; L = [(0, (1, 4, 13)[n - 1])] + ([(B / 2, 23)] if n == 3 else []); im = E.world(t); put(im, f, X, Y); im = towers(im, ()); put(im, g, X, Y); old = (0, 1, 4)[n - 1]; dy = 0
    for a, new in L:
        w = v - a
        if w >= 0: old = new; h = (4, 10, 16)[n - 1] * (1.6 if a else 1); dy = int(h * (1 if w < .034 else -.6 if w < .1 else .3 if w < .134 else 0)); continue
        if w > -.1: q = bank(new); c = q[:len(q) - (len(bank(old)) if old else 0)]; put(im, c, 696, foot - len(q) - int(9000 * -w)) if foot - 9000 * -w > 0 else None
        break
    if old: put(im, bank(old), 696, foot - len(bank(old)))
    return cv2.warpAffine(im, np.float32([[1, 0, 0], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE) if dy else im


def s_end(t, u):
    """he has paid, the tower stands, and on the TV there is nothing but Don. One more tap: Don comes out of the TV and fills the picture, and the show begins again"""
    base = E.world(t); f, g = cigar(150 + int(u * 12), lev("said", t), 1.1); X, Y = int(300 - 640 * 1.1), int(T - 587 * 1.1); im = base.copy(); put(im, f, X, Y); im = towers(im, ()); q = memo("bank end", lambda: size(bank(29), int(len(bank(29)) * .82))); put(im, q, 772, T + 146 - len(q)); put(im, g, X, Y)
    if SAYS["said"] - .03 <= t < min(SAYS["said"] + DUR["said"] + .1, 49 * B): return say(im, "I said Sofía.", (150, 440, 62), aim=(181, 502), mouth=(150, 502))
    v = np.floor((t - 49 * B) * 30 + 1e-6) / 30
    if v < 0: return im
    if t >= 50.2 * B: return pull_out(t)
    p = float(np.interp(v, [0, .033, .067, .1, .133, .2, .267, .333], [.10, .25, .30, .28, .5, 1.05, .98, 1])); w, y = 690 + 910 * p, 486 + 664 * p; q = float(np.interp(t / B, [50, 50.2], [0, 1])); q *= q
    return head(im, don_sings.mouth(song_at(t)), w + (2550 - w) * q, 540, y + (1077 - y) * q, t)      # out of the TV, over the room, over everything


FN = dict(open=s_open, vale=s_vale, tap2=tap, duo=s_duo, sofia=s_sofia, two=s_two, dad=s_dad, end=s_end, t1=tap, t2=tap, cough=s_cough, slam=s_slam, **{"ruby asks": s_asks, "don": s_don, "ruby for you": s_foryou, "dad money": s_money, "my turn": s_turn, "pay per tap": s_pay, "p1": lambda t, u: s_pile(t, u, 1), "p2": lambda t, u: s_pile(t, u, 2), "p3": lambda t, u: s_pile(t, u, 3)})


def frame(n):
    t = n / FPS + 1e-6; i = [k for k, s in enumerate(START) if s - 1e-3 <= t][-1]; t -= START[i] - OLD[i]; G["t"] = t; return FN[CUTS[i][0]](t, t - OLD[i])


def sound(path):
    R = 48000; L = int(round(N / FPS * R)); o = np.zeros(L); rng = np.random.default_rng(4); dec = lambda f, *a: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *a, "-i", f, "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
    knock = dec(vale_taps.gags.LIB + "/vale_tap/take.mp4")[:int(.2 * R)]; knock /= np.abs(knock).max()

    def add(t, x, g): a = int(round(t * R)); x = x[:max(0, L - a)]; o[a:a + len(x)] += x * g
    for a, z, s in SONG:
        d = (z - a) * B; x = dec(os.environ["SONG"], "-ss", str(95.2 + s * B - .042), "-t", str(d + .02))[:int((d + .012) * R)]; e = np.ones(len(x)); q = int(.012 * R); e[:q] = np.linspace(0, 1, q) if a else 1; e[-q:] = np.linspace(1, 0, q) if z < SONG[-1][1] else 1; add(a * B, x * e, .55)
    t = np.arange(L) / R; b = t / B; o *= np.interp(b, [0, 4, 5.4, 6, 14, 14.02, 22, 22.15, 28, 28.4, 31, 35, 36.9, 37, 45, 45.1, 48.95, 49, 51], [1, 1, .35, 0, 0, 1, 1, .30, .30, .12, .12, .12, .12, .8, .8, .22, .22, 1, 1]); o += rng.normal(size=L) * .0012
    for k, g in [(4, .4), (5, .4), (19, .75)] + [(k, .2) for k in range(22, 28)] + [(37, .9), (39, .9), (41, .9)] + [(k, .22) for k in range(45, 49)] + [(43, 1.0), (49, 1.0)]: add(k * B, knock, g)
    for k, g, f0 in ((38, .55, 70), (40, .75, 56), (44, .8, 48), (44.5, 1.0, 40)): u = np.arange(int(.6 * R)) / R; add(k * B, np.sin(2 * np.pi * (f0 * u + 5 * (1 - np.exp(-u * 30)))) * np.exp(-u * 8) + np.convolve(rng.normal(size=len(u)), np.ones(24) / 24, "same") * np.exp(-u * 24) * 1.2, g)
    for n, v in V.items():
        if n.startswith("sing"): continue
        x = np.interp(np.arange(len(v) * 2) / 2, np.arange(len(v)), v); add(SAYS[n], x / np.sqrt((x ** 2).mean()), .15 if n != "vale_turn" else .16)
    lp = lambda x: np.convolve(np.convolve(x, np.hanning(161) / np.hanning(161).sum(), "same"), np.hanning(161) / np.hanning(161).sum(), "same")
    a = int(round(10.9 * B * R)); g = int(round(GAP * R)); o = np.concatenate([o[:a], rng.normal(size=g) * .0012, o[a:L - g]])
    d = 8 * B + GAP; x = lp(dec(os.environ["SONG"], "-ss", str(95.2 + 2 * B - .042), "-t", str(d))); e = np.minimum(1, np.minimum(np.arange(len(x)) / (.3 * R), np.arange(len(x))[::-1] / (.05 * R))); add(6 * B, x * e, .24)
    for n in ("sing1", "sing2"): x = np.interp(np.arange(len(V[n]) * 2) / 2, np.arange(len(V[n])), V[n]); add(SAYS[n], x / np.sqrt((x ** 2).mean()), .15)
    for k, g in ((41.95, .5), (42.40, .85)):          # a cough, made in code: a burst of air, then a short falling voice
        u = np.arange(int(.3 * R)) / R; air = np.diff(np.convolve(rng.normal(size=len(u) + 1), np.ones(9) / 9, "same")); air /= np.abs(air).max(); f = 150 - 170 * u; ph = 2 * np.pi * np.cumsum(f) / R; v = sum(np.sin(h * ph) / h ** .6 * np.exp(-((h * f - 700) / 450) ** 2) for h in range(1, 16)); v /= np.abs(v).max(); add(k * B, air * np.exp(-u * 26) * np.minimum(1, u * 900) * .9 + v * np.exp(-u * 15) * np.minimum(1, u * 90) * .8, g)
    k = int(.04 * R); t0 = 95.2 + 12 * B - .042; pre = dec(os.environ["SONG"], "-ss", str(t0 - 1), "-t", "1.02")[R - k:R] * .55; w_ = np.linspace(0, 1, k); o[-k:] = o[-k:] * (1 - w_) + pre * w_          # the last 40 ms run into the song's own sample at frame 0
    o = np.tanh(o * 1.25) / 1.25; w = wave.open(path + ".raw.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(o, -.99, .99) * 32767).astype("<i2").tobytes()); w.close()
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", path + ".raw.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(e.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0]); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path + ".raw.wav", "-af", "volume=%.2fdB,alimiter=limit=.68:level=0:attack=2:release=60:latency=1" % (-14.6 - I), "-ar", "48000", path], check=True); print("raw", I)


def part(a):
    i, x, y = a; p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "/tmp/mt/f/p%02d.mp4" % i], stdin=subprocess.PIPE)
    for n in range(x, y): p.stdin.write(frame(n).tobytes())
    p.stdin.close(); p.wait(); return i


if __name__ == "__main__":
    if not os.path.exists("/tmp/mt/duo.npy"): np.save("/tmp/mt/duo.npy", clip())
    if A[0] == "part": part(tuple(map(int, A[1:])))
    elif A[0] == "cuts": json.dump([q for (n, _), s, z in zip(CUTS, START, START[1:] + [N / FPS]) for q in ([[n, s, z]] if n != "don" else [[n, s, SAYS["sing2"] - .06], ["don signs", SAYS["sing2"] - .06, z]])], open(A[1], "w"))
    elif A[0] == "sheet":
        ts = [float(x) for x in A[2:]] or [s + min(.5, (z - s) * .6) for s, z in zip(START, START[1:] + [N / FPS])]; I = [cv2.resize(frame(min(N - 1, int(np.ceil(t * FPS)))), (int(os.environ.get('TW', 360)), int(os.environ.get('TW', 360)) * 16 // 9), interpolation=cv2.INTER_AREA) for t in ts]
        while len(I) % 7: I.append(I[0] * 0)
        cv2.imwrite(A[1], np.vstack([np.hstack(I[k:k + 7]) for k in range(0, len(I), 7)]))
    else:
        c = [int(np.ceil(s * FPS - 1e-2)) for s in START] + [N]; J = [(i, c[i], c[i + 1]) for i in range(len(START)) if not A[2:] or CUTS[i][0] in A[2:]]
        from concurrent.futures import ThreadPoolExecutor
        me = lambda j: subprocess.run([sys.executable, os.path.abspath(__file__), "part", *map(str, j)], check=True)
        with ThreadPoolExecutor(int(os.environ.get("JOBS", 1))) as p: list(p.map(me, J))
        open("/tmp/mt/f/l.txt", "w").write("".join("file 'p%02d.mp4'\n" % i for i in range(len(START)))); sound("/tmp/mt/f/s.wav"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "/tmp/mt/f/l.txt", "-i", "/tmp/mt/f/s.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", A[1]], check=True); print(N, N / FPS)
