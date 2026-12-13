"""Elbow audit (13 Dec, Tomas: "alkūnės išlenktos į vidų"): every human arm DRAWN (cast_cz2.arm2), its elbow's side.
An elbow is INWARD when it sits on the body's side of the shoulder->wrist line (bent toward the torso): no human arm
does that from the front. Mode 'now' = as the film draws; mode 'out' = the elbow-out rule tried (nothing is saved)."""
import os, sys, math, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.dirname(HERE); sys.path.insert(0, V5); os.chdir(V5)
import g4, g2, g3, silh_test as STT
CV = g2.CV; F = CV.F; o_ik = F.ik2; o_arm2 = CV.arm2
MODE = sys.argv[1] if len(sys.argv) > 1 else 'now'
LOG = []

def side(sh, el, wr, centre_x):
    vx, vy = wr[0] - sh[0], wr[1] - sh[1]; n = math.hypot(vx, vy) or 1; nx, ny = -vy / n, vx / n
    if nx * (sh[0] - centre_x) < 0: nx, ny = -nx, -ny                       # the normal pointing away from the body
    return (el[0] - sh[0]) * nx + (el[1] - sh[1]) * ny                       # > 0 elbow out, < 0 elbow in (px)

def arm2(c, sh, tgt, up, fo, bend, ws, col, lw=7, edge=None):
    el, wr = o_ik(sh, tgt, up, fo, bend)
    LOG.append((c.user_to_device(*sh), c.user_to_device(*el), c.user_to_device(*wr)))
    return o_arm2(c, sh, tgt, up, fo, bend, ws, col, lw, edge)
CV.arm2 = arm2
if MODE == 'out':                                                         # the elbow-out rule: of the two solutions, the elbow away from the body
    BODY = {}
    def outbend(sh, tg, UP, FO):
        cx = BODY.get('x')
        sols = [(b, o_ik(sh, tg, UP, FO, b)[0]) for b in (-1, 1)]
        if cx is None: return max(sols, key=lambda t: t[1][1])[0]
        return max(sols, key=lambda t: side(sh, t[1], o_ik(sh, tg, UP, FO, t[0])[1], cx))[0]
    for m in (g2, g3, STT): m._lowbend = outbend
    o_hs, o_ha = g2.hoody_steps, g2.hoody_arm
    def hs(c, x, *a, **k): BODY['x'] = x; return o_hs(c, x, *a, **k)
    g2.hoody_steps = hs
    o_h2 = CV.hoody2
    def h2(c, x, *a, **k): BODY['x'] = x; return o_h2(c, x, *a, **k)
    CV.hoody2 = h2

def run(keys):
    sh = {str(s[0]): s for s in g4.shots()}
    out = []
    for k in keys:
        del LOG[:]
        S = g4.render(sh[k])[0]
        z, cx, cy = g4.clamp_cam(*sh[k][3]); M = sh[k][2]
        tr = (lambda p: p) if callable(M) else (lambda p: g4.cam(p, z, cx, cy))
        arms = [(tr(a), tr(b), tr(w)) for a, b, w in LOG]
        c = cairo.Context(S); bad = 0
        for i, (a, b, w) in enumerate(arms):
            mates = [x for x in arms if x is not arms[i] and abs(x[0][1] - a[1]) < 4 and 20 < abs(x[0][0] - a[0]) < 400]
            if not mates or not (0 <= w[0] <= 1080 and 0 <= w[1] <= 1920): continue
            centre = (a[0] + mates[0][0][0]) / 2; sd = side(a, b, w, centre)
            colr = (0.9, 0.1, 0.1) if sd < -4 else (0.1, 0.7, 0.2)
            bad += sd < -4
            c.arc(b[0], b[1], 16, 0, 2 * math.pi); c.set_source_rgb(*colr); c.set_line_width(6); c.stroke()
        out.append((k, S, bad))
    return out

if __name__ == '__main__':
    keys = ['3', '5', '8', '13', '14', '6', '12']
    res = run(keys)
    for k, S, bad in res: print(MODE, 'shot', k, 'inward elbows', bad); S.write_to_png(os.path.join(HERE, 'el_%s_%s.png' % (MODE, k)))
    sc = .45; w, h = int(1080 * sc), int(1920 * sc)
    T = cairo.ImageSurface(cairo.FORMAT_RGB24, len(res) * (w + 6) + 6, h + 12); c = cairo.Context(T); c.set_source_rgb(.85, .85, .85); c.paint()
    for i, (k, S, bad) in enumerate(res):
        c.save(); c.translate(6 + i * (w + 6), 6); c.scale(sc, sc); c.set_source_surface(S, 0, 0); c.paint(); c.restore()
    T.write_to_png(os.path.join(HERE, 'elbows_%s.png' % MODE))
