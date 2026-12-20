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
  10.1       runway/ext101/v3/bb_10_1_v3.mp4        (code: the push to the men, the smoke)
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

import bb_talkboard as B

EP = B.EP
RW = os.path.join(EP, "runway")
PAD = "/tmp/bb_talkboard3"
D_IN = 0.4         # grill 20 Dec (A): sequence D from 0.4 s, its bang at 0.69 s; with 7.3 at 1.0 s the silence is ~1.3 s
D_BANG = 0.69 - D_IN
# shot: (clip, in, out, sound)   out past the clip's end holds its last frame
CLIPS = {"2.1": (os.path.join(RW, "tear21", "bb_2_1_v1.mp4"), 0.0, 2.0, False),
         "2.2": (os.path.join(RW, "steam22", "bb_2_2_3_1_v5.mp4"), 0.0, 1.6, False),
         "3.1": (os.path.join(RW, "steam22", "bb_2_2_3_1_v5.mp4"), 1.6, 2.6, False),
         "5.2": (os.path.join(RW, "robot52", "bb_5_2_v3.mp4"), 0.0, 2.47, True),
         "6.2": (os.path.join(RW, "cross62", "bb_6_2_v5.mp4"), 0.0, 2.4, False),
         "8.1": (os.path.join(RW, "act89", "bb_act89_D.mp4"), D_IN, 11.86, True),
         "10.1": (os.path.join(RW, "ext101", "v3", "bb_10_1_v3.mp4"), 0.0, 2.0, False)}
DROP = ["8.2", "8.3", "9.1", "9.2", "9.3", "9.4"]
OUT = os.path.join(EP, "bb_talkboard_v3.mp4")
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
LENS = {"1.3": 4.6, "7.3": 1.0}                                 # 7.3: the whine stops dead, Father looks away (1.6 -> 1.0)                                             # to the end of Father's line (+0.1 s)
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
    # the debris: one metal piece lands, rings short
    b = st["8.1"]["t"] + D_BANG + 1.3
    n = int(0.5 * SR); tt = np.arange(n) / SR
    clank = (np.sin(2 * np.pi * 870 * tt) + 0.6 * np.sin(2 * np.pi * 1390 * tt) + 0.3 * np.sin(2 * np.pi * 2210 * tt)) \
        * np.exp(-tt / 0.09) + rng.normal(0, 1, n) * np.exp(-tt / 0.01) * 0.8
    put(b, clank * 0.09)


def setup():
    """the board's globals for v3: clips as takes, the dropped shots, the sound hooks"""
    B.OUT = OUT
    B.DROP = list(B.DROP) + DROP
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
    B.SOUND_EXTRA = [clips, siren_bed, foley]
    B.TIMES_OUT[0] = os.path.join(PAD, "times.json")
    B.CAM_OVERRIDE.update(CAMS)
    B.LEN_OVERRIDE.update(LENS)
    B.SPLIT["2.4"] = ["watch", "don", "rattle"]       # the Client's eyes: watch, Don, watch; the cups shake in the last third
    B.PROPS_EXTRA.append(rattle)
    # grill 20 Dec (A): the lines said in clips get bubbles, from when the speaker stands still (2.1: Don up from the
    # tape at 0.5 s; 5.2: the robot stopped at 1.15 s) to the line's end + 0.4 s; heads measured on the clips' frames
    B.CLIP_LINES.update({"2.1": ("Don", "Watch me, Dad.", (437, 395), 0.5, 1.6),
                         "5.2": ("robot", "Human approval required.", (275, 215), 1.15, 2.47)})
    import bb_board_hands
    bb_board_hands.install()              # Don's and the Client's hands: Gemini cut-outs (20 Dec)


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


if __name__ == "__main__":
    setup()
    import bb_talkboard
    orig_main = bb_talkboard.main
    ok = orig_main()
    if ok:
        sheet()
    sys.exit(0 if ok else 1)
