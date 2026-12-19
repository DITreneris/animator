"""Coming to the Meeting: the big men's hands, Gemini cut-outs (15 Dec; Tomas: "kliento rankas ir sargybinių rankas
reikia perdaryti ... stambių vyriškų rankų", then "reikia generuoti su gemini" for both).

The canon's coded attempts are uptimez `src/hands_v16_big.py` (test `docs/hands-big-test-v1.md`); the picks here are
Gemini paints on our own work frames:
  the bodyguard's folded hands   gemini/guard_clasp_gemini_G2.jpg   (one hand over the other, fingers over the edge)
  the Client's two hands         gemini/client_hands_gemini_K1.jpg  (one hanging, one in the pocket, the thumb out)

Cut-out: the work frame is drawn again with the rig's hands switched off (kit.HAND and hands_ps.draw no-ops); what the
paint has that this handless drawing has not is the hands (and their cuffs), and nothing of the old hands can show at
an edge. In a film the rig draws without hands and the cut-out is painted in the rig's own coordinates (its x, feet,
scale and flip), so it follows every camera, duck, bow and nod (the invitation's method, one cut-out everywhere).
Only the pose the paint was made for: the guard's GUARD_POSE (None), the Client's "stand". Opt-in: `install()`.

  python3 ctm_big_hands.py     ->  gemini/guard_clasp_cut.png, gemini/client_hands_cut.png + a check sheet
"""
import contextlib
import os

import cairo
import numpy as np
from PIL import Image
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, "..", "coming-to-the-meeting", "gemini")
W, H = 1080, 1920
GUARD_AT = (540, 2350, 4.2)                  # where the work frame drew him: x, feet, scale
CLIENT_AT = (560, 1990, 2.9)
SOFIA_AT = (540, 2050, 4.0)
PICK = {"guard": "guard_clasp_gemini_G2.jpg", "client": "client_hands_gemini_K1.jpg",
        "sofia": "sofia_hands_gemini_S2.jpg", "sofia_R": "sofia_hands_gemini_S2.jpg", "sofia_bag": "sofia_bag_gemini_B7.jpg"}
NAME = {"guard": "guard_clasp", "client": "client_hands", "sofia": "sofia_hands", "sofia_R": "sofia_hand_R",
        "sofia_bag": "sofia_bag"}
AT = {"guard": GUARD_AT, "client": CLIENT_AT, "sofia": SOFIA_AT, "sofia_R": SOFIA_AT, "sofia_bag": SOFIA_AT}
BOXES = {"guard": [(280, 1300, 800, 1760)],                       # where the hands are (work-frame px)
         "client": [(150, 1380, 420, 1760), (520, 1360, 820, 1640)],
         "sofia": [(220, 1450, 440, 1740), (640, 1450, 860, 1740)],      # both at rest: the set, for later films
         "sofia_R": [(640, 1450, 860, 1740)],
         "sofia_bag": [(150, 1420, 460, 1920)]}                           # her right hand and the burgundy bag (Tomas, 15 Dec)                             # the free hand (the other holds the invitation)
_CUT = {}
OPEN_HOLES = {"sofia_bag"}
_ORIG = {}


@contextlib.contextmanager
def no_hands():
    import kit
    import hands_ps as hp
    keep = (kit.HAND[0], hp.draw)
    kit.HAND[0] = lambda *a, **k: None
    hp.draw = lambda *a, **k: None
    try:
        yield
    finally:
        kit.HAND[0], hp.draw = keep


def _guard(k, hands=True):
    import dh_cast as dc
    f = (_ORIG.get("guard") or dc.guard)
    if hands:
        return f(k, GUARD_AT[0], GUARD_AT[1], GUARD_AT[2], seed=1600)
    with no_hands():
        return f(k, GUARD_AT[0], GUARD_AT[1], GUARD_AT[2], seed=1600)


def _client(k, hands=True):
    import bld_staging as ST
    import client_ob as co
    f = _ORIG.get("client") or co.client
    ST.CANON_PEOPLE[0] = True
    try:
        def draw():
            if hands:
                f(k, CLIENT_AT[0], CLIENT_AT[1], CLIENT_AT[2], pose="stand")
            else:
                with no_hands():
                    f(k, CLIENT_AT[0], CLIENT_AT[1], CLIENT_AT[2], pose="stand")
        ST._canon_draw(draw)
    finally:
        ST.CANON_PEOPLE[0] = False


def _sofia(k, hands=True):
    import bld_staging as ST
    import sofia_da as sd
    f = _ORIG.get("sofia") or sd.sofia
    ST.CANON_PEOPLE[0] = True
    try:
        def draw():
            if hands:
                f(k, SOFIA_AT[0], SOFIA_AT[1], SOFIA_AT[2], pose="stand")
            else:
                with no_hands():
                    f(k, SOFIA_AT[0], SOFIA_AT[1], SOFIA_AT[2], pose="stand")
        ST._canon_draw(draw)
    finally:
        ST.CANON_PEOPLE[0] = False


def work(who, hands=True):
    """the work frame as made for Gemini (the same wall, floor and figure)"""
    import kit
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    if who == "guard":
        c.set_source_rgb(0.42, 0.45, 0.55); c.paint()
        c.rectangle(0, 1500, W, 420); c.set_source_rgb(0.30, 0.33, 0.42); c.fill()
        _guard(kit.Ctx(c, 0), hands)
    elif who == "client":
        c.set_source_rgb(0.47, 0.50, 0.60); c.paint()
        c.rectangle(0, 1640, W, 280); c.set_source_rgb(0.36, 0.39, 0.47); c.fill()
        _client(kit.Ctx(c, 0), hands)
    else:
        c.set_source_rgb(0.47, 0.50, 0.60); c.paint()
        c.rectangle(0, 1700, W, 220); c.set_source_rgb(0.36, 0.39, 0.47); c.fill()
        _sofia(kit.Ctx(c, 0), hands)
    s.flush()
    a = np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :W, :3][..., ::-1].copy()
    return a


def make(who):
    base = work(who, hands=False).astype(np.int16)
    full = work(who, hands=True).astype(np.int16)
    gem = np.asarray(Image.open(os.path.join(G, PICK[who])).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32)
    bg = np.abs(gem - full).max(axis=2) < 24                          # tone match on what both share (patch tool's way)
    for ch in range(3):
        gs, ws = gem[..., ch][bg], full[..., ch][bg].astype(np.float32)
        a_ = ws.std() / max(1e-3, gs.std()); b_ = ws.mean() - a_ * gs.mean()
        gem[..., ch] = np.clip(a_ * gem[..., ch] + b_, 0, 255)
    d = np.abs(gem.astype(np.int16) - base).max(axis=2)
    box = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in BOXES[who]:
        box[y0:y1, x0:x1] = True
    m = ndimage.binary_opening((d > 34) & box, iterations=2)
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    m = np.isin(lab, [i + 1 for i, s_ in enumerate(sizes) if s_ > 1500])
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=4))
    if who in OPEN_HOLES:                                             # what the paint left as the frame (the wall between
        m &= ndimage.binary_dilation(d > 20, iterations=1)           # the bag's handles) is not cut out
    m = ndimage.binary_dilation(m, iterations=2)                      # the outline's outer edge
    al = ndimage.gaussian_filter(m.astype(np.float32), 0.8)
    rgba = np.dstack([gem.astype(np.uint8), (np.clip(al, 0, 1) * 255).astype(np.uint8)])
    p = os.path.join(G, "%s_cut.png" % NAME[who])
    Image.fromarray(rgba, "RGBA").save(p)
    return p


def _surface(path):
    if path not in _CUT:
        im = Image.open(path).convert("RGBA")
        a = np.asarray(im).astype(np.float32)
        pre = a.copy(); pre[..., :3] *= a[..., 3:4] / 255.0                # cairo wants premultiplied BGRA
        bgra = np.dstack([pre[..., 2], pre[..., 1], pre[..., 0], a[..., 3]]).astype(np.uint8)
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        np.ndarray((H, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :W] = bgra
        s.mark_dirty()
        _CUT[path] = s
    return _CUT[path]


PASTED = []       # what was laid in the last drawing (the scene file's prop check reads it)


def _paste(k, who, x, feet, s, flip=False):
    PASTED.append(who)
    at = AT[who]
    surf = _surface(os.path.join(G, "%s_cut.png" % NAME[who]))
    c = k.c
    c.save()
    c.translate(x, feet); c.scale((-1 if flip else 1) * s / at[2], s / at[2]); c.translate(-at[0], -at[1])
    c.set_source_surface(surf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    c.restore()


def install():
    """opt-in for this film: every guard in GUARD_POSE and every Client in "stand" draws the Gemini hands"""
    import dh_cast as dc
    import client_ob as co
    if os.environ.get("CTM_NOBADGE") and "badge" not in _ORIG:      # 17 Dec (Tomas): no name card on Don anywhere
        import don_v4 as dv
        _ORIG["badge"] = dv.staff_badge
        dv.staff_badge = lambda k_, name, *a, **kw: None          # every name card (Don, Pam): Tomas 17 Dec
    if "guard" in _ORIG:
        return
    _ORIG["guard"], _ORIG["client"] = dc.guard, co.client

    def guard(k, x, feet, s=1.0, pose=None, flip=False, seed=1600, mouth=None):
        if pose is not None and pose is not dc.GUARD_POSE:
            return _ORIG["guard"](k, x, feet, s, pose=pose, flip=flip, seed=seed, mouth=mouth)
        with no_hands():
            o = _ORIG["guard"](k, x, feet, s, pose=pose, flip=flip, seed=seed, mouth=mouth)
        _paste(k, "guard", x, feet, s, flip)
        return o

    def client(k, x, feet, s=1.0, pose="arrive", *a, **kw):
        if pose != "stand":
            return _ORIG["client"](k, x, feet, s, pose, *a, **kw)
        with no_hands():
            o = _ORIG["client"](k, x, feet, s, pose, *a, **kw)
        _paste(k, "client", x, feet, s)
        return o
    dc.guard, co.client = guard, client
    if SOFIA[0]:
        import sofia_da as sd
        _ORIG["sofia"] = sd.sofia

        def sofia(k, x, y, s=1.0, pose="hold", *a, **kw):
            if pose != "stand":
                return _ORIG["sofia"](k, x, y, s, pose, *a, **kw)
            import kit
            import hands_ps as hp
            keep = hp.draw

            def draw_(k_, shape, hx, hy, w, skin, d, arm, *a_, **kw_):     # her screen-right hand off (and the left
                if arm > 0 or BAG[0]:                                      # one too when the bag is in it)
                    return None
                return keep(k_, shape, hx, hy, w, skin, d, arm, *a_, **kw_)
            hp.draw = draw_
            try:
                o = _ORIG["sofia"](k, x, y, s, pose, *a, **kw)
            finally:
                hp.draw = keep
            _paste(k, "sofia_R", x, y, s)
            if BAG[0]:
                _paste(k, "sofia_bag", x, y, s)
            return o
        sd.sofia = sofia


SOFIA = [False]
BAG = [False]     # opt-in (15 Dec, Tomas: "jos kvietimą keičiam į rankinę"): the bag in her right hand instead of the invitation   # opt-in (15 Dec, Tomas: "ir sofia pasidarom su gemini gražias rankas su raudonu manikiūru")


def bag_on_paint(png, render_fn):
    """a Gemini frame painted on our work frame: the bag laid where her rig's right wrist is in that shot (the drawing
    run once on a dummy surface records where and at what scale the rig was called); covers the painted envelope"""
    import sofia_da as sd
    got = {}
    f = sd.sofia

    def spy(k, x, y, s=1.0, pose="hold", *a, **kw):
        got.update(m=k.c.get_matrix(), x=x, y=y, s=s)
        return f(k, x, y, s, pose, *a, **kw)
    sd.sofia = spy
    try:
        render_fn()
    finally:
        sd.sofia = f
    if not got:
        return False
    import kit
    surf = cairo.ImageSurface.create_from_png(png)
    k = kit.Ctx(cairo.Context(surf), 0)
    k.c.set_matrix(got["m"])
    _paste(k, "sofia_bag", got["x"], got["y"], got["s"])
    surf.write_to_png(png)
    return True


def uninstall():
    import dh_cast as dc
    import client_ob as co
    if _ORIG:
        dc.guard, co.client = _ORIG["guard"], _ORIG["client"]
        if "sofia" in _ORIG:
            import sofia_da as sd
            sd.sofia = _ORIG["sofia"]
        _ORIG.clear()


if __name__ == "__main__":
    import rv_board4_act1  # noqa: F401  (E16's machine first, as the boards)
    for who in ("guard", "client", "sofia", "sofia_R", "sofia_bag"):
        print(make(who))
