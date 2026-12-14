"""My AI Made Me Rich v5, stage 6: the first second as a blocking strip (Tomas 13 Dec: frame 0 OK, shot 1 camera A).

F0-F23  the tug: three yanks toward the robot, the pig (and the bill in its slot) dragged with the claw, Hoody leaning after it
F24-F27 his big yank back
F28-F34 the bill pops free; the pig drops back to him (jolt), Hoody sways back and settles; from F30 his face 'hopeful'
F29-F40 the claw carries the bill up to its 'up' place (1b); F30-F40 the camera pulls back from the seam zoom 1.5 to 1.1
F40-    "Trust me."

Frame 0 is drawn by the same master as G5's (no motion parameter at F0), so the seam stays exact.
  python3 s6_strip.py [step]     writes stage6/s6_strip.png (default every 3rd frame, 0..42 = 10 fps)"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cairo
import g2, g4
import kit
_mouth = kit.mouth


def _mmr_mouth(c, kind, op):                                                    # film-local mouths: the kit's grin, smaller (the shared kit is not changed)
    if kind in ('mmr_grin70', 'mmr_grin87'):
        k = .70 if kind == 'mmr_grin70' else .87; c.save(); c.translate(0, 62); c.scale(k, k); c.translate(0, -62); _mouth(c, 'grin', op); c.restore()
    else: _mouth(c, kind, op)
kit.mouth = _mmr_mouth
kit.FACES.setdefault('mmr_dawn', ('big', ('raised', 'raised'), 'mmr_grin70'))     # shock -> dawning: the eyes still wide, a small grin
kit.FACES.setdefault('mmr_hopeful', ('open', ('raised', 'raised'), 'mmr_grin87'))  # naive optimism: 'hopeful' with its grin 13 % smaller (audit)
from scene import text as T, hx, INK

W, H = 1080, 1920
HO_A = (330, 960)
CAM_1B = (1.1, 470, 1060)


def ease_io(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
def ease_out(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
def ease_in(t): t = min(max(t, 0), 1); return t * t


def key(f, seq):
    """Linear in-between of (frame, value) keys."""
    if f <= seq[0][0]: return seq[0][1]
    for (f0, v0), (f1, v1) in zip(seq, seq[1:]):
        if f <= f1: return v0 + (v1 - v0) * (f - f0) / (f1 - f0)
    return seq[-1][1]


TILT = 0.0                                     # no tip (measured: the most upright pull MY AI's arm can reach is a straight drag; audit: a smaller swing)


def motion(f):
    """C (Tomas 13 Dec): MY AI beside the pig, its short pincer on the bill's top right corner (the grip never slides).
    F0-F23 three 24 px yanks toward the robot, the pig and the bill going with the pincer; F24-F28 Hoody yanks the pig
    back 20 px while the pincer draws 28 px in and 30 up toward MY AI's shoulder (the most upright pull its arm reaches): the bill slides out
    along the slot; F28 free: the pig drops back, the bill swings on its corner and hangs; F29-F40 the pincer carries it
    up beside MY AI's head. One elbow branch throughout (each frame's arm the nearest to the last)."""
    if f < 24:
        a = 24 * (1 - math.cos(2 * math.pi * f / 8)) / 2
        return dict(grip=(a, 0), pig=(a, 0), lean=.6 * a, rot=0.0, out=False), 'shock'
    e = ease_io((f - 24) / 4)
    if f < 28:
        return dict(grip=(28 * e, -30 * e), pig=(-20 * e, 0), lean=-24 * e, rot=TILT * e, out=False), 'shock'
    t = f - 28
    b0 = BETA_OUT[0]; beta = g2.BILL_HANG + (b0 - g2.BILL_HANG) * (1 + t / 3.5) * math.exp(-t / 3.5)   # settles onto its hang without a whip (audit: the swing broke)
    rot = TILT * key(f, [(28, 1), (30, -.25), (32, .08), (34, 0)])
    pig = (key(f, [(28, -20), (31, -12), (34, -10)]), key(f, [(28, 0), (30, 4), (31, 0)]))
    lean = key(f, [(28, -28), (30, -14), (32, 4), (34, 0)])
    mix = ease_out((f - 29) / 11) if f >= 29 else 0
    ex = 'shock' if f < 29 else ('mmr_dawn' if f < 40 else 'mmr_hopeful')   # stage 8 (mute test: the smile came too soon, 'putting it in?'): wide eyes to F39, the smile on 'Trust me.'
    return dict(grip=(28, -30), pig=pig, lean=lean, rot=rot, out=True, beta=beta, mix=mix), ex


BETA_OUT = [None]


def camera(f, cam0):
    """Hold the seam camera to F28, then ease (in-out) to 1b's camera as clamped (the unclamped 470 sat off the set: the
    clamp shoved it sideways mid-move); still from F38."""
    t = ease_io((f - 28) / 10) if f >= 28 else 0
    end = g4.clamp_cam(*CAM_1B)
    return tuple(a + (b - a) * t for a, b in zip(cam0, end))


def frame(f, cam0):
    if f == 0: g2.PREV_POSE[0] = None; M = g4.master(lambda: g2.panel_A('slot'))   # frame 0: the G5 master itself
    else:
        if f >= 28 and BETA_OUT[0] is None:                                     # the bill's angle as it leaves the slot (F27's)
            keep = g2.PREV_POSE[0]; mo, ex = motion(27); g4.master(lambda: g2.panel_A('slot', expr=ex, mo=mo)); BETA_OUT[0] = g2.MO['beta']; g2.PREV_POSE[0] = keep
        mo, ex = motion(f); M = g4.master(lambda: g2.panel_A('slot', expr=ex, mo=mo))
    lean = 0 if f == 0 else motion(f)[0]['lean']
    c0 = g4.clamp_cam(*cam0); hz = g4.cam(HO_A, *c0); side0 = 1 if 300 > hz[0] else -1  # the tail's side as frame 0 has it, kept
    cf = g4.clamp_cam(*camera(f, cam0)); hf = g4.cam(HO_A, *cf); k = cf[0] / c0[0]                 # with the camera, not his quick sway (the tail's tip still follows his face)
    bpos = (hf[0] + (300 - hz[0]) * k, hf[1] + (640 - hz[1]) * k)                   # the bubble rides with his head (its offset scaled with the camera, the text not): frame 0's tail on every frame
    bub = [('MAKE ME RICH!', 'Hoody', bpos, side0)] if f < 40 else [('Trust me.', 'MY AI', (760, 700))]
    shot = (1, 'F%d' % f, M, camera(f, cam0), 'OUR MONEY', {'Hoody': (HO_A[0] + lean, HO_A[1]), 'MY AI': (g2.ROBOT_FACE[0][0] - (55 if f >= 40 else 0), g2.ROBOT_FACE[0][1])}, bub, False)
    S, fails = g4.render(shot)                                                  # (MY AI's point 55 px in for its line: render puts the tip 115 px out, on its ear; this lands it on the screen's edge)
    return S, fails, dict(g2.REPORT)


if __name__ == '__main__':
    step = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    g4.master(lambda: g2.panel_A('slot')); cam0 = g4.seam_cam(g2.CLAW0[0])
    frames = list(range(0, 43, step))
    tw = 270; th = int(H * tw / W); pad = 12; cols = 5; rows = (len(frames) + cols - 1) // cols
    Sh = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (tw + pad) + pad, rows * (th + 40) + 60); c = cairo.Context(Sh)
    c.set_source_rgb(*hx('ece6dc')); c.paint()
    T(c, 'STAGE 6: the first 1.4 s (30 fps frames, every 3rd: 0.0-1.4 s)', Sh.get_width() / 2, 32, 26, INK)
    bad = 0; os.makedirs(os.path.join(HERE, 'stage6', 'frames'), exist_ok=True)
    for i, f in enumerate(frames):
        S, fails, rep = frame(f, cam0)
        S.write_to_png(os.path.join(HERE, 'stage6', 'frames', 's6_f%02d.png' % f))
        X = pad + (i % cols) * (tw + pad); Y = 60 + (i // cols) * (th + 40)
        c.save(); c.translate(X, Y); c.scale(tw / W, tw / W); c.set_source_surface(S, 0, 0); c.paint(); c.restore()
        T(c, 'F%d  %.1fs%s' % (f, f / 30, ' FAIL' if fails else ''), X + tw / 2, Y + th + 22, 18, hx('c0262d') if fails else INK)
        bdeg = round(math.degrees(g2.MO.get('beta', math.pi / 2))) if f else 90; ps_ = g2.ROBOT_A[0][0][2]
        arm = [rep.get(('A', 'hoody arm', q), 0) for q in (1, -1)]; elb = [rep.get(('A', 'hoody elbow', q), 100) for q in (1, -1)]
        print('F%02d' % f, fails or 'ok', 'claw miss %s px' % rep.get(('S6', 'claw to its target', 'px'), '-'), 'grip-slot %s' % rep.get(('S6', 'grip to slot', 'px'), '-'), 'bill %d deg' % bdeg, 'arm %s' % [round(v, 1) for v in ps_], 'hand miss %s' % arm, 'elbows %s' % elb)
        bad += bool(fails) or max(arm) > 2 or not all(74 <= e_ <= 145 for e_ in elb)       # the arm gate's elbow corridor
    Sh.write_to_png(os.path.join(HERE, 'stage6', 's6_strip.png'))
    print('STRIP', 'PASS' if not bad else 'FAIL'); sys.exit(1 if bad else 0)
