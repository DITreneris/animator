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
GEM = os.path.join(CS, "gemini32")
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
OTS33 = 9                      # from here (the last 0.5 s) the over-the-shoulder handover, grill 22 Dec: Gemini K33,
                               # our plan without the 7 and Don's face 75 laid in (gemini32/keys33/K33_A.png)


def s33():
    import os32_say as SAY
    D = os.path.join(CS, "stage5", "d7b_v32")
    heads = [dict(who="don", x=268.2, y=397.8, r=103.8, screen=None)]
    frames, labels = [], []
    for i, f in enumerate(SEQ33):
        if i >= OTS33:
            frames.append(Image.open(os.path.join(CS, "gemini32", "keys33", "K33_A.png")).convert("RGB"))
            labels.append("%.1f s  OTS handover" % (i / FPS)); continue
        im = Image.open(os.path.join(D, "OS_D7b_%02d.png" % f)).convert("RGB")
        if i < SAY33:
            im, _ = SAY.bubble("3.3", im, heads)
        frames.append(im); labels.append("%.1f s  f%02d" % (i / FPS, f))
    return sheet("3.3", frames, labels)


ZOOM35B = [0.93]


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
    if ZOOM35B[0]:                                   # 22 Dec: Don's arm touched the right edge; 0.93 out, edges repeated
        import cv2, numpy as np
        def _out(im, z=ZOOM35B[0]):
            a = np.asarray(im); h, w = a.shape[:2]; cx, cy = w * 0.40, h * 0.55
            M = np.float32([[z, 0, cx * (1 - z)], [0, z, cy * (1 - z)]])
            return Image.fromarray(cv2.warpAffine(a, M, (w, h), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE))
        bb = [_out(im) for im in bb]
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


def _still(name, face, robot=None, look=None, paddle=None, printing=None):
    """the board's frame of shot `name` with Don's face replaced by `face` (no bubble), and its HEADS.
    robot: None = the board's robot; a number 0..1 = it keeps the phone (os32_robot_hold), the 1/5 swollen by it"""
    import os32_board5 as BD, os32_stop3 as S
    key = (name, face, robot, look, paddle, printing)
    if key not in _CACHE:
        _setup()
        BD.BUBBLES[0] = False
        row = [r for r in BD.ROWS if r[0] == name][0]
        src = row[2]
        cast = [(m[0], m[1], face) + tuple(m[3:]) if m[0] == "don" else m for m in src[2]]
        if look is not None:                             # opt-in (4.2b): Pam's eyes
            cast = [(m[0], m[1], m[2] if len(m) > 2 else None, look) if m[0].startswith("pam") else m for m in cast]
        keep = S.person
        if printing is not None:                         # opt-in (3.1p): the robot prints the plan
            import os32_print31 as P31
            S.person = lambda mark, pid, cam, f=None, l=None: [P31.layer(cam, printing)] if mark == "robot" else keep(mark, pid, cam, f, l)
        elif paddle is not None:                         # opt-in (4.4): the robot rolls in with the paddle
            import os32_paddle as PD
            S.person = lambda mark, pid, cam, f=None, l=None: [PD.layer(cam, paddle)] if mark == "robot_step" else keep(mark, pid, cam, f, l)
        elif robot is not None:
            import os32_robot_hold as RH
            S.person = lambda mark, pid, cam, f=None, l=None: [RH.layer(cam, robot)] if mark == "robot" else keep(mark, pid, cam, f, l)
        out = BD.OUT; BD.OUT = "/tmp/strip_board"; os.makedirs(BD.OUT, exist_ok=True)   # never over the board's B_*.png
        try:
            im, _ = BD.frame((row[0], row[1], (src[0], src[1], cast), row[3]))
        finally:
            S.person = keep; BD.OUT = out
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


def hold(name, length, face, push=0.04, blinks=(), blink_face=108, talk=None, say=None, robot=None, faces=(),
         looks=(), paddle=False, printing=False):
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
        lk = None
        for t1, l in looks:                              # ((t1, look), ...): Pam's eyes held until t1
            if t < t1:
                lk = l; break
        im, heads = _still(name, f, rb, lk, round(t, 2) if paddle else None, round(t, 2) if printing else None)
        u = i / max(1, n - 1); z = 1.0 + push * (3 * u * u - 2 * u * u * u)
        for sw in (say if isinstance(say, list) else [say] if say else []):   # one or more (t0, t1[, LINES key])
            if sw[0] <= t < sw[1]:                       # the bubble where the board puts it, then the push
                im, _ = SAY.bubble(sw[2] if len(sw) > 2 else name, im, heads); tag += " say"   # (placed on the pushed head it fell into the rail)
        im, heads = _push(im, heads, z)
        fr.append(im); lb.append("%.1f %s f%s %s" % (t, name, f, tag))
    return fr, lb


def _file(path, length, tag, push=0.0):
    """a still held; push (opt-in): a slow push-in about the frame's centre, eased"""
    im = Image.open(path).convert("RGB").resize((1080, 1920))
    n = int(round(length * FPS))
    fr = []
    for i in range(n):
        u = i / max(1, n - 1); z = 1.0 + push * (3 * u * u - 2 * u * u * u)
        fr.append(im if z == 1.0 else im.transform(im.size, Image.AFFINE, (1 / z, 0, 540 - 540 / z, 0, 1 / z, 960 - 960 / z), Image.BICUBIC))
    return fr, ["%.1f %s" % (i / FPS, tag) for i in range(n)]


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
    a, b = hold("1.4", 4.58, (75, 76, 77), 0.05, (1.3, 4.1), 104, (2.82, 3.54), [(0.25, 2.62, "1.4r"), (2.82, 3.9)],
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


def s2():
    """scene 2 (12.75-17.75 s): 2.1a dialing (v31 insert, 0.5 s); 2.1 Let's fix this together. (v31 13.50-15.00 =
    0.25-1.75 in the shot, INVESTOR 81/82/83, push 4 %, a blink after); 2.2a FRI 9:00 (v31 insert, 1.2 s) under
    the Client's V.O. Nine o'clock. Your office.; 2.2b Don's shock (119) with a quick push of 8 %, no blink"""
    import os32_board5 as BD
    fr, lb = [], []
    a = from_clip(BD.V31, 12.85, 13.25)[:4]; a += a[-1:]   # v31's dialing is 12.8-13.2 (12.75 is its reply, 13.25 the room)
    fr += a; lb += ["%.1f 2.1a v31" % (i / FPS) for i in range(len(a))]
    a, b = hold("2.1", 2.17, (81, 82, 83), 0.04, (1.95,), 106, (0.25, 1.75), (0.25, 2.05)); fr += a; lb += b
    a = from_clip(BD.V31, 15.6, 16.8)[:12]
    fr += a; lb += ["%.1f 2.2a v31" % (i / FPS) for i in range(len(a))]
    a, b = hold("2.2b", 1.13, 119, 0.08); fr += a; lb += b
    return sheet("s2", fr, lb, cols=10)


def s3_part():
    """scene 3 up to 3.4b (17.75-29.84 s); 3.3 and 3.5 have their own strips (s33, s35):
    3.1 the robot's V.O. (17.85-20.29 = 0.10-2.54, off screen left: Don listens, 118), Approved. (20.45-21.17 = 2.70-3.42), PROUD 75/76/77, push 4 %;
    3.1b the roll to the door and 3.2a the calendar (v31 inserts); 3.2 R1 walks in the door (os32_entrance, the
    step's phase every 1/10 s); 3.2w the room held; 3.4 the plan under his Gemini finger (still); 3.4b brow up"""
    import os32_board5 as BD, os32_entrance as EN, os32_pocket as PK, cs_cal
    fr, lb = [], []
    # 3.1p (grill 22 Dec): Don and the robot; it prints the plan (os32_print31) and says its line in a bubble, Don
    # listens pleased (118); 3.1: the close-up, PROUD for Approved. (2.70 = 0.15 into it)
    a, b = hold("3.1p", 2.55, 118, 0.02, (2.3,), 104, None, [(0.10, 2.55, "3.1p")], printing=True); fr += a; lb += b
    a, b = hold("3.1", 1.12, (75, 76, 77), 0.04, (1.0,), 104, (0.15, 0.87), (0.15, 1.0)); fr += a; lb += b
    a = from_clip(BD.V31, 21.52, 22.52)[:10]                  # 21.42 is still v31's 3.1
    fr += a; lb += ["%.1f 3.1b v31" % (i / FPS) for i in range(len(a))]
    a = from_clip(BD.V31, 22.42, 23.25)[:8]; fr += a; lb += ["%.1f 3.2a v31" % (i / FPS) for i in range(len(a))]
    _setup(); PK.ON[0] = True
    for i in range(10):
        fr.append(EN.shot("DOOR", cs_cal.FRI, (i * 0.2) % 1.0).convert("RGB")); lb.append("%.1f 3.2 step %.1f" % (i / FPS, (i * 0.2) % 1.0))
    a, b = hold("3.2w", 1.0, None, 0.02, ()); fr += a; lb += b
    a, b = _file(os.path.join(GEM, "inserts", "I-3.4_check.png"), 1.5, "3.4 plan"); fr += a; lb += b
    # 3.4b: brow up, then he tilts the plan to read it another way and holds it there (Gemini K34b_1, review 1c;
    # the quarter turn failed twice in Gemini: K34b_2 tries kept aside, option A of 22 Dec 12:5x)
    a, b = hold("3.4b", 0.5, None, 0.0, ()); fr += a; lb += b
    K = os.path.join(GEM, "keys34b")
    # grill 22 Dec: tilt 0.4, then he crumples it (Gemini K34b_c0 half, K34b_c1 ball), leading into 3.5's ball
    seq = ["K34b_1"] * 4 + ["K34b_c0"] * 3 + ["K34b_c1"] * 5
    for t, f in [(0.5 + i / FPS, n) for i, n in enumerate(seq)]:
        fr.append(Image.open(os.path.join(K, f + "_gemini_1.png")).convert("RGB").resize((1080, 1920)))
        lb.append("%.1f 3.4b %s" % (t, f))
    return sheet("s3", fr, lb, cols=10)


def s4_part():
    """scene 4 without 4.3a/4.3s (their own strip): 4.1 Wait. (the bubble 0.3-1.2); 4.2 the taped plan (v31 insert);
    4.2b Check your pocket., her eyes plan > pocket > plan (the clue read, stage 6); 4.3w the 7 fills the hole (v31);
    4.4 the robot rolls in, lifts the paddle and flips it to FOUND BY: HUMAN at Pam, its line in the bubble"""
    import os32_board5 as BD
    fr, lb = [], []
    a, b = hold("4.1", 2.0, None, 0.03, (), say=(0.3, 1.2)); fr += a; lb += b
    a = from_clip(BD.V31, 35.9, 37.7)[:18]; fr += a; lb += ["%.1f 4.2 v31" % (i / FPS) for i in range(len(a))]
    a, b = hold("4.2b", 1.5, None, 0.03, (), say=(0.1, 1.4), looks=((0.4, (1.0, 0.1)), (1.0, (1.0, 0.6)), (9, (1.0, 0.1))))
    fr += a; lb += b
    # 4.3w (1.17 s): the 7 raised, seen over his shoulder: Tomas's 16 drawings K43w_01..16 (13:24, Gemini), the fingers
    # past the strip wiped (os32_k43w_fingers), one per 1/30 s = 0.53 s (every 3rd here); then the 7 fills the hole
    # (v31 insert) 0.64 s
    T = os.path.join(GEM, "keys43w", "tomas")
    for i, n in enumerate((1, 4, 7, 10, 13, 16)):
        fr.append(Image.open(os.path.join(T, "K43w_%02d_clean.png" % n)).convert("RGB")); lb.append("%.1f 4.3w back %02d" % (i / FPS, n))
    a = from_clip(BD.V31, 42.05, 42.7)[:6]
    fr += a; lb += ["%.1f 4.3w v31" % (0.6 + i / FPS) for i in range(len(a))]
    a, b = hold("4.4", 2.83, None, 0.0, (), say=(0.4, 2.6), paddle=True); fr += a; lb += b
    return sheet("s4", fr, lb, cols=10)


def s5():
    """scene 5 (44.77-53.69 s on the board): 5.1 Your number. (his phone to her, warm); 5.2a her Gemini hands;
    5.2 the pen keys (s52); 5.3 Finds things. under his Gemini finger; 5.4c the room a beat; 5.4d Customer success."""
    fr, lb = [], []
    a, b = hold("5.1", 2.25, None, 0.03, (), say=(0.3, 1.5)); fr += a; lb += b
    a, b = hold("5.2a", 0.92, None, 0.03, ()); fr += a; lb += b
    a, b = _keys([("I-5.2k1_gemini_1.png", 4, "5.2 K1 P"), ("I-5.2k2_gemini_1.png", 4, "5.2 K2 PA 5"),
                  ("I-5.2_check.png", 7, "5.2 555")]); fr += a; lb += b
    a, b = _file(os.path.join(GEM, "inserts", "I-5.3_check.png"), 1.75, "5.3 Finds things.", push=0.04); fr += a; lb += b
    a, b = hold("5.4c", 0.25, None, 0.0, ()); fr += a; lb += b
    a, b = hold("5.4d", 1.08, 117, 0.05, (), say=(0.0, 1.08)); fr += a; lb += b
    return sheet("s5", fr, lb, cols=10)


def s6():
    """scene 6 to the seam: 6.1 phone at his chest; 6.2 the update under his Gemini finger; 6.3i + 6.3 the turn (s63);
    6.3b-a UPDATE: Pam found it. (v31 insert); 6.3b-b Some post. Others find.; 6.5 Still one star.; 6.6a the clutch
    = frame 0 (no push: its last drawing must be frame 0)"""
    import os32_board5 as BD
    fr, lb = [], []
    a, b = hold("6.1", 1.0, None, 0.03, ()); fr += a; lb += b
    a, b = _file(os.path.join(GEM, "inserts", "I-6.2_check.png"), 1.5, "6.2 update", push=0.04); fr += a; lb += b
    a, b = _keys([("I-6.3i_gemini_1.png", 10, "6.3i 1/5"), ("I-6.3k0_gemini_1.png", 4, "6.3 K0 face up"),
                  ("I-6.3v_gemini_1.png", 3, "6.3v turns"), ("I-6.3k2_gemini_1.png", 8, "6.3 K2 face down")]); fr += a; lb += b
    # 6.3b-a: the board's v31 frame at 61.7 held (before 61.5 v31 shows its own seated Pam, after 61.9 its baked
    # "Some post." card), a slow push
    v = BD.v31_frame(61.7, "/tmp/v31_63ba.png"); v.save("/tmp/v31_63ba.png")
    a, b = _file("/tmp/v31_63ba.png", 1.3, "6.3b-a v31 61.7", push=0.04); fr += a; lb += b
    a, b = hold("6.3b-b", 1.03, None, 0.03, (), say=(0.0, 1.03)); fr += a; lb += b
    a, b = hold("6.5", 1.67, None, 0.03, (), say=(0.1, 1.2)); fr += a; lb += b
    a, b = hold("6.6a", 1.17, 119, 0.0, ()); fr += a; lb += b
    return sheet("s6", fr, lb, cols=10)


STRIPS = {"s6": s6, "s5": s5, "s4": s4_part, "s3": s3_part, "s2": s2, "3.3": s33, "3.5": s35, "4.3a": s43a, "5.2": s52, "6.3": s63, "s1": s1}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in sys.argv[1:] or STRIPS:
        print(STRIPS[n]())
