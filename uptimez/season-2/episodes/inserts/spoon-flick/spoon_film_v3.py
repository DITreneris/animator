"""The spoon flick, moved, v3 (Tomas 28 Dec 15:36): Father only drinks his coffee behind the glass, then walks in and spills it on her for real (his Gemini clip, dad_clip.py). v2: board v6 in motion, 12 drawings a second.
  SOFIA_LIB3=<library_v3> python3 spoon_film_v3.py <work dir> <out.mp4>      SPOON_MUTE=1: no bubbles; ONLY="3 40": just those drawings; PLAN=1: only the times"""
import os, sys, json, functools, subprocess; OUT, DST = sys.argv[1:3]; sys.argv = ["x", OUT]; os.makedirs(OUT, exist_ok=True); WANT = {k: os.environ.pop(k, None) for k in ("PLAN", "ONLY")}
import spoon_board_v6 as Z, dad_clip as DC_, dad_cup as DP, bp_set as bs, cv2, numpy as np, math, soundfile as sf
from spoon_board_v6 import A, V, M, H, cup, P, NEAR, WIDE, CLOSE, DUO, EYE, HERE, ACT, TWO, cloud, warp, SA, O, Y, drop; from spoon_board_v3 import cup_front
sys.argv = ["x", OUT, DST]; os.environ["PLAN"] = "1"
sys.path.insert(0, os.path.join(HERE, "../../02-risen")); import e02_lips as LP; import spoon_film as F1; del os.environ["PLAN"]
NEAR, DUO, ACT = (607, 372, 2.66), (652, 334, 2.58), (652, 336, 2.62)          # her spoon hand and her tail whole in every picture (Tomas 28 Dec 16:04; gate: spoon_edges.py)
TF = 12; MUTE = bool(os.environ.get("SPOON_MUTE")); PH = json.load(open(HERE + "/voices/phones.json")); LEN = {n: sf.info(HERE + "/voices/%s.wav" % n).duration for n in PH}; lips = F1.lips; spray_l = F1.spray
# her mouth by sound, in each mood
SAY_AS = {"fake": {"U": ("o", 20, 25), "O": ("o", 21, 26), "A": ("o", 25, 32), "E": ("o", 30, 15), "C": ("o", 21, 12), "M": ("line", 22, 0), "F": ("o", 16, 6)},
          "disgust": {"U": ("o", 12, 13), "O": ("o", 16, 18), "A": ("o", 19, 21), "E": ("o", 27, 11), "C": ("o", 19, 9), "M": ("sneer", 34, 0), "F": ("o", 16, 6)},
          "plead": {"U": ("o", 11, 10), "O": ("o", 14, 13), "A": ("frown_open", 26, 23), "E": ("frown_open", 28, 13), "C": ("frown_open", 21, 11), "M": ("quiver", 26, 0), "F": ("o", 14, 6)}}; SAY_AS["leak"] = SAY_AS["fake"]
PLAN, SAY, HIT = [], {}, {}
now = lambda: len(PLAN) / TF
add = lambda *q: PLAN.extend(q)
def her(cam, win, *who, x=()): add(*[("her", cam, win, w, x) for w in who])          # win: "open" (the blinds are up all film long, or he could not see her: Tomas 28 Dec 14:37), or Father's (state, arms, lips, palm); who: a pose number or (pose, face, hand, tear, stain, shake, mouth); x: extras
def a(pose, face, hand=None, tear=None, stain=None, shake=0.0, mouth=None, left=None): return (pose, face, hand, tear, stain, shake, mouth, left)
def air(q, up): return (q[0], "AIR", round(up, 2), q)          # the same drawing, breathing
J = ("JUDGE", 1.0, None, True); T = lambda up=1.0, l=None, palm=True: ("TWIN", up, l, palm)
def flick(cam, win, first): her(cam, win, *first); d = len(PLAN); [her(cam, win, p, x=("left", i)) for i, p in enumerate((7, 8, 9, 9))]; return d / TF
# 1. alone: a nasty flick, the loud number, the smile gets out
HIT["flick1"] = flick(NEAR, "open", (1, 1, 4, 5, 5)); her(NEAR, "open", 10); on = SAY["dress"] = now() + 1 / TF; L = lips("dress", on); d0 = len(PLAN); n = math.ceil(LEN["dress"] * TF) + 2
for i in range(n): f = "fake" if i < .55 * n else "leak"; c = L.get(d0 + i); her(CLOSE, "open", a(12 if i < 1 else 13, f, shake=(0, -3)[i // 2 % 2] if f == "fake" else 0., mouth=SAY_AS[f][c] if c else (("o", 14, 12) if f == "fake" else None)))
her(CLOSE, "open", a(13, "leak"))
# 2. E03
HIT["memory"] = now(); add(*[("mem", "tip", i) for i in range(3)]); HIT["wine"] = now(); add(*[("mem", "wine", i) for i in range(3)], *[("mem", "stain", i) for i in range(1)], *[("mem", "eyes", i) for i in range(3)], *[("mem", "sad", i) for i in range(5)]); HIT["back"] = now()
# 3. the face goes off
her(CLOSE, "open", *[a(16, "flat")] * 2, a(17, "flat")); on = SAY["fake"] = now(); L = lips("fake", on); d0 = len(PLAN)
for i in range(math.ceil(LEN["fake"] * TF) + 1): c = L.get(d0 + i); her(CLOSE, "open", a(18, "disgust", mouth=SAY_AS["disgust"][c] if c else None))
HIT["flick2"] = flick(WIDE, "open", (2, 4, 5, 5))
# 4. the lake; Father behind the glass, at his coffee
W = lambda pose="hold", look=(-1.0, 0.0), x=718, lid=10.3: ("cup", x, pose, look, lid); CAM = (681, 364, 1.95); X0 = 776
HIT["drip"] = now() + 3 / TF; add(*[("eye", i) for i in (0, 1, 2, 3, 4, 5, 5)]); add(*[("face", "hold", (-.8, .9), 6.5)] * 3, *[("face", "hold", (-.8, .9), 10.3)] * 2); HIT["sip"] = now(); add(*[("face", "sip", (-.9, .2), 10.3)] * 4)
her(DUO, W("sip"), 10, a(25, "freeze", shake=-4), *[a(25, "freeze")] * 3); her(DUO, W(), a(25, "watch")); HIT["clink"] = now(); her(DUO, W(), *[a(32, "watch")] * 2, a(25, "watch", left="down"))          # caught: the spoon goes back into the cup, and from here on both her hands are free (Tomas 28 Dec 16:07: eleven seconds with the spoon in the air)
# 5. now she means it, for him
her(ACT, W(), a(25, "breath", left="down"), air(a(25, "breath", left="down"), 1.0)); on = SAY["cry"] = now() + 1 / TF; L = lips("cry", on); d0 = len(PLAN); n = 1 + math.ceil(LEN["cry"] * TF) + 2; w = .42 * n
for i in range(n): c = L.get(d0 + i); her(ACT, W("sip" if .45 < i / n < .8 else "hold"), a(25, "plead", "heart", None if i < w else round(min(1, (i - w) / (n - 2 - w)) ** 1.3, 2), shake=(0, 2.5)[i % 2], left="out" if 2 <= i < w + 2 else "down", mouth=SAY_AS["plead"][c] if c else (("quiver", 30, 0) if i % 2 else ("quiver", 26, 0))))
HIT["gone"] = now(); her(ACT, W(), a(25, "flat", "heart", left="down"), *[a(25, "bliss", "heart", left="down")] * 2)
# 6. one camera to the end: he leaves the window, walks in drinking, walks into her elbow; the coffee leaves his cup and lands on her
# he turns and walks off behind the glass, drinking: his own walk from the clip, turned over
def B(i): return air(a(25, "bliss", "heart" if i < 9 or i > 18 else None, left="out" if 3 <= i < 9 or 19 <= i < 26 else "down"), .5 - .5 * math.cos(i * 2 * math.pi / 12))          # she takes her applause: a hand thrown out, both down for a deep breath, once more
her(CAM, W(), B(0)); her(CAM, W(look=(.9, 0)), B(1)); her(CAM, ("away", 100, 718.0), B(2)); [her(CAM, ("away", 19 + 2 * i, round(721 + 9.2 * i, 1)), B(3 + i)) for i in range(13)]; her(CAM, "open", B(16)); HIT["walk"] = now()
clip = lambda n, who, lip=None, X=X0: her(CAM, "open", who, x=("clip", n, round(X, 1), lip))
for n in range(19, 50, 2): clip(n, B(17 + (n - 19) // 2), X=X0 + (50 - n) * 2.9)
HIT["bump"] = now()
for n in range(50, 70, 2): clip(n, (25, "JOLT", "bliss", (0, -4, -2)[(n - 50) // 2]) if n < 56 else a(25, "freeze", "heart", left="down") if n < 62 else a(17, "hit", left="out", stain=round(.04 * (n - 60) / 2, 2), shake=(-5, 3, 0, 0)[(n - 62) // 2]))
HIT["spill"] = HIT["bump"] + 6 / TF
for i, n in enumerate((70, 74, 80, 84, 84)): clip(n, a(17, "hit", stain=.22, left="out") if i < 1 else a(17, "down", stain=round(.3 + .1 * i, 2), left="out"))
RAGE = lambda i: air(a(25, "murder", stain=1.0, left="down"), .5 - .5 * math.cos(i * 2 * math.pi / 14))
for i, n in enumerate((102, 105, 108)): clip(n, RAGE(i))
on = SAY["dad"] = now(); L = lips("dad", on); d0 = len(PLAN); n = math.ceil(LEN["dad"] * TF) + 4
for i in range(n): clip(110 + min(i, 18), RAGE(i + 3), L.get(d0 + i))
her(NEAR, "open", 32, 32); N = len(PLAN)
BUB = {}
for name, text, cam, kind in (("dress", "Oops! Your dress!", CLOSE, 0), ("fake", "Too fake. Again.", CLOSE, 0), ("cry", "I'm so sorry!", ACT, -78), ("dad", "I'm so sorry.", CAM, "beside")):
    for d in range(round(SAY[name] * TF - .5), min(N, math.ceil((SAY[name] + LEN[name]) * TF) + 2)):
        if PLAN[d][0] == "her" and PLAN[d][1] == cam: BUB[d] = (text, cam, kind)


TAIL = (M.S.to540((760, 291), CAM), *(int(v) for v in M.S.to540((712, 228), CAM)))
def away(k, n, x):
    """behind the glass, his walk from the clip turned over: he goes to the right"""
    import cairo; gx, gy, gw, gh = bs.OFFICE_GLASS; c = k.c; w = M.RL.E.WHO["father"]; s = M.GLASS_DAD["s"]; feet = M.GLASS_DAD["head"] - w["base_head"] * s; u = 1.5 / 5.9 * s / .60; a = np.ascontiguousarray(DC_.cut(n)[:, ::-1]); c.save(); c.rectangle(gx + 1, M.STACK, gw - 2, gy + gh - M.STACK - 1); c.clip(); c.save(); c.translate(x - 240 * u, feet - 1100 * u); c.scale(u, u); c.set_source_surface(cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, 720, 1280)); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore(); c.rectangle(gx, gy, gw, gh); c.clip(); c.set_source_rgba(.80, .86, .92, .08); c.paint(); c.restore()
def glass(cam, front, win):
    """the open window with Father behind it, his cup in the hand that is nearer to her (as in the clip)"""
    if win[0] == "cup": _, x, pose, look, lid = win
    def inside(k, st, hand=None):
        if win[0] == "away": return away(k, win[1], win[2])
        gx, gy, gw, gh = bs.OFFICE_GLASS; c = k.c; w = M.RL.E.WHO["father"]; s = M.GLASS_DAD["s"]; c.save(); c.rectangle(gx + 1, M.STACK, gw - 2, gy + gh - M.STACK - 1); c.clip(); c.save(); c.translate(2 * x, 0); c.scale(-1, 1); DP.cup_dad(x, M.GLASS_DAD["head"] - w["base_head"] * s, s, pose, look=(-look[0], look[1]), lid=lid)(k); c.restore(); c.rectangle(gx, gy, gw, gh); c.clip(); c.set_source_rgba(.80, .86, .92, .08); c.paint(); c.restore()
    keep, M.in_window = M.in_window, inside
    try: return V.room(cam, front, "JUDGE")
    finally: M.in_window = keep
def spoon_in(k):
    """the spoon left standing in the cup: its handle over the rim"""
    x, y = V.CUP; c = k.c; c.save(); c.set_line_cap(1)
    for w, col in ((4.2, V.INK), (2.0, (.86, .89, .91))): c.set_source_rgb(*col); c.set_line_width(w); c.move_to(x + 2, y - 12); c.line_to(x - 8, y - 35); c.stroke()
    c.restore()
def right(i):
    """his coffee, from beyond the picture's edge onto her blouse, then falling off her"""
    def f(k):
        g = np.random.default_rng(4)
        for q, (x, y, r, an) in enumerate(Z.SPRAY):
            if i < 1: drop(k, x + 62, y - 2, r, 184)
            elif i == 1: drop(k, x, y, r, an)
            else:
                t = i - 1; vx, vy = g.uniform(-9, 24), g.uniform(-13, 1); X, Y_ = 668 + vx * t, 392 + vy * t + 8 * t * t
                if Y_ < 500: drop(k, X, Y_, r * .75, math.degrees(math.atan2(vy + 16 * t, vx)))
    return f
def eyes_down(im):
    """Ruby's own eyes, looking at the stain"""
    import cairo; a_ = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy(); s = cairo.ImageSurface.create_for_data(a_, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s)
    for x0, m in ((370, 1), (641, -1)):
        q = lambda x, y: (x0 + m * x / 3, 320 + y / 3); c.save(); c.move_to(*q(80, 208)); c.curve_to(*q(110, 150), *q(160, 116), *q(200, 116)); c.curve_to(*q(260, 118), *q(300, 180), *q(330, 236)); c.curve_to(*q(300, 270), *q(250, 299), *q(208, 299)); c.curve_to(*q(150, 299), *q(100, 262), *q(80, 208)); c.clip(); c.set_source_rgb(1, 1, 1); c.paint(); x, y = q(212, 268)
        for r, col in ((28, (.157, .106, .09)), (24, (.43, .28, .16)), (12, (.157, .106, .09))): c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgb(*col); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(x + 7, y - 9, 6, 0, 7); c.fill(); c.restore()
    s.flush(); return a_[..., :3].copy()
def pic(name): return cv2.resize(cv2.imread(HERE + "/memory/" + name), (1080, 1920), interpolation=cv2.INTER_AREA)
def crop(im, x, y, w): z = 1080 / w; return cv2.warpAffine(im, np.float32([[z, 0, -x * z], [0, z, -y * z]]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def punch(im, z, dx=0, dy=0): return cv2.warpAffine(im, np.float32([[z, 0, 540 * (1 - z) + dx], [0, z, 900 * (1 - z) + dy]]), (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
@functools.lru_cache(None)
def picture(q):
    if q[0] == "her":
        _, cam, win, p, x = q; air_ = 0.0; jolt = 0; free = None; dip = p in (1, 2, 32) or isinstance(p, tuple) and p[0] == 32
        if isinstance(p, tuple) and p[1] == "AIR": free, air_, p = p[3][7], p[2], SA.act(*p[3])
        elif isinstance(p, tuple) and p[1] == "JOLT": free, jolt, p = 1, p[3], SA.act(25, p[2], "heart", left="down")
        elif isinstance(p, tuple): free = p[7]; p = SA.act(*p)
        front = [cup] + ([spoon_in, cup_front] if free else []) + [lambda k: (k.c.save(), k.c.translate(jolt, 0), O.lay(k, p, air_), k.c.restore())] + ([cup_front] if dip else [])
        if x and x[0] == "left": front.append(spray_l(x[1]))
        if x and x[0] == "right": front.append(right(x[1]))
        if x and x[0] == "dad": front.insert(0, Z.dad_beside(x[1]))
        if win == "open": im = V.room(cam, front, None)
        elif win[0] in ("cup", "away"): im = glass(cam, front, win)
        else:
            st, A.ARMS[0], A.LIPS[0], A.PALM[0] = win
            try: im = H(front, st, cam)
            finally: A.ARMS[0], A.LIPS[0], A.PALM[0] = 1.0, None, True
        if x and x[0] == "clip": im = DC_.paste(im, cam, x[1], x[2], x[3])
        if x == ("left", 0): im = punch(im, 1.035, 0, 0)
        if x == ("right", 1): im = punch(im, 1.05, -14, 6)
        if x == ("right", 2): im = punch(im, 1.02, 8, -3)
        return im
    if q[0] == "face": return glass((718, 262, 5.2), [], ("cup", 718, q[1], q[2], q[3]))
    if q[0] == "eye": A.DROP[0] = q[1]; im = V.eyeline(V.room(EYE, [Z.lake, cup, P(10)])); A.DROP[0] = None; return im
    _, w, i = q
    if w == "tip": im = crop(pic("4_tip.png"), 14 * i, -60 + 12 * i, 1080 - 28 * i)
    elif w == "wine": im = punch(crop(pic("2_splash.png"), 0, -60, 1080), (1.10, 1.05, 1.02)[i], (10, -6, 0)[i], (-14, 8, 0)[i])
    elif w == "stain": im = crop(pic("5_stain.png"), 0, -60, 1080)
    elif w == "eyes": im = crop(eyes_down(pic("5_stain.png")), 20 + 16 * i, -40 + 18 * i, 1040 - 32 * i)
    else: im = warp("6_hands.jpg", 20 + 8 * i, 225 + 14 * i, 760 - 16 * i)
    return cloud(im)
def frame(d):
    im = picture(PLAN[d])
    if d in BUB and not MUTE:
        t, cam, kind = BUB[d]; im = im.copy(); im = Y.dad(im, t) if kind == "dad" else M.side(im, t, *TAIL) if kind == "beside" else Y.her(im, cam, t, kind)
    return im
if __name__ == "__main__":
    json.dump(dict(n=N, tf=TF, say=SAY, hit=HIT, len=LEN), open(OUT + "/times.json", "w"), indent=1); print(N, "drawings %.2f s" % (N / TF), {k: round(v, 2) for k, v in SAY.items()}, {k: round(v, 2) for k, v in HIT.items()})
    if WANT["PLAN"]: sys.exit()
    if WANT["ONLY"]: [cv2.imwrite(OUT + "/d%03d.png" % d, frame(d)) for d in map(int, WANT["ONLY"].split())]; sys.exit()
    e = subprocess.Popen(("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r %d -i - -r 24 -c:v libx264 -crf 15 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709" % TF).split() + [DST], stdin=subprocess.PIPE)
    for d in range(N): im = frame(d); e.stdin.write(cv2.cvtColor(im, cv2.COLOR_BGR2RGB).tobytes()); cv2.imwrite(OUT + "/s%03d.jpg" % d, cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA))
    e.stdin.close(); e.wait()
