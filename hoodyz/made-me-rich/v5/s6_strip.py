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


def _tug(f):
    """The pincer's sideways yank amount at frame f (24 px peaks at F4, F12, F20; 0 at F0, F8, F16)."""
    return 24 * (1 - math.cos(2 * math.pi * max(f, 0) / 8)) / 2 if f < 24 else 0.0


def motion(f):
    """C, stage 9 (the bill tug as a move): MY AI's short pincer on the bill's top right corner (the grip never slides).
    Nobody starts on the same frame: the pig follows the pincer 1 frame late, Hoody 2 frames late.
    F0-F21 three 24 px yanks toward the robot; F21-F23 ANTICIPATION: Hoody hunches, the pincer eases back 4 px;
    F24-F28 ACTION: he yanks the pig 20 px back while the pincer draws 28 in and 30 up; the bill slides out;
    F28-F30 OVERSHOOT: freed, the pincer springs 4 px past, Hoody sways back 28 px, the pig drops;
    F30-F34 SETTLE: the pincer back to its place, the pig bounces still, he settles; the bill swings and hangs."""
    if f < 24:
        a = _tug(f); ap = _tug(f - 1); ah = _tug(f - 2)
        ant = ease_io((f - 21) / 2) if f >= 21 else 0                                    # anticipation
        return dict(grip=(a - 4 * ant, 2 * ant), pig=(.25 * ap, 0), lean=.6 * ah + 6 * ant, rot=0.0, out=False), 'shock'
    e = ease_io((f - 24) / 4); ep = ease_io((f - 25) / 4); eh = ease_io((f - 26) / 4)
    if f < 28:
        return dict(grip=(-4 + 32 * e, 2 - 32 * e), pig=(-20 * ep, 0), lean=6 - 30 * eh, rot=0.0, out=False), 'shock'
    t = f - 28
    b0 = BETA_OUT[0]; beta = g2.BILL_HANG + (b0 - g2.BILL_HANG) * (1 + t / 3.5) * math.exp(-t / 3.5)
    ov = key(f, [(28, 0), (29, 4), (31, 0)])                                              # overshoot, then settle
    pig = (key(f, [(28, -18), (29, -20), (31, -12), (34, -10)]), key(f, [(28, 0), (29, 2), (30, 5), (31, 0)]))
    lean = key(f, [(28, -22), (30, -28), (32, -12), (34, 4), (36, 0)])
    mix = ease_out((f - 30) / 10) if f >= 30 else 0
    ex = 'shock' if f < 29 else ('mmr_dawn' if f < 40 else 'mmr_hopeful')
    return dict(grip=(28 + ov, -30 - ov), pig=pig, lean=lean, rot=0.0, out=True, beta=beta, mix=mix), ex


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
