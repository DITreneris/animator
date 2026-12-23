"""Approved. (E16): animation segment 3, 3.2-3.7 (process P5 (3): the machine and the catch), 20 Dec, Tomas "Proceed".

Code first (motion table v1). Each drawing is a board v4 still with the shot's moving parts set for that instant
(rv_film4_seg1's method). Hands: H hold, K a cut between painted keys on the beat, P a small slide of the cut-out.

  3.2   1.00  H  Don at the machine, the filter in upside down
  3.3   1.80  H  the panel: HUMAN APPROVAL REQUIRED, the needle in the green
  3.4a  1.59  H  Don, hands down, eyes on Father
  3.4b  0.60  P  his fingertip presses (D3 slides ~1 unit onto the button), held
  3.7a  0.40  K  the mug tips off the counter
  3.7b  0.35  K  his hand hooks it in the air
  3.7c  0.35  K  the steam passes; the mug on one finger
  3.7i  0.30  H  the cut-in: the mug on his finger

  python3 rv_film4_seg3.py  ->  ../the-review/rv_film4_seg3_v1.mp4 and _v1_10fps.png (540x960 test)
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
V = "v2"
SPANS = [("3.2", 1.00), ("3.3", 1.80), ("3.4a", 1.59), ("3.4b", 0.60), ("3.7a", 0.40), ("3.7b", 0.35), ("3.7c", 0.35),
         ("3.7i", 0.30)]
ease, seg, lerp = S1.ease, S1.seg, S1.lerp


def setup(sid, u, dur):
    """-> (spec or None, restore fn, cache key part)"""
    t = u * dur
    if sid == "3.4b":                                          # the press: the finger and hand slide onto the button
        gh.NUDGE["D3"] = (1.1 * ease(seg(t, 0.10, 0.35)), 0.0)
        return None, lambda: gh.NUDGE.pop("D3", None), min(round(t * DRAW), 6)
    return None, None, 0                                       # a held still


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
    out_dir = "/tmp/rv_seg3"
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
    mp4 = os.path.join(EP, "rv_film4_seg3_%s.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(out_dir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", mp4], check=True)
    print(mp4, n, "frames; faults:", log)


if __name__ == "__main__":
    main()
