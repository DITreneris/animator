"""Text boxes against the series' own app zones (1080x1920). The numbers are read from uptimez/src/speech_gate.py (SAFE, RAIL) and uptimez/CLAUDE.md G3 (y > 720 at 540x960): no web, no typed copies.
    import zonegate as Z;  Z.check([(name, (x0, y0, x1, y1)), ...])      raises on a fault"""
import os, re, cairo
_U = os.path.dirname(os.path.abspath(__file__)) + "/../../../../"
_s = open(_U + "src/speech_gate.py").read(); _g = lambda n: tuple(2 * int(v) for v in re.search(n + r" = \(([^)]*)\)", _s).group(1).split(","))
SAFE, RAIL = _g("SAFE"), _g("RAIL"); LOW = 2 * int(re.search(r"dead zones \(y > (\d+)", open(_U + "CLAUDE.md").read()).group(1))
def bad(b):
    x0, y0, x1, y1 = b; r = []
    if x0 < SAFE[0] or y0 < SAFE[1] or x1 > SAFE[2]: r.append("outside SAFE")
    if y1 > LOW: r.append("under the app's caption")
    if x1 > RAIL[0] and y1 > RAIL[1] and y0 < RAIL[3]: r.append("under the buttons")
    return r
def capbox(who, text, dx=0):
    """the box rtvcap.cap draws for these words"""
    c = cairo.Context(cairo.ImageSurface(0, 9, 9)); c.select_font_face("Inter", 0, 1); c.set_font_size(52); R = text.split("|"); R[0] = (who + ": " if who else "") + R[0]
    w = max(c.text_extents(r).x_advance for r in R) + 82; h = 34 + 66 * len(R); return (540 - w / 2 + dx, 1436 - h, 540 + w / 2 + dx, 1436)
OLD = [("a caption too low", (212, 1405, 868, 1499)), ("a name strip at the foot", (0, 1745, 1080, 1920)), ("a tag under the buttons", (590, 726, 990, 834))]      # real faults of Ruby TV 5, v7
assert all(bad(b) for _, b in OLD), "the gate no longer catches the old faults"
def check(L):
    F = [(n, [round(v) for v in b], bad(b)) for n, b in L if bad(b)]
    if F: raise SystemExit("ZONES: %s" % F)
    print("zones: %d boxes, no faults" % len(L))
