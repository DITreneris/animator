"""One Star v32 stage 8 (Tomas 22 Dec 15:08 "karpom ... ziurim, kur animuosime", picks 15:1x: code on the Gemini
cut-outs, breathing + a beat on the line, scene by scene, stills first): the shots at 30 fps, 1080 x 1920.

The rough cut's holds (os32_strips.hold, 10 fps, the whole board frame redrawn per face) become:
  the board frame WITHOUT Don (once) + Don's own layer (once per face), Don's layer moved per frame:
  - breathing: a y-squash about his feet, 2.4 s a breath, BREATH of his height;
  - talking: a sway about his feet following the line (SWAY radians at the loudest);
  - a beat: on a line's first word he dips (anticipation, 2 frames) and comes up (the "nod" of Approved.).
Faces, mouths (on 1/10 s, as the rough cut), blinks, bubbles and the push-in are the rough cut's.
Gemini keys get code in-betweens (smear lines on the fast move) instead of a step.

Opt-in: nothing else imports this; os32_strips and os32_rough draw as before.

  python3 os32_anim.py s1            # the scene's frames to /tmp/os32_anim/s1/, a 10 fps sheet + six full frames
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

import os32_strips as ST

FPS = 30
OUT = "/tmp/os32_anim"
BREATH = 0.006                     # of his height, peak
SWAY = 0.010                       # radians at the loudest word
PERIOD = 2.4

_SPLIT = {}


def _split(name, face, robot=None, look=None, printing=None, movers=("don",), paddle=None, mouth=None, pid_over=None):
    """(the board frame without the movers, {mark: (RGBA layer, feet)}, the heads) for shot `name`; Don's face
    `face` when he is in it; look: Pam's eyes; paddle: the 4.4 robot at that time"""
    import os32_board5 as BD, os32_stop3 as S
    key = (name, face, robot, look, printing, movers, paddle, mouth, pid_over)
    if key in _SPLIT:
        return _SPLIT[key]
    ST._setup()
    BD.BUBBLES[0] = False
    row = [r for r in BD.ROWS if r[0] == name][0]
    src = row[2]
    cast = [(m[0], m[1], face) + tuple(m[3:]) if m[0] == "don" else m for m in src[2]]
    if look is not None:
        cast = [(m[0], m[1], m[2] if len(m) > 2 else None, look) if m[0].startswith("pam") else m for m in cast]
    keep = S.person
    got = {}

    def base(mark, pid, cam, f=None, l=None):
        if printing is not None and mark == "robot":
            import os32_print31 as P31
            return [P31.layer(cam, printing)]
        if paddle is not None and mark == "robot_step":
            import os32_paddle as PD
            return [PD.layer(cam, paddle)]
        if robot is not None and mark == "robot":
            import os32_robot_hold as RH
            return [RH.layer(cam, robot)]
        return keep(mark, pid, cam, f, l)

    def split(mark, pid, cam, f=None, l=None):
        if mark in movers:
            got.setdefault(mark, []).extend(keep(mark, pid, cam, f, l)); return []
        return base(mark, pid, cam, f, l)

    out = BD.OUT; BD.OUT = "/tmp/strip_board"; os.makedirs(BD.OUT, exist_ok=True)
    try:
        S.person = split
        S.MOUTH.clear(); S.PID_OVER.clear()
        if mouth:
            S.MOUTH[mouth[0]] = mouth[1]
        if pid_over:
            S.PID_OVER[pid_over[0]] = pid_over[1]
        bg, _ = BD.frame((row[0], row[1], (src[0], src[1], cast), row[3]))
        heads = [dict(h) for h in S.HEADS]
    finally:
        S.person = keep; BD.OUT = out; S.MOUTH.clear(); S.PID_OVER.clear()
    lays = {}
    import os32_set as O
    for mark in sorted(got, key=lambda m: O.MARKS[m][1]):            # further back first, as os32_stop3.shot
        lay = Image.new("RGBA", bg.size, (0, 0, 0, 0))
        for l in got[mark]:
            lay.alpha_composite(l)
        a = np.asarray(lay)[..., 3]
        ys, xs = np.nonzero(a > 8)
        if len(xs):
            lays[mark] = (lay, (float(xs.mean()), float(ys.max())))  # the bottom of the shoes, the middle
    _SPLIT[key] = (bg.convert("RGB"), lays, heads)
    return _SPLIT[key]


def _move(lay, feet, sy=1.0, rot=0.0):
    """Don's layer squashed by sy and turned by rot about his feet (affine, one resample)"""
    if feet is None or (sy == 1.0 and rot == 0.0):
        return lay
    fx, fy = feet
    c, s = math.cos(rot), math.sin(rot)
    # output -> input: undo the rotation, then the squash, both about the feet
    a, b = c, s
    d, e = -s / sy, c / sy
    return lay.transform(lay.size, Image.AFFINE,
                         (a, b, fx - a * fx - b * fy, d, e, fy - d * fx - e * fy), Image.BICUBIC)


def _env(t, spans):
    """0..1: how loud a line is at t (spans: (t0, t1)), with 0.12 s ramps"""
    v = 0.0
    for t0, t1 in spans:
        if t0 - 0.12 < t < t1 + 0.12:
            v = max(v, min(1.0, (t - t0 + 0.12) / 0.12, (t1 + 0.12 - t) / 0.12))
    return max(0.0, v)


def _beat(t, beats):
    """the dip and rise on a line's first word: -1 (down) .. +1 (up), 0 outside"""
    for tb in beats:
        u = (t - tb) / 0.30
        if -0.25 <= u < 0:
            return u / 0.25 * 1.0                                   # 2 frames down
        if 0 <= u < 1:
            return math.sin(u * math.pi) * (1.0 - u) * 1.6          # up and settle
    return 0.0


WHO = {"don": "don", "pam_door": "pam", "pam": "pam", "client_stop": "client", "sofia": "sofia"}


def hold(name, length, face, push=0.04, blinks=(), blink_face=108, talk=None, say=None, robot=None, faces=(),
         beats=(), sway=None, t0=0.0, phase=0.0, printing=False, movers=("don",), speaker="don", looks=(),
         paddle=False, push_who="don", fade_out=False, lips=(), acts=None, poses=()):
    """os32_strips.hold at 30 fps with the movers breathing (each its own phase), the speaker swaying while it
    speaks and a beat on `beats`. sway: (t0, t1) spans of the speech (default: talk). t0: where this shot starts in
    the film (the breath runs on through cuts). looks: ((t1, look), ...) Pam's eyes as os32_strips.hold."""
    import os32_say as SAY
    n = int(round(length * FPS))
    fr, lb = [], []
    spans = [sway] if sway else ([talk] if talk else [])
    if name in M_SHOTS and face is not None and not blinks and length >= 0.6:
        blinks = (0.13,)                                           # V33m: a blink just after the cut
    for i in range(n):
        t = i / FPS
        f, tag = (face[0] if isinstance(face, tuple) else face), ""
        for t1, ff in faces:
            if t < t1:
                f = ff; break
        import os32_lips as LP                                    # lip sync (Tomas 17:56): the take's own loudness
        tri = [l for l in lips if l[3] == "triple"]
        if tri and isinstance(face, tuple) and LP.level(tri[0][0], t - tri[0][1]) > 0:
            f = face[LP.triple(LP.level(tri[0][0], t - tri[0][1]))]; tag = "lips"
        elif talk and not tri and talk[0] <= t < talk[1] and isinstance(face, tuple):
            f = face[ST.MOUTH[int((t - talk[0]) * 10) % len(ST.MOUTH)]]; tag = "talk"
        elif any(-0.001 <= t - b < 0.1 for b in blinks):
            f = blink_face; tag = "blink"
        rb = None
        if robot is not None:
            import os32_robot_hold as RH
            rob = [l for l in lips if l[3] == "robot"]
            if rob:                                                # its 1/5 swells with its own words
                rb = round(min(1.0, LP.level(rob[0][0], t - rob[0][1]) * 1.2), 1)
            else:
                rb = RH.TALK[int((t - robot[0]) * 10) % len(RH.TALK)] if robot[0] <= t < robot[1] else 0.0
        lk = None
        for t1, l in looks:
            if t < t1:
                lk = l; break
        mo = None
        for key, tl, who, mode in lips:                            # the rig draws its own mouth: nothing left under it
            if mode == "rig" and t - tl >= 0:
                a = LP.level(key, t - tl)
                if a >= 0.15:                                      # closed: the face's own mouth
                    mo = (who, LP.code(a, int((t - tl) * FPS)))
        po = None
        for ts, mk, pd in poses:                                   # V33: pose to pose (Gemini library hands)
            if t >= ts:
                po = (mk, pd)
        bg, lays, heads = _split(name, f, rb, lk, round(t, 3) if printing else None, tuple(movers),
                                 round(t, 3) if paddle else None, mo, po)
        tt = t0 + t
        im = bg.copy().convert("RGBA")
        hs = [dict(h) for h in heads]
        for j, (mark, (lay, feet)) in enumerate(lays.items()):
            br = math.sin(2 * math.pi * (tt / PERIOD + phase + 0.37 * j))
            sy, rot = 1.0 + BREATH * br * ((1.0 - i / max(1, n - 1)) if fade_out else 1.0), 0.0   # fade_out: the
            # last drawing exactly as drawn (6.6a's is frame 0's)
            mm = name in M_SHOTS
            if mm:
                sy = 1.0
            if mark == speaker and not mm:
                sy += 0.012 * _beat(t, beats)
                rot = SWAY * _env(t, spans) * math.sin(2 * math.pi * t / 0.9)
            if acts and mark in acts:                              # V33 acting (grill 23 Dec), opt-in per shot
                import os32_act as ACT
                hh = [h for h in heads if h["who"] == WHO.get(mark)]
                lay = ACT.body(lay, t, feet, hh[0] if hh else None, **acts[mark])
            if mm and feet is not None:                                # V33m: chest breath + the beat on words
                import os32_act as ACT
                hh = [h for h in heads if h["who"] == WHO.get(mark)]
                if hh:
                    fx, fy = feet; hy, r = hh[0]["y"] * 2, hh[0]["r"] * 2
                    hip_y = fy - (fy - hy) * 0.48; neck_y = hy + 0.95 * r
                    cb = math.sin(2 * math.pi * (tt / CHEST[1] + phase + 0.37 * j))
                    lay = ACT.bend(lay, (fx, hip_y), 0.0, hip_y, neck_y, stretch=CHEST[0] * (cb + 1.0) * 0.5)
                    e = _nod(lips, WHO.get(mark), t) if mark == speaker or speaker is None else 0.0
                    if e > 0.01:
                        lay = ACT.body(lay, 0.0, feet, hh[0], head_k=[(0.0, -2.2 * e)], lift=[(0.0, -0.010 * e)])
            im.alpha_composite(_move(lay, feet, sy, rot))
            for h in hs:
                if h["who"] == WHO.get(mark):
                    h["y"] -= (feet[1] / 2 - h["y"]) * (sy - 1.0)
        im = im.convert("RGB")
        for key, tl, who, mode in lips:                            # drawn mouths where the face has no triple
            if mode == "draw":
                a = LP.level(key, t - tl)
                h = [x for x in hs if x["who"] == who]
                if h and t - tl >= 0 and a > 0:
                    im = LP.draw(im, h[0], who, LP.code(a, int((t - tl) * FPS))); tag += " lips"
        u = i / max(1, n - 1); z = 1.0 + push * (3 * u * u - 2 * u * u * u)
        for sw in (say if isinstance(say, list) else [say] if say else []):
            if sw[0] <= t < sw[1]:
                im, _ = SAY.bubble(sw[2] if len(sw) > 2 else name, im, heads); tag += " say"   # the still head:
                # placed on the breathing one, a close-up's box lost its room over his crown and jumped aside
        im, _ = ST._push(im, hs, z, push_who)
        fr.append(im); lb.append("%.2f %s f%s %s" % (t, name, f, tag))
    return fr, lb


def _smear(im, p0, p1, n=3):
    """three thin ink speed lines just behind a fast move from p0 to p1 (1080 space), the cartoon way: short, close
    to the moving thing, not over the whole path"""
    d = ImageDraw.Draw(im)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1.0
    nx, ny = -dy / L, dx / L
    for k in range(n):
        o = (k - (n - 1) / 2) * 26
        a0, a1 = (0.45, 0.80) if k != 1 else (0.38, 0.84)
        a = (p0[0] + nx * o + dx * a0, p0[1] + ny * o + dy * a0)
        b = (p0[0] + nx * o + dx * a1, p0[1] + ny * o + dy * a1)
        d.line([a, b], fill=(52, 36, 28), width=5)
    return im


def s1():
    """scene 1 at 30 fps, the trimmed lengths (os32_rough.TRIM): 1.1 2.2, 1.2a 2.0, 1.2b 1.8, 1.4 3.7, 1.4b-a 1.0,
    1.4b-b 1.2 (= 11.9 s)"""
    import os32_board5 as BD, os32_inserts as IN, os32_say as SAY
    fr, lb = [], []
    import os32_gag as GG
    ST._setup()
    for f in range(0, GG.N33):                                      # V33g (grill 23 Dec): the pop-up, push and bonk
        fr.append(GG.frame33(f).convert("RGB")); lb.append("%.2f 1.1 gag f%02d" % (f / 30, f))
    hor = Image.open([r for r in BD.ROWS if r[0] == "1.1 gag"][0][2][1]).convert("RGB").resize((1080, 1920))
    while len(fr) < 66 + GG.DELAY:
        fr.append(hor); lb.append("%.2f 1.1 horror" % (len(fr) / FPS))
    for i in range(90):                                          # Tomas 22 Dec: 3 s to read the post (was 2 s);
        fr.append(_hand(IN.post_12a(i / FPS * 2 / 3), i / FPS, 0.3, 0.03, 3.0)); lb.append("%.2f 1.2a" % (i / FPS))   # its count climbs slower
    a, b = hold("1.2b", 1.8, 90, 0.04, (0.9,), 108, None, None, t0=4.2); fr += a; lb += b
    a, b = hold("1.4", 3.7, (75, 76, 77), 0.05, (1.3,), 104, (2.82, 3.54), [(0.25, 2.62, "1.4r"), (2.82, 3.7)],
                robot=(0.25, 2.62), faces=((1.3, 90),), beats=(2.82,), t0=6.0,
                lips=[("1.4d", 2.82, "don", "triple"), ("1.4r", 0.25, "robot", "robot")]); fr += a; lb += b
    for i in range(30):
        fr.append(_push1(IN.reply_14b_a(i / FPS), i / FPS, 1.0, 0.04)); lb.append("%.2f 1.4b-a" % (i / FPS))   # V33m
    import os32_act as ACT
    a, b = hold("1.4b-b", 0.9, 93, 0.0, (0.6,), 103, None, (0.0, 0.9), robot=(9, 9), t0=10.7, acts=ACT.A14BB)
    fr += a; lb += b
    _, _, heads = _split("1.4b-b", 93, 0.0)
    K = os.path.join(ST.CS, "gemini32", "keys14")
    k1 = Image.open(os.path.join(K, "K14_1_gemini_1.png")).convert("RGB").resize((1080, 1920))
    k2 = Image.open(os.path.join(K, "K14_2_gemini_1.png")).convert("RGB").resize((1080, 1920))
    k1, k2 = _shift(k1, -SHIFT14), _shift(k2, -SHIFT14)
    (a0, a1), (b0, b1) = [((x0 - SHIFT14, y0), (x1 - SHIFT14, y1)) for (x0, y0), (x1, y1) in SNATCH]
    for j, (im, tag) in enumerate([(k1, "K14_1 smear"), (k1, "K14_1"), (k2, "K14_2 smear"),
                                   (k2, "K14_2"), (k2, "K14_2"), (k2, "K14_2"), (k2, "K14_2"), (k2, "K14_2"),
                                   (k2, "K14_2")] + [(k2, "K14_2 pause")] * 9):   # V33: 0.3 s to let it land
        im = im.copy()
        if "smear" in tag:
            im = _smear(im, a0, a1) if j == 0 else _smear(im, b0, b1)
        im, _ = SAY.bubble("1.4b-b", im, heads)
        fr.append(im); lb.append("%.2f 1.4b-b %s say" % (0.9 + j / FPS, tag))
    return fr, lb


# K1: his arm shoots from his chest to the phone at the robot; K2: the phone from there to his chest (1080 space,
# measured on K14_1/2 as Gemini drew them, before the shift)
SNATCH = (((660, 940), (240, 750)), ((240, 750), (740, 860)))
SHIFT14 = 76         # the keys were painted on the DON camera before it moved 12 right (22 Dec): 12 x 3.188 x 2 px


def _shift(im, dx):
    """the picture moved dx px sideways, the edge it leaves repeated (wall and floor)"""
    import cv2
    a = np.asarray(im)
    M = np.float32([[1, 0, dx], [0, 1, 0]])
    return Image.fromarray(cv2.warpAffine(a, M, (a.shape[1], a.shape[0]), borderMode=cv2.BORDER_REPLICATE))

def clip(path, t0, t1):
    """a span of a finished clip at 30 fps, 1080 x 1920"""
    import subprocess
    tmp = "/tmp/anim_clip"; os.makedirs(tmp, exist_ok=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % t0, "-i", path, "-t", "%.3f" % (t1 - t0),
                    "-vf", "fps=30,scale=1080:1920:flags=lanczos", os.path.join(tmp, "f%03d.png")], check=True)
    return [Image.open(os.path.join(tmp, f)).convert("RGB") for f in sorted(os.listdir(tmp))]


def s2():
    """scene 2 at 30 fps, trimmed (os32_rough.TRIM): 2.1a dialing 0.5 (v31 12.85-13.25 + its last drawing),
    2.1 Let's fix this together. 1.9 (the line 0.25-1.75, his beat on the first word), 2.2a FRI 9:00 1.2 (v31),
    2.2b his shock 0.6 (119, a quick push) = 4.2 s"""
    import os32_board5 as BD
    fr, lb = [], []
    a = clip(BD.V31, 12.85, 13.25)[:12]; a += [a[-1]] * (15 - len(a))
    fr += a; lb += ["%.2f 2.1a v31" % (i / FPS) for i in range(len(a))]
    a, b = hold("2.1", 1.9, (81, 82, 83), 0.04, (), 106, (0.25, 1.75), (0.25, 1.9), beats=(0.25,), t0=12.4,
                lips=[("2.1", 0.25, "don", "triple")],
                poses=((0.9, "don", "OS-D1p"),))   # V33: on "together" his free hand opens to the robot
    fr += a; lb += b
    a = clip(BD.V31, 15.6, 16.8)[:36]; a += [a[-1]] * (36 - len(a))
    fr += a; lb += ["%.2f 2.2a v31" % (i / FPS) for i in range(len(a))]
    a, b = hold("2.2b", 0.6, 119, 0.06, t0=15.5); fr += a; lb += b
    return fr, lb


def _file(path, length, tag, push=0.0):
    im0 = Image.open(path).convert("RGB").resize((1080, 1920))
    n = int(round(length * FPS)); fr, lb = [], []
    for i in range(n):
        u = i / max(1, n - 1); z = 1.0 + push * (3 * u * u - 2 * u * u * u)
        fr.append(_zoom(im0, z)); lb.append("%.2f %s" % (i / FPS, tag))
    return fr, lb


def _frames_push(ims, tag, push=0.0):
    """_file for a list of drawings (V33j): the same push over animated stills"""
    n = len(ims); fr, lb = [], []
    for i, im in enumerate(ims):
        u = i / max(1, n - 1); z = 1.0 + push * (3 * u * u - 2 * u * u * u)
        fr.append(_zoom(im, z)); lb.append("%.2f %s" % (i / FPS, tag))
    return fr, lb


_TAP = []


def _tap65(im, t):
    """6.5 (Tomas 23 Dec grill "Bakštelėja į 1/5"): from 0.35 s her free hand is up with a pen (Gemini key
    s65_tap, cut on the 6.5 frame) and taps the 1/5 twice, on "one" (0.50 and 0.72 s); between taps it lifts 14 px"""
    if t < 0.35:
        return im
    if not _TAP:
        _TAP.append(Image.open(os.path.join(ST.CS, "runway32", "s65_tap_cut.png")).convert("RGBA"))
    down = (0.48 <= t < 0.58) or (0.70 <= t < 0.80)
    dy = 0 if down else -14
    out = im.convert("RGBA"); out.alpha_composite(_TAP[0], (0, dy))
    return out.convert("RGB")


def _high35(open_):
    nm = "K35_high_open_gemini_1.png" if open_ else "K35_high_closed_gemini_1.png"
    return Image.open(os.path.join(ST.GEM, "angles", nm)).convert("RGB").resize((1080, 1920))


# 3.5 from above from "a joke?" (frame 13 of K0): the key, its head as measured on it (540 units)
HIGH35 = (13, _high35, [{"who": "client", "x": 251.5, "y": 268.5, "r": 95.0, "screen": None}])


def _hand(im, t, seed=0.0, push=0.025, length=1.0, amp=1.0):
    """V33 (grill 23 Dec): an insert held in a hand-held camera: a slow push over the shot plus a small drift and
    sway (two sines each, never still), so a painted key is not a slide"""
    import cv2
    u = min(1.0, t / max(1e-6, length))
    z = 1.02 + push * (u * u * (3 - 2 * u))
    dx = amp * (5.0 * math.sin(2 * math.pi * t / 1.7 + seed) + 2.0 * math.sin(2 * math.pi * t / 0.63 + 2.1 * seed))
    dy = amp * (4.0 * math.sin(2 * math.pi * t / 1.9 + 1.3 * seed) + 1.5 * math.sin(2 * math.pi * t / 0.71 + seed))
    rot = amp * 0.25 * math.sin(2 * math.pi * t / 2.3 + 0.7 * seed)
    M = cv2.getRotationMatrix2D((540, 960), rot, z); M[0, 2] += dx; M[1, 2] += dy
    return Image.fromarray(cv2.warpAffine(np.asarray(im.convert("RGB")), M, (1080, 1920), flags=cv2.INTER_LINEAR,
                                          borderMode=cv2.BORDER_REPLICATE))


def _mix(a, b, w):
    """V33m in-between of two Gemini keys: one frame, b over a at w (with the smear lines it reads as motion)"""
    import cv2
    a_ = np.asarray(a.convert("RGB").resize((1080, 1920))); b_ = np.asarray(b.convert("RGB").resize((1080, 1920)))
    return Image.fromarray(cv2.addWeighted(a_, 1.0 - w, b_, w, 0))


def _push1(im, t, length, push=0.04, cx=540, cy=960):
    """V33m (grill 24 Dec, camera: inserts only, one push): a slow push one way, no drift, no sway"""
    u = min(1.0, max(0.0, t / max(1e-6, length)))
    return _zoom(im, 1.0 + push * (u * u * (3 - 2 * u)), cx, cy)


# V33m (grill 24 Dec): the holds that get beat nods (no 0.9 s sway) and a slow chest-only breath; 6.5 (Gemini pen
# arm over her) and 6.6a (its last drawing is frame 0) stay as they were
M_SHOTS = {"1.2b", "1.4", "1.4b-b", "2.1", "2.2b", "3.1p", "3.2w", "3.4b", "4.1", "4.2b", "4.4", "5.1", "5.2a", "5.4d",
           "6.3b-b"}
CHEST = (0.007, 3.5)                  # V33m: shoulders up by this fraction of the hip-neck span, period s


def _nod(lips, who, t):
    """V33m beat: 0..1, up on the loud syllables of `who`'s take, easing back between words (no cycle)"""
    import os32_lips as LP
    e = 0.0
    for key, tl, w, mode in lips:
        if w == who and t - tl >= 0:
            a = max(LP.level(key, t - tl - 0.03), 0.6 * LP.level(key, t - tl - 0.10))
            e = max(e, min(1.0, max(0.0, (a - 0.30) / 0.60)))
    return e


def _safe(im, sc=0.90, ax=60, ay=1920):
    """dead zones (Tomas 23 Dec): a painted key out by sc about (ax, ay), so what he holds up on the right comes left of
    the TikTok/Shorts button column; the edges it opens are its own edge pixels stretched (as 4.3s's 6 % before)"""
    import cv2
    M = np.float32([[sc, 0, ax * (1 - sc)], [0, sc, ay * (1 - sc)]])
    return Image.fromarray(cv2.warpAffine(np.asarray(im.convert("RGB")), M, (1080, 1920), flags=cv2.INTER_AREA,
                                          borderMode=cv2.BORDER_REPLICATE))


def _zoom(im, z, cx=540, cy=960):
    if z == 1.0:
        return im
    return im.transform(im.size, Image.AFFINE, (1 / z, 0, cx - cx / z, 0, 1 / z, cy - cy / z), Image.BICUBIC)


def _jitter(im, dx, dy):
    return _shift(im, dx) if dy == 0 else Image.fromarray(np.roll(np.asarray(_shift(im, dx)), dy, axis=0))


SEQ33 = [1, 2, 3, 3, 3, 5, 8, 11, 14, 16]          # the rough cut's drawings per 1/10 s (os32_strips.SEQ33, to f16)



LOW31 = dict(who="don", x=300.0, y=350.0, r=220.0, screen=None)   # his head on the low key, 540 space


def low31(length=1.12):
    """3.1 "Approved." seen from below (Tomas's own Gemini, 23 Dec, cell 2 of his second sheet; canon curl and UZ
    badge put back in code, DON card and star taken off): the library faces 75/76/77 on the tilted head follow the
    take's loudness; the bubble as before (0.15-1.0) and a slow hand-held push"""
    import os32_say as SAY, os32_lips as LP
    G = os.path.join(ST.CS, "gemini32", "angles")
    keys = [Image.open(os.path.join(G, "K31_low_%d_canon.png" % n)).convert("RGB") for n in (75, 76, 77)]
    fr, lb = [], []
    SAY.PIN_AT["3.1"] = (30, 98)
    for i in range(int(round(length * FPS))):
        t = i / FPS
        k = LP.triple(LP.level("3.1d", t - 0.15))
        im = keys[k].copy(); tag = "f%d" % (75 + k)
        if 0.15 <= t < 1.0:
            im, _ = SAY.bubble("3.1", im, [dict(LOW31)]); tag += " say"
        fr.append(_hand(im, t, 0.9, 0.035, length, 0.8)); lb.append("%.2f 3.1 low %s" % (t, tag))
    SAY.PIN_AT.pop("3.1", None)
    return fr, lb


RW_WALKIN = dict(path=os.path.join(ST.CS, "runway32", "rw_walkin_v1.mp4"), t_in=0.2, t_out=3.2, n=45)


def _rw_frames(path, ts):
    """V33m: the Runway take's frames at times ts (720 px). mp4s are not in git, so the frames actually used are kept
    beside it as PNGs (<take>_used/fNN.png, written from the mp4 the first time); the mp4 wins when present.
    Takes: rw_walkin_v1 = Runway task 46003a4b, rw_c61_v1 = Runway task ef2f4668 (Tomas's Runway library)"""
    import cv2
    d = os.path.splitext(path)[0] + "_used"     # not *_frames/ (ignored as work frames)
    if os.path.exists(path):
        c = cv2.VideoCapture(path); fps = c.get(5); V = []
        while True:
            ok, f = c.read()
            if not ok:
                break
            V.append(f)
        out = [V[min(len(V) - 1, int(round(t * fps)))] for t in ts]
        os.makedirs(d, exist_ok=True)
        for i, f in enumerate(out):
            fp = os.path.join(d, "f%02d.png" % i)
            if not os.path.exists(fp):
                cv2.imwrite(fp, f)
        return out
    return [cv2.imread(os.path.join(d, "f%02d.png" % i)) for i in range(len(ts))]


RW_C61 = dict(path=os.path.join(ST.CS, "runway32", "rw_c61_v1.mp4"), t_in=0.5, t_out=2.0, n=30)


def c61_rw():
    """6.1 the Client types his review with his thumbs (Tomas 23 Dec, Runway take ef2f4668 from c61_type_gemini_1 as
    first = last frame): t 0.5-2.0, where the frown builds, squeezed to 1.0 s. The take is not in git (*.mp4)"""
    import cv2
    R = RW_C61
    ts = [R["t_in"] + (R["t_out"] - R["t_in"]) * i / max(1, R["n"] - 1) for i in range(R["n"])]
    V = _rw_frames(R["path"], ts)
    fr, lb = [], []
    for i in range(R["n"]):
        t = ts[i]
        f = cv2.resize(V[i], (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
        fr.append(Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))); lb.append("%.2f 6.1 rw %.2f" % (i / FPS, t))
    return fr, lb


def walkin_rw(n=None):
    """3.2 the Client walks in (Tomas 23 Dec, Runway take 46003a4b from our first/last keys, os32_entrance.walk_in
    f0 and f35): the sliding door opens by itself and he walks to his mark; the take's t_in..t_out squeezed to n
    frames (2x), scaled 720 -> 1080. The take is not in git (*.mp4): rw_walkin_v1.mp4 in runway32/, kept for reuse"""
    import cv2
    R = RW_WALKIN; n = n or R["n"]
    ts = [R["t_in"] + (R["t_out"] - R["t_in"]) * i / max(1, n - 1) for i in range(n)]
    V = _rw_frames(R["path"], ts)
    fr, lb = [], []
    for i in range(n):
        t = ts[i]
        f = cv2.resize(V[i], (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
        fr.append(Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))); lb.append("%.2f 3.2 walk-in rw %.2f" % (i / FPS, t))
    return fr, lb

def s3():
    """scene 3 at 30 fps, trimmed: 3.1p print 2.55, 3.1 Approved. 1.12, 3.1b roll 0.6, 3.2a calendar 0.83,
    3.2 the Client in the door 0.8, 3.2w 0.6, 3.3 Recovered. 0.9 + over the shoulder 0.5, 3.4 the plan 1.5,
    3.4b brow 0.5 + tilt 0.4 + crumple 0.3 + ball 0.5, 3.5 Is this a joke? + the throw (stage 6 keys, as they are),
    3.5b the hit 1.5"""
    import os32_board5 as BD, os32_say as SAY, os32_entrance as EN, cs_cal, os32_pocket as PK
    fr, lb = [], []
    a, b = hold("3.1p", 2.55, 118, 0.02, (2.3,), 104, None, [(0.10, 2.55, "3.1p")], printing=True, t0=16.3)
    fr += a; lb += b
    a, b = low31(); fr += a; lb += b                                  # Tomas 23 Dec: Approved. from below
    a = clip(BD.V31, 21.52, 22.12)[:18]; fr += a; lb += ["%.2f 3.1b v31" % (i / FPS) for i in range(len(a))]
    a = clip(BD.V31, 22.42, 23.25)[:24]; fr += a; lb += ["%.2f 3.2a v31" % (i / FPS) for i in range(len(a))]
    ST._setup(); PK.ON[0] = True
    a, b = walkin_rw(); fr += a; lb += b                           # V33 (Tomas 23 Dec): the Runway walk-in
    import os32_letters as LT                                          # V33 (Tomas 23 Dec): UPTIMEZ on the wall
    a, b = hold("3.2w", 0.6, None, 0.0, (), t0=21.1)                    # no push: the letters stay on the wall
    fr += [LT.wall(im, i / FPS) for i, im in enumerate(a)]; lb += [x + " letters" for x in b]
    # 3.3: the rough cut's drawings, every one of the sixteen on its way up (30 fps), then over the shoulder
    D = os.path.join(ST.CS, "stage5", "d7b_v32")
    heads = [dict(who="don", x=268.2, y=397.8, r=103.8, screen=None)]
    for i in range(27):
        u = i / 3.0; j0 = int(u); j1 = min(j0 + 1, len(SEQ33) - 1)
        f = int(round(SEQ33[j0] + (SEQ33[j1] - SEQ33[j0]) * (u - j0)))
        im = Image.open(os.path.join(D, "OS_D7b_%02d.png" % f)).convert("RGB")
        import os32_lips as LP
        a3 = LP.level("3.3", i / FPS - 0.1)
        if a3 > 0:
            im = LP.draw(im, heads[0], "don", LP.code(a3, i))
        if i < 18:
            im, _ = SAY.bubble("3.3", im, heads)
        fr.append(im); lb.append("%.2f 3.3 f%02d" % (i / FPS, f))
    ots = Image.open(os.path.join(ST.CS, "gemini32", "keys33", "K33_A.png")).convert("RGB")
    for i in range(15):
        fr.append(_zoom(ots, 1.0 + 0.03 * i / 14, 700, 1100)); lb.append("%.2f 3.3 OTS handover" % (0.9 + i / FPS))
    a, b = _file(os.path.join(ST.GEM, "inserts", "I-3.4_check.png"), 1.8, "3.4 plan", 0.03); fr += a; lb += b   # V33: +0.3 s on the plan
    a, b = hold("3.4b", 0.3, None, 0.02, ()); fr += a; lb += b       # V33l: 0.5 -> 0.3, the brow comes sooner
    K = os.path.join(ST.GEM, "keys34b")
    kk = {n: Image.open(os.path.join(K, n + "_gemini_1.png")).convert("RGB").resize((1080, 1920))
          for n in ("K34b_1", "K34b_c0", "K34b_c1")}
    for i in range(12):                                              # the tilt held
        fr.append(kk["K34b_1"] if i < 11 else _jitter(kk["K34b_c0"], 3, 0)); lb.append("%.2f 3.4b tilt" % (0.3 + i / FPS))
    for i in range(9):                                               # crumpling: the hands work the paper
        dx, dy = ((3, 0), (-3, 2), (2, -2))[i % 3]
        fr.append(_jitter(kk["K34b_c0"], dx, dy)); lb.append("%.2f 3.4b crumple" % (0.9 + i / FPS))
    for i in range(15):                                              # the ball: a squeeze, then still
        z = 1.0 + (0.012 if i < 2 else 0.0)
        fr.append(_zoom(kk["K34b_c1"], z, 540, 1250)); lb.append("%.2f 3.4b ball" % (1.0 + i / FPS))
    # 3.5: as the rough cut (Tomas 15:14: the throw we have is the best one): K0 with the line, K1, K2, the hit
    import os32_cams as OC; OC._measure(); OC.hands_setup()
    import os32_gemini_batch2 as B; B.install()
    import os32_stop3 as S
    BD.BUBBLES[0] = False
    k0, _ = BD.frame([r for r in BD.ROWS if r[0] == "3.5"][0]); hd = list(S.HEADS); k0 = k0.convert("RGB")
    T = os.path.join(ST.GEM, "throw32")
    k1 = Image.open(os.path.join(T, "T35_K1_gemini_1.png")).convert("RGB")
    k2 = Image.open(os.path.join(T, "T35_K2_gemini_1.png")).convert("RGB")
    said, _ = SAY.bubble("3.5", k0.copy(), hd)
    import os32_lips as LP
    row35 = [r for r in BD.ROWS if r[0] == "3.5"][0]
    byc = {}
    k0s = []
    import os32_act as ACT                                       # V33 grill 23 Dec: he acts the line (body + head,
    for i in range(33):                                          # his Gemini hands ride with him), mouth on the take
        a = LP.level("3.5", i / FPS - 0.1)
        cd = LP.code(a, i) if a >= 0.15 else None
        if cd not in byc:
            bgc, lyc, _ = _split("3.5", None, movers=("client",), mouth=("client", cd) if cd else None)
            byc[cd] = (bgc, list(lyc.values())[0][0])
        if i >= HIGH35[0]:                                       # V33 (Tomas 23 Dec): "a joke?" cut to the Gemini key
            im = HIGH35[1](a >= 0.15)                            # seen from above; its mouth open on the loud frames
            k0s.append(SAY.bubble("3.5", im, HIGH35[2])[0])
            continue
        bgc, lyc = byc[cd]
        im = bgc.copy().convert("RGBA"); im.alpha_composite(ACT.client35(lyc, i / FPS))
        k0s.append(SAY.bubble("3.5", im.convert("RGB"), hd)[0])
    plan = [(k0s[i], "K0 line") for i in range(33)] + [(k1, "K1 release")] * 6 + [(_smear(k2.copy(), (940, 744), (940, 1124)), "K2 follow")] + [(k2, "K2 follow")] * 14   # V33m: in-betweens
    fd = os.path.join(ST.GEM, "throw", "clip35")
    bb = [Image.open(os.path.join(fd, f)).convert("RGB") for f in sorted(x for x in os.listdir(fd) if x.startswith("b"))]
    bb += [bb[-1]] * (46 - len(bb))                                 # 46: the scene ends where the rough cut's does
    import cv2
    def _out(im, z=0.93):
        a_ = np.asarray(im); h, w = a_.shape[:2]; cx, cy = w * 0.40, h * 0.55
        M = np.float32([[z, 0, cx * (1 - z)], [0, z, cy * (1 - z)]])
        return Image.fromarray(cv2.warpAffine(a_, M, (w, h), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE))
    import os32_face35 as F35                                     # grill 22 Dec 5/5: after the hit he turns his eyes
    fl = {}                                                      # to the robot (92), then they narrow (33)
    for j in range(len(bb)):
        n = 92 if j >= 28 else None                              # 92: his eyes on the robot, held (33 looked away)
        if n:
            if n not in fl:
                fl[n] = F35.put_face(bb[j].resize((1080, 1920)), n)
            bb[j] = fl[n]
    plan += [(_out(im.resize((1080, 1920))), "3.5b hit") for im in bb]
    for i, (im, tag) in enumerate(plan):
        im = im.resize((1080, 1920))
        if tag == "3.5b hit":                                         # V33m: a motivated snap on the hit, then still
            k = i - [x[1] for x in plan].index("3.5b hit")
            if k < 6:
                im = _zoom(im, 1.0 + 0.05 * (1.0 - k / 6.0) ** 2, 540, 760)
        fr.append(im); lb.append("%.2f 3.5 %s" % (i / FPS, tag))
    return fr, lb


def s4():
    """scene 4 at 30 fps, trimmed: 4.1 Wait. 1.5, 4.2 the taped plan 1.4 (v31), 4.2b Check your pocket. 1.3 (her eyes
    plan > pocket > plan), 4.3a his Gemini drawings 1.3 + 4.3s shock 1.0 (a pop on the cut), 4.3w over his shoulder
    0.6 (Tomas's 16 drawings, every one) + the 7 fills the hole 0.6 (v31), 4.4 FOUND BY: HUMAN 2.6 = 10.3 s"""
    import os32_board5 as BD, os32_c4_seq as C4, os32_say as SAY
    SAY.PIN_TOP["4.4"] = 262; SAY.PIN_W["4.4"] = 360     # 4.4's box off the Client's hands (reviews 22 Dec)
    fr, lb = [], []
    mv = ("pam_door", "client_stop")
    a, b = hold("4.1", 1.5, None, 0.0, (), say=(0.3, 1.2), movers=mv, speaker="pam_door", beats=(0.3,),
                sway=(0.3, 0.9), t0=30.5, lips=[("4.1p", 0.3, "pam", "rig")],
                poses=((0.55, "client_stop", "OS-C8f"),)); fr += a; lb += b   # V33: he clasps his hands, impatient
    a = clip(BD.V31, 35.9, 37.3)[:42]
    base42 = a[-1]                                                    # 4.3w's strip sits on the plan as drawn
    a = [_push1(im, i / FPS, 1.4, 0.04) for i, im in enumerate(a)]   # V33m: one slow push
    fr += a; lb += ["%.2f 4.2 v31" % (i / FPS) for i in range(len(a))]
    a, b = hold("4.2b", 1.3, None, 0.0, (), say=(0.1, 1.3), looks=((0.4, (1.0, 0.1)), (1.0, (1.0, 0.6)), (9, (1.0, 0.1))),
                movers=mv, speaker="pam_door", beats=(0.1,), sway=(0.1, 1.2), t0=33.4, lips=[("4.2p", 0.1, "pam", "rig")],
                poses=((0.85, "client_stop", "OS-C8k"),)); fr += a; lb += b   # V33: on "pocket" his hand goes in
    t = 0
    for nm, k in C4.TIMING[:-1]:                                    # 4.3a as timed (30 fps counts)
        gk = os.path.join(ST.GEM, "keys43a", nm + "_gemini_1.png")   # grill 22 Dec 3/5: the one strip, Gemini
        im = Image.open(gk) if os.path.exists(gk) else C4.aligned(nm)
        im = _safe(im.convert("RGB").resize((1080, 1920)), 0.86, 540)   # as 4.3s: whole at both edges
        for _ in range(k):
            fr.append(_hand(im, t / FPS, 1.1, 0.02, 1.3)); lb.append("%.2f 4.3a %s" % (t / FPS, nm)); t += 1
    gk = os.path.join(ST.GEM, "keys43a", "C5_gemini_1.png")
    shock = Image.open(gk if os.path.exists(gk) else os.path.join(ST.CS, "stage5", "B_4.3s.png")).convert("RGB").resize((1080, 1920))
    import cv2                                                      # 6 % out about his feet: the strip's top whole
    shock34 = _safe(shock, 0.86, 540)   # dead zones (23 Dec): out 14 % about the middle and his feet, so the pop and
                                        # the hand-held camera never push his shoulder off the left edge (Tomas 0:39)
    for i in range(30):                                             # the shock lands: a pop of 5 % over 4 frames
        z = 1.0 + 0.05 * max(0.0, 1.0 - i / 4.0)
        fr.append(_hand(_zoom(shock34, z, 540, 760), 1.3 + i / FPS, 1.1, 0.0, 1.0)); lb.append("%.2f 4.3s shock" % (i / FPS))
    T = os.path.join(ST.GEM, "keys43w", "tomas")
    for i in range(18):
        n = min(16, i + 1)
        fr.append(Image.open(os.path.join(T, "K43w_%02d_clean.png" % n)).convert("RGB").resize((1080, 1920)))
        lb.append("%.2f 4.3w back %02d" % (i / FPS, n))
    # the 7 snaps into the slot (grill 22 Dec 4/5): the one strip (os32_strip7) on 4.2's last drawing, 1.1 s
    import os32_strip7 as S7
    for i in range(33):
        fr.append(S7.snap(i, base42)); lb.append("%.2f 4.3w snap %02d" % (0.6 + i / FPS, i))
    import os32_act as ACT
    a, b = hold("4.4", 2.6, None, 0.0, (), say=(0.4, 2.2), paddle=True, movers=mv, speaker=None,
                t0=38.2, acts=ACT.A44, poses=((2.2, "client_stop", "OS-C8h"),))   # V33: the line done (2.17), the box
                                                                                   # goes and his hand lands on his chest
    fr += a; lb += b
    return fr, lb


def s5():
    """scene 5 at 30 fps, trimmed: 5.1 Your number. 1.4 (his line, both breathing), 5.2a her hands 0.6, 5.2 the pen
    keys (K1 P 0.4, K2 PA 5 0.4, 555 0.7), 5.3 Finds things. 1.2 (his finger presses SAVE at 0.9), 5.4c the room
    0.25, 5.4d Customer success. 1.08 = 6.0 s"""
    fr, lb = [], []
    mv = ("pam_door", "client_stop")
    a, b = hold("5.1", 1.4, None, 0.0, (), say=(0.3, 1.4), movers=mv, speaker="client_stop", beats=(0.3,),
                sway=(0.3, 1.1), t0=40.8, lips=[("5.1", 0.3, "client", "rig")],
                poses=((0.62, "client_stop", "OS-C6c"),)); fr += a; lb += b   # V33: on "number" the free hand opens, palm up
    import os32_act as ACT
    a, b = hold("5.2a", 0.6, None, 0.0, (), movers=("pam_door",), t0=42.2, acts=ACT.A52A); fr += a; lb += b   # V33l
    import os32_write52 as WR                                       # V33i (Tomas 23 Dec): the clean plan, the tape,
    a, b = WR.frames(); fr += a; lb += b                            # the pen writes where the letters come in
    im0 = Image.open(os.path.join(ST.GEM, "inserts", "I-5.3_check.png")).convert("RGB").resize((1080, 1920))
    for i in range(36):
        u = i / 35.0; z = 1.0 + 0.04 * (3 * u * u - 2 * u * u * u)
        if 27 <= i < 30:                                             # the press on SAVE: a 1.5 % pop
            z += 0.015
        fr.append(_zoom(im0, z)); lb.append("%.2f 5.3 Finds things.%s" % (i / FPS, " press" if 27 <= i < 30 else ""))
    a, b = hold("5.4d", 1.04, 117, 0.05, (), say=(0.0, 1.04), beats=(0.05,), sway=(0.0, 0.9), t0=44.7,
                lips=[("5.4d", 0.0, "don", "draw")])
    fr += a; lb += b
    a, b = sofia_marks(0.6); fr += a; lb += b                    # grill 22 Dec 1/5: 5.4c (the wide 0.25) became her
    return fr, lb


def _recam(box, old, new):
    """a 1080 screen box measured on camera old, moved to camera new"""
    (cx, cy, z), (nx, ny, nz) = old, new
    f = lambda v, c, nc, m: ((v - 2 * m) / (2 * z) + c - nc) * 2 * nz + 2 * m   # 1080 px -> world -> 1080 px
    return (int(f(box[0], cx, nx, 270)), int(f(box[1], cy, ny, 480)), int(f(box[2], cx, nx, 270)), int(f(box[3], cy, ny, 480)))


SOF_PATCH_MS = (852, 792, 1015, 1068)   # on SOFIA_MS (350, 328, 4.2): she is whole (Tomas 17:39)   # the clipboard's paper under the star and the 1/5 (1080), measured on 6.5
SOF_PATCH = _recam(SOF_PATCH_MS, (350.0, 328.0, 4.2), (359.8, 328.0, 3.94))   # on SOFIA_MS_SAFE (dead zones, 23 Dec)


def sofia_marks(length):
    """5.4s: Sofía, as in 6.5 (SOFIA_MS, OS-S3), hears 'Customer success.' and marks the 1/5: the paper blank, the
    star pops at 0.12 s, the 1/5 is written left to right 0.22-0.42 s, held; she breathes"""
    bg, lays, heads = _split("6.5", None, movers=("sofia",))
    full = bg.copy().convert("RGBA")
    for m, (l, f) in lays.items():
        full.alpha_composite(l)
    full = full.convert("RGB")
    x0, y0, x1, y1 = SOF_PATCH
    paper = full.getpixel((x0 + 6, y0 + 6))
    blank = full.copy(); ImageDraw.Draw(blank).rectangle(SOF_PATCH, fill=paper)
    ys = y0 + int((y1 - y0) * 0.45)                              # the star above, the 1/5 below
    n = int(round(length * FPS)); fr, lb = [], []
    for i in range(n):
        t = i / FPS
        im = blank.copy()
        if t >= 0.06:                                            # the star (V33l: sooner)
            im.paste(full.crop((x0, y0, x1, ys)), (x0, y0))
        if t >= 0.14:                                            # the 1/5, written
            u = min(1.0, (t - 0.14) / 0.24); xr = int(x0 + (x1 - x0) * u)
            if xr > x0:
                im.paste(full.crop((x0, ys, xr, y1)), (x0, ys))
        br = math.sin(2 * math.pi * ((44.7 + 1.04 + t) / PERIOD))
        im = _zoom(im, 1.0 + 0.004 * br, 540, 1900)
        fr.append(im); lb.append("%.2f 5.4s Sofia marks" % t)
    return fr, lb


def s6():
    """scene 6 at 30 fps, trimmed: 6.1 phone at his chest 1.0, 6.2 the update 1.0, 6.3i the 1/5 in her hand 1.0,
    6.3 K0 0.4 / turns 0.3 / K2 face down 0.8 (a slap on the desk), 6.3b-a Pam found it. 1.1 (v31 61.7), 6.3b-b
    Some post. Others find. 1.0, 6.5 Still one star. 1.7, 6.6a the clutch 1.2, its last drawing = frame 0 = 9.5 s"""
    import os32_board5 as BD
    fr, lb = [], []
    a, b = c61_rw(); fr += a; lb += b                                 # V33k: Runway, he types with his thumbs
    import os32_type6 as TY                                           # V33j (grill 23 Dec): the update is typed
    a, b = _frames_push(TY.s62(os.path.join(ST.GEM, "inserts", "I-6.2_check.png")), "6.2 update", 0.04); fr += a; lb += b
    i63 = Image.open(os.path.join(ST.INS, "I-6.3i_gemini_1.png")).convert("RGB").resize((1080, 1920))
    for i in range(30):                                               # V33l: her hand holds it, it moves with her
        fr.append(_push1(i63, i / FPS, 1.0, 0.05, 540, 1100)); lb.append("%.2f 6.3i 1/5" % (i / FPS))   # V33m
    k0, kv, k2 = [Image.open(os.path.join(ST.INS, f)).convert("RGB").resize((1080, 1920))
                  for f in ("I-6.3k0_gemini_1.png", "I-6.3v_gemini_1.png", "I-6.3k2_gemini_1.png")]
    for i in range(12):
        fr.append(_hand(k0, i / FPS, 2.0, 0.02, 1.45)); lb.append("%.2f 6.3 K0 face up" % (i / FPS))
    for i in range(9):
        fr.append(_hand(kv, 0.4 + i / FPS, 2.0, 0.02, 1.45)); lb.append("%.2f 6.3v turns" % (0.4 + i / FPS))
    for i in range(24):                                              # face down: a 2 % slap, 3 frames
        fr.append(_hand(_zoom(k2, 1.0 + (0.02 if i < 3 else 0.0), 540, 1200), 0.7 + i / FPS, 2.0, 0.02, 1.45))
        lb.append("%.2f 6.3 K2 face down" % (0.7 + i / FPS))
    import os32_stars63 as SR                                         # V33j (Tomas 16:09, A): five stars by sticker
    a, b = SR.frames(); fr += a; lb += b
    for i in range(9):                                                # 0.3 s back on her, the phone face down
        fr.append(_hand(k2, 1.5 + i / FPS, 2.0, 0.02, 1.45)); lb.append("%.2f 6.3k K2 back" % (1.5 + i / FPS))
    v = BD.v31_frame(61.7, "/tmp/v31_63ba.png"); v.save("/tmp/v31_63ba.png")
    a, b = _frames_push(TY.s63ba(v), "6.3b-a v31 61.7", 0.04); fr += a; lb += b
    a, b = hold("6.3b-b", 1.0, None, 0.0, (), say=(0.0, 1.0), movers=("pam",), speaker="pam", beats=(0.05,),
                sway=(0.0, 0.8), t0=52.2, lips=[("6.3p", -0.72, "pam", "rig")]); fr += a; lb += b
    import os32_act as ACT
    a, b = hold("6.5", 1.7, None, 0.0, (), say=(0.1, 1.2), movers=("sofia",), speaker="sofia", beats=(0.1,),
                t0=53.2, lips=[("6.5", 0.1, "sofia", "rig")], acts=ACT.A65)   # V33l: head only, the pen arm stays                 # V33j: no sway, the pen arm stays put
    a = [_tap65(im, i / FPS) for i, im in enumerate(a)]; fr += a; lb += b
    a, b = glances(); fr += a; lb += b
    import os32_act as ACT
    a, b = hold("6.6a", 1.2, 119, 0.0, (), t0=55.7, fade_out=True, acts=ACT.A66); fr += a; lb += b
    return fr, lb


GLANCE = (0.27, 0.53, 0.70, 0.8)    # V33 (both audits): Don to the robot | the robot to Don | Don down | robot back


def glances():
    """6.5g, 0.8 s before 6.6a on its camera: Don looks at the robot (92), the robot's eyes turn to him, Don drops his
    eyes to the phone (119, as 6.6a), the robot smiles on. No line, no music: the blame passed without a word."""
    a, b = hold("6.6a", GLANCE[3], 119, 0.0, (), faces=((GLANCE[1], 92),), t0=54.9)
    _, _, heads = _split("6.6a", 119)
    rb = [h for h in heads if h["who"] == "robot" and h.get("screen")]
    out = []
    for i, im in enumerate(a):
        t = i / FPS
        if rb and GLANCE[0] <= t < GLANCE[2]:
            im = _robot_look(im, rb[0])
        out.append(im)
    return out, [l.replace("6.6a", "6.5g") for l in b]


def _robot_look(im, h):
    """the robot's visor with its eyes slid to screen right (to Don), the smile gone flat"""
    import cairo, robot_ps as RP
    sx, sy = h["screen"][0] * 2, h["screen"][1] * 2
    r = h["r"] * 2 * 50 / 52.0                                # its visor (robot_ps: 50 * scale)
    W, H = im.size
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    c.set_source_rgb(*RP.VISOR); c.arc(sx, sy, 0.84 * r, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*RP.CYAN); c.set_line_cap(1); c.set_line_width(0.08 * r)
    for ex in (0.02, 0.50):                                        # its own eye size, slid to screen right
        c.arc(sx + ex * r, sy - 0.12 * r, 0.17 * r, 0, 2 * math.pi); c.fill()
    c.move_to(sx + 0.08 * r, sy + 0.30 * r); c.line_to(sx + 0.44 * r, sy + 0.30 * r); c.stroke()
    surf.flush()
    a = np.ndarray((H, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :W]
    lay = Image.fromarray(np.dstack([a[..., 2], a[..., 1], a[..., 0], a[..., 3]]).copy(), "RGBA")
    out = im.convert("RGBA"); out.alpha_composite(lay)
    return out.convert("RGB")


SCENES = {"s1": s1, "s2": s2, "s3": s3, "s4": s4, "s5": s5, "s6": s6}


def run(name):
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    for f in os.listdir(d):
        os.remove(os.path.join(d, f))
    fr, lb = SCENES[name]()
    for i, im in enumerate(fr):
        im.save(os.path.join(d, "f%04d.png" % i))
    open(os.path.join(d, "labels.txt"), "w").write("\n".join(lb))
    sh = ST.sheet("anim_%s" % name, fr[::3], lb[::3], cols=12)
    print("%d frames = %.2f s; sheet %s" % (len(fr), len(fr) / FPS, sh))
    return fr, lb




def film(out):
    """join the scenes rendered in OUT/s1..s6 (python3 os32_anim.py s1 ... first), the sound mixed from their own
    labels (os32_mix: each line at its shot's start + offset, at 10 fps), encoded 1080 x 1920 at 30 fps"""
    import json, subprocess
    import os32_mix as MX
    j = os.path.join(OUT, "film"); os.makedirs(j, exist_ok=True)
    for f in os.listdir(j):
        os.remove(os.path.join(j, f))
    labels, n = [], 0
    for sc in sorted(SCENES):
        d = os.path.join(OUT, sc)
        lb = open(os.path.join(d, "labels.txt")).read().split("\n")
        for i, l in enumerate(lb):
            os.symlink(os.path.join(d, "f%04d.png" % i), os.path.join(j, "f%04d.png" % n)); n += 1
        labels += lb
    order = labels[::3]                                          # 10 fps, as the rough cut's order
    json.dump(order, open(os.path.join(OUT, "order.json"), "w"))
    wav = os.path.join(OUT, "a.wav")
    MX.T7[0] = 0.6 + 19 / 30.0                                   # the snap (os32_strip7.snap frame 19)
    MX.mix(n / 30.0, wav, order)
    v = os.path.join(OUT, "v.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(j, "f%04d.png"), "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-color_primaries", "bt709",
                    "-color_trc", "bt709", "-colorspace", "bt709", v], check=True)
    MX.mux(v, wav, out)
    print("%d frames = %.2f s -> %s" % (n, n / 30.0, out))


if __name__ == "__main__":
    if sys.argv[1:2] == ["film"]:
        film(sys.argv[2])
    else:
        for n in sys.argv[1:] or SCENES:
            run(n)
