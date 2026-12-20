"""My AI Made Me Rich v5 - the arm and hand gate (hands round, step 2; 13 Dec).

G4 measured safe zones, faces and tails and passed 11 shots whose arms were poles or folded and whose props floated
beside the hand. This gate reads the arms the rigs actually solve and the props where they are actually drawn:

  ARM    every human arm drawn in frame: reach ratio = |shoulder->target| / (upper + fore) in 0.60..0.95
         (two equal bones: inner elbow angle 74..145 deg); above 1.0 the hand never arrives (a pole, the prop left behind)
  ROBOT  every MY AI arm drawn: the elbow bent at least 30 deg (inner angle <= 150)
  HOLD   a held prop (the shot's HELD list) within reach of a solved wrist: cup 55 px x zoom, shades 45 px x zoom;
         and (19 Dec, D5) the arm that holds it bent 74..145 deg inside: the reach ratio alone let a fist folded onto
         the cup's rim (~45 deg) through, because the gate only ever saw the G4 key stills
  MOTION (19 Dec, D5) every frame of the shots that move (stage9/street_b.py: 6, 8, 9) is gated too, as shot '8.23' etc.
  THUMB  no open hand (palm, fan) with its thumb side pointing down (more than 30 deg below level): a thumb under the hand reads broken
  FACE   no wrist or claw within 70 px x zoom of a face centre (a hand at the ear reads as a call; a claw over the eyes)

Nothing is drawn differently: it wraps the solvers and the prop functions, renders every G4 shot, and prints a table.
  python3 arm_gate.py          exit 1 if any shot or motion frame fails
  python3 arm_gate.py --keys   the G4 key stills only"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import g4, g3, g2, props as P, bling as BL
CV = g4.CV if hasattr(g4, 'CV') else g3.CV

HOLD_ANG = (74, 145)          # the canon corridor for a person's arm that holds a prop (rules-hands 'The arm')
HELD = {'5': ['cup'], '8': ['cup'], '9': ['cup'], '12': ['shades'], '13': ['cup', 'shades'], '14': ['cup', 'shades']}
import g2 as _g2
if _g2.EVA_SHADES_ON[0]:                                   # D6a / T8 pick D: on the steps the shades are worn, not held
    for _k in ('13', '14'): HELD[_k] = ['cup']
R_HOLD = {'cup': 55, 'shades': 45}
EDGE_HANDS = {'5': [(890, 1193)]}       # declared: the passer-by's hand, its sleeve out of the right frame edge (HAND_JOBS row 5)
ELBOW_LOW_OK = {'8': "Hoody's free arm, 'Seriously?' (Tomas 14 Dec): the elbow low and OUTSIDE his torso, the forearm rising out to the palm; the shoulder->wrist line test reads it as in",
                '9': "shot 9 continues shot 8's pose (Tomas 19 Dec, D5 A): the cup arm comes down with the same low, outside elbow"}
REST_MIN = 150                 # Tomas 19 Dec (D5 A): an arm hanging at rest (wrist below elbow below shoulder, holding nothing, inner angle >= 150)
                               # is a rest pose, not a reach: the reach corridor and the ELBOW IN test (no bend side on a straight arm) skip it
LOG = []                       # per shot: ('arm', sh, el, wr, ratio, inner) | ('robot', inner) | ('prop', kind, pt) | ('claw', pt)
STATE = {'draw': 0, 'robot': 0}


def _ang(a, b, c):
    v1 = (a[0] - b[0], a[1] - b[1]); v2 = (c[0] - b[0], c[1] - b[1]); d = math.hypot(*v1) * math.hypot(*v2) or 1
    return math.degrees(math.acos(max(-1, min(1, (v1[0] * v2[0] + v1[1] * v2[1]) / d))))


def _dev(c, p): return c.user_to_device(*p)


def _wire():
    F = CV.F; o_ik = F.ik2; o_arm2 = CV.arm2

    def arm2(c, sh, tg, u, f, b, *a, **k):
        el, wr = o_ik(sh, tg, u, f, b)
        LOG.append(('arm', _dev(c, sh), _dev(c, el), _dev(c, wr), math.hypot(tg[0] - sh[0], tg[1] - sh[1]) / (u + f), _ang(sh, el, wr)))
        return o_arm2(c, sh, tg, u, f, b, *a, **k)
    CV.arm2 = arm2
    o_tp = CV.taper

    def tp(c, pts, ws, col, *a, **k):                         # a forearm drawn as a tube (the hand over its end): its end is a wrist too
        if len(pts) == 3: LOG.append(('tube', _dev(c, pts[-1])))
        return o_tp(c, pts, ws, col, *a, **k)
    CV.taper = tp
    my = [m for m in sys.modules.values() if getattr(m, '__name__', '').endswith('myai') and hasattr(m, 'arm_points') and hasattr(m, 'myai')][0]
    o_ap, o_my = my.arm_points, my.myai; AI_POSES[0] = my.POSES

    def ap(q, pose):
        r = o_ap(q, pose)
        if STATE['robot']:
            (sx, sy), (ex, ey), (hx_, hy) = r[0], r[1], r[2]
            vx, vy = hx_ - sx, hy - sy; n = math.hypot(vx, vy) or 1; nx, ny = -vy / n, vx / n
            if nx * q < 0: nx, ny = -nx, -ny
            LOG.append(('robot', _ang(r[0], r[1], r[2]), (ex - sx) * nx + (ey - sy) * ny > 2))
        return r

    def mya(*a, **k):
        STATE['robot'] += 1
        try: return o_my(*a, **k)
        finally: STATE['robot'] -= 1
    for m in list(sys.modules.values()):
        try:
            if getattr(m, 'arm_points', None) is o_ap: m.arm_points = ap
            if getattr(m, 'myai', None) is o_my: m.myai = mya
        except Exception: pass

    def wrap(mod, name, kind):
        o = getattr(mod, name)

        def w(c, *a, **k):
            if kind == 'cup': LOG.append(('prop', 'cup', _dev(c, (a[0], a[1] - 70 * (a[2] if len(a) > 2 else 1)))))
            elif kind == 'claw': LOG.append(('claw', _dev(c, (a[0], a[1])), a[2] * math.hypot(c.get_matrix().xx, c.get_matrix().yx)))   # its scale on screen
            elif kind == 'shades':                             # held at the bridge or by a temple's tip: log all three grip points
                k_ = a[0] if a else 1.0
                for gp in ((0, -16), (-96, -22), (96, -22)): LOG.append(('prop', 'shades', _dev(c, (gp[0] * k_, gp[1] * k_))))
            return o(c, *a, **k)
        for m in list(sys.modules.values()):
            try:
                if getattr(m, name, None) is o: setattr(m, name, w)
            except Exception: pass
    wrap(P, 'cup', 'cup'); wrap(P, 'claw', 'claw'); wrap(P, 'pincer', 'claw'); wrap(BL, 'shades_local', 'shades')   # stage 6 C: the short pincer is MY AI's holding hand too
    o_rav = g2.robot_arm_v2                                    # stage 6 C: the reaching arm drawn on its own (not inside myai()): the ROBOT rule still sees it

    def rav(*a, **k):
        STATE['robot'] += 1
        try: return o_rav(*a, **k)
        finally: STATE['robot'] -= 1
    g2.robot_arm_v2 = rav
    o_mitt = CV.mitt
    for name in ('mitt', 'under_grip'):                       # every human hand drawn, in drawing order
        o = getattr(CV, name)

        def hw(c, shape, wr, *a, _o=o, **k):
            w_ = (a[1] if len(a) > 1 else 40) * math.hypot(c.get_matrix().xx, c.get_matrix().yx)
            LOG.append(('hand', _dev(c, wr), w_))
            if _o is o_mitt and len(a) >= 1:                   # THUMB: which way the thumb's side points on screen (mitt's ts across d)
                d = a[0]; ts = a[3] if len(a) > 3 else k.get('ts', 1); n = math.hypot(*d) or 1
                p0 = _dev(c, wr); p1 = _dev(c, (wr[0] - d[1] / n * ts * 10, wr[1] + d[0] / n * ts * 10))
                vx, vy = p1[0] - p0[0], p1[1] - p0[1]; m = math.hypot(vx, vy) or 1
                LOG.append(('thumb', p0, shape, vy / m))
            return _o(c, shape, wr, *a, **k)
        setattr(CV, name, hw)


def motion_shots():
    """The approved motion of shots 6, 8 and 9, every frame, as g4 shot tuples (the camera is the shot's own per frame)."""
    sys.path.insert(0, os.path.join(HERE, 'stage9')); import street_b as SB
    out = []
    import swing_t7 as T7, seam_t9 as T9, highfive_t6 as T6, shades_t8 as T8, slot_t10 as T10
    for n, fn, nf in (('2', T10.shot2, 45), ('10', T10.shot10, 45), ('3', T6.shot3, 60), ('13', T8.shot13, 60), ('6', SB.shot6, 60), ('8', SB.shot8, 75), ('9', SB.shot9, 45), ('11', T7.shot11, 75), ('14', T9.shot14, 96)):
        for lf in range(nf):
            M, cam_ = fn(lf); out.append(('%s.%02d' % (n, lf), 'motion', M, cam_, 'ITS MONEY', {}, [], False))
    return out


CTX = [None]
AI_POSES = [{}]


def _track_ctx():
    """Every context the shots draw into: the vector camera's, and the masters' own surfaces."""
    import cairo
    o = cairo.Context

    class Ctx(o):
        def __init__(s_, surf):
            o.__init__(s_, surf) if False else None
            CTX[0] = s_
    return Ctx


def run():
    import cairo
    _wire()
    # masters: draw each raster master again with a logging context, then map its points through that shot's camera
    o_ctx = cairo.Context
    made = []

    def Ctx(surf):
        c = o_ctx(surf); CTX[0] = c; made.append(c); return c
    rows = {}
    shots = []
    for name in ('g4', 'g3', 'g2', 'scene', 'frame0'):
        m = sys.modules.get(name)
        if m is not None and getattr(m, 'cairo', None) is cairo: pass
    cairo.Context = Ctx
    try:
        mlog = {}
        # build masters shot by shot so their logs are attributed
        import g2
        builders = {'1': lambda: g4.master(lambda: g2.panel_A('slot')), '1b': lambda: g4.master(lambda: g2.panel_A('up', expr='hopeful')),
                    '2': lambda: g3.T1_insert(), '5': lambda: g4.master(lambda: g3.T2()[1][1]), '13': lambda: g4.master(g2.panel_B),
                    '11': lambda: g4.m_shot11()}
        for k, b in builders.items():
            del LOG[:]; b(); mlog[k] = list(LOG)
        del LOG[:]
        S = g4.shots()
        if '--keys' not in sys.argv: S += motion_shots()
    finally:
        cairo.Context = o_ctx
    bad_total = 0
    print('%-4s %-6s %-6s %-6s %-6s  %s' % ('shot', 'arms', 'ARM', 'ROBOT', 'HOLD', 'FACE / details'))
    for s in S:
        no, name, M, (z, cx, cy), label, faces, bubbles, ph = s
        z, cx, cy = g4.clamp_cam(z, cx, cy)
        k = str(no); kh = k.split('.')[0]                     # a motion frame '8.23' takes shot 8's HELD list
        if callable(M):
            del LOG[:]
            cairo.Context = Ctx
            try: g4.render(s)
            finally: cairo.Context = o_ctx
            log = list(LOG); tr = lambda p: p
        else:
            log = mlog.get(k, []); tr = lambda p, z=z, cx=cx, cy=cy: g4.cam(p, z, cx, cy)
        fpos = {n: g4.cam(v, z, cx, cy) for n, v in faces.items() if n not in ('palm', 'women')}
        inf = lambda p: -40 <= p[0] <= 1120 and 200 <= p[1] <= 1960
        arms, robots, props, claws, hands, tubes, thumbs = [], [], [], [], [], [], []
        order = {}
        seen = set()
        for e in log:
            if e[0] == 'arm':
                sh, el, wr = tr(e[1]), tr(e[2]), tr(e[3])
                key = (round(sh[0]), round(sh[1]), round(wr[0]), round(wr[1]))
                if key in seen or not (inf(wr) or inf(el)): continue
                seen.add(key); arms.append((sh, el, wr, e[4], e[5]))
            elif e[0] == 'robot': robots.append((e[1], e[2]))
            elif e[0] == 'prop': props.append((e[1], tr(e[2]), len(hands) + len(props) + len(arms)))
            elif e[0] == 'claw': claws.append((tr(e[1]), e[2] * (1 if callable(M) else z)))
            elif e[0] == 'tube': tubes.append(tr(e[1]))
            elif e[0] == 'thumb': thumbs.append((tr(e[1]), e[2], e[3]))
            elif e[0] == 'hand': hands.append((len(hands) + len(props) + len(arms), tr(e[1]), e[2] * (1 if callable(M) else z)))
        held_pts = [p for kk, p, i in props if kk in HELD.get(kh, []) and inf(p)]
        rest = lambda a: a[2][1] > a[1][1] > a[0][1] and a[4] >= REST_MIN and all(math.hypot(a[2][0] - p[0], a[2][1] - p[1]) > R_HOLD['cup'] * z for p in held_pts)
        f_arm = ['%.2f/%d°' % (a[3], a[4]) for a in arms if not (0.60 <= a[3] <= 0.95) and not rest(a)]
        for i, a in enumerate(arms):                           # ELBOW IN: the elbow on the body's side of the shoulder->wrist line
            if rest(a): continue
            mates = [b for b in arms if b is not a and abs(b[0][1] - a[0][1]) < 4 and 20 < abs(b[0][0] - a[0][0]) < 400]
            if not mates: continue
            mates.sort(key=lambda b: abs(b[0][0] - a[0][0]))            # her own other shoulder: the nearest one at that height
            cxb = (a[0][0] + mates[0][0][0]) / 2; sh, el, wr = a[0], a[1], a[2]
            vx, vy = wr[0] - sh[0], wr[1] - sh[1]; n = math.hypot(vx, vy) or 1; nx, ny = -vy / n, vx / n
            if nx * (sh[0] - cxb) < 0: nx, ny = -nx, -ny
            if (el[0] - sh[0]) * nx + (el[1] - sh[1]) * ny < -4:
                if kh in ELBOW_LOW_OK and el[1] > sh[1] and (el[0] - sh[0]) * (sh[0] - cxb) > 0: continue   # 19 Dec: the elbow low (below the shoulder) and not over the torso; was 'wrist above the elbow', which dropped the same pose as the hand came down   # written exception, see ELBOW_LOW_OK
                f_arm.append('ELBOW IN (%d,%d)' % el)
        f_rob = sorted({('%d°' % round(r)) + ('' if okp else ' elbow-in') for r, okp in robots if r > 150 or not okp})
        f_hold = []
        for kind in HELD.get(kh, []):                           # a hand within reach of it, drawn AFTER it (fingers over its front)
            ps = [(p, i) for kk, p, i in props if kk == kind and inf(p)]
            if not ps: continue
            near = [(math.hypot(p[0] - h[0], p[1] - h[1]), i, j) for p, i in ps for j, h, _w in hands]
            d = min(near)[0] if near else 9999
            if d > R_HOLD[kind] * z: f_hold.append('%s: no hand (%dpx)' % (kind, d))
            elif not any(dd <= R_HOLD[kind] * z and j > i for dd, i, j in near): f_hold.append('%s: drawn over the hand' % kind)
            else:                                              # D5: the holding arm's inner elbow angle
                hp = [h for j_, h, _w in hands if j_ == min(near)[2]][0]
                own = [a for a in arms if math.hypot(a[2][0] - hp[0], a[2][1] - hp[1]) < 30 * z]
                if own:
                    ang = min(own, key=lambda a: math.hypot(a[2][0] - hp[0], a[2][1] - hp[1]))[4]
                    if not HOLD_ANG[0] <= ang <= HOLD_ANG[1]: f_hold.append('%s: holding arm %d deg' % (kind, ang))
        for j, h, hw_ in hands:                                # a hand that is no arm's (or forearm tube's) wrist: a second hand (unless declared as an edge hand)
            if any(abs(h[0] - ex_) < 6 and abs(h[1] - ey_) < 6 for ex_, ey_ in EDGE_HANDS.get(k, [])): continue
            ends = [a[2] for a in arms] + tubes
            if inf(h) and ends and min(math.hypot(h[0] - e_[0], h[1] - e_[1]) for e_ in ends) > max(12 * z, .45 * hw_): f_hold.append('loose hand (%d,%d)' % h)
        f_hold += ['THUMB DOWN %s (%d,%d)' % (sh_, p[0], p[1]) for p, sh_, dy in thumbs if inf(p) and dy > .5 and sh_ in ('palm', 'fan')]   # the thumb's side more than 30 deg below level
        f_face = []
        for n, fp in fpos.items():
            for a in arms:
                if math.hypot(a[2][0] - fp[0], a[2][1] - fp[1]) < 70 * z: f_face.append('hand@%s' % n)
            for cl in claws:
                cp, cs = cl
                if inf(cp) and math.hypot(cp[0] - fp[0], cp[1] - fp[1]) < 120 * cs: f_face.append('claw@%s' % n)   # within its head's size (the robot's face screen ~ 120 units)
        nbad = len(f_arm) + (1 if f_rob else 0) + len(f_hold) + len(f_face)
        bad_total += nbad > 0
        print('%-4s %-6d %-6s %-6s %-6s  %s%s' % (k, len(arms), 'FAIL' if f_arm else 'ok', 'FAIL' if f_rob else 'ok', 'FAIL' if f_hold else 'ok',
              ('FAIL ' + ','.join(sorted(set(f_face)))) if f_face else 'ok',
              ('  | arms ' + ' '.join(f_arm) if f_arm else '') + ('  | robot ' + ' '.join(f_rob[:4]) if f_rob else '') + ('  | ' + ' '.join(f_hold) if f_hold else '')))
    print('ARM GATE: %d of %d shots fail' % (bad_total, len(S)))
    return bad_total


if __name__ == '__main__':
    sys.exit(1 if run() else 0)
