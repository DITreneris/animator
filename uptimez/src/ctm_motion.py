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
LEG_WHO = {"guard": "guard", "guard_f": "guard", "father": "father"}
STEP_K = 0.42                                                   # a step, in hip heights (the shipped walk)


ACTIVE_WALKS = [WALKS_16B]

# ---- 1.7 (J5): Father settles onto the portrait's mark: one step forward brings the back foot level, then the hold
SETTLE_17 = {"father": ((3.47, 5.2), (3.35, 5.2), 0.08, 0.50)}     # body start, end (the mark PM), t0, t1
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


def walk16b():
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
    return encode(fdir, n, "ctm_motion_1_6_out_v2")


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


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "mark17":
        mark17()
        sys.exit()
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
