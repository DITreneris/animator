"""THE BIG BANG (episode 17): the talking board v3 (19 Dec; Tomas: "Proceed").

Board v2 (bb_talkboard.py, untouched by default) with the shots made today put in as clips, each in its place on the
timing v3 (a clip shorter than the shot's line holds its last frame; a later shot moves by any change):
  2.1        runway/tear21/bb_2_1_v1.mp4            (Runway take, cut 0.6-4.0 s at 1.7x)
  2.2        runway/steam22/bb_2_2_3_1_v5.mp4 0-1.6 (code: the bow away from the machine, the steam)
  3.1        runway/steam22/bb_2_2_3_1_v5.mp4 1.6-2.6 (the take's shudder)
  5.2        runway/robot52/bb_5_2_v3.mp4           (code; held to the robot's line, which plays with no bubble)
  6.2        runway/cross62/bb_6_2_v4.mp4           (code: the side step, the library hands)
  8.1-9.4b   runway/act89/bb_act89_D.mp4            (sequence D: burst, 9.1 take, 9.2 code smoke, 9.3 take, exit;
                                                     its own sound; 8.2, 8.3, 9.1-9.4 dropped from the timing)
  10.1       runway/ext101/v4/bb_10_1_v4.mp4        (code: the push to the men, the smoke v4)
Sound: the board's voices and beds as v2, without its synth bang and ring (sequence D carries its own); sequence D's and
5.2's own sound; 10.1's wind and far siren made here from the same recipe and carried on under 10.2, quieter under
Father's line, out at the end (Tomas: "sirenos garsą galėsime palikti fone tolesnėje scenoje").

  python3 bb_talkboard3.py --sheet   ->  ../the-big-bang/bb_talkboard_v3_sheet.png (one frame a shot, for his word)
  python3 bb_talkboard3.py           ->  ../the-big-bang/bb_talkboard_v3.mp4 (540, not committed)
"""
import os
import sys
import json
import math
import subprocess
import numpy as np
from scipy import ndimage

import bb_talkboard as B

EP = B.EP
RW = os.path.join(EP, "runway")
PAD = "/tmp/bb_talkboard3"
D_IN = 0.4         # grill 20 Dec (A): sequence D from 0.4 s, its bang at 0.69 s; with 7.3 at 1.0 s the silence is ~1.3 s
D_BANG = 0.69 - D_IN
# V4.7 (20 Dec, after two audits; Tomas: CCTV stays, Sofía's reaction stays, no Runway regeneration): sequence D's
# empty beats cut, measured on the clip (luminance, frame motion): the white flash 0.33 -> 0.20 s; the shoes' still
# 6.0-6.3; the exit's standing 8.6-8.9; the exit from 9.8 (a tilted reframe and the Client's arm smearing, a Runway
# artefact) to the smoke; the smoke wipe 1.2 -> 0.4 s. Kept spans, in the clip's own seconds:
V6 = [os.environ.get("BB_V5") != "1"]   # v6 (21 Dec); BB_V5=1 builds v5 exactly as sent (bb_talkboard_v5.mp4)
D_KEEP = [(0.0, 1.77), (2.45, 3.40), (3.90, 5.10), (5.70, 6.0), (6.3, 8.0), (8.9, 11.4)]   # v6 (21 Dec,
# audits + Tomas "karpyti"): CCTV 2.0 -> 1.2 s (v6.1: from 2.45, after its own burst: "double explosion", 0.95 s), Sofía 1.8 -> 1.2 s, Pam 1.87 -> 1.27 s (8.6 -> 7.0 s); v5 below
D_KEEP_V5 = [(0.0, 1.77), (1.90, 6.0), (6.3, 8.6), (8.9, 9.33), (11.0, 11.4)]
# v6.10 (21 Dec, Tomas: "pritruko scenos, kur pabėga Client ir Dad, graži buvo dutch kirpimas"): the exit back whole,
# 8.9 -> 11.4: they stand, the tilted reframe at 9.34, the walk out past the window, into the smoke (+1.67 s)
if not V6[0]:
    D_KEEP = D_KEEP_V5   # 20 Dec: 8.9-9.8 -> 9.33 (the AI test,
# both: "a black triangle in the corner at 43 s": the smoke's dark edge rolling in from both sides before the wipe, and
# the take's reframe jump at 9.34; the exit beat keeps its first 0.43 s)
D_CUT_ON = [True]


def d_cut():
    """the clip with only D_KEEP, sound and picture, as its own file (the source untouched)"""
    src = os.path.join(RW, "act89", "bb_act89_D.mp4")
    if V6[0] and os.path.exists(os.path.join(RW, "act89", "bb_act89_D_x.mp4")):
        src = os.path.join(RW, "act89", "bb_act89_D_x.mp4")    # v6.11: the exit's black strip under cartoon smoke
    out = os.path.join(RW, "act89", "bb_act89_D_v6.mp4" if V6[0] else "bb_act89_D_v47.mp4")   # v6: its own cut
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(__file__):
        return out
    parts, labels = [], ""
    for i, (a, b) in enumerate(D_KEEP):
        parts.append("[0:v]trim=%.3f:%.3f,setpts=PTS-STARTPTS[v%d]" % (a, b, i))
        parts.append("[0:a]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=%.3f:d=0.01[a%d]"
                     % (a, b, max(0, b - a - 0.01), i))
        labels += "[v%d][a%d]" % (i, i)
    fc = ";".join(parts) + ";%sconcat=n=%d:v=1:a=1[v][a]" % (labels, len(D_KEEP))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    out], check=True)
    return out
# shot: (clip, in, out, sound)   out past the clip's end holds its last frame
# P7b step 6 (20 Dec, Tomas "proceed"): the hero shot, the bang: the picture kicks (a punch-in 1.08 -> 1.0 and a shake
# that dies in 0.45 s, border replicated) and a sub thump under the clip's own bang (foley). Opt-in: SHAKE_ON[0] False
# plays sequence D as V4.7 cut it.
SHAKE_ON = [True]
SHAKE = (0.45, 12.0, 26.0, 0.08)     # (seconds, amplitude px at 540, Hz, punch-in)


# continuity (Tomas 20 Dec, sequence D: "Accept as a time skip"): Sofía is at the throne after the CCTV cut, Pam after
# the shoes' cut, with no walk between. Smoke puffs roll over each of those two cuts (0.36 s), so
# they read as time passing in the smoke, not as a jump. Cartoon puffs grow over the cut and shrink away. Opt-in: SMOKE_ON[0] False plays the hard cuts as before.
SMOKE_ON = [True]
SMOKE_AT = (2.72, 4.65) if V6[0] else (3.7667, 6.3)   # v6 cut (v5: 3.7667, 6.3)               # the cuts (CCTV -> Sofía, shoes -> Pam), in d_cut's own seconds (frame diff)
SMOKE = (0.36, 1.0)                    # length, peak (1: the puffs at full size cover the cut)


def d_smoke(src):
    """d_cut's file with a drifting grey smoke veil over the two time-skip cuts (picture only; the sound is copied)"""
    import cv2
    import numpy as np
    out = src.replace(".mp4", "_smoke.mp4")
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(__file__):
        return out
    tmp = out.replace(".mp4", "_v.mp4")
    cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
    w, h = int(cap.get(3)), int(cap.get(4))
    import cairo
    import math
    rng = np.random.default_rng(7)
    puffs = [(rng.uniform(-0.1, 1.1) * w, rng.uniform(-0.05, 1.05) * h, rng.uniform(0.10, 0.20) * w, rng.uniform(0, 6.3))
             for _ in range(40)]

    def veil(cov, t):
        """cartoon smoke puffs (bb_steam22's order: all rims, then the shade, then the light body); cov 0..1 grows them"""
        col = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(col)
        live = [(x + 160 * t + 20 * math.sin(t * 5 + ph), y - 60 * t, r * cov) for x, y, r, ph in puffs]
        for sh, rgb, dx in ((6, (0.17, 0.12, 0.09), 0), (0, (0.55, 0.55, 0.56), 0), (-1, (0.72, 0.72, 0.72), 1)):
            c.set_source_rgb(*rgb)
            for x, y, r in live:
                if r < 0.03 * w:                              # no specks while they grow
                    continue
                rr = r + sh if sh >= 0 else r * 0.8
                c.arc(x - dx * r * 0.12, y - dx * r * 0.16, max(rr, 1), 0, 2 * math.pi); c.new_sub_path()
            c.fill()
        col.flush()
        return np.ndarray((h, w, 4), np.uint8, col.get_data()).copy()
    wr = cv2.VideoWriter(tmp, cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))
    i = 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        t = i / fps; i += 1
        a = 0.0
        for c in SMOKE_AT:
            u = abs(t - c) / (SMOKE[0] / 2)
            if u < 1:
                a = max(a, SMOKE[1] * (1 - u * u))
        if a > 0:
            v = veil(a / SMOKE[1], t - min(SMOKE_AT, key=lambda c: abs(t - c)))     # drift measured from the cut
            al = v[..., 3:4].astype(np.float32) / 255.0
            f = (f.astype(np.float32) * (1 - al) + v[..., :3].astype(np.float32) * al).astype(np.uint8)
        wr.write(f)
    wr.release()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", src, "-map", "0:v", "-map", "1:a", "-c:v",
                    "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", out], check=True)
    os.remove(tmp)
    return out


def d_shake(src):
    """sequence D's cut with the kick at its bang (D_BANG + D_IN in the cut's own time)"""
    import cv2
    out = src.replace(".mp4", "_kick.mp4")
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(__file__):
        return out
    tmp = out.replace(".mp4", "_v.mp4")
    cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
    w, h = int(cap.get(3)), int(cap.get(4))
    wr = cv2.VideoWriter(tmp, cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))
    t0 = D_IN + D_BANG
    dur, amp, hz, punch = SHAKE
    k = w / 540.0
    i = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        t = i / fps - t0
        if 0 <= t < dur:
            e = math.exp(-t * 7.0)
            dx = amp * k * e * math.sin(2 * math.pi * hz * t)
            dy = amp * k * 0.6 * e * math.cos(2 * math.pi * hz * 0.83 * t)
            z = 1 + punch * max(0.0, 1 - t / 0.25)
            M = np.float32([[z, 0, (1 - z) * w / 2 + dx], [0, z, (1 - z) * h / 2 + dy]])
            fr = cv2.warpAffine(fr, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        wr.write(fr); i += 1
    cap.release(); wr.release()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", out], check=True)
    os.remove(tmp)
    return out


CLIPS = {"1.3": (os.path.join(RW, "shot13", "bb_1_3_v3.mp4"), 0.0, 3.56, False),    # P7 seg 1: animated (bb_shot13)
         "2.1": (os.path.join(RW, "tear21", "bb_2_1_v1.mp4"), 0.0, 2.0, False),
         "2.2": (os.path.join(RW, "steam22", "bb_2_2_v2.mp4"), 0.0, 1.6, False),         # v2: his forearms skin
         "3.1": (os.path.join(RW, "shot31", "bb_3_1_v2.mp4"), 0.0, 1.0, False),       # continuity: Don holds the page
         "5.2": (os.path.join(RW, "robot52", "bb_5_2_v4.mp4"), 0.0, 2.47, True),     # v4: no badge
         "6.2": (os.path.join(RW, "cross62", "bb_6_2_v9.mp4"), 0.0, 2.9, False),     # v9: the Client's forearms skin; v8: she carries the extinguisher (R3), Don holds the page
         "8.1": (os.path.join(RW, "act89", "bb_act89_D.mp4"), D_IN, 11.86, True),     # V4.7: d_cut() in setup
         "5.3": (os.path.join(RW, "keys", "bb_5_3_v1.mp4"), 0.0, 1.64, False),        # P7 seg 3 (bb_shot_keys): eyes glide,
         "5.4": (os.path.join(RW, "keys", "bb_5_4_v1.mp4"), 0.0, 1.60, False),        # "Almost done." mouth
         "7.2": (os.path.join(RW, "keys", "bb_7_2_v1.mp4"), 0.0, 1.00, False),
         "7.3": (os.path.join(RW, "shot73", "bb_7_3_v1.mp4"), 0.0, 1.00, False),
         "2.4": (os.path.join(RW, "shot24", "bb_2_4_v1.mp4"), 0.0, 1.50, False),
         "7.1": (os.path.join(RW, "sign71", "bb_7_1_v1.mp4"), 0.0, 1.75, False),
         "6.3": (os.path.join(RW, "shot63", "bb_6_3_v2.mp4"), 0.0, 0.70, False),      # P7b: behind the throne, Pam in view
         # P7b step 4: 7.3 Father turns away, 2.4 the Client's watch; step 5: 7.1 Runway, Don signs
         "9.5": (os.path.join(RW, "shot95", "bb_9_5_v1.mp4"), 0.0, 2.27, False),      # P7 seg 2: smile to the voice, no badge
         "10.1": (os.path.join(RW, "ext101", "v4", "bb_10_1_v4.mp4"), 0.0, 2.0, False),
         "10.2": (os.path.join(RW, "terrace102", "bb_10_2_v5.mp4"), 0.0, 3.09, False)}    # v4: 1.3s cast, his mouth on "Rest in peace."
DROP = ["8.2", "8.3", "9.1", "9.2", "9.3", "9.4"]
OUT = os.path.join(EP, ("bb_talkboard_v6_9_%s_pre.mp4" % os.environ["BB_MUSIC_TAG"] if os.environ.get("BB_MUSIC_TAG") else "bb_talkboard_v6_13_pre.mp4") if os.environ.get("BB_V5") != "1" else "bb_talkboard_v5.mp4")    # v6 (21 Dec, audits); v5 = P7b.5; v4 = V4.8
SHEET = os.path.join(EP, "bb_talkboard_v3_sheet.png")


def _dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def padded(sid):
    """the clip's span as its own 540 file, the last frame held to the shot's length"""
    clip, a, b, _ = CLIPS[sid]
    os.makedirs(PAD, exist_ok=True)
    out = os.path.join(PAD, "c_%s.mp4" % sid.replace(".", "_"))
    have = _dur(clip) - a
    hold = max(0.0, (b - a) - have)
    vf = "fps=30,scale=540:960" + (",tpad=stop_mode=clone:stop_duration=%.3f" % hold if hold > 1e-3 else "")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-i", clip, "-t", str(b - a), "-vf", vf,
                    "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", out], check=True)
    return out, b - a


def clip_sound(sid):
    clip, a, b, has = CLIPS[sid]
    if not has:
        return None
    import soundfile as sf
    w = os.path.join(PAD, "a_%s.wav" % sid.replace(".", "_"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-i", clip, "-t", str(b - a), "-vn", "-ac", "1",
                    "-ar", str(B.SR), w], check=True)
    x, _ = sf.read(w)
    return x.astype(np.float32)


def siren_bed(mix, st, SR):
    """10.1's wind and far siren (bb_ext101.sound_v3's recipe), on through 10.2 under Father's line"""
    t0 = st["10.1"]["t"]; t1 = st["10.2"]["t"] + st["10.2"]["len"]
    n = int((t1 - t0) * SR)
    tt = np.arange(n) / SR
    rng = np.random.default_rng(7)
    w = rng.standard_normal(n)
    for _ in range(3):
        w = np.convolve(w, np.ones(60) / 60, mode="same")
    w *= 0.55 + 0.45 * np.sin(2 * math.pi * 0.35 * tt + 1.0)
    w /= np.abs(w).max()
    f = 760 + 180 * np.sin(2 * math.pi * 0.9 * tt)
    ph = 2 * math.pi * np.cumsum(f) / SR
    s = 0.6 * np.sin(ph) + 0.25 * np.sin(2 * ph)
    s = np.convolve(s, np.ones(8) / 8, mode="same")
    s *= np.clip(tt / 0.6, 0, 1)
    d2 = st["10.2"]["t"] - t0
    wind_g = np.where(tt < d2, 1.0, np.clip(1 - (tt - d2) / 0.6, 0.25, 1))            # the wind drops under 10.2
    siren_g = np.where(tt < d2, 1.0, 0.55) * np.clip((t1 - t0 - tt) / 0.8, 0, 1)       # quieter under the line, out
    bed = 0.30 * w * wind_g * 0.6 + 0.09 * s * siren_g
    i = int(t0 * SR)
    mix[i:i + n] += bed[:max(0, len(mix) - i)].astype(np.float32) * 0.8


# audit 19 Dec (7.5/10; Tomas: "Tvarkom", without the opening and sequence D):
CAMS = {"2.3": (715, 300, 2.7), "2.4": (715, 300, 2.7),        # medium two-shot: the floor under the feet cut away
        "5.3": (788, 350, 3.2), "5.4": (788, 350, 3.2),        # Don medium, the dial over his shoulder
        "7.1": (788, 350, 3.2), "7.2": (788, 340, 2.9),
        "3.1i": (821, 270, 10.0), "5.5": (821, 270, 10.0)}       # the dial inserts: the dial fills the frame
LENS = {"1.3": 4.6, "7.3": 1.0,
        # R10 (people test, both viewers: the middle is slow): the still keys without a line, shorter
        "2.4": 2.2, "4.1": 1.8, "5.4": 1.6, "6.3": 1.0, "7.1": 1.3}                                 # 7.3: the whine stops dead, Father looks away (1.6 -> 1.0)                                             # to the end of Father's line (+0.1 s)
CUPS = ((776, 240), (791, 240))                                 # the two cups on the machine's top (world, set)


def rattle(c, sid, heads):
    """stage 2 of the build-up, 2.4's second half: the cups shake, the steam thickens (before 3.1's shudder)"""
    if sid != "2.4" or B.PHASE[0] != "rattle":
        return
    c.save()
    c.set_line_cap(1)
    for x, y in CUPS:                                       # shake marks either side of each cup
        c.set_source_rgba(0.15, 0.12, 0.10, 0.9); c.set_line_width(0.9)
        for sx in (-1, 1):
            for j in range(2):
                ox = x + sx * (6 + 2.5 * j)
                c.move_to(ox, y - 5 + j); c.curve_to(ox + sx * 1.5, y - 2, ox - sx * 1.5, y + 1, ox, y + 4 - j); c.stroke()
    for i, (dx, dy, r) in enumerate(((0, -16, 7), (8, -24, 9), (-4, -33, 10), (10, -40, 8))):    # thick steam
        x, y = (CUPS[0][0] + CUPS[1][0]) / 2 + dx, CUPS[0][1] + dy
        c.set_source_rgba(0.25, 0.22, 0.2, 0.9); c.arc(x, y, r + 0.9, 0, 6.3); c.fill()
    for i, (dx, dy, r) in enumerate(((0, -16, 7), (8, -24, 9), (-4, -33, 10), (10, -40, 8))):
        x, y = (CUPS[0][0] + CUPS[1][0]) / 2 + dx, CUPS[0][1] + dy
        c.set_source_rgba(0.97, 0.97, 0.97, 1); c.arc(x, y, r, 0, 6.3); c.fill()
    c.restore()


def foley(mix, st, SR):
    """the audit's missing sounds: the tape ripped up (2.1, 0-0.45 s), the wad's tap (2.1, 1.7 s), the cups
    rattling (2.4's second half through 3.1, growing), one piece of debris landing after the bang (sequence D 0.69 s
    + 1.3 s)"""
    rng = np.random.default_rng(23)

    def put(t, x):
        i = int(t * SR); mix[i:i + len(x)] += x[:max(0, len(mix) - i)].astype(np.float32)
    # V4.1: the stamp's hit, with the punch-in (a short low thud and a slap)
    if STAMP_IN[0] is not None:
        n = int(0.18 * SR); tt = np.arange(n) / SR
        hit = (np.sin(2 * np.pi * 90 * tt) * np.exp(-tt / 0.05) + rng.normal(0, 1, n) * np.exp(-tt / 0.012) * 0.6)
        put(st["1.2"]["t"] + STAMP_IN[0], hit * 0.22)
    # the rip: a dry tearing noise, bright, with a ragged envelope
    n = int(0.45 * SR); tt = np.arange(n) / SR
    rip = rng.normal(0, 1, n) * (0.35 + 0.65 * (rng.random(n // 220 + 1).repeat(220)[:n] > 0.35))
    rip = np.convolve(rip, [1, -0.95], "same") * np.minimum(1, tt / 0.03) * np.exp(-tt / 0.35)
    put(st["2.1"]["t"], rip * 0.16)
    # the wad on the floor: a soft tap
    n = int(0.12 * SR); tt = np.arange(n) / SR
    put(st["2.1"]["t"] + 1.7, (np.sin(2 * np.pi * 180 * tt) + 0.4 * rng.normal(0, 1, n)) * np.exp(-tt / 0.025) * 0.10)
    # the Client's watch: two soft ticks while he looks at it (script v6 2.4: "a tick")
    for dt in (0.25, 0.75):
        n = int(0.02 * SR); tt = np.arange(n) / SR
        put(st["2.4"]["t"] + dt, np.sin(2 * np.pi * 4200 * tt) * np.exp(-tt / 0.003) * 0.05)
    # the cups: ceramic ticks, faster and louder from 2.4's last third to the end of 3.1
    t0 = st["2.4"]["t"] + st["2.4"]["len"] * 2 / 3
    t1 = st["3.1"]["t"] + st["3.1"]["len"]
    t = t0
    while t < t1:
        k = (t - t0) / (t1 - t0)
        n = int(0.03 * SR); tt = np.arange(n) / SR
        f = rng.uniform(2600, 3600)
        tick = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.51 * tt)) * np.exp(-tt / 0.006)
        put(t, tick * (0.03 + 0.07 * k))
        t += 1.0 / (9 + 16 * k) * rng.uniform(0.7, 1.3)
    # P7b step 5: the APPROVED stamp on 7.1's page, the same thud as the opening's stamp, a little drier
    n = int(0.16 * SR); tt = np.arange(n) / SR
    hit = (np.sin(2 * np.pi * 110 * tt) * np.exp(-tt / 0.04) + rng.normal(0, 1, n) * np.exp(-tt / 0.01) * 0.5)
    put(st["7.1"]["t"] + STAMP71_AT, hit * 0.2)
    # P7b step 6: a sub thump under the clip's bang (weight, felt more than heard)
    if SHAKE_ON[0]:
        n = int(0.6 * SR); tt = np.arange(n) / SR
        f = 70 * np.exp(-tt / 0.12) + 38
        thump = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.16) * np.minimum(1, tt / 0.004)
        put(st["8.1"]["t"] + D_BANG, thump * 0.5)
    # the debris: one metal piece lands, rings short
    b = st["8.1"]["t"] + D_BANG + 1.3 - (0.13 if D_CUT_ON[0] else 0.0)   # the debris after the flash (0.13 s shorter)
    n = int(0.5 * SR); tt = np.arange(n) / SR
    clank = (np.sin(2 * np.pi * 870 * tt) + 0.6 * np.sin(2 * np.pi * 1390 * tt) + 0.3 * np.sin(2 * np.pi * 2210 * tt)) \
        * np.exp(-tt / 0.09) + rng.normal(0, 1, n) * np.exp(-tt / 0.01) * 0.8
    put(b, clank * 0.09)


# P7b step 3 (20 Dec, Tomas "proceed"): the machine escalates by sound, under the still shots of the middle: a motor hum
# from the first amber (3.1i) that grows rougher, a warning beep that speeds up and rises (amber 1/s at 1.1 kHz -> red
# 4/s at 1.7 kHz from 5.5), one relay clack on each dial insert; all of it dead at 7.3 (the silence before the bang is
# kept). Ducked under every line (-9 dB) so no word is masked. Opt-in: MACHINE_SOUND[0] False draws the old mix.
MACHINE_SOUND = [True]


SFX_V7 = [V6[0]]       # 21 Dec, the sound stage (grill): room tone under everything, the dials' takes, debris after


def sfx_v7(mix, st, SR):
    """room tone under the whole film (no digital zero, motion_gate M2, lesson 285); the dial takes' sounds on their
    own frames (bb_shot_dial v2 KEYS/SLAMS: 3.1i "fwip - tik", 5.5 "KLAK - trrr - tik"); soot and grit trickling
    down after the bang"""
    if not SFX_V7[0]:
        return
    rng = np.random.default_rng(71)
    n = len(mix)
    w = rng.standard_normal(n)                                         # room tone: soft brown-ish air, a faint 50 Hz
    w = np.cumsum(w); w -= np.convolve(w, np.ones(4801) / 4801, mode="same")
    w /= np.abs(w).max() + 1e-9
    tt = np.arange(n) / SR
    tone = 0.034 * w + 0.002 * np.sin(2 * math.pi * 50 * tt)        # about -48 dBFS RMS, under everything
    mix += tone.astype(np.float32)

    def put(t, x, g=1.0):
        i = int(t * SR)
        if i < n:
            mix[i:i + len(x)] += (x[:n - i] * g).astype(np.float32)

    def click(dur=0.012, f=3200, g=0.5):
        k = int(dur * SR); u = np.arange(k) / SR
        return (np.sin(2 * math.pi * f * u) * 0.6 + rng.standard_normal(k) * 0.4) * np.exp(-u / (dur / 4)) * g

    def klak(g=0.6):
        k = int(0.16 * SR); u = np.arange(k) / SR
        x = rng.standard_normal(k) * np.exp(-u / 0.006) * 0.8
        x += (np.sin(2 * math.pi * 1250 * u) + 0.6 * np.sin(2 * math.pi * 2730 * u) + 0.3 * np.sin(2 * math.pi * 410 * u)) \
            * np.exp(-u / 0.05)
        return x * g

    def fwip(dur=0.11, g=0.35):
        k = int(dur * SR); u = np.arange(k) / SR
        f = 600 + 4200 * (u / dur) ** 1.5
        x = rng.standard_normal(k) * np.sin(2 * math.pi * np.cumsum(f) / SR)
        return x * np.sin(math.pi * u / dur) ** 2 * g
    fr = 1 / 30.0
    a = st["3.1i"]["t"]
    put(a + 3 * fr, fwip())                                            # the swing up
    put(a + 6 * fr, click(0.02, 2400, 0.35))                           # the overshoot's tick
    put(a + 15 * fr, click(0.012, 3600, 0.22))                         # it settles: "tik"
    b = st["5.5"]["t"]
    put(b + 1 * fr, fwip(0.06, 0.3))
    put(b + 2 * fr, klak(0.55)); put(b + 6 * fr, klak(0.4))              # KLAK, KLAK
    for k in range(7 * 2, 12 * 2 + 1):                                 # trrr: the needle buzzing on the stop
        put(b + k * fr / 2, click(0.008, 2900 + 200 * (k % 2), 0.16))
    put(b + 19 * fr, click(0.02, 2200, 0.32))                          # the small last slam: "tik"
    d = st["8.1"]["t"] + 1.2                                           # after the bang: grit and soot trickling
    for i in range(70):
        tt_ = d + rng.exponential(1.1)
        if tt_ < st["9.5"]["t"] + 2.0:
            put(tt_, click(rng.uniform(0.004, 0.02), rng.uniform(1500, 5000), rng.uniform(0.03, 0.12)))


MUSIC = [os.environ.get("BB_MUSIC") or (os.path.join(EP, "music", "bed_3.mp3") if V6[0] else None)]
# 21 Dec, the grill: one bed, cut dead at the bang, back softly on the roof. Tomas picked m3 (bed_3.mp3, his
# "E17_bed_3.mp3" from Runway), "+3 % louder": x1.03 on the bed
MUSIC_DB = [-34.0 + 20 * math.log10(1.03)]  # the bed's RMS (dBFS) where nobody speaks; -9 dB more under every line


def music_bed(mix, st, SR):
    """the chosen Runway bed (a 45 s mp3, BB_MUSIC): from 0:00 to the bang's first frame (cut dead, 20 ms), nothing
    through the explosion, back on 10.1 (the roof) with a 0.8 s fade-in, out over the last 0.3 s (the loop's seam);
    ducked 9 dB under the lines (lessons 107, 390, 429)"""
    if not MUSIC[0]:
        return
    import soundfile as sf
    wav = os.path.join(PAD, "music_bed.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", MUSIC[0], "-ac", "1", "-ar", str(SR), wav], check=True)
    x, _ = sf.read(wav)
    x = x.astype(np.float32)
    x *= 10 ** (MUSIC_DB[0] / 20) / (np.sqrt((x[:SR * 30] ** 2).mean()) + 1e-9)
    n = len(mix)
    bed = np.zeros(n, np.float32); bed[:min(n, len(x))] = x[:n]
    g = np.zeros(n, np.float32)
    cut, back = int(st["8.1"]["t"] * SR), int(st["10.1"]["t"] * SR)
    g[:cut] = 1.0
    fo = int(0.02 * SR); g[cut - fo:cut] = np.linspace(1, 0, fo)
    fi = int(0.8 * SR); g[back:] = 0.7; g[back:back + fi] = np.linspace(0, 0.7, fi)
    duck = np.ones(n, np.float32)
    for sid, sh in st.items():
        if sh.get("len", 1) <= 0:                            # a dropped shot: its lines are not in the film
            continue
        for ln in sh.get("lines", []):
            w = os.path.join(B.VOX, "%s_%s.wav" % (ln["id"], ln["take"]))
            d = sf.info(w).duration
            a = int((sh["t"] + ln["at"] - 0.12) * SR); b = int((sh["t"] + ln["at"] + d + 0.15) * SR)
            duck[max(0, a):min(n, b)] = np.minimum(duck[max(0, a):min(n, b)], 10 ** (-9 / 20))
    k = int(0.12 * SR)
    duck = np.convolve(duck, np.ones(k) / k, mode="same").astype(np.float32)   # the ramps
    mix += bed * g * duck


def machine_sound(mix, st, SR):
    if not MACHINE_SOUND[0]:
        return
    import soundfile as sf
    t0, tr, t1 = st["3.1i"]["t"], st["5.5"]["t"], st["7.3"]["t"]
    n = int((t1 - t0) * SR); tt = np.arange(n) / SR; T = tt + t0
    k = np.clip((T - t0) / (t1 - t0), 0, 1)                               # 0 -> 1 across the middle
    red = (T >= tr).astype(float)
    f0 = 52 + 10 * k                                                     # the motor: a low buzz, odd harmonics
    ph = 2 * np.pi * np.cumsum(f0) / SR
    hum = sum(np.sin(h * ph) / h for h in (1, 3, 5, 7))
    hum *= 1 + (0.15 + 0.5 * k) * np.sin(2 * np.pi * (3 + 6 * k) * tt)  # the wobble grows faster and deeper
    bed = hum * (0.012 + 0.030 * k ** 1.3)
    beep = np.zeros(n)                                                   # the warning beep
    t = 0.15
    while t < (t1 - t0) - 0.05:
        isred = (t0 + t) >= tr
        f, ln_, a = (1700, 0.06, 0.05) if isred else (1100, 0.09, 0.035)
        i = int(t * SR); m = min(int(ln_ * SR), n - i); u = np.arange(m) / SR
        beep[i:i + m] += np.sign(np.sin(2 * np.pi * f * u)) * 0.5 * a * np.minimum(1, (ln_ - u) / 0.01) * np.minimum(1, u / 0.004)
        t += (0.25 if isred else 0.95) * (1 - 0.25 * (t / (t1 - t0)))
    for sid in ("3.1i", "5.5"):                                          # the relay on each dial insert
        i = int((st[sid]["t"] - t0) * SR); m = int(0.05 * SR); u = np.arange(m) / SR
        rng = np.random.default_rng(31)
        beep[i:i + m] += (rng.normal(0, 1, m) * np.exp(-u / 0.006) + np.sin(2 * np.pi * 400 * u) * np.exp(-u / 0.02)) * 0.06
    x = bed + beep
    g = np.ones(n)                                                       # duck under the lines
    for s in st.values():
        for ln in s["lines"]:
            a_ = s["t"] + ln["at"] - t0
            d_ = len(sf.read(os.path.join(B.VOX, "%s_%s.wav" % (ln["id"], ln["take"])))[0]) / SR
            i0, i1 = int((a_ - 0.05) * SR), int((a_ + d_ + 0.1) * SR)
            if i1 > 0 and i0 < n:
                g[max(0, i0):min(n, i1)] = 0.35
    g = np.convolve(g, np.ones(int(0.03 * SR)) / int(0.03 * SR), "same")
    x *= g
    x[-int(0.004 * SR):] *= np.linspace(1, 0, int(0.004 * SR))          # dead at 7.3: a 4 ms edge, no fade
    i = int(t0 * SR); mix[i:i + n] += x[:max(0, len(mix) - i)].astype(np.float32)


# P7 segment 1 (20 Dec, Tomas: "Animate segment 1 now"): the opening takes with the Client's forearms and hands as
# skin (bb_arms_rw.py), as every code shot draws him (ARMS_SKIN)
ARMS_RW = [True]


def _arms(p):
    import bb_arms_rw as AR
    q = p.replace(".mp4", "_arms2.mp4" if AR.V2[0] else "_arms.mp4")
    q3 = p.replace(".mp4", "_arms3.mp4")                     # v6 (21 Dec, A): his oil smudges in the takes too
    if V6[0] and os.path.exists(q3):
        q = q3
    return q if ARMS_RW[0] and os.path.exists(q) else p


# ---- V4.1 the opening (process v1.2 §7; 20 Dec, Tomas: "įžanga užsitęsia"): 12.8 s -> ~8.3 s ------------------
TAKES = os.path.join(RW, "takes")
LIGHT = (_arms(os.path.join(TAKES, "rw_light_v1_seedance_4s_lips.mp4")),   # _lips: opening v2's mouth on the cigar
 [(0.0, 2.0, 2.5)])     # the bill already burning at
# its first frame; the cigar lit and the arm down, at 2x (2.4 s -> 1.0 s)
DROP_TAKE = (_arms(os.path.join(TAKES, "rw_v3_seedance_8s_lips.mp4")),     # (bb_lips, 19 Dec), lost in V4.1
                          # 1.2: (in, out, speed)
             [(1.1, 2.4, 2.6 if V6[0] else 2.2),    # the bill let go, falling (on the shoe at ~2.3)
              (2.4, 4.3, 5.0 if V6[0] else 2.4),    # it burns at his shoe; his eyes go down to it (EYES), the rest of him deadpan
                                  # (v6, 21 Dec, audits: "3-6 s dead": x2.4 -> x4.0)
              (4.3, 5.2, 1.5 if V6[0] else 1.15)])   # (v6: x1.15 -> x1.5)  # the stamp (at 4.75); the second stamp and the puff cut (Tomas: "dar šiek tiek
                                  # lėtokai", 20 Dec)
EYES = (2.55, 4.5, [(326, 386, 358, 412), (364, 386, 398, 412)], (-0.22, 0.32))   # take time, eye boxes (540),
# the pupils' shift (of the white's width, height): down and to his right foot (the fire), Tomas: "client gali reaguoti
# akimis į ugnį"
PUNCH = (4.62, 10, 1.35, (0.58, 0.78)) if not V6[0] else (4.62, 10, 1.9, (0.741, 0.737))   # v6.12: 3 of 3 cold
# viewers read the half Father at the left edge as a glitch: x1.9 on the shoe and his legs, Father wholly out of frame  # 1.2's stamp: 10 frames (0.33 s; 4 read as a glitch to both cold viewers) pushed in x1.3 on the shoe (frame-relative centre)
LINE_AT = {"1.3_father": 1.27, "2.3_robot": 0.2}   # 2.3: the page already handed (20 Dec): the line sooner         # "He never pays for anything." 0.15 s after "I will kill him." (was 0.5 s)
LENS["1.3"] = 1.27 + 2.19 + 0.1     # 20 Dec: take D (1.12), Tomas "per lėtai" (was B, 2.87)
# P7b step 2 (20 Dec, Tomas "do 2-6 step by step"): cut before animating, only the still keys without a line in the
# middle; nothing that carries the cause (7.1, 7.3, the dial inserts, 6.2 Pam) is touched
CUT_P7B = {"2.3": 1.75, "2.4": 1.5, "3.2": 0.75, "5.4": 1.2, "6.3": 0.7, "7.1": 1.75}   # 7.1: the Runway signing + the stamp (step 5)
# P7b.2 (21 Dec, Tomas "proceed"): the two new lines, heard 3/3 alone. The timing file is v3 with these two lines added
# (nothing else in it changes): 2.3 the Client "Sign here." (0.1 s) before the robot's line (moved 0.2 -> 0.95), the
# shot 1.75 -> 2.47; 7.1 Don "Done." at 1.2 s, the stamp landing on it (1.40). Opt-in: P7B2_LINES[0] False = v3.
P7B2_LINES = [True]
P7B2_AT = {"2.3_client": 0.1, "2.3_robot": 0.95, "7.1_don": 1.2}
if P7B2_LINES[0]:
    CUT_P7B["2.3"] = 0.95 + 1.42 + 0.1
    LINE_AT.update({"2.3_robot": P7B2_AT["2.3_robot"]})
STAMP71_AT = 1.40                       # bb_shot71.STAMP_AT: the APPROVED stamp lands, a thud
LENS.update(CUT_P7B)
CLIPS["5.4"] = CLIPS["5.4"][:2] + (CUT_P7B["5.4"],) + CLIPS["5.4"][3:]


def _eyes_down(im, boxes, shift):
    """repaint the pupils inside each eye's white, moved by shift (fractions of the white's size)"""
    from PIL import Image, ImageDraw
    a = np.asarray(im).astype(int)
    out = im.copy()
    for x0, y0, x1, y1 in boxes:
        reg = a[y0:y1, x0:x1]
        white = (reg.sum(2) > 640) & (np.abs(reg[..., 0] - reg[..., 2]) < 40)
        if white.sum() < 12:
            continue
        ys, xs = np.where(white)
        wx0, wx1, wy0, wy1 = xs.min(), xs.max(), ys.min(), ys.max()
        pup = (reg.sum(2) < 420) & (ys.min() <= np.arange(reg.shape[0])[:, None]) & (np.arange(reg.shape[0])[:, None] <= ys.max())
        pup &= (np.arange(reg.shape[1])[None, :] >= wx0) & (np.arange(reg.shape[1])[None, :] <= wx1)
        eye = ndimage.binary_fill_holes(ndimage.binary_closing(white | pup, iterations=1))
        Z = 4
        patch = Image.new("RGBA", ((x1 - x0) * Z, (y1 - y0) * Z), (0, 0, 0, 0))
        d = ImageDraw.Draw(patch)
        w, h = (wx1 - wx0 + 1), (wy1 - wy0 + 1)
        cx = (wx0 + wx1) / 2 + shift[0] * w; cy = (wy0 + wy1) / 2 + shift[1] * h
        r = max(2.6, h * 0.58)
        d.ellipse(((cx - r) * Z, (cy - r) * Z, (cx + r) * Z, (cy + r) * Z), fill=(110, 70, 40, 255))
        d.ellipse(((cx - r * 0.5) * Z, (cy - r * 0.5) * Z, (cx + r * 0.5) * Z, (cy + r * 0.5) * Z), fill=(30, 20, 15, 255))
        patch = patch.resize((x1 - x0, y1 - y0), Image.LANCZOS)
        base = Image.fromarray(np.where(eye[..., None], np.array([250, 248, 240]), reg).astype(np.uint8))
        clip = Image.fromarray((eye * 255).astype(np.uint8))
        pa = np.asarray(patch).copy(); pa[..., 3] = (pa[..., 3] * (np.asarray(clip) / 255.0)).astype(np.uint8)
        base = base.convert("RGBA"); base.alpha_composite(Image.fromarray(pa))
        out.paste(base.convert("RGB"), (x0, y0))
    return out


FIRE_BIG = [V6[0]]     # v6.12 (21 Dec, 3 of 3 cold viewers took the burning bill for a cigarette; Tomas: "ugnį didinam")


def _big_fire(im, tt):
    """the take's own little flame found by its colour (hot orange-yellow) and a cartoon fire drawn over it, ~3x as
    tall, three tongues (red, orange, yellow), flickering, rooted where the take's flame is"""
    import cairo
    import cv2
    a = np.asarray(im).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    hot = (r > 220) & (g > 90) & (g < 215) & (b < 90) & (r - b > 150)
    hot[:490] = False                     # not his lit cigar at the mouth (y ~420-470): the bill from his hand down
    n, lab, st, cen = cv2.connectedComponentsWithStats(hot.astype(np.uint8), 8)
    if n < 2:
        return im
    i = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    if st[i, cv2.CC_STAT_AREA] < 18:          # his ring (4-13 px) is not a fire
        return im
    x, y, w, h = st[i, 0], st[i, 1], st[i, 2], st[i, 3]
    bx, by = x + w / 2.0, y + h                                         # the flame's root
    H = max(26.0, 3.0 * h) * (1 + 0.12 * math.sin(tt * 31) + 0.08 * math.sin(tt * 53))
    W = max(10.0, 1.6 * w)
    rgba = np.dstack([a[..., 2], a[..., 1], a[..., 0], np.full(a.shape[:2], 255, np.int16)]).astype(np.uint8).copy()
    srf = cairo.ImageSurface.create_for_data(rgba, cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4)
    c = cairo.Context(srf)
    for k, (col, sw, sh, dx) in enumerate((((0.86, 0.16, 0.08), 1.0, 1.0, 0.0), ((1.0, 0.55, 0.10), 0.72, 0.78, 0.0),
                                          ((1.0, 0.86, 0.25), 0.40, 0.48, 0.0))):
        for j, off in enumerate((-0.32, 0.0, 0.30)):                     # three tongues
            hh = H * sh * (0.75 if j != 1 else 1.0) * (1 + 0.15 * math.sin(tt * (23 + 7 * j) + j))
            ww = W * sw * 0.55
            xx = bx + off * W * sw + 2 * math.sin(tt * 19 + j)
            c.set_source_rgb(*col)
            c.move_to(xx - ww, by)
            c.curve_to(xx - ww * 1.1, by - hh * 0.45, xx - ww * 0.2, by - hh * 0.7, xx + 1.5 * math.sin(tt * 17 + j), by - hh)
            c.curve_to(xx + ww * 0.3, by - hh * 0.6, xx + ww * 1.1, by - hh * 0.4, xx + ww, by)
            c.close_path(); c.fill()
    from PIL import Image
    out = np.ndarray((im.height, im.width, 4), np.uint8, srf.get_data())
    return Image.fromarray(out[..., [2, 1, 0]].copy())


def _ramp(spec, name, punch=None, eyes=None):
    """a take re-timed by segments (in, out, speed) at 30 fps, 540; returns (path, length, take time -> output time)"""
    clip, segs = spec
    tmp = os.path.join(PAD, "ramp_" + name); os.makedirs(tmp, exist_ok=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", clip, "-vf", "fps=30,scale=540:960",
                    os.path.join(tmp, "src_%04d.png")], check=True)
    from PIL import Image
    src = sorted(f for f in os.listdir(tmp) if f.startswith("src_"))
    out, tmap, t_out = [], [], 0.0
    for a, b, sp in segs:
        n = int(round((b - a) / sp * 30))
        for i in range(n):
            tt = a + i * sp / 30.0
            out.append((min(len(src) - 1, int(round(tt * 30))), tt))
        tmap.append((a, b, sp, t_out)); t_out += n / 30.0
    for j, (fi, tt) in enumerate(out):
        im = Image.open(os.path.join(tmp, src[fi])).convert("RGB")
        if eyes and eyes[0] <= tt <= eyes[1]:
            im = _eyes_down(im, eyes[2], eyes[3])
        if FIRE_BIG[0]:
            im = _big_fire(im, tt)
        if punch and abs(tt - punch[0]) < punch[1] / 2 / 30.0 * 1.0 + 1e-6 or (punch and 0 <= (tt - punch[0]) < punch[1] / 30.0):
            z = punch[2]; cx, cy = punch[3][0] * 540, punch[3][1] * 960
            w, h = 540 / z, 960 / z
            x0 = min(max(0, cx - w / 2), 540 - w); y0 = min(max(0, cy - h / 2), 960 - h)
            im = im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((540, 960), Image.LANCZOS)
        im.save(os.path.join(tmp, "o_%04d.png" % j))
    mp = os.path.join(PAD, "open_%s.mp4" % name)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", os.path.join(tmp, "o_%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", mp], check=True)

    def to_out(t):
        for a, b, sp, t0 in tmap:
            if a <= t <= b:
                return t0 + (t - a) / sp
        return None
    return mp, len(out) / 30.0, to_out


def opening():
    """V4.1: the two takes re-timed; 1.2's stamp time in the new clip for the board's crackle and the hit"""
    p1, l1, _ = _ramp(LIGHT, "1_1a")
    p2, l2, to2 = _ramp(DROP_TAKE, "1_2", PUNCH, EYES)
    B.RUNWAY["1.1a"] = (p1, 0.0, l1, None)
    B.RUNWAY["1.2"] = (p2, 0.0, l2, to2(4.75))     # the stamp param is the clip's own time: the crackle stops there
    STAMP_IN[0] = to2(4.75)
    return l1, l2


STAMP_IN = [None]
OPENING_V41 = [True]


# V4.5 (20 Dec, Tomas: "darom"): reactions by the eyes only, 2-3 keys per still shot (the 2.4 method); no new
# gesture, no face covered. look = (x right, y down). A shot's keys split it evenly; its bubble runs across them.
EYES_V45 = [True]
EYE_KEYS = {          # after the eyes audit (8.2/10, Tomas "taip"): gaze at the real thing, uneven keys, faces
    "1.3": {"Client": [(-0.7, 0.0), (0.0, 0.0), (0.0, 0.0)],         # his line at Father; then front, deadpan
            "Father": [(-0.8, 0.0), (-0.8, 0.0), (0.8, 0.0)]},       # away while he says it; at the Client at the end
    "2.3": {"Don": [(-0.6, 0.8), (-1.0, -0.3), (-0.6, 0.8)],         # the OFFER (low left, in the Client's hand), him, it
            "Client": [(1.0, 0.2), (1.0, 0.2), (0.7, -0.7)]},        # Don, Don, the machine up behind him
    "3.2": {"Father": [(1.0, 0.0), ((0.0, 0.0), "brow")]},           # at Don (off right); then front, the brow up
    "4.1": {"Sofía": [(-1.0, 0.0), (-1.0, 0.1), (0.4, 0.6)]},      # CARD41: the robot all through, a little down at the end
    "5.1": {"Don": [(0.0, 0.5), ((-0.7, -0.7), "shock"), (0.0, 0.5)]},      # the page; up at the Client's "Unplug it.", shocked
    "5.3": {"Don": [(0.0, 0.6), (0.0, 0.0), (0.0, 0.6)]},            # the page; up on "Almost done."; the page
    "5.4": {"Don": [(0.0, 0.6), (-1.0, 0.0), (0.0, 0.6)]},           # the page, LEFT to Father (off frame), the page
    "7.2": {"Don": [((0.0, 0.6), "pleased"), (-1.0, -0.2)]},      # signed: pleased (eyes shut); then eyes open, up LEFT for Father (smug shuts them too)
    "7.3": {"Father": [(1.0, 0.0), (-1.0, 0.0), (-0.6, 0.8)]},       # at Don, away LEFT, down (D9, kept)
}
EYE_W = {"4.1": [0.5, 0.25, 0.25], "1.3": [0.3, 0.4, 0.3], "2.3": [0.35, 0.25, 0.4], "3.2": [0.4, 0.6], "5.1": [0.4, 0.25, 0.35],
         "5.3": [0.35, 0.25, 0.4], "5.4": [0.4, 0.2, 0.4], "7.3": [0.25, 0.35, 0.4]}   # Don quick, Father slow
EYE_CUR = [None]


def eye_keys():
    import tr_set
    for sid, d in EYE_KEYS.items():
        n = max(len(v) for v in d.values())
        B.SPLIT[sid] = ["e%d" % i for i in range(n)]

    B.SPLIT_W.update(EYE_W)

    def _key(who):
        d = EYE_KEYS.get(EYE_CUR[0], {}).get(who)
        ph = B.PHASE[0]
        if not d or not (isinstance(ph, str) and ph.startswith("e")):
            return None
        v = d[min(int(ph[1:]), len(d) - 1)]
        return v if isinstance(v[0], tuple) else (v, None)

    def _look(who, default):
        v = _key(who)
        return v[0] if v else default

    def _face(who):
        v = _key(who)
        return v[1] if v else None
    import bb_board_hands as BH
    import dh_cast as dc
    BH.FACE_FN[0] = _face
    keep_cast = B.P._cast_fn

    def cast_fn(who, mark, look):
        d = keep_cast(who, mark, _look(who, look))
        fc = _face(who)
        if who != "Father" or not fc:
            return d

        def d2(k):                                            # Father's rig takes the face; the seated pose does not pass it
            keep_f = dc.father
            dc.father = lambda *a, **kw: keep_f(*a, **{**kw, "face": kw.get("face", fc)})
            try:
                return d(k)
            finally:
                dc.father = keep_f
        return d2
    B.P._cast_fn = cast_fn
    keep_key = B.key_image

    def key_image(sid):
        EYE_CUR[0] = sid
        if V6[0]:                                             # v6.12: DON shifted only where its arrow stays off frame
            import ps_set as _ps
            _ps.MARK_DX[0] = 0 if sid == "4.1" else -34
        if sid == "1.3":                                      # the terrace cast is built once in tr_set: rebuild it
            keep_t0 = tr_set.CAST["T0"]
            tr_set.CAST["T0"] = [("Client", tr_set._client(tr_set.MARKS["client"][0], tr_set.MID,
                                                           look=_look("Client", (-0.7, 0.0)))),
                                 ("Father", tr_set._father(tr_set.MARKS["father"][0], tr_set.MID,
                                                           look=_look("Father", (-0.8, 0.0))))]
            try:
                return keep_key(sid)
            finally:
                tr_set.CAST["T0"] = keep_t0
        return keep_key(sid)
    B.key_image = key_image


ARMS_SKIN_V45 = [True]


def legs21(out):
    """0:07 (Tomas: "dingo dad kojos"): the 2.1 take kept Father's jacket and the chair but lost his legs. Drawn here as
    two trouser legs and shoes standing behind the folding chair (he grips its arms), the chair's grey metal kept in
    front (masked from the take's own frame); the take's camera does not move, so one layer serves every frame."""
    import cairo
    import numpy as np
    from scipy import ndimage
    from PIL import Image
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); c = cairo.Context(s_)
    ink, tr, sh = (0.10, 0.08, 0.08), (0.12, 0.12, 0.14), (0.07, 0.06, 0.06)

    def poly(p, col):
        c.new_path(); c.move_to(*p[0])
        for q in p[1:]:
            c.line_to(*q)
        c.close_path(); c.set_source_rgb(*col); c.fill_preserve()
        c.set_source_rgb(*ink); c.set_line_width(1.8); c.set_line_join(1); c.stroke()
    poly([(236, 498), (262, 498), (260, 592), (240, 592)], tr)
    poly([(266, 498), (292, 498), (290, 592), (270, 592)], tr)
    for x0 in (236, 268):
        c.save(); c.translate(x0 + 11, 596); c.scale(15, 6); c.arc(0, 0, 1, 0, 6.283); c.restore()
        c.set_source_rgb(*sh); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(1.6); c.stroke()
    buf = np.ndarray((960, s_.get_stride() // 4, 4), np.uint8, s_.get_data())[:, :540]
    lay = buf[..., [2, 1, 0, 3]].copy()
    fr = os.path.join(PAD, "_21_frame.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.0", "-i", CLIPS["2.1"][0], "-frames:v", "1",
                    "-vf", "scale=540:960", fr], check=True)
    f = np.asarray(Image.open(fr).convert("RGB")).astype(int)
    chair = (np.ptp(f, axis=2) < 16) & (f[..., 0] > 140) & (f[..., 0] < 215)
    chair = ndimage.binary_dilation(ndimage.binary_opening(chair, iterations=1), iterations=1)
    lay[chair, 3] = 0
    Image.fromarray(lay, "RGBA").save(out)
    return out


LEGS21_ON = [True]
SCOOT_ON = [True]


def scoot(c, sid, heads):
    """3.3's first beat (Tomas: "fizika, kaip dad važinėja ant kėdės" -> A): the cut keeps the chair gag, and its first
    frames show how he got there: speed lines back toward mark 1 and a dust trail on the floor behind the chair"""
    if sid != "3.3" or B.PHASE[0] != "trail":
        return
    import random
    rnd = random.Random(33)
    (x1, f1), (x2, f2) = B.P.M["chair1"], B.P.M["chair2"]
    dx, dy = x2 - 462.0, f2 - 418.0                  # the lines were drawn for mark 2 at (462, 418)
    ang = math.atan2(f1 - f2, x1 - x2)               # back toward mark 1
    c.save(); c.set_line_cap(1)
    c.set_source_rgba(0.12, 0.10, 0.09, 0.8); c.set_line_width(1.8)
    for i, y in enumerate((305, 318, 331)):                             # speed lines beside his back, trailing to mark 1
        a = 512 + 4 * (i % 2) + dx; y = y + dy; ln = 30 + 8 * (i % 2)
        c.move_to(a, y); c.line_to(a + ln * math.cos(ang), y + ln * math.sin(ang)); c.stroke()
    for i in range(5):                                                   # dust along the floor, thinning to mark 1
        u = i / 4.0
        x = x2 + 45 + (x1 - x2 - 45) * u; fl = f2 + (f1 - f2) * u
        c.save(); c.translate(x + rnd.uniform(-2, 2), fl - 2); c.scale(7 - 3 * u, 2.6 - 1.0 * u)
        c.arc(0, 0, 1, 0, 6.283); c.restore()
        c.set_source_rgba(0.80, 0.74, 0.64, 0.8 - 0.45 * u); c.fill()
    c.restore()


def client_look():
    """D-V4-1 (Tomas 20 Dec: B): the Client's E14 garage look (oil, the palm print, the red rag) in every shot, as on
    the terrace takes, 2.2 and 6.2; the board's E15/E16 modules switch the clean look on (da_set, rv_layouts)"""
    import client_ps as cp
    import rv_layouts as rl
    import client_of as cof
    cp.CLEAN[0] = False
    cp.overlay = rl._overlay0
    cof.POCKET_RAG[0] = True
    if ARMS_SKIN_V45[0]:                     # V4.5b: oily, but his forearms and hands are dirty skin, not black
        cp.ARMS_SKIN[0] = True
        import bb_board_hands as BH
        BH.CLIENT_OIL[0] = False             # the paint's own greasy-skin hands in the 2.3/2.4 cut-outs


def drawn():
    """V4.2: what the board draws, per shot and thing, as the code is set now (for bb_state.gate)"""
    import client_ps as cp
    import bb_board_hands as H
    d = {}
    look = "clean" if cp.CLEAN[0] else "oil"
    for sid in ("2.3", "2.4", "5.1"):
        d.setdefault(sid, {})["client"] = look
    for sid in ("1.1a", "1.2", "1.3", "2.2", "3.1", "6.2", "10.2"):       # the takes and the code clips: his E14 oil
        d.setdefault(sid, {})["client"] = "oil"
    d.setdefault("8.3", {})["client"] = "oil+soot"
    for sid in ("2.3", "2.4", "5.3", "5.4"):
        d.setdefault(sid, {})["page"] = "offer"
    d.setdefault("7.1", {})["page"] = "signing"
    d.setdefault("7.2", {})["page"] = "signed" if "7.2" in H.SIGNED else "offer"
    d.setdefault("9.1", {})["page"] = "signed"
    for sid in ("8.3", "9.1", "9.2", "9.3", "9.4"):                        # sequence D: drawn after the bang
        d.setdefault(sid, {})["room"] = "blown"
    d.setdefault("9.5", {})["room"] = ROOM_95[0]
    # continuity (20 Dec): what is in the hands, as the builders draw it now
    import bb_cross62 as C62
    import bb_shot63 as S63
    dh = {"2.4": "page", "5.3": "page", "5.4": "page", "7.1": "signing", "7.2": "page",
          "5.1": "page" if H.PAGE_51[0] else "wad",
          "3.1": "page" if "shot31" in CLIPS.get("3.1", ("shot31",))[0] else "none",   # v6: dropped (no frames)
          "6.2": "page" if C62.DON_PAGE[0] else "none"}
    for sid, v in dh.items():
        d.setdefault(sid, {})["don_hand"] = v
    ph = "ext" if C62.EXT_ON[0] else "none"
    for sid in ("6.2", "9.3", "9.4", "9.5"):
        d.setdefault(sid, {})["pam_hand"] = ph if sid == "6.2" else "ext"     # sequence D: the Gemini paints spray it
    d.setdefault("6.3", {})["pam_hand"] = "ext" if (S63.V >= 2 and C62.EXT_ON[0]) else "none"
    return d


ROOM_95 = ["blown"]          # V4.4 (20 Dec): 9.5 is the Gemini paint of the blown room (bb_board_hands.BLOWN)


def shutdown_card(path, name=True, arrow=None, pending=False):
    """D-V4-2 (Tomas 20 Dec: A): the robot's own screen asking for the one approval nobody gives: SHUTDOWN? the coffee
    machine, APPROVE, 1 pending. The robot's look (navy, its cyan). arrow: (dx, dy) from the card's right edge to the
    machine it means, drawn as the robot's dotted link (V4.3, cold read: "which machine?")"""
    from PIL import Image, ImageDraw, ImageFont
    Z, W_, H_ = 4, 158, 88
    pad = 0 if not arrow else max(0, arrow[0])
    padh = 0 if not arrow else max(0, arrow[1])
    im = Image.new("RGBA", ((W_ + pad + 6) * Z, (H_ + padh + 6) * Z), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = lambda px, b=True: ImageFont.truetype("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf", int(px * Z))
    if arrow:
        x0, y0 = (W_ - 2) * Z, 40 * Z
        x1, y1 = (W_ + arrow[0]) * Z, (40 + arrow[1]) * Z
        n = 9
        for i in range(n):
            t0, t1 = i / n, (i + 0.55) / n
            d.line((x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0, x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1),
                   fill=(90, 220, 240, 255), width=2 * Z)
        d.ellipse((x1 - 4 * Z, y1 - 4 * Z, x1 + 4 * Z, y1 + 4 * Z), fill=(90, 220, 240, 255))
    d.rounded_rectangle((Z, Z, W_ * Z - Z, H_ * Z - Z), radius=9 * Z, fill=(24, 34, 60, 245), outline=(90, 220, 240, 255),
                        width=2 * Z)
    y = 7
    if name:
        d.text((10 * Z, y * Z), "ROBOT", fill=(90, 220, 240, 255), font=f(9)); y = 18
    d.text((10 * Z, y * Z), "SHUTDOWN?", fill=(255, 255, 255, 255), font=f(17))
    d.text((10 * Z, (y + 21) * Z), "coffee machine", fill=(150, 225, 240, 255), font=f(9.5, False))
    py = y + 36
    if pending:     # v6 (audit: APPROVED on paper vs the machine's request): the request still waiting, in red
        d.rounded_rectangle((10 * Z, py * Z, 104 * Z, (py + 20) * Z), radius=9 * Z, fill=(215, 40, 45, 255))
        d.ellipse((16 * Z, (py + 6) * Z, 24 * Z, (py + 14) * Z), fill=(255, 255, 255, 255))
        d.text((29 * Z, (py + 3) * Z), "PENDING", fill=(255, 255, 255, 255), font=f(12))
    else:
        d.rounded_rectangle((10 * Z, py * Z, 80 * Z, (py + 18) * Z), radius=8 * Z, fill=(60, 190, 90, 255))
        d.text((17 * Z, (py + 3) * Z), "APPROVE", fill=(255, 255, 255, 255), font=f(10.5))
        d.text((86 * Z, (py + 3.5) * Z), "1 pending", fill=(205, 215, 235, 255), font=f(10, False))
    im.resize((im.width // Z, im.height // Z), Image.LANCZOS).save(path)
    return path


def setup():
    """the board's globals for v3: clips as takes, the dropped shots, the sound hooks"""
    if V6[0]:
        v6_clips()                            # before the clips are padded and handed to the board
    B.OUT = OUT
    B.DROP = list(B.DROP) + DROP
    if D_CUT_ON[0]:                                   # V4.7 (Tomas: "good"): sequence D with its empty beats cut
        p_ = d_cut()
        if SMOKE_ON[0]:
            p_ = d_smoke(p_)
        if SHAKE_ON[0]:
            p_ = d_shake(p_)
        if V6[0]:                             # the mug is off the counter in every other shot of the room
            import bb_v6
            p_ = bb_v6.clip(p_, mug=True)
        CLIPS["8.1"] = (p_, D_IN, sum(b - a for a, b in D_KEEP), True)
    rw = dict(B.RUNWAY)
    snd = {}
    for sid in CLIPS:
        p, ln = padded(sid)
        rw[sid] = (p, 0.0, ln, None)
        x = clip_sound(sid)
        if x is not None:
            snd[sid] = x
    B.RUNWAY = rw
    B.NO_SYNTH = {"bang", "ring"}

    def clips(mix, st, SR):
        for sid, x in snd.items():
            i = int(st[sid]["t"] * SR)
            mix[i:i + len(x)] += x[:max(0, len(mix) - i)] * 0.9
    B.SOUND_EXTRA = [clips, siren_bed, foley, machine_sound, sfx_v7, music_bed]
    B.TIMES_OUT[0] = os.path.join(PAD, "times.json")
    if OPENING_V41[0]:
        opening()
        B.LINE_AT.update(LINE_AT)
    B.CAM_OVERRIDE.update(CAMS)
    B.LEN_OVERRIDE.update(LENS)
    B.SPLIT["2.4"] = ["watch", "don", "rattle"]       # the Client's eyes: watch, Don, watch; the cups shake in the last third
    if CARD41_ON[0]:
        card41()                                       # before eye_keys: its look wraps this
    if EYES_V45[0]:
        eye_keys()
    B.PROPS_EXTRA.append(rattle)
    if CHAIR2_V48[0]:                     # 20 Dec, Tomas: "susimala Dad, kėdė, sostas": mark 2 off the throne's footprint,
        (nx, nf) = CHAIR2_V48[0]          # in front of it on the open floor; his Gemini hands go with him (cam C, x2.1)
        import bb_board_hands as _bh
        cx, cf = B.P.M["chair2"]
        off = (round((nx - cx) * 2.1), round((nf - cf) * 2.1))
        B.P.M["chair2"] = (nx, nf)
        _bh.FROM["3.3"] = ("3.3", off); _bh.FROM["7.3"] = ("3.3", off)
    if SCOOT_ON[0]:
        B.SPLIT["3.3"] = ["trail", "still"]
        B.SPLIT_W["3.3"] = [0.15, 0.85]
        B.PROPS_EXTRA.append(scoot)
    # grill 20 Dec (A): the lines said in clips get bubbles, from when the speaker stands still (2.1: Don up from the
    # tape at 0.5 s; 5.2: the robot stopped at 1.15 s) to the line's end + 0.4 s; heads measured on the clips' frames
    card = shutdown_card(os.path.join(PAD, "card_shutdown.png"), name=V6[0])     # v6: ROBOT on it from the start (v5: no name)
    B.CLIP_OVERLAY["5.2"] = (card, (326, 140), 1.15, 2.47)     # beside the robot's head, toward Don's side
    if LEGS21_ON[0]:
        B.CLIP_OVERLAY["2.1"] = (legs21(os.path.join(PAD, "legs_2_1.png")), (0, 0), 0.0, 99.0)
    import bb_board_hands as _bh
    # off frame: named, no tail; beside the machine it means, a dotted link to its panel (Tomas 20 Dec: "taip")
    _bh.CARDS["7.1"] = (shutdown_card(os.path.join(PAD, "card_shutdown_71.png"), arrow=(44, 36), pending=V6[0]), (22, 112))
    _bh.CARDS["7.2"] = (shutdown_card(os.path.join(PAD, "card_shutdown_72.png"), arrow=(50, 52), pending=V6[0]), (22, 112))
    if V6[0]:                                 # 7.1 is the Runway take (its card baked in): the PENDING card laid over it
        B.CLIP_OVERLAY["7.1"] = (_bh.CARDS["7.1"][0], _bh.CARDS["7.1"][1], 0.0, 99.0)
        B.CLIP_OVERLAY["7.2"] = (_bh.CARDS["7.2"][0], _bh.CARDS["7.2"][1], 0.0, 99.0)
        if HAND23_ON[0]:                      # the robot's 2.3 line, off frame: speech.draw's named card (no tail)
            B.CLIP_OVERLAY["2.3"] = (robot_card23(os.path.join(PAD, "card_robot_23.png")), (22, 112),
                                     LINE_AT["2.3_robot"], LINE_AT["2.3_robot"] + 1.42 + 0.3)
    if P7B2_LINES[0]:
        B.TIMING = timing_p7b2()
        B.ON_FRAME_LINES.add("2.3_client")    # the Client is in 2.3's picture; the robot still speaks off frame
        B.CLIP_LINES["7.1"] = ("Don", "Done.", (240, 385), P7B2_AT["7.1_don"], CUT_P7B["7.1"])
        if HAND23_ON[0]:                      # 2.3 is a clip now: his bubble on its frames, clear of Don's head
            B.CLIP_LINES["2.3"] = ("Client", "Sign here.", (94, 384), P7B2_AT["2.3_client"],
                                   P7B2_AT["2.3_client"] + 1.2, {"Don": (445, 531)})
    if KEY_MOUTHS_ON[0]:
        B.KEY_MOUTHS.update(KEY_MOUTHS)
    B.CLIP_LINES.update({"2.1": ("Don", "Watch me, Dad.", (437, 395), 0.5, 1.6),
                         "5.2": ("robot", "Human approval required.", (275, 215), 1.15, 2.47),
                         "10.2": ("Father", "Rest in peace.", (108, 437), 1.0, 3.09, {"Client": (367, 403)})})   # on with his voice (1.0 s)
    client_look()
    import bb_board_hands
    bb_board_hands.install()              # Don's and the Client's hands: Gemini cut-outs (20 Dec)
    _kk = B.key_image

    def _key_sh(sid):
        surf, heads, cam = _kk(sid)
        surf = _shadows(surf, sid)
        return (_v6_key(surf, sid) if V6[0] else surf), heads, cam
    B.key_image = _key_sh
    if V6[0]:
        B.tag = lambda img: None              # the SKETCH tag off (audit P0)
        B.PEAK_CAP[0] = 0.80                  # v6.1: the true peak was -0.5 dBTP at 0.89
    if NO_BADGE_E17[0]:                   # 20 Dec, Tomas: "No badge anywhere": its HR card is Sofía's (E16 2.5); last, so
        import robot_ps as _rp            # nothing set up after it wraps the robot again
        _rm = _rp.dq.rm; _old = _rm.robot
        _rm.robot = lambda *a, **kw: _old(*a, **dict(kw, badge=False))


# P7b.3 (21 Dec, Tomas "generuok", "A"): 2.3 is the handover, a Runway take by the canon recipe
# (uptimez docs/handover-runway-recipe.md): first frame the Gemini "offered" paint on the 2.3 key, last frame the key.
# Take 1 (rw23_v1.mp4, 24 fps) 0.0-3.2 s at x1.3 = 2.47 s: offered (his "Sign here."), Don's hands come up, both on
# the page, the Client lets go and his arm comes down, the page at Don's belly as the key (2.4 follows on it).
HAND23_ON = [True]
if HAND23_ON[0]:
    CLIPS["2.3"] = (os.path.join(RW, "hand23", "bb_2_3_v1.mp4"), 0.0, 2.4667, False)


# ---- v6 (21 Dec, Tomas "tvarkom" after two outside audits: "daug kartojasi, kadruotė tokia pati, reikia karpyti") ----
# trims: 2.2 0.4-1.4 (the lean and the steam in his face), 3.1 dropped (3.1i's dial says it sooner), 4.1 1.8 -> 1.4,
# 6.2 0.3-2.2 (the crossing; she stands after 2.1), 9.5 2.27 -> 2.0 (the line ends 1.92); sequence D in D_KEEP.
# punch-ins where the camera repeats: 2.4 on the Client's watch and face (M2 three times in a row), 5.4 on Don's eyes
# (B1 four times). The counter's mug off in every shot of that room (bb_v6.unmug). The SKETCH tag off. The robot's
# screen: ROBOT on it from its first show; at the signing it says PENDING in red (APPROVED on the paper, PENDING on
# the machine). The robot's 2.3 line off frame: a quoted card with its name, no tail.
DON_LEGS = ("5.1",)        # v6.1: keys where Don's feet are in the picture (the rig alone ends in a flat hem)
PUNCH_V6 = {"2.4": (1.45, 150, 470), "5.4": (1.45, 290, 400)}
MUG_KEYS = ("5.1",)                # the room's only key; the rest are clips (v6_clips)
if V6[0]:
    CLIPS["2.2"] = (os.path.join(RW, "steam22", "bb_2_2_v3.mp4"), 0.4, 1.4, False)   # 21 Dec: the Client's Gemini hands (bb_steam22 v3)
    CLIPS["6.2"] = (os.path.join(RW, "cross62", "bb_6_2_v10.mp4"), 0.3, 2.2, False)   # 21 Dec: the Client's Gemini hands
    CLIPS["9.5"] = (os.path.join(RW, "shot95", "bb_9_5_v2.mp4"), 0.0, 2.0, False)
    CLIPS["3.1i"] = (os.path.join(RW, "dials", "bb_3_1i_v2.mp4"), 0.0, 0.6, False)   # 21 Dec grill: the dial takes
    CLIPS["5.5"] = (os.path.join(RW, "dials", "bb_5_5_v2.mp4"), 0.0, 0.8, False)    # v2: the audit's frame tables
    CLIPS["2.1"] = (os.path.join(RW, "tear21", "bb_2_1_v3.mp4"),) + tuple(CLIPS["2.1"][1:])   # v6.12: DON whole (bb_don21); v6.13: his mouth by his voice (bb_mouth21)
    import ps_set as _pss
    _pss.MARK_DX[0] = -34                                    # v6.12: DON clear of the archive cabinet (cold: "DOR"); 4.1 keeps 0 (key_image)
    import rv_props2 as _p2
    _p2.NEEDLE_R[0] = 0.75                                   # the needle 6 % shorter, its tip off the rim (all v6)
    CLIPS["5.3"] = (os.path.join(RW, "takes2", "bb_5_3_take_v1.mp4"),) + tuple(CLIPS["5.3"][1:])   # the nod (bb_take)   # 21 Dec polish #2: the robot's take
    CLIPS["1.3"] = (os.path.join(RW, "shot13", "bb_1_3_v4.mp4"),) + tuple(CLIPS["1.3"][1:])   # polish #1: blinks, the smoke
    DROP.append("3.1")
    CLIPS.pop("3.1", None)
    # 3.2 + 3.3 (Tomas 21 Dec: "dad nušoka, 0:14" -> B, Runway; "gera komiška scena"): Father hops his stool from
    # mark 1 (behind the ARCHIVE bin) out left, back right past the bin, and down to mark 2, deadpan, eyes on Don.
    # The whole take (first frame the 3.2 key, last the 3.3 key) at x1.8 = 2.24 s replaces both; 3.3 dropped.
    CLIPS["3.2"] = (os.path.join(RW, "scoot33", "bb_3_2_scoot_v2.mp4"), 0.0, 2.0333, False)   # v6.1: x2.0
    LENS["3.2"] = 2.0333
    # v6.1 micro-trims (second audit, 21 Dec): the watch 1.5 -> 1.3, the dial 0.8 -> 0.6, the exterior's last 0.5 s
    # (the zoom put the roof's red pole straight behind Father's head: the tangent)
    CLIPS["2.4"] = (CLIPS["2.4"][0], 0.0, 1.3, False)
    LENS["3.1i"] = 0.6
    # P7 animation, segment 1 (Tomas 21 Dec: "eik prie animacijos", the climax first): 7.2 is a take, not a swap
    # (lesson 525: anticipation, accent, settle, hold >= 0.5 s; the audit: "pride -> the beep goes -> eyes to the machine
    # -> the smile freezes -> cut"): proud (^^), eyes open still smiling, the eyes slide right toward the machine behind
    # him and the smile stays on, held. 1.0 -> 1.3 s. bb_shot_keys builds it (v2).
    EYE_KEYS["7.2"] = {"Don": [((0.0, 0.4), "pleased"), ((0.0, 0.0), "grin"), ((1.0, -0.3), "frozen")]}
    EYE_W["7.2"] = [0.40, 0.25, 0.35]
    LENS["7.2"] = 1.3
    CLIPS["7.2"] = (os.path.join(RW, "keys", "bb_7_2_v2.mp4"), 0.0, 1.3, False)
    CLIPS["10.1"] = (CLIPS["10.1"][0], 0.0, 0.6, False)    # the wide only: from 0.7 s the zoom stands the pole on his head
    DROP.append("3.3")
    LENS["4.1"] = 1.4


def robot_card23(path):
    """v6.1 (audit: the named quote card read as a label over the Client): the robot's line off frame as its own
    screen, in the SHUTDOWN card's look (navy, its cyan, ROBOT on top), top left where its cards always are"""
    from PIL import Image, ImageDraw, ImageFont
    Z, W_, H_ = 4, 158, 62
    im = Image.new("RGBA", ((W_ + 6) * Z, (H_ + 6) * Z), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = lambda px: ImageFont.truetype("DejaVuSans-Bold.ttf", int(px * Z))
    d.rounded_rectangle((Z, Z, W_ * Z - Z, H_ * Z - Z), radius=9 * Z, fill=(24, 34, 60, 245), outline=(90, 220, 240, 255),
                        width=2 * Z)
    d.text((10 * Z, 7 * Z), "ROBOT", fill=(90, 220, 240, 255), font=f(9))
    d.text((10 * Z, 19 * Z), "HUMAN APPROVAL", fill=(255, 255, 255, 255), font=f(13))
    d.text((10 * Z, 36 * Z), "REQUIRED.", fill=(255, 255, 255, 255), font=f(13))
    im.resize((im.width // Z, im.height // Z), Image.LANCZOS).save(path)
    return path


def v6_clips():
    """the room's clips without the mug (and 2.4 punched in), each its own _v6 file (sources untouched)"""
    import bb_v6
    for sid in ("2.2", "2.3", "2.4", "5.3", "5.4", "6.2", "7.1", "7.2"):
        if sid not in CLIPS:                  # a shot being rebuilt by its own builder (bb_shot_keys pops it)
            continue
        c, a, b, snd = CLIPS[sid]
        nomug = c.endswith("bb_2_2_v3.mp4") or "takes2" in c          # made without the mug already
        CLIPS[sid] = (bb_v6.clip(c, mug=not nomug, pz=PUNCH_V6.get(sid)), a, b, snd)   # 2.2 v3: no mug drawn


def _v6_key(surf, sid):
    """a key without the mug, punched in where PUNCH_V6 says (cairo ARGB32 in place)"""
    import numpy as np
    import bb_v6
    if sid not in MUG_KEYS and sid not in PUNCH_V6:
        return surf
    surf.flush()
    w, h, st_ = surf.get_width(), surf.get_height(), surf.get_stride()
    a = np.ndarray((h, st_ // 4, 4), np.uint8, surf.get_data())[:, :w]
    rgb = np.ascontiguousarray(a[..., [2, 1, 0]])
    if sid in MUG_KEYS:
        rgb = bb_v6.unmug(rgb)
    if sid in PUNCH_V6:
        z, cx, cy = PUNCH_V6[sid]
        rgb = bb_v6.punch(rgb, z, cx, cy)
    a[..., 0], a[..., 1], a[..., 2] = rgb[..., 2], rgb[..., 1], rgb[..., 0]
    surf.mark_dirty()
    return surf


# P7b.4 (21 Dec, Tomas "proceed"): the three lines spoken over still keys open their speaker's mouth by the take's
# loudness (bb_shot13's mouth). The mouth line measured on each key at 540: centre, width, the open height.
KEY_MOUTHS_ON = [True]
KEY_MOUTHS = {"7.1_don": ((245.0, 441.0), 30.0, 10.0),      # P7 seg 1: "Done." on his mouth (the take's face is shut)
              "2.3_client": ((100.0, 433.0), 30.0, 10.0), "4.1_sofia": ((425.0, 557.0), 17.0, 6.0),
              "5.1_client": ((107.0, 263.0), 30.0, 10.0)}


def timing_p7b2():
    """bb_timing_v3.json with the two P7b.2 lines added (their takes' picks and lengths from takes.json): v4"""
    src = os.path.join(B.EP, "bb_timing_v3.json"); dst = os.path.join(B.EP, "bb_timing_v4.json")
    tm = json.load(open(src))
    meta = json.load(open(os.path.join(B.VOX, "takes.json")))
    for lid in ("2.3_client", "7.1_don"):
        m = meta[lid]
        sh = next(x for x in tm["shots"] if x["shot"] == m["shot"])
        sh["lines"] = [l for l in sh["lines"] if l["id"] != lid]
        sh["lines"].append(dict(id=lid, who=m["who"], text=m["text"], at=P7B2_AT[lid], len=m["len"], take=m["pick"],
                                note_21dec="P7b.2, heard 3/3 alone"))
        sh["lines"].sort(key=lambda l: l["at"])
    tm["note_v4"] = "21 Dec: v3 + 2.3_client and 7.1_don (P7b.2); nothing else changed"
    json.dump(tm, open(dst, "w"), indent=1)
    return dst


def sheet():
    """one frame a shot (the clips at their middle, the keys as drawn), in timeline order, for his word"""
    from PIL import Image, ImageDraw
    tm = json.load(open(B.TIMING))
    order = [s["shot"] for s in tm["shots"] if s["shot"] not in B.DROP + DROP]
    os.makedirs(PAD, exist_ok=True)
    mp = OUT
    assert os.path.exists(mp), "render the board first"
    # read each shot's middle from the render's own report
    rep = json.load(open(os.path.join(PAD, "times.json")))
    tiles = []
    for sid in order:
        t0, ln = rep[sid]
        if ln <= 0:
            continue
        f = os.path.join(PAD, "s_%s.png" % sid.replace(".", "_"))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "%.3f" % (t0 + ln / 2), "-i", mp, "-frames:v", "1",
                        "-vf", "scale=180:320", f], check=True)
        tiles.append((sid, t0, ln, f, sid in CLIPS))
    cols = 8
    rows = (len(tiles) + cols - 1) // cols
    im = Image.new("RGB", (cols * 190 + 10, rows * 350 + 40), (245, 243, 238))
    d = ImageDraw.Draw(im)
    d.text((10, 10), "E17 The Big Bang - talking board v3 (%.1f s): one frame a shot, mid-shot. Green: today's shots" %
           rep["_total"][0], fill=0)
    for i, (sid, t0, ln, f, new) in enumerate(tiles):
        x, y = 10 + (i % cols) * 190, 40 + (i // cols) * 350
        if new:
            d.rectangle((x - 4, y - 4, x + 184, y + 344), fill=(60, 170, 90))
        im.paste(Image.open(f), (x, y))
        d.text((x, y + 324), "%s  %.1f s @ %.1f" % (sid if sid != "8.1" else "8.1-9.4b (D)", ln, t0), fill=0)
    im.save(SHEET)
    print("wrote", SHEET)


# 4.1 (20 Dec, Tomas: the line "I can approve that." + three keys): Sofía's arm out LEFT to the robot, the HR card
# up in it (pose "show", sofia_pose_library A15 "offering a business card" = row pinch); the robot looks at the card,
# leans in to it, then looks away LEFT (back to Don, off frame). No new gesture for the robot: look + tilt only.
CARD41_ON = [True]
NO_BADGE_E17 = [True]
CHAIR2_V48 = [(470.0, 545.0)]
# 20 Dec (the AI people test: "the robot behind the HR woman looks like a floating head with no body or shadow"): a soft
# contact shadow under the robot's wheel on the floor (only the floor's own pixels darken, so the wheel stays over it)
SHADOWS = {"4.1": [(335, 690, 32, 7)],      # (x, y, rx, ry) at 540
           "9.5": [(437, 634, 44, 9)],
           "5.1": [(140, 630, 52, 8), (442, 802, 36, 7)]}   # v6.1: the Client and Don on the floor (audit: "hanging")    # continuity (20 Dec): the robot by the throne in the blown room, its wheel on the floor


def _shadows(surf, sid):
    if sid not in SHADOWS:
        return surf
    w, h = surf.get_width(), surf.get_height()
    a = np.ndarray((h, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :w]
    sc = w / 540.0
    yy, xx = np.mgrid[0:h, 0:w]
    for x, y, rx, ry in SHADOWS[sid]:
        d = ((xx - x * sc) / (rx * sc)) ** 2 + ((yy - y * sc) / (ry * sc)) ** 2
        k = np.clip(1 - d, 0, 1) ** 0.6 * 0.38
        b, g, r = a[..., 0].astype(int), a[..., 1].astype(int), a[..., 2].astype(int)
        floor = (r > 120) & (r - b > 20) & (g > 90)
        f = 1 - k * floor
        for i in range(3):
            a[..., i] = (a[..., i] * f).astype(np.uint8)
    surf.mark_dirty()
    return surf
CARD41_HAND = (-70, -165)   # low enough that her bubble at mouth height clears the card
CARD41_DROP = 7
CARD41_XY = [(253.3, 393.8)]
ROBOT41 = {"e0": dict(), "e1": dict(tilt=0.14), "e2": dict(tilt=-0.05)}
FACE41 = {"e0": (1.0, 0.5), "e1": (1.0, 0.8), "e2": (-1.0, -0.2)}   # e1/e2: E16's flat face (2.6a), eyes down on the card
                                                               # (left of its screen), then RIGHT, back to Don (off frame)


def card41():
    B.CARD_OWN["4.1"] = True

    def avoid(heads, cam):                                  # the Gemini hand and card (rv_patch_2.5's box, at 540)
        return [(783 / 2, 1150 / 2, 923 / 2, 1421 / 2)]
    B.AVOID["4.1"] = avoid
    keep_key = B.key_image

    def key_image(sid):
        img, heads, cam = keep_key(sid)
        if sid == "4.1" and EYE_CUR[0] == "4.1" and cam == (218, 350, 2.15):
            import cairo as _cr
            pt = _cr.ImageSurface.create_from_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rv_patch_2.5.png"))
            c = _cr.Context(img); c.scale(img.get_width() / 1080.0, img.get_height() / 1920.0)
            c.set_source_surface(pt, 0, 0); c.get_source().set_filter(_cr.FILTER_GOOD); c.paint()
        return img, heads, cam
    B.key_image = key_image
    if V6[0]:                                 # v6.1 (audit: "Don's legs cut flat at the shins" in 5.1): the canon front legs
        _kc = B.P._cast_fn

        def cast_legs(who, mark, look):
            d = _kc(who, mark, look)
            if who == "Don" and EYE_CUR[0] in DON_LEGS:
                import bp_leg_side as side
                x, f = B.P.M[mark]
                def legs(k):
                    got = []
                    side.front(k, x, f, 0.60, "don", "contact", lambda k_, x_, f_, s_: got.append(d(k_)) or got[-1])
                    return got[-1] if got else None
                return legs
            return d
        B.P._cast_fn = cast_legs
    keep = B.P._cast_fn

    def cast_fn(who, mark, look):
        if EYE_CUR[0] != "4.1" or who not in ("robot", "Sofía"):
            return keep(who, mark, look)
        x, f = B.P.M[mark]
        lk = look if isinstance(look, tuple) else (0, 0)
        if who == "robot":
            kw = ROBOT41.get(B.PHASE[0], ROBOT41["e0"])

            def d(k):
                import robot_ps as rp
                import rv_layouts as RL
                import rv_board4_act2 as A2
                with RL.no_badge():                           # its HR card is in Sofía's hand (E16 2.5)
                    o = rp.robot(k, x, f, 0.48, **kw)
                fl = FACE41.get(B.PHASE[0])
                if fl:                                        # the screen as the tilt carries it (o["screen"] is untilted)
                    import math
                    sx, sy = o["screen"][:2]; th = kw.get("tilt", 0.0); px, py = x, f - 12
                    dx, dy = sx - px, sy - py
                    A2.flat_face(k, px + dx * math.cos(th) - dy * math.sin(th), py + dx * math.sin(th) + dy * math.cos(th),
                                 look=fl)
                return o
            return d

        def d(k):                                               # E16 2.5 exactly (same camera R, same mark SOF_25):
            import rv_props as pr                               # the card on her jacket, her pinch on it; the hand
            import robot_tg as rt                               # itself is Gemini's (row 52), pasted in key_image
            o_s = pr.sofia_ceo(k, x, f, 0.47, "pinch", "knowing", look=lk)
            hx, hy = o_s["head"][:2]
            c = k.c
            c.save(); c.translate(hx + 12 * 0.47, hy + 118 * 0.47); c.scale(0.42, 0.42)
            rt.tg_badge(k, -29, -20, 5010)
            c.restore()
            return o_s
        return d
    B.P._cast_fn = cast_fn


if __name__ == "__main__":
    setup()
    import bb_state
    bb_state.selftest()
    for f in bb_state.gate(drawn()):
        print("STATE", *f)
    bb_state.sheet(drawn(), os.path.join(EP, "v4", "bb_v4_2_state.png"))
    import bb_talkboard
    orig_main = bb_talkboard.main
    ok = orig_main()
    if ok:
        sheet()
    sys.exit(0 if ok else 1)
