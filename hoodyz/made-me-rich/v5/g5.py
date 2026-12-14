"""My AI Made Me Rich v5 - G5, the loop gate (CONCEPT.md "The seam").

Frame 0 (shot 1, home) and frame 719 (the end of shot 14, the steps) are composed together: the robot's hand (the
claw) and the $100 have the same centre, size and angle on both sides. The rest of each frame differs (declared).

It renders both frames through the G4 cameras, logs where props.claw and the $100 are drawn on screen (centre, scale,
angle), prints the differences and writes g5/mmr5_g5_seam.png (the two frames side by side, the seam area of each,
and an overlay of the two seam crops). Exit 1 when a tolerance is missed.

  python3 g5.py"""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import g4, props as P

OUT = os.path.join(HERE, 'g5'); os.makedirs(OUT, exist_ok=True)
TOL = dict(pos=6.0, scale=.05, angle=3.0)            # px, relative, degrees
LOG = []


def _m(c):
    m = c.get_matrix(); return math.hypot(m.xx, m.yx), math.degrees(math.atan2(m.yx, m.xx))


def _wire():
    o_claw, o_bill, o_cup, o_pin = P.claw, P.bill, P.cup, P.pincer

    def pincer(c, x, y, s, ang=math.pi / 2, layer='front'):
        if layer == 'front':
            sc, rot = _m(c); LOG.append(('pincer', c.user_to_device(x, y), s * sc, math.degrees(ang) + rot))
        return o_pin(c, x, y, s, ang, layer)

    def claw(c, x, y, s, ang=0.0, state='open', holding=None):
        sc, rot = _m(c); LOG.append(('claw', c.user_to_device(x, y), s * sc, math.degrees(ang) + rot))
        return o_claw(c, x, y, s, ang, state, holding)

    def bill(c, x, y, k=1.0, rot=0.0):
        sc, r0 = _m(c); a = rot + math.radians(r0)
        # frame 0: the note stands in the slot, only the half above (x, y) shows: its visible middle is 55 k up its long axis
        mid = c.user_to_device(x - math.cos(rot) * 55 * k, y - math.sin(rot) * 55 * k)
        LOG.append(('bill', mid, 110 * k * sc, (math.degrees(a)) % 180, 'flat, half out'))
        return o_bill(c, x, y, k, rot)

    def cup(c, x, y, k=1.0, state='empty'):
        if state == 'bill':                              # the folded note standing in the cup: props.cup translate(10, -176), rotate(-.3)
            c.save(); c.translate(x, y); c.scale(k, k); c.translate(10, -176); c.rotate(-.3)
            sc, r0 = _m(c); LOG.append(('bill', c.user_to_device(0, -6), 100 * sc, (r0 + 90) % 180, 'folded')); c.restore()
        return o_cup(c, x, y, k, state)
    for m in list(sys.modules.values()):
        for name, o, w in (('claw', o_claw, claw), ('bill', o_bill, bill), ('cup', o_cup, cup), ('pincer', o_pin, pincer)):
            try:
                if getattr(m, name, None) is o: setattr(m, name, w)
            except Exception: pass


def measure(shot):
    del LOG[:]
    no, name, M, (z, cx, cy) = shot[:4]
    S = g4.render(shot)[0]
    if not callable(M):                                  # a raster master: its props were drawn when shots() built it
        return S, None
    return S, list(LOG)


def run():
    _wire()
    # shot 1 is a raster master (built inside shots()): log while shots() builds it, then map through its camera
    del LOG[:]
    shots = {str(s[0]): s for s in g4.shots()}
    built = list(LOG)
    s1, s14 = shots['1'], shots['14e']
    z1, cx1, cy1 = g4.clamp_cam(*s1[3])
    first = [e for e in built if e[0] in ('claw', 'bill', 'pincer')]
    HOLD = 'pincer' if any(e[0] == 'pincer' for e in first) else 'claw'               # stage 6 C: the short pincer holds the note
    # shots() builds several masters; frame 0's are the first claw and bill (g2.panel_A('slot'))
    claw0 = next(e for e in first if e[0] == HOLD); bill0 = next(e for e in first if e[0] == 'bill')
    f0 = {'claw': (g4.cam(claw0[1], z1, cx1, cy1), claw0[2] * z1, claw0[3]), 'bill': (g4.cam(bill0[1], z1, cx1, cy1), bill0[2] * z1, bill0[3], bill0[4])}
    S0 = g4.render(s1)[0]
    S14, log = measure(s14)
    claw1 = [e for e in log if e[0] == HOLD][-1]; bill1 = [e for e in log if e[0] == 'bill'][-1]
    f1 = {'claw': (claw1[1], claw1[2], claw1[3]), 'bill': (bill1[1], bill1[2], bill1[3], bill1[4])}
    fails = []
    print('claw: scale and angle; bill: the visible length (px) and its long axis')
    print('%-6s %-22s %-22s %s' % ('', 'frame 0 (shot 1)', 'frame 719 (shot 14)', 'difference'))
    for k in ('claw', 'bill'):
        a, b = f0[k], f1[k]
        dp = math.hypot(a[0][0] - b[0][0], a[0][1] - b[0][1]); ds = abs(a[1] - b[1]) / max(a[1], 1e-6)
        da = abs((a[2] - b[2] + 180) % 360 - 180)
        print('%-6s (%4d,%4d) %6.2f %5.1f°  (%4d,%4d) %6.2f %5.1f°  pos %5.1f px  size %4.1f %%  angle %4.1f°' % (
            k, a[0][0], a[0][1], a[1], a[2], b[0][0], b[0][1], b[1], b[2], dp, ds * 100, da) + ('   [%s vs %s]' % (a[3], b[3]) if k == 'bill' else ''))
        if dp > TOL['pos']: fails.append('%s position %.0f px' % (k, dp))
        if ds > TOL['scale']: fails.append('%s size %.0f %%' % (k, ds * 100))
        if da > TOL['angle']: fails.append('%s angle %.0f°' % (k, da))
    # the sheet: both frames, then the seam crops around frame 0's claw, and their overlay
    c0 = f0['claw'][0]; R = 260
    T = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 405 + 3 * 270 + 60, 740); c = cairo.Context(T); c.set_source_rgb(.85, .85, .85); c.paint()
    for i, (S, lab) in enumerate(((S0, 'frame 0'), (S14, 'frame 719'))):
        c.save(); c.translate(10 + i * 415, 30); c.scale(.375, .375); c.set_source_surface(S, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(0, 0, 0); c.set_font_size(22); c.move_to(10 + i * 415, 22); c.show_text(lab)
    for j, (S, a) in enumerate(((S0, 1.0), (S14, 1.0), (None, .5))):
        x0 = 860 + j * 280; c.save(); c.translate(x0, 60); c.rectangle(0, 0, 270, 270); c.clip(); c.scale(270 / (2 * R), 270 / (2 * R)); c.translate(-(c0[0] - R), -(c0[1] - R))
        if S is None:
            c.set_source_surface(S0, 0, 0); c.paint(); c.set_source_surface(S14, 0, 0); c.paint_with_alpha(.5)
        else:
            c.set_source_surface(S, 0, 0); c.paint()
        c.restore(); c.set_source_rgb(0, 0, 0); c.set_font_size(18); c.move_to(x0, 50); c.show_text(('seam: frame 0', 'seam: frame 719', 'overlay 50 %')[j])
    T.write_to_png(os.path.join(OUT, 'mmr5_g5_seam.png'))
    print('G5 %s: %s' % ('PASS' if not fails else 'FAIL', '; '.join(fails) or 'claw and bill match'))
    return fails


if __name__ == '__main__':
    sys.exit(1 if run() else 0)
