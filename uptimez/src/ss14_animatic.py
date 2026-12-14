"""Secret Santa v14: animatic (540 x 960, 30 fps). Tomas 14 Dec: "renderink final" -> "Statom v14 filma", step 1.

Time is v13's (ss_anim6, 42.85 s; the lines measured off ss_sound_v6's mix), cut by timing v1 (ss14-timing-v1.md,
picked 14 Dec: s1 -0.4, s4 -1.0, s6 -0.6, s15 -0.6, APPROVED held +1.0 s, the bed silent) to 41.25 s.
Each shot is either a board v2 still in the canon room (held, no motion yet: that is step 2) or v13's own frame at the
mapped time, with board v2's patches (the canon cards, APPROVED solid 2x in the brand green, Sofía left in 21.8).
The sound is ss_mix_v6.wav cut at the same windows (no spoken word inside one: checked below) with 1 s of silence
at the APPROVED hold. python3 ss14_animatic.py OUT.mp4
"""
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

import ss14_board2 as B2
import ss14_board as B
import ss14_motion as SM

MAKERS = {t: fn for t, _l, fn in B2.KEYS}

FPS = 30
HI = [False]                  # release: python3 ss14_animatic.py OUT.mp4 --hi (ss14_hi: native 1080 x 1920)
MOTION = [True]               # False: animatic v1 (the board stills held)
from ss14_timemap import CUTS, HOLD, V13_END, segments   # noqa: E402  (one map for picture and sound)
LINES = [(1.65, 3.82), (3.97, 4.92), (5.37, 6.67), (6.82, 8.00), (8.65, 10.78), (12.83, 15.10), (15.60, 17.53),
         (18.03, 18.86), (19.38, 20.89), (27.44, 29.89), (36.34, 37.55), (37.74, 38.46), (39.17, 40.15)]

# shots in v13 time: (start, end, kind, arg); kind "still" = board v2 key label, "v13" = v13 frame (+ patch)
SHOTS = [
    (0.00, 1.30, "v13", None),                       # frame 0, the kiss, the pull-out
    (1.30, 3.90, "still", "1.6"),                    # L1 Pam
    (3.90, 5.30, "still", "3.0"),                    # L2 Sofía
    (5.30, 6.75, "still", "5.3"),                    # L3 Pam
    (6.75, 8.35, "still", "6.5"),                    # L4 Sofía
    (8.35, 10.85, "still", "9.0"),                   # L5 Don's shout
    (10.85, 11.40, "still", "9.8"),                  # THUNK, the robot at the door
    (11.40, 12.75, "still", "12.5"),                 # glasses out, Pam + Don
    (12.75, 14.08, "v13", ("card", "Agent Santa. Licensed to gift.", "DON")),   # the glasses insert (v13 cuts out at 14.10)
    (14.08, 15.15, "v13hold", (14.05, ("card", "Agent Santa. Licensed to gift.", "DON"))),   # held to the line's end:
    #   v13 finished his line in the old two-shot; v14 keeps the card in the insert (set sheet v3: DON as a named card)
    (15.15, 17.70, "still", "16.0"),                 # L7 Pam
    (17.70, 18.95, "still", "18.2"),                 # L8 Don
    (18.95, 21.34, "still", "19.8"),                 # L9 Don
    (21.34, 22.94, "v13", "sofia_left"),             # CU Pam, Sofía behind her, left
    (22.94, 26.94, "v13", None),                     # the writing insert, the kiss CU
    (26.94, 30.14, "still", "27.5"),                 # L10 the robot
    (30.14, 34.14, "v13", "stamps"),                 # the three stamps, held by the robot itself (owner in frame)
    (34.14, 35.34, "v13", None),                     # Pam's stare
    (35.34, 37.65, "still", "34.6"),                 # L11 Pam: "Will Don get it?"
    (37.65, 39.10, "still", "35.4"),                 # L12 the robot at the door: "He won't."
    (39.10, 41.10, "v13", "approved"),               # v13's insert ends at 41.10 (its old room showed 3 frames)               # the APPROVED insert, card HR
    (41.10, 41.85, "still", "41.5"),                 # the last wide, the tick
    (41.85, V13_END, "v13", None),                   # the last CU
]


def check_cuts():
    for a, b in CUTS:
        for l0, l1 in LINES:
            if a < l1 and b > l0:
                raise SystemExit("CUT %.2f-%.2f inside the line %.2f-%.2f" % (a, b, l0, l1))
    for (a0, a1, *_), (b0, b1, *_) in zip(SHOTS, SHOTS[1:]):
        if abs(a1 - b0) > 1e-6:
            raise SystemExit("SHOTS not contiguous at %.2f" % a1)


def v14_to_v13(n_frames):
    seq = []
    for seg in segments():
        if seg[0] == "hold":
            seq += [seg[1]] * int(round(seg[2] * FPS))
        else:
            f0, f1 = int(round(seg[0] * FPS)), int(round(seg[1] * FPS))
            seq += [f / FPS for f in range(f0, f1)]
    return seq


def shot_at(s):
    for a, b, kind, arg in SHOTS:
        if a <= s < b:
            return a, b, kind, arg
    return SHOTS[-1][0], SHOTS[-1][1], SHOTS[-1][2], SHOTS[-1][3]


def camera(surf, z, dy=0.0):
    """the finished frame through a camera move: scaled z about the centre, shifted dy px (the THUNK shake; the hold's
    push-in). z covers the shift, so no edge shows."""
    import cairo
    ds = surf.get_device_scale()
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, surf.get_width(), surf.get_height())   # pixels as the frame's
    out.set_device_scale(*ds)
    W, H = surf.get_width() / ds[0], surf.get_height() / ds[1]                         # logical units
    c = cairo.Context(out)
    c.translate(W / 2, H / 2 + dy); c.scale(z, z); c.translate(-W / 2, -H / 2)
    c.set_source_surface(surf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    return out


HOLD_PUSH = 0.0            # 14 Dec: the stamp's slow rise carries the hold now (no push)          # rules-motion 2: a held still gets a slow push-in (the APPROVED hold, Q5: held, the print down)


def held_live(t0, line, s):
    """v13's frame t0 held to the line's end, but its mouths speak at the real time s (rules-lipsync; rules-motion 2:
    the held glasses insert froze 34 frames while Don's reflection said "Licensed to gift.")"""
    import ss_anim as SA_
    o_code = SA_.code

    def code(who):
        keep = SA_.CUR[0]
        SA_.CUR[0] = keep + (s - t0)
        try:
            return o_code(who)
        finally:
            SA_.CUR[0] = keep
    SA_.code = code
    try:
        return B.v13(t0, line)
    finally:
        SA_.code = o_code


def room_frame(key, s, a, b):
    """A canon-room shot at v13 time s, alive (ss14_motion): the shot's line pops with its first word."""
    SM.TIME[0] = s
    SM.pre_frame()
    if key == "12.5":
        B2.v13_clock(s)                                   # v13's storyboard clock for its glasses-off patches
    SM.BUBBLE[0] = next(((l0, l1) for l0, l1 in LINES if l0 < b and l1 > a), None)
    try:
        surf = MAKERS[key]()
        dy = SM.shake_px()
        return camera(surf, 1.0 + (0.03 if dy else 0.0), dy) if dy else surf
    finally:
        SM.TIME[0] = None
        SM.pre_frame()
        SM.BUBBLE[0] = None


def audio(out_wav):
    """ss14_sound writes the mix in v14 time already (every sound placed through ss14_timemap.m14)."""
    d, sr = sf.read("ss_mix_v14.wav")
    sf.write(out_wav, d, sr)
    return len(d) / sr


def main(out):
    check_cuts()
    frames = {lab: surf for lab, _l, surf in [(t, l, f) for t, l, f in B.build(B2.KEYS)]}
    if B.FAULTS:
        for f in B.FAULTS:
            print("FAULT", *f)
        raise SystemExit("board faults: nothing written")
    seq = v14_to_v13(None)
    wav = out[:-4] + ".wav"
    dur = audio(wav)
    print("frames %d (%.2f s), audio %.2f s" % (len(seq), len(seq) / FPS, dur))
    W, H = (1080, 1920) if HI[0] else (540, 960)
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "%dx%d" % (W, H),
                           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
    still_cache = {}
    del B.FAULTS[:]                                        # PIN keeps the boxes the board stills put down
    hold_n = int(round(HOLD[1] * FPS))
    hold_i = [i for i in range(1, len(seq)) if seq[i] == seq[i - 1] == HOLD[0]]
    hold0 = hold_i[0] - 1 if hold_i else -1
    push0 = next(i for i in range(len(seq)) if seq[i] >= 39.30 and shot_at(seq[i])[3] == "approved")
    hold1 = next((i for i in range(hold0 + 1, len(seq)) if shot_at(seq[i])[3] != "approved"), len(seq))   # to the cut
    for fi, s in enumerate(seq):
        B.KEY[0] = "%.3f" % s
        a, b, kind, arg = shot_at(s)
        if kind == "still":
            surf = room_frame(arg, s, a, b) if MOTION[0] else frames[arg]
        elif arg == "sofia_left":
            surf = B2.v13_sofia_left(s)
        elif arg == "stamps":
            surf = B2.v13_stamps(s)
        elif arg == "approved":
            B2.V14_T[0] = fi / float(FPS)
            try:
                surf = B2.v13_approved(s, ("card", "You're welcome.", "HR"))
            finally:
                B2.V14_T[0] = None
        elif kind == "v13hold":
            surf = held_live(arg[0], arg[1], s)
        elif isinstance(arg, tuple):
            surf = B.v13(s, arg)
        else:
            surf = B.v13(s)
        if push0 <= fi < hold1:                    # from the print's landing, through the hold, to the cut: eased out,
            u = (fi - push0) / float(hold1 - push0)    # so it moves from its first frame (the print lands at 39.17)
            surf = camera(surf, 1.0 + HOLD_PUSH * (1 - (1 - u) ** 2))
        surf.flush()
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close()
    ff.wait()
    if B.FAULTS:                                           # every frame is gated: one fault, nothing kept
        for f in B.FAULTS[:40]:
            print("FAULT", *f)
        os.remove(out)
        raise SystemExit("faults: %d. NOTHING WRITTEN." % len(B.FAULTS))
    print("written", out)


if __name__ == "__main__":
    if "--hi" in sys.argv:
        import ss14_hi
        ss14_hi.on()
        HI[0] = True
    main(next((a for a in sys.argv[1:] if not a.startswith("--")), "/tmp/ss14_animatic.mp4"))
