"""Approved. (E16): Act VII acted, 0:52.1-0:55.8 (acting sheet act7 v1, 21 Dec, after Act VI v2 "proceed").

7.1a  the board's keys a1 (eyes down on the tail) / a2 (cut on 0.40: eyes up to TOMORROW, pleased).
7.1b  his heel feels for the lever, a finger short (0-0.30), finds it (0.30-0.45); the click: the throne tips back
      properly with him on it (0 -> TIP, 0.45-0.75), pleased; it springs up and settles (0.85-1.40), the heel back,
      eyes shut.
7.2   = 1.1a: the gripper swings down from behind the throne's back (0.20-1.05) onto the knob, then frame 0 held.
      The seam: its drift runs backwards (lands on the board's camera) and its breathing ends at the film's t = 0.
"""
import contextlib
import math
import os
import shutil
import sys

import rv_film4_act1 as F
import rv_board4_act1 as A1
import rv_board4_act7 as M7
import rv_film4_life as L
import rv_film4_act6 as F6

V = "v3"
ease, seg, lerp = F.ease, F.seg, F.lerp
patch = F6.patch

SHOTS = [("7.1a", 0.80, []), ("7.1b", 1.40, []), ("7.2", 1.50, [])]
TOTAL = sum(d for _, d, _ in SHOTS)
FEEL = (2.0, -16.0)
ON_KNOB = (6.0, -3.0)           # v2: the heel on the knob's top edge, not over it (HEEL_FOOT showed 18 % of the red
                                # knob; this 72 %; at (8, -4), 88 %, his shoe left the frame as the throne tipped)
HOLD_72 = 0.20                  # v2: 7.2's frame-0 hold (with 1.1a's 0.40: ~0.6 s still across the seam)


def ease_face(lid, smile, asym=0.0, look=(0.6, 0.6)):
    """Don's face eased between the board's keys (v2, as act VI's rv_dawn): lid 0 open .. 1 shut (kit's squint line);
    smile 0 flat .. 1 the pleased smile; asym lifts one corner (a smirk). At lid 1 and smile 0 it IS kit's squint."""
    import kit

    def wrap(keep):
        def face_draw(k, x, y, face, look_, glasses=False, seed=0):
            if face != "rv_ease":
                return keep(k, x, y, face, look_, glasses=glasses, seed=seed)
            if lid >= 0.999 and smile <= 0.001:
                return keep(k, x, y, "squint", look_, glasses=glasses, seed=seed)
            c = k.c
            skin = kit.PEOPLE["DON"]["skin"]
            for sx in (-17, 17):
                if lid >= 0.999:
                    c.set_source_rgb(*kit.INK); c.set_line_width(4)
                    c.move_to(sx - 9, y); c.curve_to(sx - 3, y + 3 * smile, sx + 3, y + 3 * smile, sx + 9, y); c.stroke()
                    continue
                kit.ellipse(k, sx, y, 10, 10, (1, 1, 1), seed + sx, shadow=False, lw=2 * (1 - lid) + 0.5)
                kit.ellipse(k, sx + look[0] * 4, y + 2 + look[1] * 3, 4.5, 4.5, kit.INK, seed + sx + 1, shadow=False, outline=False)
                top = y - 11 + 21 * lid                    # the upper lid down over the eye
                c.save(); c.new_path(); c.arc(sx, y, 12.5, 0, 2 * math.pi); c.clip()   # past the ring: no ghost
                c.set_source_rgb(*skin); c.rectangle(sx - 14, y - 14, 28, top - (y - 14)); c.fill(); c.restore()
                c.set_source_rgb(*kit.INK); c.set_line_width(3.4)
                c.move_to(sx - 10, top); c.curve_to(sx - 4, top + 1.5, sx + 4, top + 1.5, sx + 10, top); c.stroke()
            my = y + 28
            c.set_source_rgb(*kit.INK); c.set_line_width(4)
            d = 9 * smile
            c.move_to(-12, my - 2 * smile); c.curve_to(-5, my + d, 5, my + d, 13, my - 2 * smile - 6 * asym); c.stroke()
        return face_draw
    return F6.patch(kit, "face_draw", wrap)            # 7.1b: the heel starts this far past HEEL_SHORT (old sprawl units), feeling for it


def mix(a, b, u):
    return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def face_71b(t):
    """v2 (the review: no reset between the cut and no snap to sleep): pleased -> sure of himself -> blissful -> asleep"""
    if t < 0.45:
        return dict(lid=0.45, smile=0.35, asym=0.8)                       # a small lopsided smile, the eyes half shut
    if t < 0.85:
        u = ease(seg(t, 0.45, 0.70))
        return dict(lid=0.45 + 0.35 * u, smile=0.35 + 0.65 * u, asym=0.8 * (1 - u))   # the click: the big smile
    u = ease(seg(t, 0.90, 1.25))                                          # the smile goes, the lids close, asleep
    return dict(lid=0.80 + 0.20 * ease(seg(t, 1.00, 1.20)), smile=1.0 - u, asym=0.0)


def spec_71b(t):
    sp = M7.s71b("0")
    on = (M7.HEEL_FOOT[0] + ON_KNOB[0], M7.HEEL_FOOT[1] + ON_KNOB[1])
    if t < 0.45:                                              # the heel feels, a finger short, then finds the knob
        hs = (M7.HEEL_SHORT[0] + FEEL[0], M7.HEEL_SHORT[1] + FEEL[1])
        foot = mix(hs, M7.HEEL_SHORT, ease(seg(t, 0.0, 0.30)))
        foot = mix(foot, on, ease(seg(t, 0.32, 0.45)))
        lean = 0.0
    elif t < 0.85:                                            # the click: back properly, he rides it
        foot = (on[0], on[1] + 0.8 * knob_press(t))            # v3: the heel goes down with the knob
        lean = M7.TIP * ease(seg(t, 0.45, 0.75))
    else:                                                     # it springs up and settles; the heel back, asleep
        u = t - 0.85
        foot = None
        lean = M7.TIP * math.exp(-7.0 * u) * math.cos(2 * math.pi * 2.2 * u) * (1 - ease(seg(t, 1.15, 1.30)))   # v2: exactly level by the cut
    piv = M7.PIVOT

    def draw(k):
        c = k.c
        c.save(); c.translate(*piv); c.rotate(lean); c.translate(-piv[0], -piv[1])
        try:
            hd = M7._sprawl(k, foot, "rv_ease")
        finally:
            c.restore()
        hx, hy = hd[0] - piv[0], hd[1] - piv[1]
        return {"don": (piv[0] + hx * math.cos(lean) - hy * math.sin(lean), piv[1] + hx * math.sin(lean) + hy * math.cos(lean))}
    sp["draw"] = draw
    sp["state"] = dict(sp["state"], throne_lean=lean)
    return sp


def spec_72(t, dur=1.50):
    """v2 (the review: a deliberate act): out from behind the back, a beat's hesitation, a straight aim down at the red
    knob; then frame 0 held HOLD_72. v3 (review of v2, Tomas A: K1 stays): approach / capture / grip: the jaws spread
    wider than the knob, come down slowly on both sides of it (the last 0.15 s slower), then close up into K1's grip"""
    sp = A1.SHOTS["7.2"]()
    g = dur - HOLD_72                                         # the grip closes here (1.30)
    if t >= g:
        return sp
    root = (A1.THRONE[0] + 40, A1.THRONE[1] - 70)
    out = ease(seg(t, 0.15, 0.60))                            # swung out from behind the back, to above-right of the knob
    aim = ease(seg(t, 0.72, 1.00))                            # (0.60-0.72: the hesitation) then down at the knob
    ang = math.radians(-75.0 + 55.0 * out + 20.0 * aim)
    cap = 1 - (1 - seg(t, 1.00, g - 0.08)) ** 2               # capture: slow down past the knob's top, either side of it
    dy = -8.0 * (1 - aim) + (-8.0 + 20.0 * cap) * aim         # above it, then 12 below K1's: the jaws beside the knob
    grip = ease(seg(t, g - 0.08, g))                          # the grip: closed, up into K1's pose
    dy = dy * (1 - grip)
    jaw = 2.3 * ease(seg(t, 0.55, 0.72)) * (1 - grip)

    def behind(k):
        if t < 0.15:                                          # v2: not drawn before it starts out (at -75 deg it showed over
            return                                            # the throne's arm on 7.2's first frame)
        c = k.c
        c.save(); c.translate(*root); c.rotate(ang); c.translate(-root[0], -root[1]); c.translate(0, dy)
        try:
            A1.gripper(k, jaw=jaw)
        finally:
            c.restore()
    sp["behind"] = [behind]
    return sp


def knob_press(t):
    """v3: the knob under his heel: pressed 4 units (0.42-0.48), held while he rides it, let go when the heel goes
    (0.85) with a small spring back"""
    if t < 0.42:
        return 0.0
    if t < 0.85:
        return 4.0 * ease(seg(t, 0.42, 0.48))
    u = t - 0.85
    return 4.0 * math.exp(-10.0 * u) * math.cos(2 * math.pi * 3.0 * u)


@contextlib.contextmanager
def knob(dy):
    import dh_props as dhp
    keep = dhp.KNOB_DY[0]
    dhp.KNOB_DY[0] = dy
    try:
        yield
    finally:
        dhp.KNOB_DY[0] = keep


def beats(sid, t, dur):
    if sid == "7.1a":
        return (A1.SHOTS["7.1a1"]() if t < 0.40 else A1.SHOTS["7.1a2"]()), []
    if sid == "7.1b":
        return spec_71b(t), [ease_face(**face_71b(t)), knob(knob_press(t))]
    if sid == "7.2":
        return spec_72(t), []
    return None, []


@contextlib.contextmanager
def drift_backwards():
    keep = L.drift
    L.drift = lambda spec, sid, t, dur: keep(spec, sid, dur - t, dur)
    try:
        yield
    finally:
        L.drift = keep


def frames(out_dir):
    """F.frames, with 7.2's seam: its drift backwards, its film time ending at 0 (Act I's frame 0)"""
    from PIL import Image  # noqa: F401
    shutil.rmtree(out_dir, ignore_errors=True); os.makedirs(out_dir)
    n, log, t0, marks = 0, [], 0.0, []
    for sid, dur, lines in SHOTS:
        for k_ in ("7.1a", "7.1b", "7.2"):
            A1.SHOTS.setdefault(k_, A1.SHOTS.get("7.1b0"))
        checks = [dur] + ([0.75] if sid == "7.1b" else [])   # v2: 7.1b's widest moment is mid-shot (the tip), not its end
        if sid in ("7.1b", "7.2"):                       # v2: one camera across 7.1b -> 7.2 (both T, the same drawing):
            L.SIGN[sid] = 0                              # a drift in either made a small zoom jump at the cut
        else:
            L.choose_sign(sid, lambda: [f for tt in checks for f in F.render(sid, tt, dur, lines, t0 + tt)[1]])
        nfr = int(round(dur * F.FPS))
        last = None
        for i in range(nfr):
            if i % (F.FPS // F.DRAW) == 0 or (sid == "7.2" and i == nfr - 1):
                t = i / F.FPS
                tf = t0 + t - TOTAL                            # v2: the act's film time ends at 0 (frame 0): the breathing
                                                               # runs on across 7.1b -> 7.2 (v1: only 7.2 counted to 0)
                ctx = drift_backwards() if sid == "7.2" else contextlib.nullcontext()
                with ctx:
                    last, faults = F.render(sid, t, dur, lines, tf)
                if faults:
                    log.append((sid, round(t, 2), faults))
            last.save(os.path.join(out_dir, "f%04d.png" % n)); marks.append(sid); n += 1
        t0 += dur
    return n, log, marks


def main(mode="strip"):
    F.render = F6._with_edge(F.render)
    F.SHOTS[:] = SHOTS
    F.beats = beats
    F.V = V
    F._picks()
    A1.SHOTS.update(M7.SHOTS)
    out = "/tmp/rv_act7_%s" % V
    n, log, marks = frames(out)
    print(n, "frames; faults:", log)
    if mode == "strip":
        p = F.strip(out, marks)
        q = p.replace("rv_film4_act1_", "rv_film4_act7_")
        os.replace(p, q)
        print(q)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "strip")
