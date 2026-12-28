"""The spoon flick, moved, v2 (Tomas 28 Dec 14:29, "darom"): board v6 in motion, 12 drawings a second.
  SOFIA_LIB3=<library_v3> python3 spoon_film_v2.py <work dir> <out.mp4>      SPOON_MUTE=1: no bubbles; ONLY="3 40": just those drawings; PLAN=1: only the times"""
import os, sys, json, functools, subprocess; OUT, DST = sys.argv[1:3]; sys.argv = ["x", OUT]; os.makedirs(OUT, exist_ok=True); WANT = {k: os.environ.pop(k, None) for k in ("PLAN", "ONLY")}
import spoon_board_v6 as Z, cv2, numpy as np, math, soundfile as sf
from spoon_board_v6 import A, V, M, H, cup, P, NEAR, WIDE, CLOSE, DUO, EYE, HERE, ACT, TWO, cloud, warp, SA, O, Y, drop; from spoon_board_v3 import cup_front
sys.argv = ["x", OUT, DST]; os.environ["PLAN"] = "1"
sys.path.insert(0, os.path.join(HERE, "../../02-risen")); import e02_lips as LP; import spoon_film as F1; del os.environ["PLAN"]
TF = 12; MUTE = bool(os.environ.get("SPOON_MUTE")); PH = json.load(open(HERE + "/voices/phones.json")); LEN = {n: sf.info(HERE + "/voices/%s.wav" % n).duration for n in PH}; lips = F1.lips; spray_l = F1.spray
# her mouth by sound, in each mood
SAY_AS = {"fake": {"U": ("o", 20, 25), "O": ("o", 21, 26), "A": ("o", 25, 32), "E": ("o", 30, 15), "C": ("o", 21, 12), "M": ("line", 22, 0), "F": ("o", 16, 6)},
          "disgust": {"U": ("o", 12, 13), "O": ("o", 16, 18), "A": ("o", 19, 21), "E": ("o", 27, 11), "C": ("o", 19, 9), "M": ("sneer", 34, 0), "F": ("o", 16, 6)},
          "plead": {"U": ("o", 11, 10), "O": ("o", 14, 13), "A": ("frown_open", 26, 23), "E": ("frown_open", 28, 13), "C": ("frown_open", 21, 11), "M": ("quiver", 26, 0), "F": ("o", 14, 6)}}; SAY_AS["leak"] = SAY_AS["fake"]
PLAN, SAY, HIT = [], {}, {}
now = lambda: len(PLAN) / TF
add = lambda *q: PLAN.extend(q)
def her(cam, win, *who, x=()): add(*[("her", cam, win, w, x) for w in who])          # win: "open" (the blinds are up all film long, or he could not see her: Tomas 28 Dec 14:37), or Father's (state, arms, lips, palm); who: a pose number or (pose, face, hand, tear, stain, shake, mouth); x: extras
def a(pose, face, hand=None, tear=None, stain=None, shake=0.0, mouth=None): return (pose, face, hand, tear, stain, shake, mouth)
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
# 4. the lake; Father
HIT["drip"] = now() + 3 / TF; add(*[("eye", i) for i in (0, 1, 2, 3, 4, 5, 5)]); add(("dad", "TO"), *[("dad", "JUDGE")] * 5)
her(DUO, J, 10, a(25, "freeze", shake=-4), *[a(25, "freeze")] * 3); HIT["spoon"] = now(); [her(DUO, T(u, None, False), a(25, "freeze")) for u in (.25, .7, 1, 1, 1)]
her(DUO, T(.5), a(25, "watch")); on = SAY["dad"] = now() + 1 / TF; HIT["arms"] = on - 1 / TF; L = lips("dad", on); d0 = len(PLAN); n = 1 + math.ceil(LEN["dad"] * TF) + 1
for i in range(n): her(DUO, T(1, L.get(d0 + i)), 25 if i == n // 2 else a(25, "watch"))
# 5. now she means it
her(ACT, J, 25, (25, "AIR", 1.0)); on = SAY["cry"] = now() + 1 / TF; L = lips("cry", on); d0 = len(PLAN); n = 1 + math.ceil(LEN["cry"] * TF) + 2; w = .42 * n
for i in range(n): c = L.get(d0 + i); her(ACT, J, a(25, "plead", "heart", None if i < w else round(min(1, (i - w) / (n - 2 - w)) ** 1.3, 2), shake=(0, 2.5)[i % 2], mouth=SAY_AS["plead"][c] if c else (("quiver", 30, 0) if i % 2 else ("quiver", 26, 0))))
HIT["gone"] = now(); her(ACT, J, a(25, "flat", "heart"), a(25, "smug2", "heart")); her(ACT, "open", *[a(25, "smug2", "heart")] * 4)
# 6. his turn
her(TWO, "open", a(25, "smug2", "heart"), x=("right", 0)); HIT["flick3"] = now(); [her(TWO, "open", a(17, "hit", stain=.0 + .06 * i, shake=(-5, 3, 0, 0, 0)[i]), x=("right", 1 + i)) for i in range(4)]
her(ACT, "open", *[a(25, "down", stain=round(.35 + .12 * i, 2)) for i in range(5)]); her(TWO, "open", *[a(25, "murder", stain=1.0)] * 2, x=("dad", None))
on = SAY["dadfake"] = now(); L = lips("dadfake", on); d0 = len(PLAN); [her(TWO, "open", a(25, "murder", stain=1.0), x=("dad", L.get(d0 + i))) for i in range(math.ceil(LEN["dadfake"] * TF) + 4)]
her(NEAR, "open", 32, 32); N = len(PLAN)
BUB = {}
for name, text, cam, kind in (("dress", "Oops! Your dress!", CLOSE, 0), ("fake", "Too fake. Again.", CLOSE, 0), ("dad", "I'm so sorry.", DUO, "dad"), ("cry", "I'm so sorry!", ACT, -78), ("dadfake", "Too fake. Again.", TWO, "beside")):
    for d in range(round(SAY[name] * TF - .5), min(N, math.ceil((SAY[name] + LEN[name]) * TF) + 2)):
        if PLAN[d][0] == "her" and PLAN[d][1] == cam: BUB[d] = (text, cam, kind)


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
        _, cam, win, p, x = q; air = 0.0
        if isinstance(p, tuple) and p[1] == "AIR": air, p = p[2], 25
        elif isinstance(p, tuple): p = SA.act(p[0], p[1], p[2], p[3], p[4], p[5], p[6])
        front = [cup, lambda k: O.lay(k, p, air)] + ([cup_front] if p in (1, 2, 32) else [])
        if x and x[0] == "left": front.append(spray_l(x[1]))
        if x and x[0] == "right": front.append(right(x[1]))
        if x and x[0] == "dad": front.insert(0, Z.dad_beside(x[1]))
        if win == "open": im = V.room(cam, front, None)
        else:
            st, A.ARMS[0], A.LIPS[0], A.PALM[0] = win
            try: im = H(front, st, cam)
            finally: A.ARMS[0], A.LIPS[0], A.PALM[0] = 1.0, None, True
        if x == ("left", 0): im = punch(im, 1.035, 0, 0)
        if x == ("right", 1): im = punch(im, 1.05, -14, 6)
        if x == ("right", 2): im = punch(im, 1.02, 8, -3)
        return im
    if q[0] == "dad": return M.shot4a(q[1])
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
        t, cam, kind = BUB[d]; im = im.copy(); im = Y.dad(im, t) if kind == "dad" else M.side(im, t, *Z.TAIL) if kind == "beside" else Y.her(im, cam, t, kind)
    return im
if __name__ == "__main__":
    json.dump(dict(n=N, tf=TF, say=SAY, hit=HIT, len=LEN), open(OUT + "/times.json", "w"), indent=1); print(N, "drawings %.2f s" % (N / TF), {k: round(v, 2) for k, v in SAY.items()}, {k: round(v, 2) for k, v in HIT.items()})
    if WANT["PLAN"]: sys.exit()
    if WANT["ONLY"]: [cv2.imwrite(OUT + "/d%03d.png" % d, frame(d)) for d in map(int, WANT["ONLY"].split())]; sys.exit()
    e = subprocess.Popen(("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r %d -i - -r 24 -c:v libx264 -crf 15 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709" % TF).split() + [DST], stdin=subprocess.PIPE)
    for d in range(N): im = frame(d); e.stdin.write(cv2.cvtColor(im, cv2.COLOR_BGR2RGB).tobytes()); cv2.imwrite(OUT + "/s%03d.jpg" % d, cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA))
    e.stdin.close(); e.wait()
