"""PICK A SIDE v9: the hand gates on the painted (cut-out) hands (Tomas, 28 Dec: "4.2 ranka ar ji turi kabeti neprijungta",
"mes turime tokius gates, tik tu ju neleidi"). The series' gates log the coded hands; a pasted one passed them unseen.
  LOOSE   read from the picture. An insert: what the hand drawers add to the frame must run out of the frame's edge (canon,
          rules-hands: "no stub reads as a floating hand"). A shot with people: every hand's own shape must join one with a head.
  ARM     hands_lr.check_arms (uptimez canon): elbows over the shoulder, folded or tucked arms
  plant() 4.2's hand as it was (cut at the cuff) must fail LOOSE. What it does not see: which way a painted thumb points."""
import numpy as np
import cairo
from scipy import ndimage
OFF = [False]
LAID = []
INSERTS = ("4.1", "4.2", "5.2", "5.7")


def install(PG):
    import hands_ps as hp, of_scenes as ofs                    # hands_lr.setup() goes BEFORE ps_gem_hands.install (after it, it redraws 2.3's arm)
    GH = PG.GH

    def off(mod, name, log=False):
        f = getattr(mod, name)

        def g(*a, **kw):
            if OFF[0]:
                return None
            if log:
                c = getattr(a[0], "c", a[0]); LAID.append((c.get_target().get_width(), c.user_to_device(a[3], a[4])))
            return f(*a, **kw)
        for at in ("_psgem",):
            if hasattr(f, at):
                setattr(g, at, getattr(f, at))
        setattr(mod, name, g)
    off(GH, "lay", True); off(PG, "paste"); off(hp, "draw"); off(ofs, "insert_cuff")


def px(s):
    s.flush(); w, h = s.get_width(), s.get_height()
    return np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, :3].astype(int).copy()


def edge(m):
    return m[:4].any() or m[-4:].any() or m[:, :4].any() or m[:, -4:].any()


def loose(ps, sh):
    """-> faults of one still (540 wide), drawn by ps.render (no bubbles)"""
    out = []
    if sh["cam"] == "screen" and sh["id"] not in INSERTS:      # the photo and the booth: whole people, their sleeves are not the hand drawers'
        return out
    if sh["cam"] == "screen":
        a = px(ps.render(sh)[0]); OFF[0] = True
        try:
            b = px(ps.render(sh)[0])
        finally:
            OFF[0] = False
        lab, n = ndimage.label(ndimage.binary_closing(np.abs(a - b).max(2) > 9, iterations=2))
        for i, sl in enumerate(ndimage.find_objects(lab)):
            m = lab == i + 1
            if m.sum() > 1500 and not edge(m):
                out.append("LOOSE: a hand of %d px at x %d-%d, y %d-%d ends inside the frame" % (m.sum(), sl[1].start, sl[1].stop, sl[0].start, sl[0].stop))
        return out
    LAID.clear(); a = px(ps.render(sh)[0]); laid = [p for w, p in LAID if w == ps.W]; faces = dict(ps.LAST[0])
    b = px(ps.render(dict(sh, cast=lambda k: {}, fg=None, story=[]))[0]); ps.LAST[0] = faces
    lab, n = ndimage.label(ndimage.binary_dilation(np.abs(a - b).max(2) > 20, iterations=1))
    ok = set()
    for x, y, r in faces.values():
        x0, x1, y0, y1 = [int(v) for v in (max(0, x - r / 2), min(ps.W, x + r / 2), max(0, y - r / 2), min(ps.H, y + r / 2))]
        if x1 > x0 and y1 > y0:
            ok |= set(np.unique(lab[y0:y1, x0:x1]))
    for i in range(1, n + 1):
        if edge(lab == i):
            ok.add(i)
    for x, y in laid:
        if 6 < x < ps.W - 6 and 6 < y < ps.H - 6:
            q = set(np.unique(lab[int(y) - 5:int(y) + 6, int(x) - 5:int(x) + 6])) - {0}
            if q and not q & ok:
                out.append("LOOSE: a hand at (%d, %d) joined to nobody" % (x, y))
    return out
