"""Approved. (E16): animation segment 2, 6.1-6.10b (process P5 (2): approval and the silence), 20 Dec, Tomas "Pradėk".

Code first (motion table v1). Each drawing is a board v4 still with the shot's moving parts set for that instant
(rv_film4_seg1's method). Hands: H hold, K a cut between painted keys on the beat, P a small slide of the cut-out.

  6.1   1.00  H  the robot in the throne, HUMAN APPROVAL REQUIRED
  6.2   1.20  C  K2 v7 (locked file), held
  6.3a  0.40  H   6.3b 0.40 H
  6.4   1.20     push in on Don's eyes (the close -> 6.4's camera)
  6.5   1.00  P  D-point (the cut is the rise), then the finger drifts up 3 units while it hovers
  6.6   0.80  H  the hand freezes
  6.7   1.20  K  fists on his hips (the cut on the pull); the silence starts
  6.8   0.80  H  Sofía's card (patch)
  6.7b  1.38  H
  6.9   1.00  K  the robot seated 0.40 s, then up and stepping aside (its slide from the throne to its mark)
  6.10a 0.90  K  the tag TODAY (1.7b) then TOMORROW (1.7a) under his held pinch (F3)
  6.10b 1.00  H  F6 (the chair folded and the report), held; the cut to 7.1a is his exit

  python3 rv_film4_seg2.py  ->  ../the-review/rv_film4_seg2_v1.mp4 and _v1_10fps.png (540x960 test)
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
SPANS = [("6.1", 1.00), ("6.2", 1.20), ("6.3a", 0.40), ("6.3b", 0.40), ("6.4", 1.20), ("6.5", 1.00), ("6.6", 0.80),
         ("6.7", 1.20), ("6.8", 0.80), ("6.7b", 1.38), ("6.9", 1.00), ("6.10a", 0.90), ("6.10b", 1.00)]
ease, seg, lerp = S1.ease, S1.seg, S1.lerp


def setup(sid, u, dur):
    """-> (spec or None, restore fn, cache key part)"""
    t = u * dur
    if sid == "6.4":
        sp = A1.SHOTS["6.4"]()
        c0 = (A6.DON_6[0] + 40, 360, 2.6)
        sp["cam"] = lerp(c0, sp["cam"], ease(seg(t, 0.15, 1.0)))
        return sp, None, round(t * DRAW)
    if sid == "6.5":
        gh.NUDGE["D-point"] = (0.0, -3.0 * ease(seg(t, 0.2, 1.0)))
        return None, lambda: gh.NUDGE.pop("D-point", None), round(t * DRAW)
    if sid == "6.9":
        if t < 0.40:
            sp = A1.SHOTS["6.9"]()
            keep = sp["draw"]

            def draw(k):
                import rv_board4_act6 as M
                h = {"robot": M.robot_throne(k, "APPROVER: CEO", arms=M.RL.ROBOT_ARMS_6)}
                h["father"] = M.father_stand(k, (-1, 0.1))
                h["don"] = M.don(k, M.DON_6R, M.RL.HIPS2, "neutral", (1, -0.2), ("fist", "fist"))["head"]
                return h
            sp["draw"] = draw
            return sp, None, 0
        x0 = A1.THRONE[0]
        keep = A6.ROBOT_ASIDE
        A6.ROBOT_ASIDE = (x0 + (keep[0] - x0) * ease(seg(t, 0.40, 0.85)), keep[1])
        return None, lambda: setattr(A6, "ROBOT_ASIDE", keep), round(t * DRAW)
    if sid == "6.10a":
        if t < 0.45:
            sp = A1.SHOTS["1.7b"]()                           # TODAY under the pinch, then the turn (1.7a: TOMORROW)
            sp["state"] = dict(sp["state"], needle="red")
            return sp, None, 0
        return None, None, 1
    # 6.10b: held (v1 slid him out to screen right: the report and the chair crossed the button rail at once, and a
    # slide with no walk reads "moves by itself"); his exit is the cut to 7.1a's empty room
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
    out_dir = "/tmp/rv_seg2"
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
    mp4 = os.path.join(EP, "rv_film4_seg2_%s.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(out_dir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", mp4], check=True)
    print(mp4, n, "frames; faults:", log)


if __name__ == "__main__":
    main()
