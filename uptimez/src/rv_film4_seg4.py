"""Approved. (E16): animation segment 4, the rest (process P5 (4)): 1.4a-2.6, 4.2b-5.10, 7.1, 20 Dec, Tomas "Darom".

Code first (motion table v1). Each drawing is a board v4 still with the shot's moving parts set for that instant
(rv_film4_seg1's method). Hands: H hold, K a cut between painted keys on the beat, P a small slide of the cut-out.

  Script v9 timing; a shot with board keys is cut between them on its beat (K): 1.7 the hop, the pull, the turn; 2.6
  the tear; 4.2b the palms on "Thank you, Dad"; 4.4 Pam's eyes; 7.1a eyes down then up; 7.1b the heel, the press,
  asleep. 2.5i: Sofía's hand and the card slide off the clip (P). Every drawing has the life layer (rv_film4_life).

  python3 rv_film4_seg4.py  ->  ../the-review/rv_film4_seg4_v1.mp4 and _v1_10fps.png (540x960 test)
"""
import os
import shutil
import subprocess

from PIL import Image

import rv_board4  # noqa: F401
import rv_board4_all as ALL
import rv_board4_act1 as A1
import rv_gemini_hands as gh
import rv_film4_seg1 as S1

A6 = ALL.A6
EP = S1.EP
FPS, DRAW = 30, 15
V = "v1"
SPANS = [("1.4a", 2.90), ("1.4b", 3.19), ("1.7h", 0.25), ("1.7a", 0.25), ("1.7b", 0.30), ("2.1", 1.40), ("2.3", 1.40),
         ("2.4", 0.80), ("2.5", 1.47), ("2.5i", 0.60), ("2.6a", 0.40), ("2.6b", 0.40), ("4.2b a", 1.90), ("4.2b b", 1.28),
         ("4.4a", 1.36), ("4.4b", 1.36), ("5.1", 1.07), ("5.2", 1.20), ("5.3", 1.20), ("5.4", 1.00), ("5.6", 0.80),
         ("5.8", 0.80), ("5.8b", 1.82), ("5.9", 0.80), ("5.10", 2.20), ("7.1a1", 0.40), ("7.1a2", 0.40), ("7.1b0", 0.45),
         ("7.1b1", 0.45), ("7.1b2", 0.50)]
ease, seg, lerp = S1.ease, S1.seg, S1.lerp


def setup(sid, u, dur):
    """-> (spec or None, restore fn, cache key part)"""
    t = u * dur
    if sid == "2.5i":                                          # the card unclipped: hand and card slide off the clip
        gh.NUDGE["G7"] = (-2.5 * ease(seg(t, 0.15, 0.7)), 0.6 * ease(seg(t, 0.15, 0.7)))
        return None, lambda: gh.NUDGE.pop("G7", None), round(t * DRAW)
    return None, None, 0                                       # a held still (with the life layer)


def render_one(sid, u, dur):
    import rv_film4_life as L
    t = u * dur
    sp, restore, _ = setup(sid, u, dur)
    keep_fn = A1.SHOTS[sid]
    if sp is None:
        sp = keep_fn()
    if LIFE[0] and "file" not in sp:                           # v2 (Tomas: "statiška"): drift, breathing, blinks, shake
        sp = L.shake(L.drift(sp, sid, t, dur), sid, t)
    A1.SHOTS[sid] = lambda sp=sp: sp
    try:
        if LIFE[0]:
            with L.alive(GLOBAL_T[0] + t):
                im, faults, _ = A6.still(sid)
        else:
            im, faults, _ = A6.still(sid)
    finally:
        A1.SHOTS[sid] = keep_fn
        if restore:
            restore()
    im = im.convert("RGB")
    if LIFE[0] and "file" in sp:
        im = L.drift_image(im, t, dur)
    return im, faults


LIFE = [True]
GLOBAL_T = [0.0]


def main():
    out_dir = "/tmp/rv_seg4"
    shutil.rmtree(out_dir, ignore_errors=True); os.makedirs(out_dir)
    n, log, cache = 0, [], {}
    t0 = 0.0
    for sid, dur in SPANS:
        GLOBAL_T[0] = t0; t0 += dur
        frames = int(round(dur * FPS))
        if LIFE[0]:
            import rv_film4_life as L
            base = set(render_one(sid, 0.0, dur)[1] and [str(x) for x in render_one(sid, 0.0, dur)[1]] or [])
            L.choose_sign(sid, lambda: [x for x in render_one(sid, 1.0, dur)[1] if str(x) not in base])
        for i in range(frames):
            j = i - i % (FPS // DRAW)
            u = j / max(1, frames - 1)
            _, restore, part = setup(sid, u, dur)
            if restore:
                restore()
            key = (sid, j) if LIFE[0] else (sid, part)
            if key not in cache:
                im, faults = render_one(sid, u, dur)
                cache = {key: im}
                if faults:
                    log.append((sid, round(u, 2), faults))
            cache[key].save(os.path.join(out_dir, "f%04d.png" % n)); n += 1
    mp4 = os.path.join(EP, "rv_film4_seg4_%s.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(out_dir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", mp4], check=True)
    print(mp4, n, "frames; faults:", log)


if __name__ == "__main__":
    main()
