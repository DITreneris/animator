"""The spoon flick, moved: board v5 with all of Tomas's 32 poses as motion, 12 drawings a second.
  SOFIA_LIB3=<library_v3> python3 spoon_film.py <work dir> <out.mp4>      SPOON_MUTE=1: no bubbles (for the zone gate); ONLY="3 40": just those drawings as pictures"""
import os, sys, json, functools, subprocess; OUT, DST = sys.argv[1:3]; sys.argv = ["x", OUT]; os.makedirs(OUT, exist_ok=True)
import spoon_board_v5 as Y, cv2, numpy as np, math, soundfile as sf
from spoon_board_v5 import A, V, M, H, cup, NEAR, WIDE, CLOSE, DUO, EYE, HERE, cloud, warp
B = A.B
import oops_cuts as O; from spoon_board_v3 import cup_front, INK, BROWN
sys.path.insert(0, os.path.join(HERE, "../../02-risen")); import e02_lips as LP
TF = 12; MUTE = bool(os.environ.get("SPOON_MUTE")); PH = json.load(open(HERE + "/voices/phones.json")); LEN = {n: sf.info(HERE + "/voices/%s.wav" % n).duration for n in PH}

# --- her mouths: every shape is cut from his own pictures (13's round mouth, 16's line, 12's bitten lip, 29 and 31's smiles) and laid where the pose's own mouth was
SHAPE = {"M": (16, 1, 1), "U": (13, 1, 1), "O": (13, 1.3, 1.25), "A": (13, 1.4, 1.4), "E": (13, 1.75, .85), "C": (13, 1.35, .72), "F": (12, .8, .8)}; HAPPY = {"M": (29, 1, .8), "E": (31, 1, 1), "C": (29, 1, 1), "F": (12, .8, .8), "U": (29, .8, 1), "O": (31, .9, 1.1), "A": (31, 1, 1.15)}
def bgr(n, only=True):
    """his picture n; only: nothing but the mouth on bare skin"""
    a = cv2.imread("%s/gemini/oops_seq/%02d.png" % (HERE, n)); b = np.empty_like(a); b[:] = a[800, 760]; w = np.s_[757:830, 632:750]; b[w] = a[w]; return b if only else a
SK = bgr(16, False)[815, 690].astype(float)
def talk(n, code, happy=False):
    """pose n with the mouth of a sound; upright heads only (12, 13, 16-19, 22-26, 28, 29, 31 keep one place)"""
    key = (n, code, happy)
    if key in O._C: return key
    src, zx, zy = (HAPPY if happy else SHAPE)[code]; Z = O.cut(n).copy(); box = np.s_[753:842, 630:752]; m = cv2.warpAffine(bgr(src), np.float32([[zx, 0, 690 * (1 - zx)], [0, zy, 790 * (1 - zy)]]), (1080, 1920), flags=cv2.INTER_CUBIC)[box].astype(float)
    a = np.clip((np.abs(m - SK).sum(2) - 14) / 40, 0, 1); e = np.zeros(Z.shape[:2], np.uint8); cv2.ellipse(e, (690, 794), (54, 31), 0, 0, 360, 255, -1); e[757:796, 632:750] = 255; wipe = e[box] > 0; q = Z[box].astype(float); q[wipe, :3] = SK; q[..., :3] = q[..., :3] * (1 - a[..., None]) + m * a[..., None]; Z[box] = q.clip(0, 255).astype(np.uint8); O._C[key] = np.ascontiguousarray(Z); return key
def lips(name, on):
    """{drawing: mouth}; two frames ahead of the sound"""
    Q, carry = [], None
    for p, a, b in PH[name]:
        if p in ".,!?:;…": carry = None; continue
        if p in "ˈˌ ː": carry = a if carry is None else carry; continue
        Q.append((LP.MAP.get(p, "C"), on + (a if carry is None else carry) - 1 / 12, on + min(b, LEN[name]) - 1 / 12)); carry = None
    out = {}
    for d in range(int((on - .1) * TF), int((on + LEN[name]) * TF) + 2):
        t0, t1 = d / TF, (d + 1) / TF; w = [(min(t1, y) - max(t0, x), c in "MF", c) for c, x, y in Q if min(t1, y) > max(t0, x)]
        if w: out[d] = max(w, key=lambda v: v[0] + .03 * v[1])[2]
        elif Q[0][1] < t0 < Q[-1][2]: out[d] = "M"
    return out

# --- the coffee: seven drops on their own throws from the spoon
def spray(n):
    """n drawings after the bowl lets go"""
    def f(k):
        for i, (x, y, r, a) in enumerate(Y.Q.DROPS):
            t = n + 1; ox, oy = 530, 349; vx, vy = (x - ox), (y - oy); px, py = ox + vx * t * 1.05, oy + vy * t + 4.5 * (t * t - 1) * .9; vyn = vy + 8.1 * t; ang = math.degrees(math.atan2(vyn, vx)); c = k.c
            if py > 505: continue
            c.save(); c.translate(px, py); c.rotate(math.radians(ang) if n else math.radians(a)); c.move_to(r * 2.1, 0); c.curve_to(r * .6, -r * .55, r * .3, -r, -r * .1, -r); c.curve_to(-r * 1.35, -r, -r * 1.35, r, -r * .1, r); c.curve_to(r * .3, r, r * .6, r * .55, r * 2.1, 0); c.close_path(); c.set_source_rgb(*BROWN); c.fill_preserve(); c.restore(); c.set_source_rgb(*INK); c.set_line_width(1.3); c.stroke()
    return f

# --- the plan: (seconds are drawings / 12)
def flick(cam, dad=None, first=(1, 3, 4, 5, 5, 6)): return [("hall", cam, dad, p, None) for p in first] + [("hall", cam, dad, 7, 0), ("hall", cam, dad, 8, 1), ("hall", cam, dad, 9, 2), ("hall", cam, dad, 9, 3)]
PLAN, SAY, HIT = [], {}, {}
def now(): return len(PLAN) / TF
def add(*q): PLAN.extend(q)
def hall(cam, dad, *poses): add(*[("hall", cam, dad, p, None) for p in poses])
def line(name, cam, dad, poses, lead=1, tail=2, happy=False):
    """the poses take turns under the line; her mouth follows the sound; poses given as {share of the line: pose}"""
    on = now() + lead / TF; SAY[name] = on; n = lead + math.ceil(LEN[name] * TF) + tail; L = lips(name, on); d0 = len(PLAN)
    for i in range(n):
        u = (i - lead) / max(1, n - lead - tail); p = [v for s, v in poses if u >= s or s == poses[0][0]][-1]; c = L.get(d0 + i); add(("hall", cam, dad, p if c is None or p in (14, 27, 30) else (p, c, happy), None))
HIT["flick1"] = 6 / TF; add(*flick(NEAR)); hall(NEAR, None, 10); hall(CLOSE, None, 11, 12)
line("dress", CLOSE, None, ((0, 13), (.10, 14), (.20, 13), (.80, 15)), 0, 1); hall(CLOSE, None, 16)
HIT["memory"] = now(); add(*[("mem", 0, i) for i in range(4)]); HIT["wine"] = now(); add(*[("mem", 1, i) for i in range(5)]); add(*[("mem", 2, i) for i in range(5)])
hall(CLOSE, None, 17, 19, 20, 21, 21, 22); line("fake", CLOSE, None, ((0, 23), (.55, 18), (.8, 24)), 0, 1)
HIT["flick2"] = now() + 5 / TF; add(*flick(WIDE, "ON", (2, 4, 5, 5, 6)))
add(("dad", "ON"), ("dad", "ON"), *[("dad", "TO")] * 3); HIT["drip"] = now() + 3 / TF; add(*[("eye", i) for i in range(6)]); add(("dad", "TO"), *[("dad", "JUDGE")] * 4)
hall(DUO, "JUDGE", 24, 25, 25); add(("hall", DUO, ("TWIN", .45, None), 25, None))
on = SAY["dad"] = now() + 1 / TF; HIT["arms"] = on - 1 / TF; L = lips("dad", on); d0 = len(PLAN)
m = 1 + math.ceil(LEN["dad"] * TF) + 1
for i in range(m): add(("hall", DUO, ("TWIN", 1, L.get(d0 + i)), (25, "AIR", round(.5 - .5 * math.cos(math.pi * min(1, 1.35 * i / m)), 1)), None))          # she draws a long breath under his line
T = ("TWIN", 1, None); hall(DUO, T, 26); line("sorry", DUO, T, ((0, 28), (.36, 27), (.44, 28)), 1, 1); hall(DUO, ("TWIN", .45, None), 29); line("perfect", DUO, "JUDGE", ((0, 29), (.4, 31), (.9, 30)), 1, 2, True)
HIT["slam"] = now() + 3 / TF; add(*[("fall", u) for u in (.18, .52, .9)]); hall(DUO, None, 31, 29); hall(NEAR, None, 32, 32); N = len(PLAN)
BUB = {}          # drawing -> (line, camera, whose, dx)
for name, text, cam, dx in (("dress", "Oops! Your dress!", CLOSE, 0), ("fake", "Too fake. Again.", CLOSE, 0), ("dad", "I'm so sorry.", DUO, None), ("sorry", "I'm so sorry!", DUO, -78), ("perfect", "Perfect.", DUO, -74)):
    for d in range(round(SAY[name] * TF - .5), min(N, math.ceil((SAY[name] + LEN[name]) * TF) + 2)):
        if PLAN[d][0] == "hall" and PLAN[d][1] == cam: BUB[d] = (text, cam, name == "dad", dx)
for d in list(BUB):          # one bubble at a time
    if BUB[d][0] == "I'm so sorry." and d >= round(SAY["sorry"] * TF - .5): del BUB[d]

# --- the drawings
@functools.lru_cache(None)
def picture(q):
    if q[0] == "hall":
        _, cam, dad, p, n = q; code = None
        air = 0.0
        if isinstance(p, tuple) and p[1] == "AIR": air, p = p[2], 25
        elif isinstance(p, tuple): p = talk(*p)
        if isinstance(dad, tuple): dad, A.ARMS[0], A.LIPS[0] = dad
        front = [cup, lambda k: O.lay(k, p, air)] + ([cup_front] if p in (1, 2, 32) else []) + ([] if n is None else [spray(n)])
        try: return H(front, dad, cam)
        finally: A.ARMS[0], A.LIPS[0] = 1.0, None
    if q[0] == "dad": return M.shot4a(q[1])
    if q[0] == "eye": A.DROP[0] = q[1]; return V.eyeline(V.room(EYE, [A.flood, cup, lambda k: O.lay(k, 10)]))
    if q[0] == "fall":          # the blinds come down over him: the shut window down to the rail, the open one under it
        up, shut = picture(("hall", DUO, "JUDGE", 31, None)), picture(("hall", DUO, None, 31, None)); d = cv2.absdiff(up, shut).max(2) > 12; ys = np.nonzero(d.any(1))[0]; y = int(ys[0] + (ys[-1] - ys[0]) * q[1]); im = up.copy(); im[:y] = shut[:y]
        m = d.astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)) > 0
        for a, b, col in ((y - 4, y + 22, (38, 28, 27)), (y, y + 18, (196, 205, 208))): s = im[a:b]; s[m[a:b]] = col
        return im
    if q[0] == "mem":
        _, w, i = q; u = i / 5
        if w == 0: im = warp("1_spoon", 20 + 60 * u, 225 + 95 * u, 760 - 120 * u)
        elif w == 1: z = (.80, .97, 1.04, 1.0, 1.0)[i]; im = warp("2_splash", 540 - 540 / z * (1 / 1.0) * 1.0 if z > 1 else 0, -60 + (0, 10, 18, 4, 0)[i], 1080 / max(z, 1)); im = splash(im, i)
        else: im = warp("3_after", 60 * u, 200 + 70 * u, 960 - 60 * u)
        return cloud(im)
def splash(im, i): return im
def frame(d):
    im = picture(PLAN[d])
    if d in BUB and not MUTE:
        t, cam, dad, dx = BUB[d]; im = Y.dad(im.copy(), t) if dad else Y.her(im.copy(), cam, t, dx)
    return im
if __name__ == "__main__":
    json.dump(dict(n=N, tf=TF, say=SAY, hit=HIT, len=LEN), open(OUT + "/times.json", "w"), indent=1); print(N, "drawings %.2f s" % (N / TF), {k: round(v, 2) for k, v in SAY.items()}, {k: round(v, 2) for k, v in HIT.items()}, "poses unused:", sorted(set(range(1, 33)) - {p[3][0] if isinstance(p[3], tuple) else p[3] for p in PLAN if p[0] == "hall"}))
    if "PLAN" in os.environ: sys.exit()
    if "ONLY" in os.environ:
        for d in map(int, os.environ["ONLY"].split()): cv2.imwrite(OUT + "/d%03d.png" % d, frame(d))
        sys.exit()
    e = subprocess.Popen(("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r %d -i - -r 24 -c:v libx264 -crf 15 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709" % TF).split() + [DST], stdin=subprocess.PIPE)
    for d in range(N): im = frame(d); e.stdin.write(cv2.cvtColor(im, cv2.COLOR_BGR2RGB).tobytes()); cv2.imwrite(OUT + "/s%03d.jpg" % d, cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA))
    e.stdin.close(); e.wait()
