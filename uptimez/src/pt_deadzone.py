"""Dead-zone audit of the Prompt Telephone loop at 540x960 (lessons 33, 125, 126, 170).
Zones: app bar y<105; captions y>720; right buttons x>470 for 380<y<860; left x<30."""
import sys, math, collections
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairo, kit, canon_hands
canon_hands.setup(edition="2026-12-10")
import pt_loop as P, pt4, pt_hands as ph, pt_canon_sheets as ls, hands_ps as hp
LOG = []
def boxed(mod, name, label, kind):
    fn = getattr(mod, name)
    def w(k, *a, **kw):
        rec = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)
        raw = isinstance(k, cairo.Context)
        rc = cairo.Context(rec); rc.set_matrix((k if raw else k.c).get_matrix())
        try:
            fn(rc if raw else kit.Ctx(rc, 0), *a, **kw)
            x, y, ww, hh = rec.ink_extents()
            lab = label(a) if callable(label) else label
            LOG.append((lab, kind, (x, y, x + ww, y + hh)))
        except Exception:
            pass
        return fn(k, *a, **kw)
    setattr(mod, name, w)
boxed(kit, "sfx", lambda a: "SFX " + a[0], "text")
boxed(P, "sfx", lambda a: "SFX " + a[0], "text")
boxed(kit, "bubble", lambda a: "bubble " + a[0], "text")
boxed(P.kit, "bubble", lambda a: "bubble " + a[0], "text")
boxed(pt4, "big_tile", lambda a: "tile " + a[0], "text")
boxed(P, "gold_tile", lambda a: "tile " + a[0], "text")            # v4: the gold tiles (the audit was blind to them)
for n in ("ui_chat", "ui_dialog", "ui_post"):
    boxed(ls, n, "screen " + n, "text")
boxed(P, "marker", "Pam's marker", "prop")
boxed(ph, "bottle", "RUSH's bottle", "prop")
boxed(P, "printout", "Don's printout", "prop")
boxed(P, "new_order", "new printout + palm", "prop")
o_hp = hp.draw
def hp_draw(k, g, hx, hy, w, *a, **kw):
    if g != "_held" and g != "quiet":
        cc = k if isinstance(k, cairo.Context) else k.c
        X, Y = cc.user_to_device(hx, hy); sc = math.sqrt(abs(cc.get_matrix().xx * cc.get_matrix().yy))
        r = w * sc * 1.1
        LOG.append(("hand " + g, "prop", (X - r, Y - r, X + r, Y + r)))
    return o_hp(k, g, hx, hy, w, *a, **kw)
hp.draw = hp_draw
ZONES = {"app bar (top)": (-1e9, -1e9, 1e9, 105), "captions (bottom)": (-1e9, 720, 1e9, 1e9),
         "buttons (right)": (470, 380, 1e9, 860), "left edge": (-1e9, -1e9, 30, 1e9)}
def inter(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    return max(0, w) * max(0, h)
faults = collections.defaultdict(list)
N = int(round(P.L * 30))
for i in range(N):
    t = i / 30
    LOG.clear()
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); c = cairo.Context(S); P.frame(kit.Ctx(c, 0), t)
    for lab, kind, b in LOG:
        area = max(1, (b[2] - b[0]) * (b[3] - b[1]))
        for zn, z in ZONES.items():
            f = inter(b, z) / area
            if (kind == "text" and f > 0.02) or (kind == "prop" and f > 0.25):
                faults[(lab, zn)].append(t)
def spans(ts):
    out = []; s = p = ts[0]
    for x in ts[1:]:
        if x - p > 0.05: out.append((s, p)); s = x
        p = x
    out.append((s, p)); return ", ".join("%.2f-%.2f" % sp for sp in out)
print("frames:", N)
for (lab, zn), ts in sorted(faults.items(), key=lambda kv: kv[1][0]):
    print("%-34s %-18s %3d fr  %s" % (lab[:34], zn, len(ts), spans(ts)))
