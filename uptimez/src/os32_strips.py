"""One Star v32 stage 6: motion strips (10 fps PNG sheets, drawing by drawing), Tomas 22 Dec 11:21: holds + Gemini
keys, the quick moments first.
  python3 os32_strips.py [name ...]   -> customer-success/stage6/strip_<name>.png
  3.3    Recovered. at the chest, then the lift (his OS_D7b_01..16, v32 tie/stain/fit): 0.5 s chest, 0.4 s lift, top held
  3.5    the throw and the hit (gemini32/throw/os32_3.5_3.5b_v2.mp4, stage 3)
  4.3a   the pull from the pocket and the 7 up (gemini32/batch2/c4seq/os32_4.3a_4.3s_v1.mp4)"""
import os, sys, subprocess
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
CS = os.path.join(HERE, "..", "customer-success")
OUT = os.path.join(CS, "stage6")
FPS = 10
TW, TH = 216, 384


def sheet(name, frames, labels, cols=7):
    rows = (len(frames) + cols - 1) // cols
    sh = Image.new("RGB", (cols * TW, rows * (TH + 18)), "white"); d = ImageDraw.Draw(sh)
    for i, (im, lb) in enumerate(zip(frames, labels)):
        x, y = (i % cols) * TW, (i // cols) * (TH + 18)
        sh.paste(im.convert("RGB").resize((TW, TH)), (x, y + 18)); d.text((x + 4, y + 3), lb, fill="black")
    p = os.path.join(OUT, "strip_%s.png" % name); sh.save(p)
    return p


def from_clip(path, t0=0.0, t1=None):
    tmp = "/tmp/strip_clip"; os.makedirs(tmp, exist_ok=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % t0, "-i", path]
    if t1:
        cmd += ["-t", "%.3f" % (t1 - t0)]
    subprocess.run(cmd + ["-vf", "fps=%d" % FPS, os.path.join(tmp, "f%03d.png")], check=True)
    return [Image.open(os.path.join(tmp, f)).copy() for f in sorted(os.listdir(tmp))]


# 3.3: which of his drawings shows at each 1/10 s (14 = 1.42 s): chest 0.5, lift 0.4, the top held 0.5
SEQ33 = [1, 2, 3, 3, 3, 5, 8, 11, 14, 16, 16, 16, 16, 16]
SAY33 = 6                      # "Recovered." over the head for the first 0.6 s (the plan reaches his crown at f09)


def s33():
    import os32_say as SAY
    D = os.path.join(CS, "stage5", "d7b_v32")
    heads = [dict(who="don", x=268.2, y=397.8, r=103.8, screen=None)]
    frames, labels = [], []
    for i, f in enumerate(SEQ33):
        im = Image.open(os.path.join(D, "OS_D7b_%02d.png" % f)).convert("RGB")
        if i < SAY33:
            im, _ = SAY.bubble("3.3", im, heads)
        frames.append(im); labels.append("%.1f s  f%02d" % (i / FPS, f))
    return sheet("3.3", frames, labels)


def s35():
    """3.5 on the board's frame (OS-C3, suspicious, the corner in his pocket) with two Gemini keys of the throw
    (throw32/T35_K1 release, K2 follow-through; his arm is Gemini's, as 4.3a), then 3.5b (stage 3's DON hit)"""
    import os32_cams as OC; OC._measure(); OC.hands_setup()
    import os32_gemini_batch2 as B; B.install()
    import os32_board5 as BD, os32_stop3 as S, os32_say as SAY
    BD.BUBBLES[0] = False
    k0, _ = BD.frame([r for r in BD.ROWS if r[0] == "3.5"][0]); heads = list(S.HEADS)
    k0 = k0.convert("RGB")
    T = os.path.join(CS, "gemini32", "throw32")
    k1 = Image.open(os.path.join(T, "T35_K1_gemini_1.png")).convert("RGB")
    k2 = Image.open(os.path.join(T, "T35_K2_gemini_1.png")).convert("RGB")
    said, _ = SAY.bubble("3.5", k0.copy(), heads)
    plan = [(said, "K0 line")] * 11 + [(k1, "K1 release")] * 2 + [(k2, "K2 follow")] * 5
    fd = os.path.join(CS, "gemini32", "throw", "clip35")
    bs = sorted(f for f in os.listdir(fd) if f.startswith("b"))[::3]
    bb = [Image.open(os.path.join(fd, f)).convert("RGB") for f in bs]
    bb += [bb[-1]] * (15 - len(bb))
    plan += [(im, "3.5b hit") for im in bb]
    return sheet("3.5", [p[0] for p in plan], ["%.1f s  %s" % (i / FPS, p[1]) for i, p in enumerate(plan)])


def s43a():
    """4.3a: his four Gemini drawings (os32_c4_seq.TIMING, 1.30 s), then the cut to 4.3s as the board has it
    (OS-C5, the shock face, 1.0 s): the c4seq clip ended on OS-C5's plain face"""
    import os32_c4_seq as C4
    fr, lb = [], []
    t = 0
    for name, n in C4.TIMING[:-1]:
        im = C4.aligned(name)
        for _ in range(n):
            if t % 3 == 0:
                fr.append(im); lb.append("%.1f s  4.3a %s" % (t / 30.0, name))
            t += 1
    shock = Image.open(os.path.join(CS, "stage5", "B_4.3s.png")).convert("RGB")
    for i in range(10):
        fr.append(shock); lb.append("%.1f s  4.3s shock" % (1.3 + i / FPS))
    return sheet("4.3a", fr, lb)


INS = os.path.join(CS, "gemini32", "inserts")


def _keys(plan):
    fr, lb = [], []
    for f, n, tag in plan:
        im = Image.open(os.path.join(INS, f)).convert("RGB")
        for _ in range(n):
            fr.append(im); lb.append("%.1f s  %s" % (len(lb) / FPS, tag))
    return fr, lb


def s52():
    """5.2 (1.5 s): her pen writes the number on the tape, Gemini keys K1 (P), K2 (PA + 5), then the board's insert"""
    fr, lb = _keys([("I-5.2k1_gemini_1.png", 4, "K1 P"), ("I-5.2k2_gemini_1.png", 4, "K2 PA 5"),
                    ("I-5.2_check.png", 7, "final 555")])
    return sheet("5.2", fr, lb)


def s63():
    """6.3i (1.0 s), the real phone with 1/5 in her hand (before 6.3 from 22 Dec 11:47); then 6.3 (1.5 s): seated Pam,
    phone face up (K0), she turns it (the board's 6.3v), it lies face down under her hand (K2, held)"""
    fr, lb = _keys([("I-6.3i_gemini_1.png", 10, "6.3i 1/5"), ("I-6.3k0_gemini_1.png", 4, "K0 face up"),
                    ("I-6.3v_gemini_1.png", 3, "6.3v turns"), ("I-6.3k2_gemini_1.png", 8, "K2 face down")])
    return sheet("6.3", fr, lb)


# ---- holds by code (Tomas 11:22): a push-in about the speaker's head, blinks and mouths from his Gemini faces ----
_SET = []


def _setup():
    if not _SET:
        import os32_cams as OC; OC._measure(); OC.hands_setup()
        import os32_gemini_batch2 as B; B.install()
        _SET.append(1)


_CACHE = {}


def _still(name, face, robot=None):
    """the board's frame of shot `name` with Don's face replaced by `face` (no bubble), and its HEADS.
    robot: None = the board's robot; a number 0..1 = it keeps the phone (os32_robot_hold), the 1/5 swollen by it"""
    import os32_board5 as BD, os32_stop3 as S
    key = (name, face, robot)
    if key not in _CACHE:
        _setup()
        BD.BUBBLES[0] = False
        row = [r for r in BD.ROWS if r[0] == name][0]
        src = row[2]
        cast = [(m[0], m[1], face) + tuple(m[3:]) if m[0] == "don" else m for m in src[2]]
        keep = S.person
        if robot is not None:
            import os32_robot_hold as RH
            S.person = lambda mark, pid, cam, f=None, l=None: [RH.layer(cam, robot)] if mark == "robot" else keep(mark, pid, cam, f, l)
        try:
            im, _ = BD.frame((row[0], row[1], (src[0], src[1], cast), row[3]))
        finally:
            S.person = keep
        _CACHE[key] = (im.convert("RGB"), [dict(h) for h in S.HEADS])
    return _CACHE[key]


def _push(im, heads, z, who="don"):
    """zoom z about the speaker's head (the head stays where it is); heads moved with it (540 space)"""
    h = [x for x in heads if x["who"] == who]
    if z == 1.0 or not h:
        return im, heads
    hx, hy = h[0]["x"] * 2, h[0]["y"] * 2
    out = im.transform(im.size, Image.AFFINE, (1 / z, 0, hx - hx / z, 0, 1 / z, hy - hy / z), Image.BICUBIC)
    hs = [dict(x, x=hx / 2 + (x["x"] - hx / 2) * z, y=hy / 2 + (x["y"] - hy / 2) * z, r=x["r"] * z,
               screen=None if not x.get("screen") else tuple(hx / 2 + (v - hx / 2) * z if i % 2 == 0 else
                                                             hy / 2 + (v - hy / 2) * z for i, v in enumerate(x["screen"])))
          for x in heads]
    return out, hs


MOUTH = [0, 2, 1, 2, 0, 1, 2, 1]                   # closed, open, half ... for the talk triples, 1/10 s each


def hold(name, length, face, push=0.04, blinks=(), blink_face=108, talk=None, say=None, robot=None, faces=()):
    """a held shot at 10 fps: face (a number or a talk triple), a push-in of `push` over the shot (ease in-out),
    blinks at the given times (one drawing), talk = (t0, t1) mouths from the triple, say = (t0, t1) the bubble;
    robot = None (the board's) or (t0, t1): it keeps the phone, the 1/5 pulsing while it speaks in that window;
    faces = ((t1, face), ...): an earlier face held until t1 (review 3: 1.4 starts on the reading face)"""
    import os32_say as SAY
    n = int(round(length * FPS))
    fr, lb = [], []
    for i in range(n):
        t = i / FPS
        f, tag = (face[0] if isinstance(face, tuple) else face), ""
        for t1, ff in faces:
            if t < t1:
                f = ff; break
        if talk and talk[0] <= t < talk[1] and isinstance(face, tuple):
            f = face[MOUTH[int((t - talk[0]) * FPS) % len(MOUTH)]]; tag = "talk"
        elif any(abs(t - b) < 0.05 for b in blinks):
            f = blink_face; tag = "blink"
        rb = None
        if robot is not None:
            import os32_robot_hold as RH
            rb = RH.TALK[int((t - robot[0]) * FPS) % len(RH.TALK)] if robot[0] <= t < robot[1] else 0.0
            if rb:
                tag += " rob"
        im, heads = _still(name, f, rb)
        u = i / max(1, n - 1); z = 1.0 + push * (3 * u * u - 2 * u * u * u)
        im, heads = _push(im, heads, z)
        if say and say[0] <= t < say[1]:
            im, _ = SAY.bubble(name, im, heads); tag += " say"
        fr.append(im); lb.append("%.1f %s f%d %s" % (t, name, f, tag))
    return fr, lb


def _file(path, length, tag):
    im = Image.open(path).convert("RGB").resize((1080, 1920))
    n = int(round(length * FPS))
    return [im] * n, ["%.1f %s" % (i / FPS, tag) for i in range(n)]


def s1():
    """scene 1 (0.00-12.75 s), shot by shot as the board (lengths of board v2):
    1.1 the gag (stage 4's frames, every 3rd) and the horror held to 2.17; 1.2a the post (v31 insert, 2.0 s);
    1.2b Don reads (90, push 4 %, a blink); 1.4 the robot's V.O., Approved. 8.82-9.54 (2.82-3.54 in the shot,
    PROUD 75/76/77, blinks); 1.4b-a the reply (still); 1.4b-b Stupid human. (93, the line runs from 11.00 in
    1.4b-a, so the bubble is on the whole shot as on the board)"""
    import os32_board5 as BD
    G4 = os.path.join(CS, "stage4", "gag_frames")
    fr, lb = [], []
    for f in range(0, 58, 3):
        fr.append(Image.open(os.path.join(G4, "f%02d.png" % f)).convert("RGB")); lb.append("%.1f 1.1 gag f%02d" % (f / 30, f))
    hor = Image.open([r for r in BD.ROWS if r[0] == "1.1 gag"][0][2][1]).convert("RGB").resize((1080, 1920))
    while len(fr) < 22:
        fr.append(hor); lb.append("%.1f 1.1 horror" % (len(fr) / FPS - 0.1))
    import os32_inserts as IN
    for i in range(20):
        fr.append(IN.post_12a(i / FPS)); lb.append("%.1f 1.2a %s" % (i / FPS, IN.count_12a(i / FPS)[0]))
    for args in [("1.2b", 1.83, 90, 0.04, (0.9,), 108, None, None),
                 ]:
        a, b = hold(*args); fr += a; lb += b
    # review 3: the robot keeps the phone and speaks (V.O. 6.25-8.62 = 0.25-2.62 in 1.4); Don reads (90) until
    # "Human approval required." (about 1.4), blinks, and the PROUD face comes for Approved.
    a, b = hold("1.4", 4.58, (75, 76, 77), 0.05, (1.3, 4.1), 104, (2.82, 3.54), (2.82, 3.9),
                robot=(0.25, 2.62), faces=((1.3, 90),)); fr += a; lb += b
    import os32_inserts as IN
    for i in range(10):
        fr.append(IN.reply_14b_a(i / FPS)); lb.append("%.1f 1.4b-a reply" % (i / FPS))
    # 1.4b-b: Stupid human. held, then he snatches his phone back from the robot (Gemini keys, review 3, Tomas 12:15
    # "darom"): K1 the grab (0.9), K2 at his chest (1.0-1.17), so 2.1 opens with the phone in his hands
    a, b = hold("1.4b-b", 0.9, 93, 0.0, (0.6,), 103, None, (0.0, 0.9), robot=(9, 9)); fr += a; lb += b
    import os32_say as SAY
    _, heads = _still("1.4b-b", 93, 0.0)
    K = os.path.join(CS, "gemini32", "keys14")
    for t, f in ((0.9, "K14_1"), (1.0, "K14_2"), (1.1, "K14_2")):
        im = Image.open(os.path.join(K, f + "_gemini_1.png")).convert("RGB").resize((1080, 1920))
        im, _ = SAY.bubble("1.4b-b", im, heads)
        fr.append(im); lb.append("%.1f 1.4b-b %s say" % (t, f))
    return sheet("s1", fr, lb, cols=10)


STRIPS = {"3.3": s33, "3.5": s35, "4.3a": s43a, "5.2": s52, "6.3": s63, "s1": s1}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in sys.argv[1:] or STRIPS:
        print(STRIPS[n]())
