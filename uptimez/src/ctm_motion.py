"""Coming to the Meeting: motion tests, one gag at a time (15 Dec, Tomas: "testuojam judesius ir gag po vieną judesį").

Each test renders one shot at 30 fps, 540 x 960, with its own picked take under it (dry), and a 10 fps strip, so the
motion is judged before the next gag is touched. Nothing here changes the board's stills.

  python3 ctm_motion.py wipe   -> ../coming-to-the-meeting/animatic/ctm_motion_0_1_wipe.mp4 (not committed)
                                  ../series/ctm_motion_0_1_wipe_strip.png

0.1 the wipe (the 0:01 joke): Pam's screen-right arm re-solved (bld_wipe.solve) to points along Don's dome, the
angles eased between five solves; the Gemini hand-and-rag (G4, hands_0_1_patch.png) moved with her wrist, as one
piece (one prop, one hold). Short strokes; she stops for half a second on "approved" (lines v3), then polishes on.
"""
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)

from PIL import Image

FPS = 30
OUT = os.path.join(HERE, "..", "coming-to-the-meeting", "animatic")
GEM = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
SERIES = os.path.join(HERE, "..", "series")


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def encode(frames_dir, n, name, wav=None, wav_at=0.0, dur=None):
    mp4 = os.path.join(OUT, name + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(frames_dir, "f%04d.png")]
    if wav:
        ms = int(round(wav_at * 1000))
        cmd += ["-i", wav, "-filter_complex", "[1:a]aresample=48000,adelay=%d|%d,apad,atrim=0:%.3f[a]" % (ms, ms, n / FPS),
                "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "160k"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", mp4]
    subprocess.run(cmd, check=True)
    step = FPS // 10
    picks = list(range(0, n, step))
    cols = 10
    rows = (len(picks) + cols - 1) // cols
    strip = Image.new("RGB", (cols * 182, rows * 322), "white")
    for i, f in enumerate(picks):
        im = Image.open(os.path.join(frames_dir, "f%04d.png" % f)).resize((180, 320), Image.LANCZOS)
        strip.paste(im, ((i % cols) * 182, (i // cols) * 322))
    sp = os.path.join(SERIES, name + "_strip.png")
    strip.save(sp)
    print("wrote", mp4, "and", sp)
    return mp4


# ---- 0.1 the wipe --------------------------------------------------------------------------------------------------
DUR_01 = 2.0
AMP = 9.0                  # world units each side of his crown along the dome
PERIOD = 0.5               # one stroke there and back
STOP = (1.25, 1.75)        # on "approved" (the take runs 0.4-1.84): she stops half a second, then polishes on


def wipe_offset(t):
    """the rag's world offset (dx, dy) from DON_CROWN at time t: strokes along the dome, the stop on 'approved'"""
    if STOP[0] <= t < STOP[1]:
        ph = STOP[0]                                            # frozen where she stopped
    elif t >= STOP[1]:
        ph = STOP[0] + (t - STOP[1])                            # the stroke picks up where it stopped
    else:
        ph = t
    dx = AMP * math.sin(2 * math.pi * ph / PERIOD)
    return dx, 0.22 * abs(dx)                                   # the dome falls away to both sides


def wipe():
    import bld_office as O
    import bld_wipe as W
    import rv_board4_act1 as A
    import ctm_big_hands
    ctm_big_hands.install()
    O.LIFT_GLOWS[0] = True
    O.OPEN_RAG[0] = False                                       # the base under Gemini's hand (as the board)
    crown0 = tuple(O.DON_CROWN[0])
    # five solves along the stroke, eased between (a solve draws Pam hundreds of times)
    keys = [-AMP, -AMP / 2, 0.0, AMP / 2, AMP]
    sol = {}
    keep_f = W.PAM_F
    W.PAM_F = O.OPEN_PAM[1]
    try:
        for dx in keys:
            tgt = (crown0[0] + dx, crown0[1] + 0.22 * abs(dx))
            pose, err = W.solve(tgt, x=O.OPEN_PAM[0])
            hand = W._hands(pose, x=O.OPEN_PAM[0])[1]
            sol[dx] = (pose, hand)
            print("solve dx %+.1f: pose %s err %.1f wrist (%.1f, %.1f)" % (dx, pose, err, hand[0], hand[1]))
    finally:
        W.PAM_F = keep_f
    hand0 = sol[0.0][1]

    def pose_at(dx):
        for a, b in zip(keys, keys[1:]):
            if a <= dx <= b:
                u = (dx - a) / (b - a)
                pa, pb = sol[a][0], sol[b][0]
                return tuple(x + (y - x) * u for x, y in zip(pa, pb))
        return sol[keys[0] if dx < keys[0] else keys[-1]][0]

    patch = Image.open(os.path.join(GEM, "hands_0_1_patch.png")).convert("RGBA").resize((540, 960), Image.LANCZOS)
    A.SHOTS["0.1m"] = O.s01v2
    A.CAMS["0.1m"] = "W"
    zoom = O.s01v2()["cam"][2]
    fdir = "/tmp/ctm_motion_0_1"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(DUR_01 * FPS))
    import bld_office as O2
    for f in range(n):
        t = f / FPS
        dx, dy = wipe_offset(t)
        pose = pose_at(dx)
        O.OPEN_POSE[:] = [pose, (crown0[0] + dx, crown0[1] + dy)]
        keep_pam = O2.S.pam
        O2.S.pam = lambda k: None                               # Pam is drawn in the shot's own draw (as the board)
        try:
            im, faults, _ = A.still("0.1m")
        finally:
            O2.S.pam = keep_pam
        # the wrist actually drawn this frame (the pose is eased, so measured, not assumed)
        keep_f = W.PAM_F
        W.PAM_F = O.OPEN_PAM[1]
        try:
            wx, wy = W._hands(pose, x=O.OPEN_PAM[0])[1]
        finally:
            W.PAM_F = keep_f
        sx, sy = int(round((wx - hand0[0]) * zoom)), int(round((wy - hand0[1]) * zoom))
        pa = Image.new("RGBA", (540, 960), (0, 0, 0, 0))
        pa.paste(patch, (sx, sy))
        base = im.convert("RGBA")
        base.alpha_composite(pa)
        base.convert("RGB").save(os.path.join(fdir, "f%04d.png" % f))
        if faults and f % 15 == 0:
            print("frame", f, "faults:", faults)
    wav = os.path.join(HERE, "ctm_voices", "0.1_don_C.wav")
    return encode(fdir, n, "ctm_motion_0_1_wipe", wav, 0.4)


# ---- 0.1 the wipe, v2: on Gemini's clean plate --------------------------------------------------------------------
# v1 (moving the whole G4 patch with her wrist) dragged the patch's repainted head, tag and throne along: not sent.
# v2: the still frame is Gemini's clean plate (the same frame without her arm, hand and rag; Tomas, 15 Dec); the
# moving piece is her arm, hand and rag cut from the approved frame (where it differs from the plate, inside a hand-
# drawn outline), turned about her shoulder: short polishing strokes on the dome, the stop on "approved".
PIVOT_01 = (103.0, 492.0)          # her shoulder, at 540 (measured on the frame)
ANG = 5.0                          # degrees each side
PERIOD2 = 0.4


def wipe2():
    import numpy as np
    import cv2
    from PIL import ImageDraw
    work = np.asarray(Image.open(os.path.join(GEM, "clean_0_1_work.png")).convert("RGB").resize((540, 960), Image.LANCZOS))
    plate = np.asarray(Image.open(os.path.join(GEM, "clean_0_1_gemini_src.png")).convert("RGB").resize((540, 960), Image.LANCZOS))
    # the piece: her sleeve, hand and rag, Don's skin and his eye lines left out (built by colour, checked by eye;
    # the mask is kept beside the paints)
    piece = (np.asarray(Image.open(os.path.join(GEM, "clean_0_1_piece.png")).convert("L")) > 127).astype(np.float32)
    alpha = cv2.GaussianBlur(piece, (0, 0), 0.7)
    fdir = "/tmp/ctm_motion_0_1b"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(DUR_01 * FPS))
    for f in range(n):
        t = f / FPS
        if STOP[0] <= t < STOP[1]:
            ph = STOP[0]
        elif t >= STOP[1]:
            ph = STOP[0] + (t - STOP[1])
        else:
            ph = t
        a = ANG * math.sin(2 * math.pi * ph / PERIOD2)
        M = cv2.getRotationMatrix2D(PIVOT_01, a, 1.0)
        rp = cv2.warpAffine(work, M, (540, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        ra = cv2.warpAffine(alpha, M, (540, 960), flags=cv2.INTER_LINEAR)[..., None]
        out = (plate * (1 - ra) + rp * ra).astype(np.uint8)
        Image.fromarray(out).save(os.path.join(fdir, "f%04d.png" % f))
    wav = os.path.join(HERE, "ctm_voices", "0.1_don_C.wav")
    return encode(fdir, n, "ctm_motion_0_1_wipe", wav, 0.4)


# ---- 0.1 the wipe, v3 (motion review, Tomas "Darom"): ±8°, two short strokes, one long, the stop on "approved",
# the long final sweep into the cut, in the shot's 2.0 s. Option B: Don's head dragged 1-2 px by the rag.
# toward his face (negative) only to -5: past it the rag lies on his eye line (looked at full size); up the dome to +8
KEYS_V3 = [(0.00, 0.0), (0.08, -4.0), (0.22, 5.0), (0.30, 0.0),            # short 1
           (0.38, -4.0), (0.52, 5.0), (0.60, 0.0),                         # short 2
           (0.85, -5.0), (1.10, 8.0), (1.25, 2.0),                         # the long one, she stops on "approved"
           (1.75, 2.0), (2.00, -5.0)]                                      # the final sweep into the cut
HEAD_01 = (220.0, 442.0, 62.0)     # Don's head in the plate at 540: centre and radius (measured)
HAND_01 = (180.0, 420.0)           # her hand, at 540


def ang_v3(t):
    for (t0, a0), (t1, a1) in zip(KEYS_V3, KEYS_V3[1:]):
        if t <= t1:
            return a0 + (a1 - a0) * ease((t - t0) / (t1 - t0))
    return KEYS_V3[-1][1]


def wipe3(nudge=False):
    import numpy as np
    import cv2
    work = np.asarray(Image.open(os.path.join(GEM, "clean_0_1_work.png")).convert("RGB").resize((540, 960), Image.LANCZOS))
    plate = np.asarray(Image.open(os.path.join(GEM, "clean_0_1_gemini_src.png")).convert("RGB").resize((540, 960), Image.LANCZOS))
    piece = (np.asarray(Image.open(os.path.join(GEM, "clean_0_1_piece.png")).convert("L")) > 127).astype(np.float32)
    alpha = cv2.GaussianBlur(piece, (0, 0), 0.7)
    yy, xx = np.mgrid[0:960, 0:540].astype(np.float32)
    cx, cy, rr = HEAD_01
    r = np.hypot(xx - cx, yy - cy)
    fall = np.clip((rr * 1.25 - r) / (rr * 0.5), 0, 1)
    fall = fall * fall * (3 - 2 * fall)                    # 1 on the head, 0 a little outside it: no seam
    name = "ctm_motion_0_1_wipe_v3" + ("_nudge" if nudge else "")
    fdir = "/tmp/" + name
    os.makedirs(fdir, exist_ok=True)
    n = int(round(DUR_01 * FPS))
    for f in range(n):
        t = f / FPS
        a = ang_v3(t)
        base = plate
        if nudge:
            th = math.radians(-a)                          # cv2's angle is counter-clockwise on screen
            hx = PIVOT_01[0] + (HAND_01[0] - PIVOT_01[0]) * math.cos(th) - (HAND_01[1] - PIVOT_01[1]) * math.sin(th)
            hy = PIVOT_01[1] + (HAND_01[0] - PIVOT_01[0]) * math.sin(th) + (HAND_01[1] - PIVOT_01[1]) * math.cos(th)
            ddx, ddy = (hx - HAND_01[0]) * 0.12, (hy - HAND_01[1]) * 0.12     # the rag drags the skin: ~1.5 px at ±8°
            mx = (xx - ddx * fall).astype(np.float32)
            my = (yy - ddy * fall).astype(np.float32)
            base = cv2.remap(plate, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        M = cv2.getRotationMatrix2D(PIVOT_01, a, 1.0)
        rp = cv2.warpAffine(work, M, (540, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        ra = cv2.warpAffine(alpha, M, (540, 960), flags=cv2.INTER_LINEAR)[..., None]
        out = (base * (1 - ra) + rp * ra).astype(np.uint8)
        Image.fromarray(out).save(os.path.join(fdir, "f%04d.png" % f))
    wav = os.path.join(HERE, "ctm_voices", "0.1_don_C.wav")
    return encode(fdir, n, name, wav, 0.4)


def push_test(zoom=1.08, frame=0):
    """one frame of the v3 wipe, the camera pushed `zoom` about the frame's middle (a crop and a scale of the plate)"""
    im = Image.open("/tmp/ctm_motion_0_1_wipe_v3/f%04d.png" % frame)
    w, h = im.size
    cw, ch = w / zoom, h / zoom
    box = ((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2)
    pushed = im.crop(tuple(int(round(v)) for v in box)).resize((w, h), Image.LANCZOS)
    sh = Image.new("RGB", (2 * w + 10, h), "white")
    sh.paste(im, (0, 0)); sh.paste(pushed, (w + 10, 0))
    out = os.path.join(SERIES, "ctm_motion_0_1_push_test.png")
    sh.save(out)
    print("wrote", out)


# ---- J1, the door pins Sofía (1.1pre -> 1.1): the slam is the cut; the impact a camera jolt on 1.1's first frames
JOLT = [(0, 6), (1, -5), (2, 4), (3, -3), (4, 2), (5, -1)]     # frame of 1.1 -> vertical offset at 540 (px)


def door():
    import json
    tm = {s["shot"]: s for s in json.load(open(os.path.join(HERE, "ctm_timing.json")))["shots"]}
    pre, one = tm["1.1pre"], tm["1.1"]
    fdir = "/tmp/ctm_motion_1_1"
    os.makedirs(fdir, exist_ok=True)
    st = "/tmp/ctm_scenes"
    n_pre, n_one = int(round(pre["len"] * FPS)), int(round(one["len"] * FPS))
    talk = Image.open(os.path.join(st, "1.1pre.png")).convert("RGB").resize((540, 960), Image.LANCZOS)
    plain = Image.open(os.path.join(st, "1.1pre_plain.png")).convert("RGB").resize((540, 960), Image.LANCZOS)
    t_on = pre["lines"][0]["at"]
    for f in range(n_pre):
        (talk if f / FPS >= t_on else plain).save(os.path.join(fdir, "f%04d.png" % f))
    im = Image.open(os.path.join(st, "1.1_plain.png")).convert("RGB").resize((540, 960), Image.LANCZOS)
    k = 1.03
    big = im.resize((int(540 * k), int(960 * k)), Image.LANCZOS)
    ox, oy = (big.width - 540) // 2, (big.height - 960) // 2
    jolt = dict(JOLT)
    for f in range(n_one):
        dy = jolt.get(f, 0)
        fr = big.crop((ox, oy - dy, ox + 540, oy - dy + 960)) if f in jolt else big.crop((ox, oy, ox + 540, oy + 960))
        fr.save(os.path.join(fdir, "f%04d.png" % (n_pre + f)))
    ln = pre["lines"][0]
    wav = os.path.join(HERE, "ctm_voices", "%s_%s.wav" % (ln["key"], ln["take"]))
    return encode(fdir, n_pre + n_one, "ctm_motion_1_1_door", wav, ln["at"])


# ---- J1 v2 (Tomas: "reikia surinkti iš dalių"): the slam in Gemini keys on 1.1's camera. Of his six paints three
# share the framing, the cast's looks and a clean progression (k1 the guard grabs the bar, k2 the leaf at ~90° and
# she turns, k3 she is pinned behind the glass); the other three were set aside (two draw Sofía off-model with pearls
# and another jacket, one is framed closer and would jump). Her line's bubble is lifted off 1.1pre and kept on the keys
# until "li—"; the jolt on the contact; the pinned key held to the end of the gag.
# the bubble only on 1.1pre (0.1-0.66 s): on the keys the guard stands where it was, over his chin (looked at full
# size); her voice runs on under the swing, and the slam lands on "li—"
DOOR_KEYS = [("1.1pre", 0.00), ("door_g6_k1_src.png", 0.66), ("door_g1_k2_src.png", 0.80), ("door_g4_k3_src.png", 0.92)]
DOOR_END = 2.0


def door2(name="ctm_motion_1_1_door_v2"):
    import json
    import numpy as np
    tm = {s["shot"]: s for s in json.load(open(os.path.join(HERE, "ctm_timing.json")))["shots"]}
    pre = tm["1.1pre"]
    ln = pre["lines"][0]
    st = "/tmp/ctm_scenes"
    plain = np.asarray(Image.open(os.path.join(st, "1.1pre_plain.png")).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.int16)
    talk = np.asarray(Image.open(os.path.join(st, "1.1pre.png")).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.int16)
    bub = (np.abs(talk - plain).max(2) > 12)[..., None]                # the bubble and its tail, lifted off 1.1pre
    keys = []
    for kname, t0 in DOOR_KEYS:
        if kname == "1.1pre":
            im = plain
        else:
            im = np.asarray(Image.open(os.path.join(GEM, kname)).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.int16)
        keys.append((t0, im))
    t_li = ln["at"] + ln["len"] * 0.92                                 # the bubble goes with "li—"
    t_hit = DOOR_KEYS[-1][1]
    k = 1.03
    fdir = "/tmp/ctm_motion_1_1b"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(DOOR_END * FPS))
    for f in range(n):
        t = f / FPS
        im = [k_ for t0, k_ in keys if t0 <= t + 1e-6][-1]
        if ln["at"] <= t < min(t_li, DOOR_KEYS[1][1]):
            im = np.where(bub, talk, im)
        fr = Image.fromarray(im.astype(np.uint8))
        j = int(round((t - t_hit) * FPS))
        if 0 <= j < len(JOLT):                                         # the jolt on the contact
            big = fr.resize((int(540 * k), int(960 * k)), Image.LANCZOS)
            ox, oy = (big.width - 540) // 2, (big.height - 960) // 2
            fr = big.crop((ox, oy - JOLT[j][1], ox + 540, oy - JOLT[j][1] + 960))
        fr.save(os.path.join(fdir, "f%04d.png" % f))
    wav = os.path.join(HERE, "ctm_voices", "%s_%s.wav" % (ln["key"], ln["take"]))
    return encode(fdir, n, name, wav, ln["at"])


# ---- J1 v3 (the grip review, Tomas "Darom"): one bar, one hand. The keys are Gemini's clean plates (k1, k2: no bar,
# no right hand) and k3 as painted (our bar and hand cover its own). The bar is drawn here (grey, dark outline, two
# brackets), the same in every key, a long pull bar; the hand is one Gemini paint (grip_hand_L_gemini.png) cut without
# its bar (grip_hand_L_cut.png): laid over our bar, its palm falls behind the bar and its fingers in front. The bar
# goes where each key's painted cuff puts the hand (Gemini drew the leaf's hinge in a different place in each key).
HAND_S = 0.091                       # the hand paint's scale onto the 941-wide keys (its bar 220 px -> 20 px)
HAND_BAR = (550.0, 824.0)            # the hand paint's bar centre and grip middle
BAR_X = (440, 660)                   # the hand paint's bar edges
GRIP_KEYS = {                        # key: (plate, bar centre x, bar top, bar bottom, grip y), at 941 x 1672
    "k1": ("grip_clean_k1_gemini_A.png", 519, 706, 1078, 897),
    "k2": ("grip_clean_k2_gemini.png", 537, 668, 1137, 921),
    "k3": ("grip_clean_k3_gemini.png", 648, 634, 1153, 928),     # the far side of the leaf, over her a little
}
# k3's clean plate has no right arm (Gemini took it with the hand): his sleeve drawn from the shoulder to the hand's
# cuff, a little bend at the elbow (no pole), in front of the glass
SLEEVE = {"k3": [(468.0, 848.0), (550.0, 896.0), (612.0, 926.0)]}   # under her mouth (looked at full size)
SLEEVE_W = (24.0, 21.0)              # half widths at the shoulder and at the cuff


def sleeve_layer(size, pts):
    import cairo
    import numpy as np
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, *size)
    c = cairo.Context(s)
    left, right = [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        a = pts[min(i + 1, n - 1)]; b = pts[max(i - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]
        L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L, dx / L
        w = SLEEVE_W[0] + (SLEEVE_W[1] - SLEEVE_W[0]) * i / (n - 1)
        left.append((x + nx * w, y + ny * w)); right.append((x - nx * w, y - ny * w))
    c.move_to(*left[0])
    for p in left[1:]:
        c.line_to(*p)
    for p in reversed(right):
        c.line_to(*p)
    c.close_path()
    c.set_source_rgb(0.11, 0.11, 0.13); c.fill_preserve()
    c.set_source_rgb(0.16, 0.12, 0.10); c.set_line_width(3); c.stroke()
    ex, ey = pts[1]                                                  # one crease at the elbow
    c.move_to(ex - 6, ey + 8); c.curve_to(ex - 2, ey + 2, ex + 4, ey + 2, ex + 8, ey + 6)
    c.set_source_rgba(0.30, 0.30, 0.34, 0.9); c.set_line_width(2); c.stroke()
    a = np.ndarray((size[1], s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :size[0]].astype(np.float32)
    al = a[..., 3:4] / 255.0
    rgb = np.where(al > 0, a[..., [2, 1, 0]] / np.maximum(al, 1e-3), 0)
    return rgb, al


def bar_layer(size, cx, y0, y1, w):
    import cairo
    import numpy as np
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, *size)
    c = cairo.Context(s)
    ink = (0.16, 0.12, 0.10)
    for by in (y0 + 0.07 * (y1 - y0), y1 - 0.07 * (y1 - y0)):      # the brackets, toward the glass
        c.rectangle(cx + w / 2 - 1, by - 5, 10, 10)
        c.set_source_rgb(0.55, 0.56, 0.58); c.fill_preserve()
        c.set_source_rgb(*ink); c.set_line_width(2.5); c.stroke()
    x0 = cx - w / 2
    c.new_path()
    r = w / 2
    c.arc(cx, y0 + r, r, math.pi, 0); c.arc(cx, y1 - r, r, 0, math.pi); c.close_path()
    g = cairo.LinearGradient(x0, 0, x0 + w, 0)
    g.add_color_stop_rgb(0, 0.50, 0.51, 0.54); g.add_color_stop_rgb(0.55, 0.70, 0.71, 0.73); g.add_color_stop_rgb(1, 0.45, 0.46, 0.49)
    c.set_source(g); c.fill_preserve()
    c.set_source_rgb(*ink); c.set_line_width(3); c.stroke()
    a = np.ndarray((size[1], s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :size[0]].astype(np.float32)
    al = a[..., 3:4] / 255.0
    rgb = np.where(al > 0, a[..., [2, 1, 0]] / np.maximum(al, 1e-3), 0)
    return rgb, al


def grip_keys():
    import numpy as np
    hand = Image.open(os.path.join(GEM, "grip_hand_L_cut.png")).convert("RGBA")
    hw, hh = int(hand.width * HAND_S), int(hand.height * HAND_S)
    hand_s = hand.resize((hw, hh), Image.LANCZOS)
    w = (BAR_X[1] - BAR_X[0]) * HAND_S
    out = {}
    for k, (plate, bx, y0, y1, gy) in GRIP_KEYS.items():
        im = np.asarray(Image.open(os.path.join(GEM, plate)).convert("RGB").resize((941, 1672), Image.LANCZOS)).astype(np.float32)
        rgb, al = bar_layer((941, 1672), bx, y0, y1, w)
        im = im * (1 - al) + rgb * al
        if k in SLEEVE:
            rgb, al = sleeve_layer((941, 1672), SLEEVE[k])
            im = im * (1 - al) + rgb * al
        fr = Image.fromarray(im.astype(np.uint8)).convert("RGBA")
        ox, oy = int(round(bx - HAND_BAR[0] * HAND_S)), int(round(gy - HAND_BAR[1] * HAND_S))
        lay = Image.new("RGBA", fr.size, (0, 0, 0, 0)); lay.paste(hand_s, (ox, oy))
        fr.alpha_composite(lay)
        name = "door3_%s.png" % k
        fr.convert("RGB").save(os.path.join(GEM, name))
        out[k] = name
    return out


def door3():
    keys = grip_keys()
    global DOOR_KEYS
    DOOR_KEYS = [("1.1pre", 0.00), (keys["k1"], 0.66), (keys["k2"], 0.80), (keys["k3"], 0.92)]
    import ctm_motion as me
    return door2(name="ctm_motion_1_1_door_v3")


# ---- J2, the lift doors (1.4a the bounce off the guard's shoulder, 1.4b the close on "See you soon."): coded shots,
# drawn per frame from the scene file's own specs, only the doors keyed
# 1.4a: the guards are wider than the doorway (at 1.0 their shoulders already pass the jambs): the doors run in fast,
# stop on their shoulders at 0.84, shudder and slide back; nobody moves (looked at 1.0-0.6). 1.4b: the bubble stays
# while the gap is at least the board still's (0.55), so its tail never lands on a door
LIFT_KEYS = {"1.4a": [(0.0, 1.0), (0.75, 1.0), (0.9, 0.84), (0.97, 0.9), (1.03, 0.85), (1.09, 0.88), (1.45, 1.0)],
             "1.4b": [(0.0, 1.0), (1.5, 1.0), (2.45, 0.0)]}
BUBBLE_MIN_OPEN = 0.55
# the motion review (Tomas "Darom"): her smile goes when the doors bounce (1.4a, "smile" -> "neutral", the rig's own
# faces); Father blinks once before "See you soon." (dh_cast.BLINK, opt-in); the shut doors held 0.6 s (1.4b 2.5 -> 3.1)
SOFIA_FACE_14A = [(0.0, "smile"), (1.55, "neutral")]
FATHER_BLINK_14B = (0.25, 0.36)


def lift():
    import copy
    import json
    import numpy as np
    import rv_board4_act1  # noqa: F401  (E16's machine first, as the scene file)
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    tm = {s["shot"]: s for s in json.load(open(os.path.join(HERE, "ctm_timing.json")))["shots"]}
    fdir = "/tmp/ctm_motion_1_4"
    import shutil
    shutil.rmtree(fdir, ignore_errors=True)            # (16 Dec) a shorter retime left the old tail frames to be encoded
    os.makedirs(fdir, exist_ok=True)
    f_all = 0
    audio = []
    t_shot0 = 0.0
    for sid in ("1.4a", "1.4b"):
        sh = tm[sid]
        src = CS.shot_src(sid)
        plain = np.asarray(Image.open("/tmp/ctm_scenes/%s_plain.png" % sid).convert("RGB")).astype(np.int16)
        talk = np.asarray(Image.open("/tmp/ctm_scenes/%s.png" % sid).convert("RGB")).astype(np.int16)
        bub = (np.abs(talk - plain).max(2) > 12)[..., None]
        ln = sh["lines"][0]
        audio.append((os.path.join(HERE, "ctm_voices", "%s_%s.wav" % (ln["key"], ln["take"])), t_shot0 + ln["at"]))
        n = int(round(sh["len"] * FPS))
        import bld_staging as ST
        import sofia_da
        import dh_cast
        draw0 = ST.DRAW["sofia"]
        for f in range(n):
            t = f / FPS
            s2 = copy.deepcopy(src)
            s2["open"] = keys_at(t, LIFT_KEYS[sid])
            fk = [k_ for t0, k_ in SOFIA_FACE_14A if t >= t0][-1] if sid == "1.4a" else "smile"
            ST.DRAW["sofia"] = (lambda fk_: (lambda k, x, y, s, look=(0, 0): sofia_da.sofia(
                k, x, y, s, pose=ST.SOFIA_POSE[0], look=look, tablet_kind=ST.SOFIA_TABLET[0], face_kind=fk_)))(fk)
            dh_cast.BLINK[0] = sid == "1.4b" and FATHER_BLINK_14B[0] <= t < FATHER_BLINK_14B[1]
            T.v5_people(True)
            try:
                surf = R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]])
            finally:
                T.v5_people(False)
                ST.DRAW["sofia"] = draw0
                dh_cast.BLINK[0] = False
            surf.write_to_png("/tmp/_lift.png")
            im = np.asarray(Image.open("/tmp/_lift.png").convert("RGB")).astype(np.int16)
            if t >= ln["at"] and s2["open"] >= BUBBLE_MIN_OPEN:
                im = np.where(bub, talk, im)
            Image.fromarray(im.astype(np.uint8)).save(os.path.join(fdir, "f%04d.png" % f_all))
            f_all += 1
        t_shot0 += sh["len"]
    return encode_multi(fdir, f_all, "ctm_motion_1_4_lift", audio)


def keys_at(t, ks):
    if t <= ks[0][0]:
        return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1:
            return v0 + (v1 - v0) * ease((t - t0) / (t1 - t0))
    return ks[-1][1]


def encode_multi(fdir, n, name, audio):
    """as encode, with several takes each at its own time"""
    mp4 = os.path.join(OUT, name + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png")]
    flt = []
    for i, (wav, at) in enumerate(audio):
        cmd += ["-i", wav]
        ms = int(round(at * 1000))
        flt.append("[%d:a]aresample=48000,adelay=%d|%d[a%d]" % (i + 1, ms, ms, i))
    flt.append("".join("[a%d]" % i for i in range(len(audio))) + "amix=inputs=%d:normalize=0,apad,atrim=0:%.3f[a]" % (len(audio), n / FPS))
    cmd += ["-filter_complex", ";".join(flt), "-map", "0:v", "-map", "[a]", "-c:a", "aac", "-b:a", "160k",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", mp4]
    subprocess.run(cmd, check=True)
    step = FPS // 10
    picks = list(range(0, n, step))
    cols = 10
    rows = (len(picks) + cols - 1) // cols
    strip = Image.new("RGB", (cols * 182, rows * 322), "white")
    for i, f in enumerate(picks):
        im = Image.open(os.path.join(fdir, "f%04d.png" % f)).resize((180, 320), Image.LANCZOS)
        strip.paste(im, ((i % cols) * 182, (i // cols) * 322))
    sp = os.path.join(SERIES, name + "_strip.png")
    strip.save(sp)
    print("wrote", mp4, "and", sp)
    return mp4


# ---- J3, 1.5: the display climbs and stalls on 5 until her third press (lines v3). The frame is Gemini's clean plate
# (her forearm and hand taken out, the upper arm kept; Tomas, 15 Dec); the piece is her forearm and hand from the
# approved frame, turned about her elbow: resting a little off the button, three short presses. The display is the
# coded shot's own (CODED_RECTS), drawn at each floor.
ELBOW_15 = (322.0, 705.0)            # at 540, measured on the frame
REST_15 = 2.5                        # degrees off the button between presses
PRESSES_15 = [0.00, 0.95, 1.25, 1.55]   # the press that sent it up, then the three impatient ones
FLOORS_15 = [(0.0, 3), (0.35, 4), (0.70, 5), (1.70, 6)]
POLY_15 = [(296, 688), (318, 738), (346, 722), (372, 668), (412, 596), (414, 560), (392, 552), (366, 590), (330, 660)]


def press_angle(t):
    for t0 in PRESSES_15:
        if t0 <= t < t0 + 0.22:
            u = (t - t0) / 0.22
            return REST_15 * (1 - math.sin(math.pi * min(1.0, u)))      # in, a beat on the button, out
    return REST_15


def press():
    import copy
    import numpy as np
    import cv2
    from PIL import ImageDraw
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    work = np.asarray(Image.open(os.path.join(GEM, "jewel_1_5_final.png")).convert("RGB").resize((540, 960), Image.LANCZOS))
    plate = np.asarray(Image.open(os.path.join(GEM, "press_clean_1_5_gemini.png")).convert("RGB").resize((540, 960), Image.LANCZOS))
    poly = Image.new("L", (540, 960), 0)
    ImageDraw.Draw(poly).polygon(POLY_15, fill=255)
    poly = np.asarray(poly) > 0
    d = (np.abs(work.astype(np.int16) - plate.astype(np.int16)).max(2) > 26) & poly
    m = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n_, lab, st, _ = cv2.connectedComponentsWithStats(m)
    piece = (lab == 1 + np.argmax(st[1:, 4]))
    piece = ((cv2.dilate(piece.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0) & poly)
    # by the button the cut keeps only her skin, nail and the outline round them: the panel's grey went along (a smear)
    r, g, b = (work[..., i].astype(np.int16) for i in range(3))
    skin = (((r - b > 45) & (r > 150) & ~((b < 105) & (g > 160))) | ((r > 170) & (g < 80)))   # skin, the red nail; not the yellow button
    yellow = (b < 120) & (g > 150) & (r > 180)
    ring = cv2.dilate(yellow.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0         # the button and its outline
    finger = cv2.dilate((skin & poly).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0   # her skin and its own outline
    top = np.zeros_like(piece); top[:612] = True
    piece = np.where(top, piece & finger & ~(ring & ~skin), piece).astype(np.float32)
    Image.fromarray((piece * 255).astype(np.uint8)).save(os.path.join(GEM, "press_1_5_piece.png"))
    alpha = cv2.GaussianBlur(piece, (0, 0), 0.7)
    # the display at each floor, from the coded shot (the same camera)
    src = CS.shot_src("1.5")
    box = CS.CODED_RECTS["1.5"][0]
    disp = {}
    for _, fl in FLOORS_15:
        s2 = copy.deepcopy(src); s2.pop("patch_v4", None); s2["lit"] = fl
        T.v5_people(True)
        try:
            surf = R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]])
        finally:
            T.v5_people(False)
        surf.write_to_png("/tmp/_disp.png")
        disp[fl] = np.asarray(Image.open("/tmp/_disp.png").convert("RGB"))[box[1]:box[3], box[0]:box[2]]
    fdir = "/tmp/ctm_motion_1_5"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(2.0 * FPS))
    for f in range(n):
        t = f / FPS
        a = press_angle(t)
        M = cv2.getRotationMatrix2D(ELBOW_15, a, 1.0)
        rp = cv2.warpAffine(work, M, (540, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        ra = cv2.warpAffine(alpha, M, (540, 960), flags=cv2.INTER_LINEAR)[..., None]
        out = (plate * (1 - ra) + rp * ra).astype(np.uint8)
        fl = [v for t0, v in FLOORS_15 if t >= t0][-1]
        out[box[1]:box[3], box[0]:box[2]] = disp[fl]
        Image.fromarray(out).save(os.path.join(fdir, "f%04d.png" % f))
    return encode(fdir, n, "ctm_motion_1_5_press")


# ---- J3 v2 (Tomas's fixed hand: his Gemini pass over our zoom sheet, press_1_5_sheet_gemini.png; its left panel is
# the 540 frame's (250, 520)-(450, 760) at 2x): the arm comes from that paint, not from turning a cut. The press key
# is the paint; the lifted key moves only her forearm and hand, the elbow fixed, the fingertip back ~6 px (a soft
# shift along the forearm, no turning); the presses alternate the two.
SHEET_REG_15 = (250, 520, 450, 760)
POLY_15B = [(300, 762), (346, 762), (376, 700), (422, 600), (422, 542), (380, 542), (352, 598), (322, 650), (292, 702)]
ELBOW_15B, TIP_15B = (335.0, 686.0), (390.0, 574.0)
LIFT_15B = (-5.0, 4.0)


def press2():
    import copy
    import numpy as np
    import cv2
    from PIL import ImageDraw
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    plate = np.asarray(Image.open(os.path.join(GEM, "press_clean_1_5_gemini.png")).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.float32)
    x0, y0, x1, y1 = SHEET_REG_15
    left = Image.open(os.path.join(GEM, "press_1_5_sheet_gemini.png")).convert("RGB").crop((0, 0, 879, 1054))
    panel = plate.copy()
    panel[y0:y1, x0:x1] = np.asarray(left.resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(np.float32)
    poly = Image.new("L", (540, 960), 0)
    ImageDraw.Draw(poly).polygon(POLY_15B, fill=255)
    poly = np.asarray(poly) > 0
    r, g, b = panel[..., 0], panel[..., 1], panel[..., 2]
    skin = (((r - b > 45) & (r > 150) & ~((b < 105) & (g > 160))) | ((r > 170) & (g < 80))) & poly
    # her skin with its whole outline (9 px: a 5 px cut left the outline behind as a dotted ghost); on the button
    # panel only 3 px, so the panel and the button stay where they are
    wide = cv2.dilate(skin.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    tight = cv2.dilate(skin.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    pnl = np.zeros_like(wide); pnl[548:614, 375:412] = True
    hand = np.where(pnl, tight, wide) & poly
    soft = cv2.GaussianBlur(poly.astype(np.float32), (0, 0), 2.0)[..., None]
    static = plate * (1 - soft) + panel * soft                 # the paint's sleeve and jacket in, its arm still there
    static = np.where(hand[..., None], plate, static)          # where her forearm and hand are: the clean wall
    static[548:614, 375:412] = plate[548:614, 375:412]         # the button panel always the plate's (no finger lines left on it)
    ha = cv2.GaussianBlur(hand.astype(np.float32), (0, 0), 0.7)
    Image.fromarray((hand * 255).astype(np.uint8)).save(os.path.join(GEM, "press_1_5_piece_v2.png"))
    yy, xx = np.mgrid[0:960, 0:540].astype(np.float32)
    ax, ay = TIP_15B[0] - ELBOW_15B[0], TIP_15B[1] - ELBOW_15B[1]
    w = np.clip(((xx - ELBOW_15B[0]) * ax + (yy - ELBOW_15B[1]) * ay) / (ax * ax + ay * ay), 0, 1)
    w = w * w * (3 - 2 * w)

    def key(u):                                                # u 0: pressing, 1: lifted
        mx = (xx - LIFT_15B[0] * u * w).astype(np.float32)
        my = (yy - LIFT_15B[1] * u * w).astype(np.float32)
        hp = cv2.remap(panel, mx, my, cv2.INTER_LINEAR)
        hm = cv2.remap(ha, mx, my, cv2.INTER_LINEAR)[..., None]
        return static * (1 - hm) + hp * hm
    src = CS.shot_src("1.5")
    box = CS.CODED_RECTS["1.5"][0]
    disp = {}
    for _, fl in FLOORS_15:
        s2 = copy.deepcopy(src); s2.pop("patch_v4", None); s2["lit"] = fl
        T.v5_people(True)
        try:
            surf = R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]])
        finally:
            T.v5_people(False)
        surf.write_to_png("/tmp/_disp.png")
        disp[fl] = np.asarray(Image.open("/tmp/_disp.png").convert("RGB"))[box[1]:box[3], box[0]:box[2]]
    fdir = "/tmp/ctm_motion_1_5b"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(2.0 * FPS))
    for f in range(n):
        t = f / FPS
        u = press_angle(t) / REST_15                           # the same press timing: 1 lifted, 0 on the button
        out = np.clip(key(u), 0, 255).astype(np.uint8)
        fl = [v for t0, v in FLOORS_15 if t >= t0][-1]
        out[box[1]:box[3], box[0]:box[2]] = disp[fl]
        Image.fromarray(out).save(os.path.join(fdir, "f%04d.png" % f))
    return encode(fdir, n, "ctm_motion_1_5_press_v2")


# ---- 1.6, floor 6: the guards come out and sweep the landing, Father steps out between them. Legs: the `front` row
# (on4_scenes.stepped: the figure's own drawing cut at the hip, each half lifted in its turn) with the plant of the
# `onto a mark` row (ps_motion.k_gait: each foot holds its floor point between its swings, the body rides midway and
# rises at mid-swing): each half is drawn at its own foot's floor point, so a standing foot does not slide.
HIP_M = {"guard": 0.70, "guard_f": 0.70, "father": 0.80}     # the cut, in metres: right under the guards' jacket hem (0.72 m on f40): 0.94 took a piece of the hem into each leg, 0.62 left a stub of trouser on the body that showed its edge when a leg swung out
FOOT_HALF = 0.12                                             # each foot this far to the side of the body's line (m)
LIFT_M, BOB_M = 0.07, 0.025
WALKS_16 = {"guard": ((-0.15, 2.6), (1.3, 2.05), 0.45, 1.60, 5),          # from inside the car (x < 0); five short
            "guard_f": ((-0.15, 3.2), (1.3, 3.75), 0.55, 1.70, 5),        # steps (three long ones swung a leg out past
                                                                          # the jacket: its top showed)
            "father": ((-0.6, 2.9), (0.45, 2.9), 1.05, 1.85, 4)}          # the review: his steps shorter and quicker
# the review (Tomas "tvarkom"): heavier steps (the foot 40 % in the air, 60 % on the floor), the weight over the standing
# foot (the body leans 0.02 m to it), the last step slowing over ~7 frames; 1.6 1.7 -> 2.1 s
SWING = {"guard": 0.40, "guard_f": 0.40, "father": 0.55}
SHIFT_M = 0.02
LAST_SLOW = 1.6
DOORS_16 = [(0.0, 0.0), (0.5, 1.0)]


def gait_plan(start, end, t0, t1, n, right, swing=0.5):
    """steps: (ta, tb, leg, from, to, swing) with leg 0 the screen-left foot; n strides then the trailing foot
    alongside; the last slot LAST_SLOW times as long (it slows to a stop)"""
    rx, ry = right
    side = [(-FOOT_HALF * rx, -FOOT_HALF * ry), (FOOT_HALF * rx, FOOT_HALF * ry)]
    pos = [(start[0] + side[i][0], start[1] + side[i][1]) for i in (0, 1)]
    steps = []
    wts = [1.0] * n + [LAST_SLOW]
    unit = (t1 - t0) / sum(wts)
    ta = t0
    for j in range(n + 1):
        leg = j % 2
        u = min(1.0, (j + 1) / n)
        to = (start[0] + (end[0] - start[0]) * u + side[leg][0], start[1] + (end[1] - start[1]) * u + side[leg][1])
        tb = ta + wts[j] * unit
        steps.append((ta, tb, leg, pos[leg], to, swing))
        pos[leg] = to
        ta = tb
    return steps, [(start[0] + side[i][0], start[1] + side[i][1]) for i in (0, 1)], right


def gait_at(plan, t):
    steps, feet0, right = plan
    f = [feet0[0], feet0[1]]; lift = [0.0, 0.0]; bob = 0.0; lean = 0.0
    for ta, tb, leg, a, b, sw in steps:
        if t >= tb:
            f[leg] = b
        elif t > ta:
            u = min(1.0, (t - ta) / ((tb - ta) * sw))              # the swing, then the foot down until the next
            e = ease(u)
            f[leg] = (a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e)
            lift[leg] = LIFT_M * math.sin(math.pi * u)
            bob = BOB_M * math.sin(math.pi * u)
            lean = (1 if leg == 0 else -1) * SHIFT_M * math.sin(math.pi * min(1.0, (t - ta) / (tb - ta)))
    body = ((f[0][0] + f[1][0]) / 2 + lean * right[0], (f[0][1] + f[1][1]) / 2 + lean * right[1])
    return body, f, lift, bob


WALK_NOW = {}
CAM_RIGHT = [(0.0, 1.0)]


def walk_stand_patch():
    import bld_staging as ST
    import bld_rooms as R
    import kit
    orig = ST.stand

    def stand(c, cam, who, x, y, clip=None, look=None, duck=1.0):
        if who not in WALK_NOW:
            return orig(c, cam, who, x, y, clip=clip, look=look, duck=duck)
        body, feet, lift, bob = WALK_NOW[who]

        def scr(wx, wy, z=0.0):
            v = cam.depth((wx, wy, z))
            X, Y = cam.scr((wx, wy, z))
            return X, Y, getattr(cam, "f", R.F) / v / ST.PX_PER_M1

        def draw(X, Y, s):
            f = (lambda: ST.DRAW[who](kit.Ctx(c, 0), X, Y, s)) if look is None else \
                (lambda: ST.DRAW[who](kit.Ctx(c, 0), X, Y, s, look=look))
            if ST.CANON_PEOPLE[0]:
                ST._canon_draw(f)
            else:
                f()
        BX, BY, bs = scr(*body)
        c.save()
        if clip is not None:
            sp = R._clip(cam, clip)
            c.new_path(); R._path(c, sp); c.clip()
        ST.person_shadow(c, cam, body[0], body[1], ST.WIDE_M.get(who, 0.6))
        yh_body = BY - (HIP_M[who] + bob) * ST.PX_PER_M1 * bs
        side = (-1, 1)
        for i in (0, 1):                                       # the legs: each half at its own foot's floor point, less
            fx = feet[i][0] - side[i] * FOOT_HALF * CAM_RIGHT[0][0]      # the foot's own side offset (the rig already
            fy = feet[i][1] - side[i] * FOOT_HALF * CAM_RIGHT[0][1]      # draws that leg off its centre)
            X, Y, s = scr(fx, fy)
            dyl = lift[i] * ST.PX_PER_M1 * s
            yh = min(Y - dyl - HIP_M[who] * ST.PX_PER_M1 * s, yh_body) - 4
            c.save()
            c.rectangle(X - 600, yh, 600, 4000) if i == 0 else c.rectangle(X, yh, 600, 4000)
            c.clip()
            draw(X, Y - dyl, s)
            c.restore()
        c.save()                                               # the body above the hip, riding midway between the feet
        c.rectangle(BX - 600, yh_body - 3000, 1200, 3000); c.clip()
        draw(BX, BY - bob * ST.PX_PER_M1 * bs, bs)
        c.restore()
        c.restore()
        return bs
    ST.stand = stand
    return orig


def walk16():
    import copy
    import numpy as np
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    import bld_staging as ST
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src = CS.shot_src("1.6")
    cam = B.CAMS3[src["cam"]][1]
    plans = {w: gait_plan(a, b, t0, t1, n, (cam.rx, cam.ry), SWING[w]) for w, (a, b, t0, t1, n) in WALKS_16.items()}
    CAM_RIGHT[0] = (cam.rx, cam.ry)
    s_src = dict(src)
    src = copy.deepcopy(src); src["doors_hide"] = True       # inside the car until the doors open
    orig = walk_stand_patch()
    fdir = "/tmp/ctm_motion_1_6"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(2.1 * FPS))
    log = []
    try:
        only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x]
        for f in range(n):
            if only and f not in only:
                continue
            t = f / FPS
            s2 = copy.deepcopy(src)
            s2["open"] = keys_at(t, DOORS_16)
            who = []
            WALK_NOW.clear()
            for p in s2["who"]:
                p = list(p)
                if p[0] in plans:
                    body, feet, lift, bob = gait_at(plans[p[0]], t)
                    WALK_NOW[p[0]] = (body, feet, lift, bob)
                    p[1] = body
                    log.append((f, p[0], feet[0], feet[1], lift[0], lift[1]))
                who.append(tuple(p))
            s2["who"] = who
            T.v5_people(True)
            try:
                surf = R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]])
            finally:
                T.v5_people(False)
            surf.write_to_png(os.path.join(fdir, "f%04d.png" % f))
    finally:
        ST.stand = orig
        WALK_NOW.clear()
    # the plant check: a foot with no lift must not move on the floor between frames
    worst = 0.0
    last = {}
    for f, w, f0, f1, l0, l1 in log:
        for i, (ft, l) in enumerate(((f0, l0), (f1, l1))):
            key = (w, i)
            if key in last and l == 0.0 and last[key][1] == 0.0:
                worst = max(worst, math.hypot(ft[0] - last[key][0][0], ft[1] - last[key][0][1]))
            last[key] = (ft, l)
    print("planted-foot slide (world m, between frames):", worst)
    return encode(fdir, n, "ctm_motion_1_6_out")


# ---- 1.6 v2, the legs row `toward` (B, Tomas 15 Dec): the canon front legs (bp_leg_side.front: one pelvis, two hip
# joints under the clothes, thigh and shin of fixed length, the stance sole planted, the swing ankle travelling), the
# phase from distance as the shipped walk (dlx_loop.don_walk), plus ctm_legs.front_depth: each foot on its own floor
# point in depth (the nearer foot lands lower on the screen). A shadow under each shoe.
WALKS_16B = {"guard": ((-0.15, 2.6), (1.3, 2.05), 0.45, 1.65),
             "guard_f": ((-0.15, 3.2), (1.3, 3.75), 0.55, 1.75),
             "father": ((-0.6, 2.9), (1.9, 2.9), 0.60, 2.60)}     # 16 Dec: straight at the lens, cut mid-walk
EXIT_16 = {"father"}                                             # these leave moving: ease in, no slowing
SHOT_16 = [70 / 30.0]                 # 16 Dec: the cut on f69, Father's foot down
TILT_DEG = [0.0]   # the ±1° torso turn (the review) staircased the jacket hem against the leg clip: off (15 Dec)
LEG_WHO = {"guard": "guard", "guard_f": "guard", "father": "father", "client": "client"}
STEP_K = 0.42                                                   # a step, in hip heights (the shipped walk)


ACTIVE_WALKS = [WALKS_16B]

# ---- 1.7 (J5): Father settles onto the portrait's mark: one step forward brings the back foot level, then the hold
SETTLE_17 = {"father": ((3.47, 5.2), (3.35, 5.2), 0.08, 0.50),
             "client": ((3.47, 5.2), (3.35, 5.2), 0.08, 0.50)}   # 2.5: the same step onto the same mark     # body start, end (the mark PM), t0, t1
FATHER_BLINK_17 = (1.15, 1.26)
WEIGHT_17 = 0.02                                                   # m toward the standing foot (16 Dec review)
SETTLE_SIDE = -1.0                                                  # 16 Dec: the front foot matches 1.6's last frame


def settle_state(who, t, cam):
    """One step onto a mark (the `toward` row): the front foot already where it stops, the back one swings up level
    with it; the body goes from between the feet to over them, eased into the stop."""
    import ctm_legs  # noqa: F401
    import bld_staging as ST
    import bp_leg_side as BL
    (sx, sy), (ex, ey), t0, t1 = SETTLE_17[who]
    spec = BL.COSTUME[LEG_WHO[who]]
    u = max(0.0, min(1.0, (t - t0) / (t1 - t0)))
    e = 1 - (1 - u) ** 2
    side = (BL._gap(spec["hip"]) + spec["splay"]) / ST.PX_PER_M1
    rx, ry = cam.rx, cam.ry
    off = lambda p, sg: (p[0] + sg * side * rx, p[1] + sg * side * ry)
    back = (ex + 2 * (sx - ex), ey + 2 * (sy - ey))
    plant = off((ex, ey), SETTLE_SIDE)
    swing = off((back[0] + (ex - back[0]) * e, back[1] + (ey - back[1]) * e), -SETTLE_SIDE)
    w8 = SETTLE_SIDE * WEIGHT_17 * math.sin(math.pi * e) if 0.0 < u < 1.0 else 0.0   # over the standing foot while the other swings
    body = (sx + (ex - sx) * e + w8 * rx, sy + (ey - sy) * e + w8 * ry)
    frac = min(0.999, e)
    pose = BL.POSES[min(3, int(frac * 4))] if 0.0 < u < 1.0 else "contact"
    return dict(body=body, plant=plant, swing=swing, pose=pose, frac=frac, moving=0.0 < u < 1.0,
                mirror=SETTLE_SIDE < 0)


def walk_state(who, t, cam):
    import bld_staging as ST
    import ctm_legs  # noqa: F401  (the guard's and Father's costumes)
    import bp_leg_side as BL
    (sx, sy), (ex, ey), t0, t1 = WALKS_16B[who]
    L = math.hypot(ex - sx, ey - sy)
    u = max(0.0, min(1.0, (t - t0) / (t1 - t0)))
    if who in EXIT_16 and ACTIVE_WALKS[0] is WALKS_16B:
        a = 0.2                                                      # speeds up out of the lift, then even
        trav = L * ((u * u / (2 * a)) if u < a else (u - a / 2)) / (1 - a / 2)
    else:
        trav = L * (1 - (1 - u) ** 2) if u < 1 else L              # slows into the stop
    spec = BL.COSTUME[LEG_WHO[who]]
    step0 = STEP_K * spec["hip"] / ST.PX_PER_M1
    step = L / max(1, round(L / step0))                              # a whole number of steps: the stop lands on one
    P = lambda d: (sx + (ex - sx) * d / L, sy + (ey - sy) * d / L)
    at = lambda j: max(0.0, min(L, (j + 0.5) * step))
    n = int(trav / step)
    frac = min(0.999, (trav - n * step) / step)
    pose = BL.POSES[min(3, int(frac * 4))] if 0.0 < u < 1.0 else "contact"
    side = (BL._gap(spec["hip"]) + spec["splay"]) / ST.PX_PER_M1     # each foot under its own hip
    st = 1.0 if n % 2 == 0 else -1.0                                  # the stance foot changes every step
    rx, ry = cam.rx, cam.ry
    off = lambda p, sg: (p[0] + sg * side * rx, p[1] + sg * side * ry)
    plant = off(P(at(n)), st)
    swing = off(P(at(n - 1) + frac * (at(n + 1) - at(n - 1))), -st)
    body = P(trav)
    return dict(body=body, plant=plant, swing=swing, pose=pose, frac=frac, moving=0.0 < u < 1.0, mirror=st < 0)


def walk_stand_patch2(cam):
    import bld_staging as ST
    import bld_rooms as R
    import kit
    import ctm_legs
    import bp_leg_side as BL
    import bp_scenes as bsc
    orig = ST.stand

    def scr(p):
        v = cam.depth((p[0], p[1], 0.0))
        X, Y = cam.scr((p[0], p[1], 0.0))
        return X, Y, getattr(cam, "f", R.F) / v / ST.PX_PER_M1

    def stand(c, cam_, who, x, y, clip=None, look=None, duck=1.0):
        if who not in WALK_NOW:
            return orig(c, cam_, who, x, y, clip=clip, look=look, duck=duck)
        w = WALK_NOW[who]
        lw = LEG_WHO[who]
        spec = BL.COSTUME[lw]
        BX, BY, bs = scr(w["body"])
        PX, PY, _ = scr(w["plant"])
        SX, SY, _ = scr(w["swing"])
        pose = w["pose"]
        ends = [(-1.0, 0.0)]
        fwd = 1 if (scr(ACTIVE_WALKS[0][who][1])[0] - scr(ACTIVE_WALKS[0][who][0])[0]) >= 0 else -1

        def body(bk, bx, bfeet, bs_):
            f = (lambda: ST.DRAW[who](bk, bx, bfeet, bs_)) if look is None else \
                (lambda: ST.DRAW[who](bk, bx, bfeet, bs_, look=look))
            if ST.CANON_PEOPLE[0]:
                ST._canon_draw(f)
            else:
                f()
        c.save()
        if clip is not None:
            sp = R._clip(cam_, clip)
            c.new_path(); R._path(c, sp); c.clip()
        for (fx, fy, lifted) in ((PX, PY, False), (SX, SY, w["moving"] and pose in ("pass", "up"))):
            k_ = 0.6 if lifted else 1.0                               # a shadow under each shoe; smaller and lighter
            c.save(); c.translate(fx, fy + 1); c.scale(spec["thick"] * 0.75 * bs * k_, 5 * bs * k_)   # under a lifted one
            c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(0.05, 0.06, 0.10, 0.14 if lifted else 0.28); c.fill()
        if not w["moving"]:          # standing: the same drawing at the step's start (no pop at the stop)
            ctm_legs.front_walk(kit.Ctx(c, 0), PX - (-1.0 if w["mirror"] else 1.0) * ctm_legs.stance_blend(lw, 0.0, fwd) * bs,
                                BY, bs, lw, 0.0, body, root=BX, forward=fwd, swing=SX, swing_lift=0.0,
                                dy=(PY - BY, SY - BY), mirror=w["mirror"], knee_cap=9.0)
            c.restore()
            return bs
        m = -1.0 if w["mirror"] else 1.0
        origin = PX - m * ctm_legs.stance_blend(lw, w["frac"], fwd) * bs
        lift = 0.5 * spec["hip"] * 0.12 * math.sin(math.pi * w["frac"])            # one smooth low arc a step
        tilt = TILT_DEG[0] * (1.0 if w["mirror"] else -1.0) * math.sin(math.pi * w["frac"])   # toward the stance side
        ctm_legs.front_walk(kit.Ctx(c, 0), origin, BY, bs, lw, w["frac"], body, root=BX, forward=fwd,
                            swing=SX, swing_lift=lift, dy=(PY - BY, SY - BY), mirror=w["mirror"],
                            knee_cap=9.0, tilt=tilt)
        c.restore()
        return bs
    ST.stand = stand
    return orig


def walk16b(out="ctm_motion_1_6_out_v2"):
    import copy
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    import bld_staging as ST
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src = copy.deepcopy(CS.shot_src("1.6")); src["doors_hide"] = True
    cam = B.CAMS3[src["cam"]][1]
    orig = walk_stand_patch2(cam)
    fdir = "/tmp/ctm_motion_1_6b"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(SHOT_16[0] * FPS))
    slide, last = 0.0, {}
    try:
        only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x]
        for f in range(n):
            if only and f not in only:
                continue
            t = f / FPS
            s2 = copy.deepcopy(src)
            s2["open"] = keys_at(t, DOORS_16)
            WALK_NOW.clear()
            who = []
            for p in s2["who"]:
                p = list(p)
                if p[0] in WALKS_16B:
                    st_ = walk_state(p[0], t, cam)
                    WALK_NOW[p[0]] = st_
                    p[1] = st_["body"]
                    k_ = (p[0], round(st_["plant"][0], 4), round(st_["plant"][1], 4))
                    last.setdefault(p[0], k_)
                who.append(tuple(p))
            s2["who"] = who
            T.v5_people(True)
            try:
                surf = R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]])
            finally:
                T.v5_people(False)
            surf.write_to_png(os.path.join(fdir, "f%04d.png" % f))
    finally:
        ST.stand = orig
        WALK_NOW.clear()
    if os.environ.get("CTM_FRAMES"):
        return None
    return encode(fdir, n, out)


def mark17():
    import copy
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    import bld_staging as ST
    import dh_cast
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src = copy.deepcopy(CS.shot_src("1.7"))
    cam = B.CAMS3[src["cam"]][1]
    ACTIVE_WALKS[0] = SETTLE_17
    orig = walk_stand_patch2(cam)
    fdir = "/tmp/ctm_motion_1_7"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(2.0 * FPS))
    only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x]
    try:
        for f in range(n):
            if only and f not in only:
                continue
            t = f / FPS
            s2 = copy.deepcopy(src)
            WALK_NOW.clear()
            who = []
            for p in s2["who"]:
                p = list(p)
                if p[0] in SETTLE_17:
                    st_ = settle_state(p[0], t, cam)
                    WALK_NOW[p[0]] = st_
                    p[1] = st_["body"]
                who.append(tuple(p))
            s2["who"] = who
            dh_cast.BLINK[0] = FATHER_BLINK_17[0] <= t < FATHER_BLINK_17[1]
            ST.PERSON_SHADOW_K[0] = R.CONTACT_K[0] = CS.SOFT_SHADOW.get("1.7", 1.0)
            T.v5_people(True)
            try:
                surf = R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]])
            finally:
                T.v5_people(False)
                dh_cast.BLINK[0] = False
                ST.PERSON_SHADOW_K[0] = R.CONTACT_K[0] = 1.0
            surf.write_to_png(os.path.join(fdir, "f%04d.png" % f))
    finally:
        ST.stand = orig
        WALK_NOW.clear()
        ACTIVE_WALKS[0] = WALKS_16B
    if only:
        return None
    return encode(fdir, n, "ctm_motion_1_7_mark")


# ---- J6 (3.1a-3.1b): the forehead opens the glass door, the duck through it (Tomas "A": the door in code) ---------
DOOR_KEYS_31 = [(0.0, 0.0), (0.15, 0.0), (0.50, 62.0), (0.60, 66.0)]      # 3.1a: (t, degrees open)
LEAN_31 = [(0.0, 0.0), (0.15, 1.5), (0.50, 3.5), (0.60, 3.5)]             # 3.1a: his feet forward as he pushes (world)
GLASS_A = 0.42                                                            # the glass panel's own opacity (the frame 1.0)
STEP_31B = (0.05, 0.50)                                                   # 3.1b: one step over the threshold
RISE_31B = (0.50, 0.78)                                                   # 3.1b: up out of the duck, past the lintel
END_31B = (76.0, 424.0)                                                   # 3.1b: his mark just inside (F + 24)


def _w2s(p, cam):
    cx, cy, z = cam
    return 270 + (p[0] - cx) * z, 480 + (p[1] - cy) * z


def door_panel(cam, inside_draw):
    """the closed door alone (its frame, the glass, the print), cut from a render with nobody behind it; an alpha
    that keeps the frame solid and the glass see-through"""
    import numpy as np
    import bld_office as O
    import rv_board4_act1 as A
    A.SHOTS["3.1p"] = lambda: dict(O.s31a(), behind=[], draw=lambda k: (O.forehead_print(k), {})[1], unlit=None)
    A.CAMS["3.1p"] = "R'"
    im = A.still("3.1p")[0].convert("RGB")
    x0, y0 = _w2s((O.DOOR[0], O.DOOR[1]), cam); x1, y1 = _w2s((O.DOOR[0] + O.DOOR[2], O.DOOR[1] + O.DOOR[3]), cam)
    g0 = _w2s((O.GLASS_IN[0], O.GLASS_IN[1]), cam); g1 = _w2s((O.GLASS_IN[0] + O.GLASS_IN[2], O.GLASS_IN[1] + O.GLASS_IN[3]), cam)
    box = tuple(int(round(v)) for v in (x0, y0, x1, y1))
    rgba = np.zeros((960, 540, 4), np.uint8)
    rgba[..., :3] = np.asarray(im)
    a = np.zeros((960, 540), np.float32)
    a[max(0, box[1]):box[3], max(0, box[0]):box[2]] = 1.0
    gy0, gy1 = int(round(g0[1])), int(round(g1[1])); gx0, gx1 = int(round(g0[0])), int(round(g1[0]))
    a[max(0, gy0):gy1, max(0, gx0):gx1] = GLASS_A
    street = np.median(np.asarray(im)[max(0, gy0) + 20:gy1 - 20, max(0, gx0) + 10:gx1 - 10].reshape(-1, 3), axis=0)
    rgba[..., 3] = (a * 255).astype(np.uint8)
    return rgba, box, tuple(int(v) for v in street)


def warp_panel(rgba, box, deg):
    """the door swung `deg` toward the lens about its left (hinge) edge: the free edge comes in and grows"""
    import numpy as np
    import cv2
    x0, y0, x1, y1 = box
    w = x1 - x0; h = y1 - y0
    th = math.radians(deg)
    xf = x0 + w * math.cos(th)
    grow = 0.30 * math.sin(th) * h                                         # nearer the lens: the free edge taller
    src = np.float32([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
    dst = np.float32([[x0, y0], [xf, y0 - grow * 0.45], [xf, y1 + grow * 0.55], [x0, y1]])
    M = cv2.getPerspectiveTransform(src, dst)
    return cv2.warpPerspective(rgba, M, (540, 960), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))


def door31(only=None):
    import numpy as np
    import bld_office as O
    import rv_board4_act1 as A
    import dh_cast as dc
    import bp_leg_side as BL
    import ctm_legs
    import kit
    cam = O.CAM_DOOR
    panel, box, street = door_panel(cam, None)
    fdir = "/tmp/ctm_motion_3_1"
    os.makedirs(fdir, exist_ok=True)
    col = tuple(v / 255.0 for v in street)

    def back_guard(k, x, f, duck, clip, legs=None):
        c = k.c
        c.save()
        if clip:
            c.rectangle(*clip); c.clip()
        if duck != 1.0:
            c.translate(x, f); c.scale(1, duck); c.translate(-x, -f)
        if legs is None:
            O.guard(k, x, f)
        else:
            legs(k)
        c.restore()

    def opening(k):                                     # the doorway open: the night street where the door was
        c = k.c
        c.set_source_rgb(*col); c.rectangle(*O.DOOR); c.fill()

    NIGHT_A = [0.45]

    def night(k):                                       # the street's dark over whoever is still outside
        c = k.c
        c.save(); c.rectangle(*O.DOOR_CLIP); c.clip()
        c.set_source_rgba(col[0] * 0.6, col[1] * 0.6, col[2] * 0.6, NIGHT_A[0]); c.rectangle(*O.DOOR); c.fill()
        c.restore()

    frames = []
    for sid, dur in (("3.1a", 0.6), ("3.1b", 0.9)):
        n = int(round(dur * FPS))
        for f in range(n):
            frames.append((sid, f, f / FPS))
    out_i = 0
    for sid, f, t in frames:
        if only is not None and out_i not in only:
            out_i += 1
            continue
        if sid == "3.1a":
            deg = keys_at(t, DOOR_KEYS_31)
            NIGHT_A[0] = 0.45
            fy = O.PRINT[1] + 179 + keys_at(t, LEAN_31)
            gx, duck, clip, legs = O.PRINT[0], O.DUCK_DOOR, O.DOOR_CLIP, None
        else:
            deg = DOOR_KEYS_31[-1][1]
            u = max(0.0, min(1.0, (t - STEP_31B[0]) / (STEP_31B[1] - STEP_31B[0])))
            e = 1 - (1 - u) ** 2
            y0 = O.PRINT[1] + 179 + LEAN_31[-1][1]
            gx = O.PRINT[0] + (END_31B[0] - O.PRINT[0]) * e
            fy = y0 + (END_31B[1] - y0) * e
            r = max(0.0, min(1.0, (t - RISE_31B[0]) / (RISE_31B[1] - RISE_31B[0])))
            r = r * r * (3 - 2 * r)
            duck = O.DUCK_DOOR + (1.0 - O.DUCK_DOOR) * r
            clip = O.DOOR_CLIP if fy < O.F else None
            NIGHT_A[0] = 0.45 * (1 - e)                  # he steps out of the street's dark as he comes in
            spec = BL.COSTUME["guard"]
            side = (BL._gap(spec["hip"]) + spec["splay"]) * O.GS
            plant = (END_31B[0] + side, END_31B[1])
            swing = (gx - side, y0 + (END_31B[1] - y0) * e)
            frac = min(0.999, e) if 0 < u < 1 else 0.0
            def legs(k, gx=gx, fy=fy, plant=plant, swing=swing, frac=frac, u=u):
                body = lambda bk, bx, bf, bs_: dc.guard(bk, bx, bf, bs_)
                origin = plant[0] - ctm_legs.stance_blend("guard", frac, 1) * O.GS
                ctm_legs.front_walk(k, origin, fy, O.GS, "guard", frac, body, root=gx, forward=1,
                                    swing=swing[0], swing_lift=(0.5 * spec["hip"] * 0.12 * math.sin(math.pi * frac) if 0 < u < 1 else 0.0),
                                    dy=(plant[1] - fy, swing[1] - fy), mirror=False, knee_cap=9.0)
        def compose(clip, gx=gx, fy=fy, duck=duck, legs=legs):
            behind = [opening, (lambda k, gx=gx, fy=fy, duck=duck, clip=clip, legs=legs: back_guard(k, gx, fy, duck, clip, legs)),
                      night]
            inside = lambda k: (O.guard(k, 196, O.MID, flip=True, seed=1610), {})[1]
            if sid == "3.1b" and clip is None:            # past the threshold: drawn with the room's people, in front
                behind = [opening]
                inside = (lambda k, gx=gx, fy=fy, duck=duck, legs=legs: (O.guard(k, 196, O.MID, flip=True, seed=1610),
                                                                          back_guard(k, gx, fy, duck, None, legs), {})[2])
            spec_fn = (lambda behind=behind, inside=inside: dict(O.s31a(), behind=behind, draw=inside, unlit=True))
            import rv_night_bp as RNB
            keep_dk = RNB._darken
            gx_, gy_, gw_, gh_ = RNB.GLASS_DOOR
            RNB._darken = lambda k_, r_, a_: None if (abs(r_[0] - (gx_ + 8)) < 1e-6 and abs(r_[1] - (gy_ + 8)) < 1e-6) else keep_dk(k_, r_, a_)
            try:
                im = O.unlit("3.1m", spec_fn)[0].convert("RGBA")
            finally:
                RNB._darken = keep_dk
            pw = warp_panel(panel, box, deg)
            base = np.asarray(im).copy()
            a = pw[..., 3:4].astype(np.float32) / 255.0
            base[..., :3] = (base[..., :3] * (1 - a) + pw[..., :3] * a).round().astype(np.uint8)
            if sid == "3.1b" and clip is None:            # in front of the door now: redraw him over the panel
                A.SHOTS["3.1f"] = lambda inside=inside: dict(O.s31a(), behind=[opening], draw=inside, unlit=None)
                A.CAMS["3.1f"] = "R'"
                front = np.asarray(O.unlit("3.1f", lambda inside=inside: dict(O.s31a(), behind=[opening], draw=inside, unlit=True))[0].convert("RGB"))
                A.SHOTS["3.1e"] = lambda: dict(O.s31a(), behind=[opening], draw=lambda k: (O.guard(k, 196, O.MID, flip=True, seed=1610), {})[1], unlit=None)
                A.CAMS["3.1e"] = "R'"
                empty = np.asarray(O.unlit("3.1e", lambda: dict(O.s31a(), behind=[opening], draw=lambda k: (O.guard(k, 196, O.MID, flip=True, seed=1610), {})[1], unlit=True))[0].convert("RGB"))
                him = np.abs(front.astype(np.int16) - empty.astype(np.int16)).sum(axis=2) > 6
                base[..., :3][him] = front[him]
            return base
        if sid == "3.1b" and t - STEP_31B[0] < 0.20:          # the threshold: from behind the door to in front, blended
            w_ = max(0.0, min(1.0, (t - STEP_31B[0]) / 0.20)); w_ = w_ * w_ * (3 - 2 * w_)
            NIGHT_A[0] = 0.45 * (1 - w_)
            b0 = compose(O.DOOR_CLIP).astype(np.float32); b1 = compose(None).astype(np.float32)
            base = (b0 * (1 - w_) + b1 * w_).round().astype(np.uint8)
        else:
            base = compose(clip)
        Image.fromarray(base[..., :3]).save(os.path.join(fdir, "f%04d.png" % out_i))
        out_i += 1
    if only is not None:
        return None
    return encode(fdir, out_i, "ctm_motion_3_1_door")



def j6_keys():
    """J6 v2 work frames for Gemini: the door in code at each key, the guard drawn where he stands (to be repainted),
    and the clean plate of each (the same frame without him)."""
    import numpy as np
    import bld_office as O
    import rv_board4_act1 as A
    import rv_night_bp as RNB
    cam = O.CAM_DOOR
    panel, box, street = door_panel(cam, None)
    col = tuple(v / 255.0 for v in street)
    KEYS = {"k1": (0.0, (O.PRINT[0], O.PRINT[1] + 179), O.DUCK_DOOR, True),
            "k2": (35.0, (O.PRINT[0] + 2, O.PRINT[1] + 181), O.DUCK_DOOR, True),
            "k3": (85.0, (78.0, 410.0), O.DUCK_DOOR, False),
            "k4": (85.0, END_31B, 1.0, False)}

    def opening(k):
        k.c.set_source_rgb(*col); k.c.rectangle(*O.DOOR); k.c.fill()

    def night(k):
        c = k.c
        c.save(); c.rectangle(*O.DOOR_CLIP); c.clip()
        c.set_source_rgba(col[0] * 0.6, col[1] * 0.6, col[2] * 0.6, 0.30); c.rectangle(*O.DOOR); c.fill()
        c.restore()

    def render(deg, guard_at):
        behind, extra = ([opening] if deg > 0 else []), []
        first = lambda k: O.guard(k, 196, O.MID, flip=True, seed=1610)
        if guard_at is None:
            draw = lambda k: (first(k), {})[1]
        else:
            (gx, fy), duck, outside = guard_at
            if outside:
                behind += [lambda k: O.guard(k, gx, fy, duck=duck, clip=O.DOOR_CLIP), night]
                draw = lambda k: (first(k), {})[1]
            else:
                draw = lambda k: (first(k), O.guard(k, gx, fy, duck=duck), {})[2]
        if deg == 0 and guard_at is not None and guard_at[2]:
            spec = lambda: dict(O.s31a(), unlit=True)                       # the board's own closed door
            return np.asarray(O.unlit("3.1k", spec)[0].convert("RGB"))
        spec = lambda: dict(O.s31a(), behind=behind, draw=draw, unlit=True)
        keep = RNB._darken
        gx_, gy_, gw_, gh_ = RNB.GLASS_DOOR
        if deg > 0:
            RNB._darken = lambda k_, r_, a_: None if (abs(r_[0] - (gx_ + 8)) < 1e-6 and abs(r_[1] - (gy_ + 8)) < 1e-6) else keep(k_, r_, a_)
        try:
            im = np.asarray(O.unlit("3.1k", spec)[0].convert("RGB")).copy()
        finally:
            RNB._darken = keep
        if deg > 0:
            pw = warp_panel(panel, box, deg)
            a = pw[..., 3:4].astype(np.float32) / 255.0
            im = (im * (1 - a) + pw[..., :3] * a).round().astype(np.uint8)
            if guard_at is not None and not guard_at[2]:                    # inside: he is in front of the door
                (gx, fy), duck, _ = guard_at
                spec_f = lambda: dict(O.s31a(), behind=[opening], draw=lambda k: (first(k), O.guard(k, gx, fy, duck=duck), {})[2], unlit=True)
                spec_e = lambda: dict(O.s31a(), behind=[opening], draw=lambda k: (first(k), {})[1], unlit=True)
                f_ = np.asarray(O.unlit("3.1kf", spec_f)[0].convert("RGB")); e_ = np.asarray(O.unlit("3.1ke", spec_e)[0].convert("RGB"))
                him = np.abs(f_.astype(np.int16) - e_.astype(np.int16)).sum(axis=2) > 6
                im[him] = f_[him]
        return im

    for name, (deg, at, duck, outside) in KEYS.items():
        Image.fromarray(render(deg, (at, duck, outside))).save(os.path.join(GEM, "j6_%s_work.png" % name))
        plate = render(deg, None) if deg > 0 else None
        if plate is None:                                                    # k1's plate: the closed door, nobody behind
            spec = lambda: dict(O.s31a(), behind=[], draw=lambda k: (O.guard(k, 196, O.MID, flip=True, seed=1610), O.forehead_print(k), {})[2], unlit=True)
            plate = np.asarray(O.unlit("3.1k", spec)[0].convert("RGB"))
        Image.fromarray(plate).save(os.path.join(GEM, "j6_%s_plate.png" % name))
        print("wrote", name)



J6_KEYS = [("k1", 0.00), ("k2", 0.30), ("k3", 0.60), ("k4", 1.10)]   # J6 v2: painted keys, held and cut
J6_MASK = (0, 60, 268, 728)                                         # the doorway and the guard in it, screen px
J6_KEYS_B = [("k1", 0.00), ("k3", 0.60), ("k4", 1.05)]              # option B (Tomas): three clean keys, cut


J6_KEYS_V5 = [("k1", 0.00), ("k2", 0.55), ("k3", 1.00), ("k4", 1.45)]   # ledger 129 (audit P0): the forehead on the
# glass held, then the key where the door moves and the print shows (K2, dropped in B), the bow, upright: 1.9 s


def door31v2(key_list=None, out="ctm_motion_3_1_door_v2", dur=1.5):
    import numpy as np
    import cv2
    keys = {}
    m = np.zeros((960, 540), np.float32)
    x0, y0, x1, y1 = J6_MASK
    m[y0:y1, x0:x1] = 1.0
    m = cv2.GaussianBlur(m, (0, 0), 4)[..., None]
    key_list = key_list or J6_KEYS
    right = np.zeros((960, 540), np.float32); right[:, 270:] = 1.0
    right = cv2.GaussianBlur(right, (0, 0), 1.5)[..., None]
    for k, _ in key_list:
        paint = np.asarray(Image.open(os.path.join(GEM, "j6_%s_gemini_src.png" % k)).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.float32)
        plate = np.asarray(Image.open(os.path.join(GEM, "j6_%s_plate.png" % k)).convert("RGB")).astype(np.float32)
        mk = plate * (1 - m) + paint * m
        keys[k] = (mk * (1 - right) + plate * right).round().astype(np.uint8)
    fdir = "/tmp/ctm_motion_3_1v2"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(dur * FPS))
    for f in range(n):
        t = f / FPS
        cur = [k for k, t0 in key_list if t0 <= t + 1e-9][-1]
        Image.fromarray(keys[cur]).save(os.path.join(fdir, "f%04d.png" % f))
    return encode(fdir, n, out)



def door31v3():
    import numpy as np
    import cv2
    plate = np.asarray(Image.open(os.path.join(GEM, "j6_k4_plate.png")).convert("RGB")).astype(np.float32)
    m = np.zeros((960, 540), np.float32); m[:, 270:] = 1.0
    m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]
    ib = []
    for i in range(1, 17):
        g = np.asarray(Image.open(os.path.join(GEM, "j6_inbetween", "door_inbetween_%02d.png" % i)).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.float32)
        ib.append((g * (1 - m) + plate * m).round().astype(np.uint8))
    fdir = "/tmp/ctm_motion_3_1v3"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(1.5 * FPS))
    for f in range(n):
        Image.fromarray(ib[min(15, f * 16 // n)]).save(os.path.join(fdir, "f%04d.png" % f))
    return encode(fdir, n, "ctm_motion_3_1_door_v3")



NOD_34B = {"back": (0.04, 0.20, 0.40), "front": (0.16, 0.32, 0.52)}      # (start, deepest, back up) s


def _nod_at(t, k):
    a, b, c = k
    if t <= a or t >= c:
        return 0.0
    u = (t - a) / (b - a) if t < b else (c - t) / (c - b)
    return u * u * (3 - 2 * u)


def nod34(only=None):
    import bld_office as O
    import bld_office_sil as SIL
    import rv_board4 as B
    import ctm_big_hands
    ctm_big_hands.install()
    O.LIFT_GLOWS[0] = True
    O.V3[0] = True; O.BLOCK_X[0] = 694; O.BACK_X[0] = (864, 858)
    fdir = "/tmp/ctm_motion_3_4b"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(0.8 * FPS))
    for f in range(n):
        if only and f not in only:
            continue
        t = f / FPS
        nb, nf = _nod_at(t, NOD_34B["back"]), _nod_at(t, NOD_34B["front"])

        def spec(nb=nb, nf=nf):
            base = O.s34b()
            def back(k):
                bx = O.BACK_X[0][1]
                B.contact(k, bx, O.BACK + 2, 46)
                SIL.guard_lean(k, bx, O.BACK + 2, True, -6, nod=nb)
            def draw(k):
                B.contact(k, O.BLOCK_X[0], O.FRONT + 4, 46)
                SIL.guard_lean(k, O.BLOCK_X[0], O.FRONT + 4, False, 0, seed=1600, nod=nf)
                return {}
            return dict(base, back=back, draw=draw)
        im = O.composite("3.4n", spec)[0]
        im.convert("RGB").save(os.path.join(fdir, "f%04d.png" % f))
    if only:
        return None
    return encode(fdir, n, "ctm_motion_3_4b_nod")



PIVOT_35 = (268.0, 518.0)            # Pam's shoulder in 3.5, at 540
RUB_35 = (3.5, 0.025, 0.5)           # degrees, stretch, seconds per rub


def wipe35():
    import numpy as np
    import cv2
    work = np.asarray(Image.open(os.path.join(GEM, "clean_3_5_work.png")).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.float32)
    plate = np.asarray(Image.open(os.path.join(GEM, "clean_3_5_gemini_src.png")).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.float32)
    piece = (np.asarray(Image.open(os.path.join(GEM, "clean_3_5_piece.png")).convert("L")) > 127).astype(np.float32)
    alpha = cv2.GaussianBlur(piece, (0, 0), 0.8)
    fdir = "/tmp/ctm_motion_3_5"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(1.5 * FPS))
    deg, st, per = RUB_35
    for f in range(n):
        t = f / FPS
        ramp = min(1.0, t / 0.15) * min(1.0, (1.5 - t) / 0.15)        # in and out of the rub softly
        a = deg * math.sin(2 * math.pi * t / per) * ramp
        s = 1.0 + st * math.cos(2 * math.pi * t / per) * ramp - st * ramp * 0.0
        M = cv2.getRotationMatrix2D(PIVOT_35, a, s)
        rp = cv2.warpAffine(work, M, (540, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        ra = cv2.warpAffine(alpha, M, (540, 960), flags=cv2.INTER_LINEAR)[..., None]
        out = (plate * (1 - ra) + rp * ra).round().astype(np.uint8)
        Image.fromarray(out).save(os.path.join(fdir, "f%04d.png" % f))
    return encode(fdir, n, "ctm_motion_3_5_wipe")



PIVOT_36 = (112.0, 280.0)            # Pam's shoulder in 3.6b, at 540
RUB_36 = (4.0, 0.03, 0.45, 0.9)      # degrees, stretch, seconds per rub, rubbing until (then held)


def wipe36():
    import numpy as np
    import cv2
    work = np.asarray(Image.open(os.path.join(GEM, "clean_3_6b_work.png")).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.float32)
    plate = np.asarray(Image.open(os.path.join(GEM, "clean_3_6b_gemini_src.png")).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.float32)
    piece = (np.asarray(Image.open(os.path.join(GEM, "clean_3_6b_piece.png")).convert("L")) > 127).astype(np.float32)
    prt = (np.asarray(Image.open(os.path.join(GEM, "clean_3_6b_print.png")).convert("L")) > 127).astype(np.float32)
    alpha = cv2.GaussianBlur(piece, (0, 0), 0.8)
    pa = cv2.GaussianBlur(prt, (0, 0), 1.0)[..., None]
    base = plate * (1 - pa) + work * pa                                  # the print stays where it is
    fdir = "/tmp/ctm_motion_3_6b"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(1.4 * FPS))
    deg, st, per, until = RUB_36
    for f in range(n):
        t = f / FPS
        tt = min(t, until)
        ramp = min(1.0, tt / 0.12) * min(1.0, max(0.0, until - tt) / 0.12)
        a = deg * math.sin(2 * math.pi * tt / per) * ramp
        s = 1.0 + st * math.cos(2 * math.pi * tt / per) * ramp
        M = cv2.getRotationMatrix2D(PIVOT_36, a, s)
        rp = cv2.warpAffine(work, M, (540, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        ra = cv2.warpAffine(alpha, M, (540, 960), flags=cv2.INTER_LINEAR)[..., None]
        out = (base * (1 - ra) + rp * ra).round().astype(np.uint8)
        Image.fromarray(out).save(os.path.join(fdir, "f%04d.png" % f))
    return encode(fdir, n, "ctm_motion_3_6b_wipe")



SNAP_21A = [("work", 0.0), ("E1", 0.75), ("E2", 0.90)]
HAND_21A = (345, 585, 455, 680)        # her hand and the compact, at 540
EYES_21A = (300, 525, 445, 600)        # her eyes


def snap21a():
    import numpy as np
    import cv2
    rd = lambda f: np.asarray(Image.open(os.path.join(GEM, f)).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.float32)
    work = rd("sofia_2_1a_snap_work.png")

    def mask(*boxes):
        m = np.zeros((960, 540), np.float32)
        for x0, y0, x1, y1 in boxes:
            m[y0:y1, x0:x1] = 1.0
        return cv2.GaussianBlur(m, (0, 0), 3)[..., None]
    keys = {"work": work.astype(np.uint8),
            "E1": (work * (1 - mask(HAND_21A)) + rd("sofia_2_1a_snap_E1.png") * mask(HAND_21A)).round().astype(np.uint8),
            "E2": (work * (1 - mask(HAND_21A, EYES_21A)) + rd("sofia_2_1a_snap_E2.png") * mask(HAND_21A, EYES_21A)).round().astype(np.uint8)}
    fdir = "/tmp/ctm_motion_2_1a"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(1.2 * FPS))
    for f in range(n):
        cur = [k for k, t0 in SNAP_21A if t0 <= f / FPS + 1e-9][-1]
        Image.fromarray(keys[cur]).save(os.path.join(fdir, "f%04d.png" % f))
    return encode(fdir, n, "ctm_motion_2_1a_snap")



JAM_24 = [(0.0, 0.0), (0.15, 0.0), (0.30, 1.0), (0.38, 0.85), (0.55, 0.0), (0.70, 0.0), (0.86, 1.0), (0.94, 0.8), (1.3, 0.7)]
JAM_DEG = 3.0                                                     # each leans into the other by this much at 1.0
SOFIA_K = [1.2]
CLIENT_K = [0.33]                                                  # opt-in: who shoves harder


def jam24(only=None):
    import copy
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    import bld_staging as ST
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src = copy.deepcopy(CS.shot_src("2.4"))
    cam = B.CAMS3[src["cam"]][1]
    orig = ST.stand
    LEAN = {}

    def stand(c, cam_, who, x, y, clip=None, look=None, duck=1.0):
        d = LEAN.get(who, 0.0)
        if not d:
            return orig(c, cam_, who, x, y, clip=clip, look=look, duck=duck)
        X, Y = cam_.scr((x, y, 0.0))
        c.save(); c.translate(X, Y); c.rotate(math.radians(d)); c.translate(-X, -Y)
        try:
            return orig(c, cam_, who, x, y, clip=clip, look=look, duck=duck)
        finally:
            c.restore()
    ST.stand = stand
    fdir = "/tmp/ctm_motion_2_4"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(1.3 * FPS))
    try:
        for f in range(n):
            if only and f not in only:
                continue
            u = keys_at(f / FPS, JAM_24)
            LEAN["sofia"] = JAM_DEG * SOFIA_K[0] * u                  # her top toward him (screen right)
            LEAN["client"] = -JAM_DEG * CLIENT_K[0] * u                # his toward her (screen left)
            T.v5_people(True)
            try:
                surf = R.render(B.shot3_fn(copy.deepcopy(src)), B.MOOD[B.CAMS3[src["cam"]][0]])
            finally:
                T.v5_people(False)
            surf.write_to_png(os.path.join(fdir, "f%04d.png" % f))
    finally:
        ST.stand = orig
    if only:
        return None
    return encode(fdir, n, "ctm_motion_2_4_jam")



# J11 v2 (Tomas: the lean "very childish" -> A, acting): Gemini keys on jam_2_4_work.png (figures crop at 3x), held and cut
JAM_CROP = (110, 330, 470, 790)                       # in the 540 frame; the work frame is this at 3x (1080x1380)
JAM_MASKS = {"client_face": (590, 210, 830, 450), "sofia_face": (200, 520, 360, 660), "sofia_arm": (320, 690, 480, 1030)}
JAM_KEYS = [("k1", 0.0), ("k2", 0.55)]                 # stiff smiles | her elbow (grill 16 Dec: K3, his look down, moved into 2.4b)
JAM_LAYERS = {"k1": [("smile", "client_face"), ("smile", "sofia_face")],
              "k2": [("smile", "client_face"), ("elbow", "sofia_face"), ("elbow", "sofia_arm")],
              "k3": [("look", "client_face"), ("elbow", "sofia_face"), ("elbow", "sofia_arm")]}


def jam_key(name, base):
    import numpy as np, cv2
    from PIL import Image
    g = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    work = np.asarray(Image.open(os.path.join(g, "jam_2_4_work.png")).convert("RGB")).astype(np.float32)
    out = work.copy()
    for src, m in JAM_LAYERS[name]:
        a = np.asarray(Image.open(os.path.join(g, "jam_2_4_g_%s.png" % src)).convert("RGB")).astype(np.float32)
        x0, y0, x1, y1 = JAM_MASKS[m]
        mk = np.zeros(work.shape[:2], np.float32); mk[y0:y1, x0:x1] = 1.0
        mk = cv2.GaussianBlur(mk, (0, 0), 6)[..., None]
        out = out * (1 - mk) + a * mk
    x0, y0, x1, y1 = JAM_CROP
    small = cv2.resize(out, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    fr = np.asarray(Image.open(base).convert("RGB")).copy()
    fr[y0:y1, x0:x1] = np.clip(small, 0, 255).astype(np.uint8)
    return Image.fromarray(fr)


def jam24b():
    base = "/tmp/ctm_motion_2_4/f0000.png"              # the board frame drawn by jam24 at rest
    fdir = "/tmp/ctm_motion_2_4b"
    os.makedirs(fdir, exist_ok=True)
    keys = {k: jam_key(k, base) for k, _ in JAM_KEYS}
    n = int(round(1.3 * FPS))
    for f in range(n):
        k = [k for k, t0 in JAM_KEYS if f / FPS >= t0][-1]
        keys[k].save(os.path.join(fdir, "f%04d.png" % f))
    for k in keys:
        keys[k].save(os.path.join(fdir, "key_%s.png" % k))
    return encode(fdir, n, "ctm_motion_2_4_jam_v2")


# J12 (2.5): the Client's head alone tilts on its neck (grill 16 Dec: code, ~6 deg, 0.4 s, held), the face unchanged
TILT_25 = (0.75, 1.15, -6.0)                           # (16 Dec: after the step onto the mark, ledger 119; was 0.55-0.95)                           # start s, end s, degrees (negative: toward screen left)


def head25(only=None, deg=None):
    import copy
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    import client_ob as CO
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src = copy.deepcopy(CS.shot_src("2.5"))
    # the head's roll rides on the face's own tilt (client_ob is patched by text elsewhere: client_of; not edited)
    base_tilt = {k_: v_["tilt"] for k_, v_ in CO.FACES.items()}
    a, b, d = TILT_25 if deg is None else (TILT_25[0], TILT_25[1], deg)
    fdir = "/tmp/ctm_motion_2_5"
    import shutil, json
    if not only:
        shutil.rmtree(fdir, ignore_errors=True)
    os.makedirs(fdir, exist_ok=True)
    n = int(round({s["shot"]: s for s in json.load(open(os.path.join(HERE, "ctm_timing.json")))["shots"]}["2.5"]["len"] * FPS))
    try:
        for f in range(n):
            if only and f not in only:
                continue
            u = min(1.0, max(0.0, (f / FPS - a) / (b - a)))
            u = u * u * (3 - 2 * u)
            for k_, v_ in CO.FACES.items():
                v_["tilt"] = base_tilt[k_] + math.radians(d) * u
            T.v5_people(True)
            try:
                surf = R.render(B.shot3_fn(copy.deepcopy(src)), B.MOOD[B.CAMS3[src["cam"]][0]])
            finally:
                T.v5_people(False)
            surf.write_to_png(os.path.join(fdir, "f%04d.png" % f))
    finally:
        for k_, v_ in CO.FACES.items():
            v_["tilt"] = base_tilt[k_]
    if only:
        return None
    return encode(fdir, n, "ctm_motion_2_5_tilt")


# J13 (2.3b): the fingers meet on 6 (grill 16 Dec: code, J3's way). Pieces = the approved paint where it differs from
# the Gemini clean plate (her forearm and hand, his hand and sleeve); under them the plate.
PRESS_23B = dict(her_box=(300, 460, 412, 650), his_box=(405, 455, 540, 600),
                 her_elbow=(345, 640), her_tip=(405, 475), her_back=22.0,
                 his_dir=(0.81, 0.58), his_back=40.0)
PRESS_23B_KEYS = [(0.0, 1.0), (0.30, 0.0), (1.00, 0.0), (1.07, 1.0), (1.5, 1.0)]   # 1: pulled back; 0.7 s held


def press23b():
    import numpy as np, cv2
    from PIL import Image
    P = PRESS_23B
    def load(n):
        return np.asarray(Image.open(os.path.join(GEM, n)).convert("RGB").resize((540, 960), Image.LANCZOS)).astype(np.float32)
    app, plate = load("jewel_2_3b_final.png"), load("press_2_3b_clean_gemini.jpg")
    diff = (np.abs(app - plate).sum(2) > 70).astype(np.uint8)
    def piece(box):
        m = np.zeros_like(diff); x0, y0, x1, y1 = box; m[y0:y1, x0:x1] = diff[y0:y1, x0:x1]
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
        n, l, st, _ = cv2.connectedComponentsWithStats(m)
        big = 1 + int(np.argmax(st[1:, 4]))
        m = (l == big).astype(np.uint8)
        # no hole filling: a filled outline carried the panel's buttons between the fingers along (ghost buttons)
        same = (np.abs(app - plate).sum(2) < 40)
        r, g, b = app[..., 0], app[..., 1], app[..., 2]
        gold = (r > 170) & (g > 140) & (b < 140) & (r - b > 60)            # the lit 6 and its glow stay on the panel
        yy_, xx_ = np.mgrid[0:960, 0:540]
        gold &= ((xx_ - 410) ** 2 + (yy_ - 470) ** 2) < 15 ** 2
        m = (cv2.dilate(m, np.ones((3, 3), np.uint8)) > 0) & ~same & ~gold
        return m.astype(np.float32)
    her, his = piece(P["her_box"]), piece(P["his_box"])
    # the plate goes in 9 px wide around the pieces (J3's lesson: a tight cut leaves the outline behind as a ghost)
    both = cv2.dilate(np.clip(her + his, 0, 1).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32)
    both[(np.abs(app - plate).sum(2) < 40)] = 0.0
    static = app * (1 - both[..., None]) + plate * both[..., None]
    yy, xx = np.mgrid[0:960, 0:540].astype(np.float32)
    ex, ey = P["her_elbow"]; tx, ty = P["her_tip"]
    ax, ay = tx - ex, ty - ey
    w = np.clip(((xx - ex) * ax + (yy - ey) * ay) / (ax * ax + ay * ay), 0, 1); w = w * w * (3 - 2 * w)
    L = math.hypot(ax, ay); bx, by = -ax / L, -ay / L                       # back: from the tip toward the elbow

    def frame(u):
        out = static.copy()
        mx = xx - bx * P["her_back"] * u * w; my = yy - by * P["her_back"] * u * w
        hp = cv2.remap(app, mx, my, cv2.INTER_LINEAR); hm = cv2.remap(her, mx, my, cv2.INTER_LINEAR)[..., None]
        out = out * (1 - hm) + hp * hm
        dx, dy = P["his_dir"][0] * P["his_back"] * u, P["his_dir"][1] * P["his_back"] * u
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        gp = cv2.warpAffine(app, M, (540, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        gm = cv2.warpAffine(his, M, (540, 960), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[..., None]
        out = out * (1 - gm) + gp * gm
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    fdir = "/tmp/ctm_motion_2_3b"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(1.5 * FPS))
    for f in range(n):
        frame(keys_at(f / FPS, PRESS_23B_KEYS)).save(os.path.join(fdir, "f%04d.png" % f))
    return encode(fdir, n, "ctm_motion_2_3b_press")


# J14 (2.2): the doors open in code, then two Gemini keys held and cut (both half a step in; eyes on each other)
STEP22_CROP = (120, 340, 470, 770)                 # the work frame is this at 3x (1050x1290)
STEP22_MASKS = {"her_leg": (240, 1050, 430, 1262), "his_legs": (540, 800, 760, 1262), "his_boot": (470, 1040, 560, 1262),
                "her_eyes": (178, 500, 318, 560), "his_eyes": (622, 210, 782, 290)}
STEP22_KEYS = [("doors", 0.0), ("k1", 0.40), ("k2", 0.80)]
STEP22_LAYERS = {"k1": [("step", "her_leg"), ("step", "his_legs"), ("step", "his_boot")],
                 "k2": [("step", "her_leg"), ("step", "his_legs"), ("step", "his_boot"), ("eyes", "her_eyes"), ("eyes", "his_eyes")]}
STEP22_OPEN = (0.0, 0.40)
STEP22_SRC = {"his_legs": "step", "his_boot": "step", "her_leg": "step", "her_eyes": "eyes", "his_eyes": "eyes"}
STEP22_STAGGER = [("his_legs", 0.40), ("his_boot", 0.40), ("her_leg", 0.53),   # he goes first, she 4 frames later
                  ("her_eyes", 0.83), ("his_eyes", 0.97)]                        # she looks first, he answers                          # the doors: closed -> open over these seconds


def _step22_key(name, base):
    import numpy as np, cv2
    g = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    work = np.asarray(Image.open(os.path.join(g, "step_2_2_work.png")).convert("RGB")).astype(np.float32)
    out = work.copy()
    for src, m in STEP22_LAYERS[name]:
        a = np.asarray(Image.open(os.path.join(g, "step_2_2_g_%s.png" % src)).convert("RGB")).astype(np.float32)
        x0, y0, x1, y1 = STEP22_MASKS[m]
        mk = np.zeros(work.shape[:2], np.float32); mk[y0:y1, x0:x1] = 1.0
        mk = cv2.GaussianBlur(mk, (0, 0), 5)[..., None]
        out = out * (1 - mk) + a * mk
    x0, y0, x1, y1 = STEP22_CROP
    small = cv2.resize(out, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    fr = np.asarray(Image.open(base).convert("RGB")).copy()
    fr[y0:y1, x0:x1] = np.clip(small, 0, 255).astype(np.uint8)
    return Image.fromarray(fr)


def step22():
    import copy
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src = CS.shot_src("2.2")
    fdir = "/tmp/ctm_motion_2_2"
    import shutil, json
    shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir, exist_ok=True)
    n = int(round({s["shot"]: s for s in json.load(open(os.path.join(HERE, "ctm_timing.json")))["shots"]}["2.2"]["len"] * FPS))
    def render(op, out):
        s2 = copy.deepcopy(src); s2["open"] = op
        T.v5_people(True)
        try:
            R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]]).write_to_png(out)
        finally:
            T.v5_people(False)
    base = os.path.join(fdir, "base_open.png"); render(1.0, base)
    # (Tomas 16 Dec: "a mirror is unnatural" -> "let one lag a little after the other") each layer on its own time
    lay = {}
    a, b = STEP22_OPEN
    for f in range(n):
        t_ = f / FPS
        out = os.path.join(fdir, "f%04d.png" % f)
        if t_ < STEP22_STAGGER[0][1]:
            render(ease(min(1.0, max(0.0, (t_ - a) / (b - a)))), out)
            continue
        on = tuple(m for m, t0 in STEP22_STAGGER if t_ >= t0)
        if on not in lay:
            STEP22_LAYERS["_now"] = [(STEP22_SRC[m], m) for m in on]
            lay[on] = _step22_key("_now", base)
        lay[on].save(out)
    keys = {"k1": lay[tuple(m for m, _ in STEP22_STAGGER[:3])], "k2": lay[tuple(m for m, _ in STEP22_STAGGER)]}
    for k in keys:
        keys[k].save(os.path.join(fdir, "key_%s.png" % k))
    return encode(fdir, n, "ctm_motion_2_2_step")


def _paste_keys(work, crop, layers, masks, base, feather=6, only_masks=False):
    """a key: the work frame with each (paint, mask) laid in feathered, shrunk back into base's crop"""
    import numpy as np, cv2
    g = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    w = np.asarray(Image.open(os.path.join(g, work)).convert("RGB")).astype(np.float32)
    out = w.copy(); tot = np.zeros(w.shape[:2] + (1,), np.float32)
    for src, m in layers:
        a = np.asarray(Image.open(os.path.join(g, src)).convert("RGB").resize(w.shape[1::-1], Image.LANCZOS)).astype(np.float32)
        x0, y0, x1, y1 = masks[m]
        mk = np.zeros(w.shape[:2], np.float32); mk[y0:y1, x0:x1] = 1.0
        mk = cv2.GaussianBlur(mk, (0, 0), feather)[..., None]
        out = out * (1 - mk) + a * mk; tot = np.maximum(tot, mk)
    fr = np.asarray(Image.open(base).convert("RGB").resize((540, 960), Image.LANCZOS)).copy()
    x0, y0, x1, y1 = crop
    small = cv2.resize(out, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    if only_masks:                                  # v30: only the painted parts over base (base on another set)
        m_ = cv2.resize(tot, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)[..., None]
        small = fr[y0:y1, x0:x1].astype(np.float32) * (1 - m_) + small * m_
    fr[y0:y1, x0:x1] = np.clip(small, 0, 255).astype(np.uint8)
    return Image.fromarray(fr)


def _hold_cut(name, keys, dur):
    fdir = "/tmp/ctm_motion_" + name
    os.makedirs(fdir, exist_ok=True)
    n = int(round(dur * FPS))
    for f in range(n):
        img = [im for im, t0 in keys if f / FPS >= t0][-1]
        img.save(os.path.join(fdir, "f%04d.png" % f))
    for i, (im, _) in enumerate(keys):
        im.save(os.path.join(fdir, "key_%d.png" % i))
    return encode(fdir, n, "ctm_motion_" + name)


# J11b (2.4b): E1 on "After you." (his look down, her elbow, her stiff smile); E2 on "I know." (her eyes up to him)
JAM_B_CROP = (30, 280, 540, 940)                   # the work frame is this at 2x (1020x1320)
JAM_B_MASKS = {"his_face": (575, 160, 790, 300), "her_face": (160, 485, 325, 630), "her_arm": (275, 675, 455, 1030)}
JAM_B_E2 = ["jam_2_4b_E2b.png"]                    # the picked "I know." paint (Tomas sent it again, 16 Dec; E2a spare)


def jam24c(base="/tmp/ctm_scenes/2.4b_plain.png", name="2_4b_lines", only=False):
    e1 = [("jam_2_4b_E1.png", "his_face"), ("jam_2_4b_E1.png", "her_face"), ("jam_2_4b_E1.png", "her_arm")]
    e2 = [("jam_2_4b_E1.png", "his_face"), ("jam_2_4b_E1.png", "her_arm"), (JAM_B_E2[0], "her_face")]
    k1 = _paste_keys("jam_2_4b_work.png", JAM_B_CROP, e1, JAM_B_MASKS, base, only_masks=only)
    k2 = _paste_keys("jam_2_4b_work.png", JAM_B_CROP, e2, JAM_B_MASKS, base, only_masks=only)
    return _hold_cut(name, [(k1, 0.0), (k2, 1.0)], 1.5)


# J13 (2.3b) as keys (Tomas "A"): the approved frame held, cut to both hands pulled back
PRESS_B_MASKS = {"hands": (500, 870, 1080, 1570), "hair": (280, 650, 1080, 1600)}
DISP_23B = [(115, 238, 343, 288), 1]               # the display box (the paint's = the coded one) and its floor
PRESS_B_HAIR = ["press_2_3b_hair_a.png"]            # the third key (b spare: off by 10-23 levels)
PRESS_B_PAINT = ["press_2_3b_back_a.png"]           # (b spare: her hand flinched up)


def press23c():
    base = os.path.join(GEM, "jewel_2_3b_final.png")
    k0 = Image.open(base).convert("RGB").resize((540, 960), Image.LANCZOS)
    k1 = _paste_keys("press_2_3b_work_v2.png", (0, 0, 540, 960), [(PRESS_B_PAINT[0], "hands")], PRESS_B_MASKS, base,
                     feather=10)
    if DISP_23B[0]:                                  # (ledger 110) with 2.3a cut they have not ridden yet: the display on 1
        import copy
        import rv_board4_act1  # noqa: F401
        import ctm_scenes as CS
        import bld_blocking as B
        import bld_rooms as R
        import bld_talk as T
        s = copy.deepcopy(CS.shot_src("2.3b")); s.pop("patch", None); s.pop("patch_v4", None)
        s["lit_floor"] = s["lit"] = DISP_23B[1]
        T.v5_people(True)
        try:
            R.render(B.shot3_fn(s), B.MOOD[B.CAMS3[s["cam"]][0]]).write_to_png("/tmp/_disp23b.png")
        finally:
            T.v5_people(False)
        box = DISP_23B[0]
        disp = Image.open("/tmp/_disp23b.png").convert("RGB").crop(box)
        for im in (k0, k1):
            im.paste(disp, box[:2])
        _k2_disp = disp
    if not PRESS_B_HAIR[0]:
        return _hold_cut("2_3b_back", [(k0, 0.0), (k1, 1.0)], 1.5)
    # (16 Dec, Tomas "prailginam vienu kadru" -> A) she smooths her ponytail while he presses 6
    k2 = _paste_keys("press_2_3b_work_v2.png", (0, 0, 540, 960), [(PRESS_B_PAINT[0], "hands"), (PRESS_B_HAIR[0], "hair")],
                     PRESS_B_MASKS, base, feather=10)
    if DISP_23B[0]:
        k2.paste(_k2_disp, DISP_23B[0][:2])
    return _hold_cut("2_3b_back", [(k0, 0.0), (k1, 1.0), (k2, 1.5)], 2.1)


# 2.5 (ledger 112): the Client takes Father's step onto the mark (1.7's settle), then the head tilt
TILT_25B = (0.75, 1.15, -6.0)


def mark25():
    import copy
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    import bld_staging as ST
    import client_ob as CO
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src = copy.deepcopy(CS.shot_src("2.5"))
    cam = B.CAMS3[src["cam"]][1]
    walks = {"client": SETTLE_17["client"]}
    ACTIVE_WALKS[0] = walks
    orig = walk_stand_patch2(cam)
    base_tilt = {k_: v_["tilt"] for k_, v_ in CO.FACES.items()}
    fdir = "/tmp/ctm_motion_2_5b"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(src.get("t", 2.0) * FPS))
    only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x]
    try:
        for f in range(n):
            if only and f not in only:
                continue
            t = f / FPS
            s2 = copy.deepcopy(src)
            WALK_NOW.clear()
            who = []
            for p in s2["who"]:
                p = list(p)
                if p[0] in walks:
                    st_ = settle_state(p[0], t, cam)
                    WALK_NOW[p[0]] = st_
                    p[1] = st_["body"]
                who.append(tuple(p))
            s2["who"] = who
            a, b, d = TILT_25B
            u = min(1.0, max(0.0, (t - a) / (b - a))); u = u * u * (3 - 2 * u)
            for k_, v_ in CO.FACES.items():
                v_["tilt"] = base_tilt[k_] + math.radians(d) * u
            T.v5_people(True)
            try:
                surf = R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]])
            finally:
                T.v5_people(False)
            surf.write_to_png(os.path.join(fdir, "f%04d.png" % f))
    finally:
        ST.stand = orig
        WALK_NOW.clear()
        ACTIVE_WALKS[0] = WALKS_16B
        for k_, v_ in CO.FACES.items():
            v_["tilt"] = base_tilt[k_]
    if only:
        return None
    return encode(fdir, n, "ctm_motion_2_5_mark")


# 2.5 (ledger 119): his last step onto the mark as one held key (Tomas's paint b: the planted boot on its board place,
# the other boot behind on its toe), cut to the board frame, then the head tilt (head25's frames)
MARK25_CROP = (100, 300, 440, 840)                     # the work frame is this at 3x (1020x1620)
MARK25_BOX = (505, 945, 810, 1425)                     # where the paint changed (his right leg as seen), at 3x
MARK25_KEY = (0.0, 0.40)


def mark25b():
    import numpy as np, cv2
    head25()
    fdir = "/tmp/ctm_motion_2_5"
    g = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    work = np.asarray(Image.open(os.path.join(g, "mark_2_5_work.png")).convert("RGB")).astype(np.float32)
    paint = np.asarray(Image.open(os.path.join(g, "mark_2_5_g_b.png")).convert("RGB")).astype(np.float32)
    x0, y0, x1, y1 = MARK25_BOX
    mk = np.zeros(work.shape[:2], np.float32); mk[y0:y1, x0:x1] = 1.0
    mk = cv2.GaussianBlur(mk, (0, 0), 6)[..., None]
    key = work * (1 - mk) + paint * mk
    cx0, cy0, cx1, cy1 = MARK25_CROP
    small = cv2.resize(key, (cx1 - cx0, cy1 - cy0), interpolation=cv2.INTER_AREA)
    msm = cv2.resize(mk[..., 0], (cx1 - cx0, cy1 - cy0), interpolation=cv2.INTER_AREA)[..., None]
    n = len([f for f in os.listdir(fdir) if f.startswith("f")])
    for f in range(n):
        if not (MARK25_KEY[0] <= f / FPS < MARK25_KEY[1]):
            continue
        fp = os.path.join(fdir, "f%04d.png" % f)
        fr = np.asarray(Image.open(fp).convert("RGB")).astype(np.float32)
        sub = fr[cy0:cy1, cx0:cx1]
        fr[cy0:cy1, cx0:cx1] = sub * (1 - msm) + small * msm
        Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(fp)
    return encode(fdir, n, "ctm_motion_2_5_mark")


# (ledger 123) the camera turns: the elbow insert 2.4c (from 2.4's K2 at the work frame's 3x, framing b: her face and
# his jacket in frame), 1.4b's Dutch angle and 2.5's push are laid on in the animatic (ctm_animatic v4)
ELBOW_B = (420, 800, 520)                              # centre x, centre y, width in the 3x work frame


def elbow_insert(key="k2"):
    import numpy as np, cv2
    g = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    work = np.asarray(Image.open(os.path.join(g, "jam_2_4_work.png")).convert("RGB")).astype(np.float32)
    o = work.copy()
    for src, m in JAM_LAYERS[key]:
        a = np.asarray(Image.open(os.path.join(g, "jam_2_4_g_%s.png" % src)).convert("RGB")).astype(np.float32)
        x0, y0, x1, y1 = JAM_MASKS[m]
        mk = np.zeros(work.shape[:2], np.float32); mk[y0:y1, x0:x1] = 1
        mk = cv2.GaussianBlur(mk, (0, 0), 6)[..., None]
        o = o * (1 - mk) + a * mk
    cx, cy, w = ELBOW_B
    h = int(w * 960 / 540)
    x0 = max(0, min(int(cx - w / 2), o.shape[1] - w)); y0 = max(0, min(int(cy - h / 2), o.shape[0] - h))
    return Image.fromarray(cv2.resize(o[y0:y0 + h, x0:x0 + w], (540, 960), interpolation=cv2.INTER_CUBIC).clip(0, 255).astype(np.uint8))


# 1.3 (ledger 126): Father steps toward the lift, last (Tomas "A"): one key held at the shot's end; only his stepping
# leg from the paint (Gemini moved his planted foot ~12 px too: that one stays ours)
STEP13 = dict(crop=(30, 360, 310, 820), masks={"leg": (448, 1240, 760, 1660)}, at=1.0)


def step13():
    import json
    base = "/tmp/ctm_scenes/1.3_plain.png"
    k0 = Image.open(base).convert("RGB").resize((540, 960), Image.LANCZOS)
    k1 = _paste_keys("step_1_3_work.png", STEP13["crop"], [("step_1_3_g.png", "leg")], STEP13["masks"], base, feather=5)
    ln = {s["shot"]: s for s in json.load(open(os.path.join(HERE, "ctm_timing.json")))["shots"]}["1.3"]["len"]
    return _hold_cut("1_3_step", [(k0, 0.0), (k1, STEP13["at"])], ln)


# 1.4b (ledger 127): Father's pocket watch (Tomas "A"): paints 1 (open) and 3 (lid shut) on the chest crop of 1.4b;
# laid on the lift test's 1.4b frames only where the doors do not cover him; open on the line, shut just before the
# doors reach his chest (they cover it from ~1.9 s)
WATCH = dict(crop=(160, 575, 360, 805), open="watch_hands_g1.png", shut="watch_hands_g3.png", t_open=0.45, t_shut=1.75)


def watch14b():
    """run after lift(): writes ctm_motion_1_4_lift_watch.mp4 (1.4a as it is, 1.4b with the watch)"""
    import json, shutil
    import numpy as np, cv2
    g = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    tm = {s["shot"]: s for s in json.load(open(os.path.join(HERE, "ctm_timing.json")))["shots"]}
    n_a, n_b = round(tm["1.4a"]["len"] * FPS), round(tm["1.4b"]["len"] * FPS)
    src, dst = "/tmp/ctm_motion_1_4", "/tmp/ctm_motion_1_4w"
    shutil.rmtree(dst, ignore_errors=True); shutil.copytree(src, dst)
    x0, y0, x1, y1 = WATCH["crop"]
    work = np.asarray(Image.open(os.path.join(g, "watch_1_4b_hands_work.png")).convert("RGB")).astype(np.float32)
    keys = {}
    for k in ("open", "shut"):
        a = np.asarray(Image.open(os.path.join(g, WATCH[k])).convert("RGB").resize(work.shape[1::-1], Image.LANCZOS)).astype(np.float32)
        m = (np.abs(a - work).sum(2) > 60).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        m = cv2.dilate(m, np.ones((25, 25), np.uint8)).astype(np.float32)
        m = cv2.GaussianBlur(m, (0, 0), 4)
        size = (x1 - x0, y1 - y0)
        keys[k] = (cv2.resize(a, size, interpolation=cv2.INTER_AREA), cv2.resize(m, size, interpolation=cv2.INTER_AREA)[..., None])
    openref = None
    for i in range(n_b):
        tt = i / FPS
        if tt < WATCH["t_open"]:
            continue
        k = "open" if tt < WATCH["t_shut"] else "shut"
        fp = os.path.join(dst, "f%04d.png" % (n_a + i))
        fr = np.asarray(Image.open(fp).convert("RGB")).astype(np.float32)
        if openref is None:
            openref = fr[y0:y1, x0:x1].copy()                       # the chest before the doors move
        sub = fr[y0:y1, x0:x1]
        free = (np.abs(sub - openref).sum(2) < 30).astype(np.float32)[..., None]    # no door over it yet
        a, m = keys[k]
        mm = m * free
        fr[y0:y1, x0:x1] = sub * (1 - mm) + a * mm
        Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(fp)
    return encode(dst, n_a + n_b, "ctm_motion_1_4_lift_watch")


# 3.6 (ledger 129, audit P0 "Pam appears on the ladder"): the step stool is set down by the door inside 3.6, before
# 3.6b finds her on it. Two keys, held and cut: the shot as it is | the same with the empty stool (bld_office STOOL_36)
def stool36(at=0.4):
    import subprocess
    out = "/tmp/ctm_office_3.6_stool.png"
    subprocess.run([sys.executable, "ctm_office_one.py", "3.6", "stool", out], cwd=HERE, check=True, capture_output=True)
    k0 = Image.open("/tmp/ctm_scenes/3.6_plain.png").convert("RGB").resize((540, 960), Image.LANCZOS)
    k1 = Image.open(out).convert("RGB").resize((540, 960), Image.LANCZOS)
    return _hold_cut("3_6_stool", [(k0, 0.0), (k1, at)], 1.0)


# ledger 137 (Tomas's paints, 16 Dec): J1's contact key (the leaf meets her) and 3.6's stool brought in and stepped on.
# Each paint aligned to its work frame on the background (ORB, similarity; door bg diff 5-14, stool 3-4) and laid
# back into the 540 frame inside its crop, edges feathered.
HIT_11 = dict(crop=(200, 200, 470, 680), at=28, n=2,         # test frames 28-29 (0.93 s, the jolt's frames)
              only=(336, 290, 470, 530))   # only Sofía from the paint: it redrew the guard ~45 px right (doubled) and
                                           # left the leaf where it was; the leaf and the guard stay ours
STOOL_36 = dict(crop=(0, 120, 300, 760), keys=[(None, 0.0), ("stool_3_6_carry_a_g.png", 0.75),
                                              ("stool_3_6_step_g.png", 1.25)], dur=1.8)


def _lay(base, paint, crop, feather=6, left_open=False, only=None):
    import numpy as np, cv2
    x0, y0, x1, y1 = crop
    a = np.asarray(Image.open(os.path.join(GEM, paint)).convert("RGB")).astype(np.float32)
    small = cv2.resize(a, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    m = np.zeros((y1 - y0, x1 - x0), np.float32); f = feather
    if only:
        ox0, oy0, ox1, oy1 = only
        m[oy0 - y0 + f:oy1 - y0 - f, ox0 - x0 + f:ox1 - x0 - f] = 1
    else:
        m[f:-f, (0 if left_open else f):-f] = 1
    m = cv2.GaussianBlur(m, (0, 0), f / 2.0)[..., None]
    fr = np.asarray(base.convert("RGB")).astype(np.float32).copy()
    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - m) + small * m
    return Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8))


def door11v4():
    """J1 v3 with the contact key on frames 28-29 (the leaf meets her), then pinned as before"""
    import shutil, subprocess
    src = "/tmp/ctm_motion_1_1v3_src"
    shutil.rmtree(src, ignore_errors=True); os.makedirs(src)
    subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(OUT, "ctm_motion_1_1_door_v3.mp4"),
                    os.path.join(src, "f%04d.png")], check=True)
    fs = sorted(os.listdir(src))
    fdir = "/tmp/ctm_motion_1_1v4"; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    for i, fn in enumerate(fs):
        im = Image.open(os.path.join(src, fn)).convert("RGB")
        if HIT_11["at"] <= i < HIT_11["at"] + HIT_11["n"]:
            im = _lay(Image.open(os.path.join(src, fs[HIT_11["at"] - 1])), "door_1_1_hit_g.png", HIT_11["crop"],
                      only=HIT_11["only"])
        im.save(os.path.join(fdir, "f%04d.png" % i))
    return encode(fdir, len(fs), "ctm_motion_1_1_door_v4")


def stool36v2():
    """3.6, 1.8 s: the guards and the print ("Clear."), then Pam carries the stool in, then her foot on its step"""
    import shutil
    base = Image.open("/tmp/ctm_scenes/3.6_plain.png").convert("RGB").resize((540, 960), Image.LANCZOS)
    keys = [(base if p is None else _lay(base, p, STOOL_36["crop"], left_open=True), t0) for p, t0 in STOOL_36["keys"]]
    shutil.rmtree("/tmp/ctm_motion_3_6_stool_v2", ignore_errors=True)
    return _hold_cut("3_6_stool_v2", keys, STOOL_36["dur"])


# ledger 137: 3.6 v3 with Tomas's own eight Pam frames (pam_01-08: at the stool, knee up, the low step, both feet, the
# top step, up, reaching; 08 is 3.6b's wipe), aligned to the work frame already (bg diff 1.5-4.7). The carry paint's
# stool stood 225 px (work) right of where pam_01 has it: only Pam and the stool from it, moved onto the stool's place.
STOOL_36V3 = dict(crop=(0, 120, 300, 760), carry=("stool_3_6_carry_a_g.png", -225, 0.80),
                  climb=[("stool_3_6_pam_0%d.png" % i, 1.10 + 0.12 * (i - 1)) for i in range(1, 8)], dur=2.0)


def _carry_layer(base, paint, dx, crop):
    import numpy as np, cv2
    x0, y0, x1, y1 = crop
    g = os.path.join(GEM, "stool_3_6_work.png")
    w = np.asarray(Image.open(g).convert("RGB")).astype(np.float32)
    a = np.asarray(Image.open(os.path.join(GEM, paint)).convert("RGB")).astype(np.float32)
    m = (np.abs(a - w).sum(2) > 40).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m = cv2.dilate(m, np.ones((9, 9), np.uint8)).astype(np.float32)
    M = np.float32([[1, 0, dx], [0, 1, 0]])
    a = cv2.warpAffine(a, M, (w.shape[1], w.shape[0]), borderMode=cv2.BORDER_REPLICATE)
    m = cv2.warpAffine(m, M, (w.shape[1], w.shape[0]))
    m = cv2.GaussianBlur(m, (0, 0), 2)
    size = (x1 - x0, y1 - y0)
    a = cv2.resize(a, size, interpolation=cv2.INTER_AREA); m = cv2.resize(m, size, interpolation=cv2.INTER_AREA)[..., None]
    fr = np.asarray(base.convert("RGB")).astype(np.float32).copy()
    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - m) + a * m
    return Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8))


def stool36v3():
    import shutil
    base = Image.open("/tmp/ctm_scenes/3.6_plain.png").convert("RGB").resize((540, 960), Image.LANCZOS)
    S_ = STOOL_36V3
    keys = [(base, 0.0), (_carry_layer(base, S_["carry"][0], S_["carry"][1], S_["crop"]), S_["carry"][2])]
    keys += [(_lay(base, p, S_["crop"], left_open=True), t0) for p, t0 in S_["climb"]]
    shutil.rmtree("/tmp/ctm_motion_3_6_stool_v3", ignore_errors=True)
    return _hold_cut("3_6_stool_v3", keys, S_["dur"])


# ledger 139: J1 v5 from Tomas's door sequence (eight frames, his numbering 8 -> 1: at the button, the step, the
# press, the leaf reaches her, pushes her, pins her), the work crop's framing (scale 1.00, shift <= 5 px; frames 2-3
# by plain resize); each colour-matched on the wall right of the door (offsets 5-10 levels), laid into the crop over
# the v3 frame before the leaf moves. Test frames 24-31; v3's pinned frames from 32 on.
SEQ_11 = dict(crop=(200, 200, 470, 680), base=27, at=24, order=[8, 7, 6, 5, 4, 3], wall=(850, 300, 1080, 700))
# (frames 30+ are shot 1.1, its own camera: 2 and 1 there doubled the plate; v3's pinned frames stay. 3 sits on the
# hit, frame 29, under the jolt; its guard is redrawn a little right: one frame, a faint ghost at the crop's edge)


def _seq_frame(base, n):
    import numpy as np, cv2
    x0, y0, x1, y1 = SEQ_11["crop"]
    w = np.asarray(Image.open(os.path.join(GEM, "door_1_1_hit_work.png")).convert("RGB")).astype(np.float32)
    a = np.asarray(Image.open(os.path.join(GEM, "door_1_1_seq_%d.png" % n)).convert("RGB").resize(
        (w.shape[1], w.shape[0]), Image.LANCZOS)).astype(np.float32)
    bx0, by0, bx1, by1 = SEQ_11["wall"]
    a += (w[by0:by1, bx0:bx1].reshape(-1, 3).mean(0) - a[by0:by1, bx0:bx1].reshape(-1, 3).mean(0))
    small = cv2.resize(np.clip(a, 0, 255), (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
    m = np.zeros((y1 - y0, x1 - x0), np.float32); f = 6
    m[f:-f, f:-f] = 1
    m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]
    fr = np.asarray(base.convert("RGB")).astype(np.float32).copy()
    fr[y0:y1, x0:x1] = fr[y0:y1, x0:x1] * (1 - m) + small * m
    return Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8))


def door11v5():
    import shutil, subprocess
    src = "/tmp/ctm_motion_1_1v3_src"
    if not os.path.isdir(src):
        os.makedirs(src)
        subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(OUT, "ctm_motion_1_1_door_v3.mp4"),
                        os.path.join(src, "f%04d.png")], check=True)
    fs = sorted(os.listdir(src))
    fdir = "/tmp/ctm_motion_1_1v5"; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    base = Image.open(os.path.join(src, fs[SEQ_11["base"]])).convert("RGB")
    base2 = Image.open(os.path.join(src, fs[SEQ_11.get("base2", SEQ_11["base"])])).convert("RGB")
    for i, fn in enumerate(fs):
        k = i - SEQ_11["at"]
        if 0 <= k < len(SEQ_11["order"]):
            n = SEQ_11["order"][k]
            im = _seq_frame(base2 if n in SEQ_11.get("late", ()) else base, n)
        else:
            im = Image.open(os.path.join(src, fn)).convert("RGB")
        im.save(os.path.join(fdir, "f%04d.png" % i))
    return encode(fdir, len(fs), "ctm_motion_1_1_door_v5")


# ledger 140 (v7, the second audit's frame budget): the same keys, uneven holds: the carry 9 frames, then Tomas's
# 01-07 at 5/4/5/4/5/4 and 8 frames standing; the carry from 0.70 s ("Clear." ends 0.81, its bubble off at 0.85)
STOOL_36V4 = dict(carry_at=0.70, holds=[9, 5, 4, 5, 4, 5, 4, 8])


def stool36v4():
    import shutil
    base = Image.open("/tmp/ctm_scenes/3.6_plain.png").convert("RGB").resize((540, 960), Image.LANCZOS)
    S_, S4 = STOOL_36V3, STOOL_36V4
    imgs = [_carry_layer(base, S_["carry"][0], S_["carry"][1], S_["crop"])] + \
           [_lay(base, p, S_["crop"], left_open=True) for p, _ in S_["climb"]]
    keys, t0 = [(base, 0.0)], S4["carry_at"]
    for im, n in zip(imgs, S4["holds"]):
        keys.append((im, t0)); t0 += n / FPS
    shutil.rmtree("/tmp/ctm_motion_3_6_stool_v4", ignore_errors=True)
    return _hold_cut("3_6_stool_v4", keys, round(t0, 3))


# 2.2c (16 Dec, ledger 142): Sofía, her back to us, into the lift first; Tomas's eight Gemini paints, all of one step
# (the right foot in the cabin, the left trailing), laid on 2.2's camera A2 with the Client only
# (gemini/enter_2_2c_base540.png). gemini/enter_2_2c_lay.py made enter_2_2c_k1..k8 (nearest first, by the trailing foot).
ENTER_22C = dict(crop=(30, 300, 450, 800), order=[1, 2, 3, 6, 4, 7, 5, 8], holds=[4, 3, 3, 3, 3, 3, 3, 10])


def enter22c():
    import cv2, numpy as np
    G = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    x0, y0, x1, y1 = ENTER_22C["crop"]
    base = cv2.imread(os.path.join(G, "enter_2_2c_base540.png"))
    work = cv2.imread(os.path.join(G, "enter_2_2c_work.png")).astype(np.float32)
    keys, t = [], 0.0
    for k, h in zip(ENTER_22C["order"], ENTER_22C["holds"]):
        kp = cv2.imread(os.path.join(G, "enter_2_2c_k%d.png" % k)).astype(np.float32)
        a = (np.abs(kp - work).sum(2) > 6).astype(np.float32)
        a = cv2.GaussianBlur(a, (5, 5), 0)
        sz = (x1 - x0, y1 - y0)
        kd = cv2.resize(kp, sz, interpolation=cv2.INTER_AREA)
        ad = cv2.resize(a, sz, interpolation=cv2.INTER_AREA)[..., None]
        out = base.astype(np.float32).copy()
        out[y0:y1, x0:x1] = kd * ad + out[y0:y1, x0:x1] * (1 - ad)
        im = Image.fromarray(cv2.cvtColor(out.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB))
        keys.append((im, t)); t += h / FPS
    return _hold_cut("2_2c_enter", keys, t)


# 2.2c v2 (16 Dec, ledger 143; Tomas: "artimesnė kamera; dabar stringa ir atrodo eitų du kartus, nors turime pradžios
# kadrą ir pabaigos viduje"): one step only (k1 trailing foot outside, k4 heel up, k5 passing, k8 inside; k2/k3/k6/k7
# repeated k1's stance and made the second step), composed at 3x so her paint stays sharp, a 1.5x camera on the door.
ENTER_22C2 = dict(crop=(30, 300, 450, 800), order=[1, 4, 5, 8], holds=[6, 4, 4, 14], cam=(150, 280, 450, 813))


def enter22c2():
    import cv2, numpy as np
    G = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    E = ENTER_22C2
    x0, y0, x1, y1 = E["crop"]
    cx0, cy0, cx1, cy1 = E["cam"]
    base = cv2.imread(os.path.join(G, "enter_2_2c_base540.png"))
    big = cv2.resize(base, (base.shape[1] * 3, base.shape[0] * 3), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    work = cv2.imread(os.path.join(G, "enter_2_2c_work.png")).astype(np.float32)
    keys, t = [], 0.0
    for k, h in zip(E["order"], E["holds"]):
        kp = cv2.imread(os.path.join(G, "enter_2_2c_k%d.png" % k)).astype(np.float32)
        a = (np.abs(kp - work).sum(2) > 6).astype(np.uint8)
        dark = cv2.dilate((kp.max(2) < 110).astype(np.uint8), np.ones((5, 5), np.uint8))
        a[980:] *= dark[980:]                     # below the knees only shoes and tights: drops Gemini's tan smudges
        a = cv2.GaussianBlur(a.astype(np.float32), (7, 7), 0)[..., None]
        out = big.copy()
        out[3 * y0:3 * y1, 3 * x0:3 * x1] = kp * a + out[3 * y0:3 * y1, 3 * x0:3 * x1] * (1 - a)
        out = out[3 * cy0:3 * cy1, 3 * cx0:3 * cx1]
        out = cv2.resize(out.clip(0, 255).astype(np.uint8), (540, 960), interpolation=cv2.INTER_AREA)
        keys.append((Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB)), t)); t += h / FPS
    return _hold_cut("2_2c_enter_v2", keys, t)


# 1.3 (16 Dec, ledger 146): Father walks into the lift; Tomas's paints (guards already in the cabin, they part for him),
# laid by gemini/enter_1_3_lay.py on 1.3's camera A2 (Sofía always from the render). Ends on his back on the sill;
# 1.4a cuts to him on the sill facing the lens.
ENTER_13 = dict(crop=(60, 300, 540, 860), holds=[14, 9, 9, 13])


def enter13(holds=None, name="1_3_enter"):
    import cv2, numpy as np
    G = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    x0, y0, x1, y1 = ENTER_13["crop"]
    base = cv2.imread(os.path.join(G, "enter_1_3_base540_noGuards.png")).astype(np.float32)
    keys, t = [], 0.0
    for i, h in enumerate(holds or ENTER_13["holds"]):
        k = cv2.imread(os.path.join(G, "enter_1_3_k%d.png" % i))
        out = base.copy()
        out[y0:y1, x0:x1] = cv2.resize(k, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA)
        im = Image.fromarray(cv2.cvtColor(out.astype(np.uint8), cv2.COLOR_BGR2RGB))
        keys.append((im, t)); t += h / FPS
    return _hold_cut(name, keys, t)


# 1.1c (16 Dec, ledger 154): Tomas's Gemini video (gemini/received_16dec/video/buzz_1_1c.mp4, 720x1280, 24 fps, 10 s):
# closer on the glass door after the hit: Sofía peels off the leaf, rubs her nose, then presses the intercom although
# the guard holds the door open; the light goes green; she is pleased. Real time for the peel (0-1 s) and the green
# (4.25-5.6 s), the walk to the button at 3x (1-4.25 s). The video's own sound is not used (voices are dry, ours).
BUZZ_11C = [(0.0, 1.0, 1.0), (1.0, 4.25, 3.0), (4.25, 5.6, 1.0)]       # video from, to, speed


# v2 (ledger 155; Tomas: "per ilgai … gal ten jos frazė Hi, I'm on the list, esą ji kalba į domofoną", A): the peel
# (0-0.5 s), a cut to her press and the green (4.0-4.8 s), then 4.8-5.6 s at 0.6x under her line into the intercom
# (her head within 7 px of the bubble still, video 5.0 s)
BUZZ_11C2 = [(0.0, 0.5, 1.0), (4.0, 4.8, 1.0), (4.8, 5.6, 0.6)]


def buzz11c(segs=None, name="ctm_motion_1_1c_buzz"):
    import cv2
    src = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini", "received_16dec", "video", "buzz_1_1c.mp4")
    cap = cv2.VideoCapture(src); vf = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        vf.append(im)
    vfps = 24.0
    import shutil
    fdir = "/tmp/" + name                              # a clean folder: encode() reads every f%04d.png in it
    shutil.rmtree(fdir, ignore_errors=True)
    os.makedirs(fdir)
    n = 0
    for a, b, sp in (segs or BUZZ_11C):
        k = int(round((b - a) / sp * FPS))
        for i in range(k):
            t = a + i * sp / FPS
            im = vf[min(len(vf) - 1, int(round(t * vfps)))]
            im = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
            cv2.imwrite(os.path.join(fdir, "f%04d.png" % n), im); n += 1
    return encode(fdir, n, name)

# 3.4a: the plant (17 Dec, ledgers 180-181; Tomas's Gemini video from the plant prompts: the box shown, pushed into the
# opened machine, the red light inside, the lid shut). Each video frame is matched to its first (ORB, a similarity
# transform on the wall, blinds and table: Gemini's camera zooms ~1.4x), then to the approved paint; only the back
# guard and the machine come from the video (the front guard grew an arm there); the colours shifted to the paint
# on the wall; where the video no longer covers the right edge the shot pushes in to stay inside it.
PLANT_34A = [(0.2, 2.5, 1.3)]                 # (from s, to s, speed) of the video


def plant34a(segs=None, name="ctm_motion_3_4a_plant"):
    import cv2, shutil
    import numpy as np
    G = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
    work = cv2.imread(os.path.join(G, "plant_3_4a_work.png"))
    cap = cv2.VideoCapture(os.path.join(G, "received_17dec", "plant", "plant_3_4a.mp4")); vf = []
    while True:
        ok, im = cap.read()
        if not ok:
            break
        vf.append(cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_CUBIC))
    orb = cv2.ORB_create(4000)

    def aff(a, b, mask=None):
        ga, gb = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY)
        ka, da = orb.detectAndCompute(ga, mask); kb, db = orb.detectAndCompute(gb, None)
        m = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(da, db)
        pa = np.float32([ka[x.queryIdx].pt for x in m]); pb = np.float32([kb[x.trainIdx].pt for x in m])
        M, _ = cv2.estimateAffinePartial2D(pa, pb, method=cv2.RANSAC, ransacReprojThreshold=3)
        return np.vstack([M, [0, 0, 1]])
    M0 = aff(vf[0], work)
    still = np.full(work.shape[:2], 255, np.uint8); still[300:1400, 500:1080] = 0      # the moving guard left out
    reg = np.zeros(work.shape[:2], np.uint8)
    reg[300:1500, 478:1080] = 255; reg[300:740, 380:1080] = 255                          # back guard, machine, lid
    cache = {}

    def comp(i):
        if i in cache:
            return cache[i]
        A = (M0 @ aff(vf[i], vf[0], still))[:2]
        w = cv2.warpAffine(vf[i], A, (1080, 1920), flags=cv2.INTER_AREA)
        m = cv2.warpAffine(np.full((1920, 1080), 255, np.uint8), A, (1080, 1920))
        m = cv2.min(m, reg); m = cv2.erode(m, np.ones((9, 9), np.uint8))
        m = cv2.GaussianBlur(m, (0, 0), 4).astype(np.float32)[..., None] / 255
        ref = (slice(330, 440), slice(460, 860))
        b = np.clip(work[ref].reshape(-1, 3).astype(np.float32).mean(0) - w[ref].reshape(-1, 3).astype(np.float32).mean(0), -12, 12)
        out = (np.clip(w.astype(np.float32) + b, 0, 255) * m + work * (1 - m)).astype(np.uint8)
        R = min(1080.0, A[0, 2] + np.hypot(A[0, 0], A[0, 1]) * 1080 - 14)
        z = 1080.0 / R
        if z > 1.0:
            cy = 900.0
            out = cv2.warpAffine(out, np.float32([[z, 0, 0], [0, z, cy - cy * z]]), (1080, 1920), flags=cv2.INTER_CUBIC)
        cache[i] = out
        return out
    fdir = "/tmp/" + name
    shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    n = 0
    for a, b, sp in (segs or PLANT_34A):
        k = int(round((b - a) / sp * FPS))
        for j in range(k):
            i = min(len(vf) - 1, int(round((a + j * sp / FPS) * 24)))
            cv2.imwrite(os.path.join(fdir, "f%04d.png" % n), cv2.resize(comp(i), (540, 960), interpolation=cv2.INTER_AREA)); n += 1
    return encode(fdir, n, name)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ("jam24c", "press23c", "mark25", "mark25b", "step13", "watch14b", "stool36", "door11v4", "stool36v2", "stool36v3", "door11v5", "stool36v4"):
        globals()[sys.argv[1]]()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "plant34a":
        plant34a()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "step22":
        step22()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "buzz11c2":
        buzz11c(BUZZ_11C2, "ctm_motion_1_1c_buzz_v2")
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "buzz11c":
        buzz11c()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "enter13v2":      # v18: 1.2 s, the four keys kept (ledger 160)
        enter13([8, 8, 8, 12], "1_3_enter_v2")
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "enter13":
        enter13()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "enter22c2":
        enter22c2()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "enter22c":
        enter22c()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "press23b":
        press23b()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "head25":
        only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x] or None
        head25(only)
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "jam24b":
        jam24b()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "jam24":
        only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x] or None
        jam24(only)
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "snap21a":
        snap21a()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "wipe36":
        wipe36()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "wipe35":
        wipe35()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "nod34":
        only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x] or None
        nod34(only)
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "door31c":
        door31v2(J6_KEYS_V5, "ctm_motion_3_1_door_v5", dur=1.9)
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "door31b":
        door31v2(J6_KEYS_B, "ctm_motion_3_1_door_v4")
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "door31v3":
        door31v3()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "door31v2":
        door31v2()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "j6keys":
        j6_keys()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "door31":
        only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x] or None
        door31(only)
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "mark17":
        mark17()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "set6":                 # v30: 1.6 and 2.4b on the 6th floor's new set
        import bld_rooms as R6
        R6.LAND6[0] = R6.FLOORSIGN[0] = True
        if "only24" not in sys.argv:
            walk16b("ctm_motion_1_6_out_s6")
        jam24c(os.path.join(HERE, "..", "coming-to-the-meeting", "stills", "ctm_2.4bn_plain.png"), "2_4b_lines_s6", only=True)
    if len(sys.argv) > 1 and sys.argv[1] == "walk16b":
        walk16b()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "walk16":
        walk16()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "press2":
        press2()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "press":
        press()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "lift":
        lift()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "door3":
        door3()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "door2":
        door2()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "door":
        door()
        sys.exit()
    if len(sys.argv) > 1 and sys.argv[1] == "v3":
        wipe3(False); wipe3(True); push_test(1.08, 50)
        sys.exit()
    {"wipe": wipe, "wipe2": wipe2}[sys.argv[1] if len(sys.argv) > 1 else "wipe2"]()


# v33 (ledger 205, Tomas "B"): the way in: Father walks through the held street door, then Sofía comes out from
# behind the leaf and follows him in; shot 1.1's camera, 2.6 s
ENTER_11 = {"father": [((3.2, -1.6), (2.95, 0.9), 0.0, 1.5)],
            "sofia": [((4.85, -0.14), (4.65, -1.45), 0.75, 1.3), ((4.65, -1.45), (3.2, 0.9), 1.3, 2.45)]}
GUARD_11 = ((4.2, -1.1), (3.3, 0.3, 1.6))                         # beside the leaf, holding it, turned to the way in


def enter11(dur=2.6, out="ctm_motion_1_1_enter"):
    import copy
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    import bld_staging as ST
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src = copy.deepcopy(CS.shot_src("1.1"))
    cam = B.CAMS3[src["cam"]][1]
    LEG_WHO["sofia"] = "sofia"
    keep = dict(WALKS_16B)
    orig = walk_stand_patch2(cam)
    fdir = "/tmp/ctm_motion_1_1e"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(dur * FPS))
    only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x]
    try:
        for f in range(n):
            if only and f not in only:
                continue
            t = f / FPS
            s2 = copy.deepcopy(src)
            WALKS_16B.clear()
            WALK_NOW.clear()
            who = []
            for p in s2["who"]:
                p = list(p)
                if p[0] == "guard" and s2["id"] == "1.1":
                    p[1], p[2] = GUARD_11
                if p[0] in ENTER_11:
                    segs = ENTER_11[p[0]]
                    seg = [sg for sg in segs if t >= sg[2]]
                    seg = seg[-1] if seg else segs[0]
                    WALKS_16B[p[0]] = seg
                    st_ = walk_state(p[0], t, cam)
                    WALK_NOW[p[0]] = st_
                    p[1] = st_["body"]
                    ex, ey = seg[1]
                    p[2] = (ex + (ex - seg[0][0]) * 3, ey + (ey - seg[0][1]) * 3, 1.5)
                who.append(tuple(p))
            s2["who"] = who
            T.v5_people(True)
            try:
                surf = R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]])
            finally:
                T.v5_people(False)
            surf.write_to_png(os.path.join(fdir, "f%04d.png" % f))
    finally:
        ST.stand = orig
        WALK_NOW.clear(); WALKS_16B.clear(); WALKS_16B.update(keep)
    if only:
        return None
    return encode(fdir, n, out)


# v34 (ledger 206, Tomas "B"): the cut on the step: from the street, Father steps at the held door; cut to the lobby,
# camera A4 (inside, looking at the street doors): Father comes in through the open leaf toward the lens, Sofía after him
IN_12 = {"father": ((3.15, -0.9), (3.2, 2.2), 0.0, 1.55),
         "sofia": ((3.75, -1.3), (3.95, 1.75), 0.55, 2.15)}
# v35 (Tomas: they walk through the glass; tiny figures far off): from the threshold, A1 2.2 m in, he stops and
# speaks there
# v41 (ledger 219, the cuts audit: the second guard never came in): both guards in first, out past the lens's sides,
# then Father, Sofía after him ("My men go in first.")
IN_12C = {"guard": ((2.95, 0.15), (2.0, 3.7), 0.0, 1.25), "guard_f": ((3.75, 0.15), (4.75, 3.7), 0.1, 1.35),
          "father": ((3.15, 0.3), (3.2, 1.9), 0.75, 2.05), "sofia": ((2.95, 0.2), (2.75, 1.45), 1.05, 2.2)}
IN_12B = {"father": ((3.15, 0.3), (3.2, 1.9), 0.0, 1.3),
          "sofia": ((2.95, 0.2), (2.75, 1.45), 0.3, 1.45)}            # v35c (Tomas "A"): on his right, his line on the left


CAMS_12 = {"A1n": (3.45, 3.7, 1.6, None), "A1t": (3.3, 5.0, 1.1, 1000.0)}   # x, y, eye, lens: A1t (Tomas: 3/4 empty) a
                                                                         # longer lens, the eye low: the two fill the frame


def inside12(dur=2.3, out="ctm_motion_1_2_inside", walks=None, cam_id="A1"):
    import copy
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    import bld_staging as ST
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src = copy.deepcopy(CS.shot_src("1.3"))
    walks = walks or IN_12
    if cam_id not in B.CAMS3:                                # v35: A1 brought 1 m in (the same lens)
        cx, cy, ce, cf = CAMS_12[cam_id]
        B.CAMS3[cam_id] = ("lobby", R.Cam(cx, cy, (0, -1), eye=ce, f=cf), "lobby → the street door, closer")
    src.update(id="1.2n", cam=cam_id, street_open=True, open=0.0)
    src["who"] = [(w, walks[w][0], "cam") for w in walks]
    cam = B.CAMS3[cam_id][1]
    LEG_WHO["sofia"] = "sofia"
    keep = dict(WALKS_16B)
    orig = walk_stand_patch2(cam)
    fdir = "/tmp/ctm_motion_1_2n"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(dur * FPS))
    only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x]
    try:
        WALKS_16B.clear(); WALKS_16B.update(walks)
        for f in range(n):
            if only and f not in only:
                continue
            t = f / FPS
            s2 = copy.deepcopy(src)
            WALK_NOW.clear()
            who = []
            for p in s2["who"]:
                p = list(p)
                st_ = walk_state(p[0], t, cam)
                WALK_NOW[p[0]] = st_
                p[1] = st_["body"]
                who.append(tuple(p))
            s2["who"] = who
            T.v5_people(True)
            try:
                surf = R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]])
            finally:
                T.v5_people(False)
            surf.write_to_png(os.path.join(fdir, "f%04d.png" % f))
    finally:
        ST.stand = orig
        WALK_NOW.clear(); WALKS_16B.clear(); WALKS_16B.update(keep)
    if only:
        return None
    return encode(fdir, n, out)


# v36 (ledger 210, Tomas: "the Client can't stand, he comes up to Sofía as she notices him"): 2.1a, the Client walks
# from the street door toward the lens to her; she is the approved still (the compact, Gemini), laid over each frame
WALK_21A = {"client": ((4.05, 0.3), (3.95, 1.9), 0.0, 1.6)}


def client21a(dur=2.2, out="ctm_motion_2_1a_client"):
    import copy
    import numpy as np, cv2
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    import bld_staging as ST
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src = copy.deepcopy(CS.shot_src("2.1a"))
    cam = B.CAMS3[src["cam"]][1]
    plain = np.asarray(Image.open(os.path.join(HERE, "..", "coming-to-the-meeting", "stills", "ctm_2.1a_plain.png")).convert("RGB"))
    H_, W_ = plain.shape[:2]
    LEG_WHO["client"] = "client"
    keep = dict(WALKS_16B)
    orig = walk_stand_patch2(cam)
    fdir = "/tmp/ctm_motion_2_1ac"
    os.makedirs(fdir, exist_ok=True)
    n = int(round(dur * FPS))
    only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x]

    def draw(t, with_client=True):
        s2 = copy.deepcopy(src)
        who = []
        for p in s2["who"]:
            p = list(p)
            if p[0] == "sofia":
                continue
            if p[0] == "client":
                if not with_client:
                    continue
                st_ = walk_state("client", t, cam); WALK_NOW.clear(); WALK_NOW["client"] = st_
                p[1] = st_["body"]
            who.append(tuple(p))
        s2["who"] = who
        T.v5_people(True)
        try:
            surf = R.render(B.shot3_fn(s2), B.MOOD[B.CAMS3[s2["cam"]][0]])
        finally:
            T.v5_people(False)
        surf.write_to_png("/tmp/_c21.png")
        return np.asarray(Image.open("/tmp/_c21.png").convert("RGB").resize((W_, H_), Image.LANCZOS))
    try:
        WALKS_16B.clear(); WALKS_16B.update(WALK_21A)
        empty = draw(0.0, with_client=False)
        m = (np.abs(plain.astype(int) - empty.astype(int)).max(2) > 24).astype(np.uint8)
        xs = np.arange(W_)[None, :]
        m[:, :W_ // 2 - 60] = m[:, :W_ // 2 - 60] * 0                         # keep only her side
        n_, lab, st, _ = cv2.connectedComponentsWithStats(m)
        big = 1 + int(np.argmax(st[1:, 4]))
        m = (lab == big).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
        cnt, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        m = np.zeros_like(m); cv2.drawContours(m, cnt, -1, 1, -1)
        mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None]
        Image.fromarray((m * 255).astype(np.uint8)).save("/tmp/_c21_mask.png")
        for f in range(n):
            if only and f not in only:
                continue
            fr = draw(f / FPS).astype(np.float32)
            out_ = fr * (1 - mf) + plain.astype(np.float32) * mf
            Image.fromarray(np.clip(out_, 0, 255).astype(np.uint8)).save(os.path.join(fdir, "f%04d.png" % f))
    finally:
        ST.stand = orig
        WALK_NOW.clear(); WALKS_16B.clear(); WALKS_16B.update(keep)
    if only:
        return None
    return encode(fdir, n, out)


# v37 (ledger 212, Tomas: the guards' hands in 3.1 read as lumps): the film's Gemini clasp (guard_clasp_cut, the one
# ctm_big_hands lays on every building guard) laid over the old two-disc hands of the right guard in 3.1a/3.1b,
# scaled cuff to cuff (cut 348-682 px wide -> his cuffs 343-453 at 540)
CLASP_31 = dict(src=(348, 1386, 682, 1678), dst=(343, 438, 453, 534))
CLASP_CUFFS = [((332, 1497), (446, 1408)), ((600, 1372), (702, 1475))]  # the cut's cuffs (its work frame), under the hands


def clasp31(name="ctm_motion_3_1_door_v5", out="ctm_motion_3_1_door_v6"):
    """each frame: the old disc hands found by their skin colour (below y 400, both guards, the one behind the glass
    is tinted and not found), the clasp laid cuff to cuff over each pair (1.27x the discs' width, 20 px lower)"""
    import shutil, subprocess
    import numpy as np, cv2
    src = "/tmp/ctm_clasp31_src"; shutil.rmtree(src, ignore_errors=True); os.makedirs(src)
    subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(OUT, name + ".mp4"), os.path.join(src, "f%04d.png")], check=True)
    cut = np.asarray(Image.open(os.path.join(GEM, "guard_clasp_cut.png")).convert("RGBA")).astype(np.float32)
    x0, y0, x1, y1 = CLASP_31["src"]
    piece = cut[y0:y1, x0:x1]; asp = (y1 - y0) / float(x1 - x0)
    fdir = "/tmp/ctm_clasp31"; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    fs = sorted(os.listdir(src))
    for i, fn in enumerate(fs):
        fr = np.asarray(Image.open(os.path.join(src, fn)).convert("RGB")).astype(np.float32)
        r, g, b = fr[..., 0], fr[..., 1], fr[..., 2]
        m = ((r > 200) & (g > 150) & (g < 215) & (b > 110) & (b < 180)).astype(np.uint8); m[:400] = 0
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        boxes = sorted([st[k] for k in range(1, n) if st[k, 4] > 200], key=lambda q: q[0])
        groups = []
        for q in boxes:
            if groups and q[0] - (groups[-1][2]) < 40:
                gx0, gy0, gx1, gy1 = groups[-1]
                groups[-1] = [min(gx0, q[0]), min(gy0, q[1]), max(gx1, q[0] + q[2]), max(gy1, q[1] + q[3])]
            else:
                groups.append([q[0], q[1], q[0] + q[2], q[1] + q[3]])
        for gx0, gy0, gx1, gy1 in groups:
            # the old hands out first (Tomas: "palms doubled"): the discs and the white cuff marks around them painted
            # over in the suit's own colour, sampled just under the pair
            ex0, ey0, ex1, ey1 = gx0 - 22, gy0 - 22, gx1 + 22, gy1 + 6
            box = fr[ey0:ey1, ex0:ex1]
            rr, gg, bb = box[..., 0], box[..., 1], box[..., 2]
            old = ((rr > 150) & (gg > 110) & (bb > 80)) | ((rr > 200) & (gg > 200) & (bb > 200))
            old = cv2.dilate(old.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
            suit = fr[gy1 + 8:gy1 + 14, gx0:gx1].reshape(-1, 3)
            suit = suit[suit.sum(1) < 200].mean(0) if (suit.sum(1) < 200).any() else np.array([30.0, 30.0, 38.0])
            box[old] = suit
            w = int(round((gx1 - gx0) * 1.27)); h = int(round(w * asp))
            cx, cy = (gx0 + gx1) / 2.0, (gy0 + gy1) / 2.0 + 20
            X0, Y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
            pt = cv2.resize(piece, (w, h), interpolation=cv2.INTER_AREA)
            k_ = w / float(x1 - x0)                                   # the cuffs as the cut's work frame has them
            for (ax, ay), (bx, by) in CLASP_CUFFS:
                pa = (int(round(X0 + (ax - x0) * k_)), int(round(Y0 + (ay - y0) * k_)))
                pb = (int(round(X0 + (bx - x0) * k_)), int(round(Y0 + (by - y0) * k_)))
                cv2.line(fr, pa, pb, (245.0, 245.0, 245.0), max(2, int(round(18 * k_))), cv2.LINE_AA)
            al = pt[..., 3:] / 255.0
            sub = fr[Y0:Y0 + h, X0:X0 + w]
            fr[Y0:Y0 + h, X0:X0 + w] = sub * (1 - al) + pt[..., :3] * al
        Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(os.path.join(fdir, "f%04d.png" % i))
    return encode(fdir, len(fs), out)


# v41 (ledger 220, the cuts audit: after the press at the lift she stood at the street door): 2.1a moved to the lift.
# The whole shot shifted by MOVE_21B (camera, Sofía, the Client's end) so her approved compact still lands on the same
# pixels; behind her the whole lobby to the street door, the Client walks from the door up to her shoulder.
MOVE_21B = (0.6, 3.3)
WALK_21B = {"client": ((3.6, 0.45), (3.95 + 0.6, 1.9 + 3.3), 0.0, 2.3)}


def client21b(dur=2.9, out="ctm_motion_2_1a_lift"):
    import copy
    import numpy as np, cv2
    import rv_board4_act1  # noqa: F401
    import ctm_scenes as CS
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    import ctm_big_hands as BH
    import bld_staging as ST
    BH.SOFIA[0] = True; BH.BAG[0] = True; T.INVITE[0] = False; BH.install()
    src0 = copy.deepcopy(CS.shot_src("2.1a"))
    c0 = B.CAMS3[src0["cam"]][1]; dx, dy = MOVE_21B
    B.CAMS3["L2m"] = ("lobby", R.Cam(c0.x + dx, c0.y + dy, (c0.dx, c0.dy), eye=c0.eye, f=c0.f), "2.1a at the lift")
    cam = B.CAMS3["L2m"][1]
    plain = np.asarray(Image.open(os.path.join(HERE, "..", "coming-to-the-meeting", "stills", "ctm_2.1a_plain.png")).convert("RGB"))
    H_, W_ = plain.shape[:2]
    LEG_WHO["client"] = "client"
    keep = dict(WALKS_16B); orig = walk_stand_patch2(cam)
    fdir = "/tmp/ctm_motion_2_1ab"; os.makedirs(fdir, exist_ok=True)
    n = int(round(dur * FPS))
    only = [int(x) for x in os.environ.get("CTM_FRAMES", "").split(",") if x]

    def draw(src, t, with_client=True):
        s2 = copy.deepcopy(src); who = []
        for p in s2["who"]:
            p = list(p)
            if p[0] == "sofia":
                continue
            if p[0] == "client":
                if not with_client:
                    continue
                st_ = walk_state("client", t, B.CAMS3[s2["cam"]][1]); WALK_NOW.clear(); WALK_NOW["client"] = st_
                p[1] = st_["body"]
            who.append(tuple(p))
        s2["who"] = who
        T.v5_people(True)
        try:
            surf = R.render(B.shot3_fn(s2), B.MOOD["lobby"])
        finally:
            T.v5_people(False)
        surf.write_to_png("/tmp/_c21b.png")
        return np.asarray(Image.open("/tmp/_c21b.png").convert("RGB").resize((W_, H_), Image.LANCZOS))
    try:
        empty0 = draw(src0, 0.0, with_client=False)                   # her outline from the old frame
        m = (np.abs(plain.astype(int) - empty0.astype(int)).max(2) > 24).astype(np.uint8)
        m[:, :W_ // 2 - 60] = 0
        n_, lab, st, _ = cv2.connectedComponentsWithStats(m)
        m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
        cnt, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        m = np.zeros_like(m); cv2.drawContours(m, cnt, -1, 1, -1)
        mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None]
        src = copy.deepcopy(src0); src["cam"] = "L2m"
        src["who"] = [(p[0], (p[1][0] + dx, p[1][1] + dy)) + tuple(p[2:]) for p in src["who"]]
        WALKS_16B.clear(); WALKS_16B.update(WALK_21B)
        for f in range(n):
            if only and f not in only:
                continue
            fr = draw(src, f / FPS).astype(np.float32)
            o = fr * (1 - mf) + plain.astype(np.float32) * mf
            Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(os.path.join(fdir, "f%04d.png" % f))
    finally:
        ST.stand = orig
        WALK_NOW.clear(); WALKS_16B.clear(); WALKS_16B.update(keep)
    if only:
        return None
    return encode(fdir, n, out)


# v42 (ledger 222): K1a alive: he breathes (his chest and the papers rise and fall, ~2.2 s a breath, the head and the
# mouth still) and the REVIEW TOMORROW tag sways on its ring (±2.2°)
K1A_LIFE = dict(tag=(95, 126, 230, 206), ring=(160, 136), chest=(240, 420), r=110, amp=2.6, period=2.2, sway=2.2)


def k1a_life(plain, dur=2.5, out="ctm_motion_K1a_life"):
    import numpy as np, cv2, shutil
    P = K1A_LIFE
    base = cv2.imread(plain); H_, W_ = base.shape[:2]
    x0, y0, x1, y1 = P["tag"]
    tagm = np.zeros((H_, W_), np.uint8); tagm[y0:y1, x0:x1] = 1
    g = base.astype(int).sum(2); tagm &= ((g > 330) | (g < 200)).astype(np.uint8)       # the tag's paper and its ink
    tagm = cv2.morphologyEx(tagm, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    hole = cv2.inpaint(base, cv2.dilate(tagm, np.ones((5, 5), np.uint8)) * 255, 5, cv2.INPAINT_TELEA)
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    rr = np.hypot(xx - P["chest"][0], yy - P["chest"][1]) / P["r"]
    bump = np.clip(1 - rr, 0, 1); bump = bump * bump * (3 - 2 * bump)
    fdir = "/tmp/ctm_k1a_life"; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    n = int(round(dur * FPS))
    for f in range(n):
        t = f / FPS
        lift = P["amp"] * 0.5 * (1 - math.cos(2 * math.pi * t / P["period"]))
        fr = cv2.remap(hole, xx, (yy + lift * bump).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        a = P["sway"] * math.sin(2 * math.pi * t / 1.7)
        M = cv2.getRotationMatrix2D(P["ring"], a, 1.0)
        tg = cv2.warpAffine(base, M, (W_, H_), flags=cv2.INTER_LINEAR)
        tm = cv2.warpAffine(tagm.astype(np.float32), M, (W_, H_), flags=cv2.INTER_LINEAR)[..., None]
        fr = (fr * (1 - tm) + tg * tm).astype(np.uint8)
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % f), cv2.resize(fr, (1080, 1920), interpolation=cv2.INTER_LANCZOS4))
    return encode(fdir, n, out)
