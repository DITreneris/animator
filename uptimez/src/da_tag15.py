"""The Double Agent 15a part 1 (30 Dec, Tomas's /grill-me): ONE ticket on the throne, the price on one side and REVIEW TOMORROW on
the other. The loop opens as it ends, on REVIEW TOMORROW; Don's first haul spins it to $49,999 (1.1h, 0.2 s); it hangs there on the
throne's back until Father's hand takes its edge and flicks it round (1.3b). Opt-in: ON[0]; everything else draws as before."""
import inspect
import math

ON = [False]
SQ, FACE = [1.0], ["review"]                                 # the card's width as it turns, the side seen
ROW = "s1 1.1 from 0.6 s - 1.3"
SPIN = {6: 42, 8: 100, 10: 152, 12: 204, 14: 168}            # 1.1h, on twos: frame -> degrees (180 = the price), past it and back
SWAY = {6: .16, 8: .22, 10: .12, 12: -.08, 14: -.10, 16: .03, 18: .05}
FLICK = {.42: 74, .50: 128, .58: 200, .67: 166}              # 1.3b, on its drawings (12 a second)
HAND_IN, GRIP, LET, OUT = .25, .33, .42, .75                 # his hand: at the edge, turns it, lets go, gone
MOVE = [0, 0.0]
_F = {}


def on(seg=None):
    import da_frame15 as FR
    return ON[0] and FR.ON[0] and (seg is None or FR.AT[0] == seg)


def _turn(deg, front):
    """front: the side seen at 0 degrees"""
    c = math.cos(math.radians(deg)); other = {"review": "price", "price": "review"}[front]
    SQ[0] = max(.07, abs(c)); FACE[0] = front if c >= 0 else other


def _back(k, *a, **kw):
    return _F["back"](k, *a, **kw)


def hand(S1, t):
    import da_layouts as L
    from da_motion import ease, seg
    td = S1.drawn(t); hx0, hy0 = L.TX - 56 * L.TS, S1.F - 432 * L.TS

    def cast(k_):
        c = k_.c; q = int(round(td * 12))
        deg = 0
        for t0, d in FLICK.items():
            if q >= int(round(t0 * 12)):
                deg = d
        if q > int(round(.67 * 12)):
            deg = 180
        if int(round(GRIP * 12)) <= q < int(round(LET * 12)):
            deg = 38
        tt = td - LET
        ang = .30 * math.exp(-4.5 * tt) * math.cos(2 * math.pi * 2.2 * tt) if tt >= 0 else (.06 if deg else 0.0)
        _turn(deg, "price")
        c.save(); c.translate(hx0, hy0); c.rotate(ang); c.translate(-hx0, -hy0); _F["on_back"](k_); c.restore()
        SQ[0], FACE[0] = 1.0, "review"
        S1.declare("1.3b", k_, t, [("tag knot", (hx0 - 14, hy0, 28, 34))])
        come, go = ease(seg(td, 0.0, HAND_IN)), ease(seg(td, LET, OUT))
        if td < OUT:
            import da_canon_father as CF
            e0, e1, z, r = S1.TAG_EDGE
            ex = hx0 + e0 * (math.cos(math.radians(38)) if int(round(GRIP * 12)) <= q < int(round(LET * 12)) else (.4 if q >= int(round(LET * 12)) else 1)) + 130 * (1 - come) + 230 * go
            ey = hy0 + e1 - 26 * (1 - come) - 36 * go
            CF.reach(k_, "tag" if q < int(round(LET * 12)) else "leave", ex, ey, z, rot=r, far=(200, 40))
        return {"tag": (hx0, hy0 + 30, 30)}
    return cast


def install():
    if _F:
        return
    import da_anim_s1 as S1
    import da_frame15 as FR
    import da_layouts as L
    import dh_props as P

    def copy(fn, subs, ns):
        s = inspect.getsource(fn)
        for a, b in subs:
            assert s.count(a) == 1, a
            s = s.replace(a, b)
        d = dict(vars(inspect.getmodule(fn))); d["_T15"] = ns; exec(s, d); return d[fn.__name__]
    me = type("N", (), dict(SQ=SQ, FACE=FACE))
    rv = copy(L.review_tag, [("    W, H = 104, 58\n", "    W, H = 104, 58; c.scale(_T15.SQ[0], 1)\n"),
                             ('for txt, yy in (("REVIEW", 32), ("TOMORROW", 48)):', 'c.set_font_size(14 if _T15.FACE[0] == "review" else 20)\n    for txt, yy in ((("REVIEW", 32), ("TOMORROW", 48)) if _T15.FACE[0] == "review" else (("$49,999", 42),)):')], me)
    keep_rv, keep_back, keep_price = L.review_tag, L.tag_on_back, P._price_tag
    pr = copy(P._price_tag, [("    c.translate(0, ln)\n", "    c.translate(0, ln); c.scale(_T15.SQ[0], 1)\n")], me)

    def on_back(k):
        L.review_tag = rv; L.tag_on_back.__globals__["review_tag"] = rv
        try:
            keep_back(k)
        finally:
            L.review_tag = keep_rv
    _F["on_back"] = on_back

    def tag_on_back(k):
        if on(ROW):
            SQ[0], FACE[0] = 1.0, "price"
            c = k.c; x, f = MOVE[0], S1.F                    # with the throne as it lurches and rocks (1.3)
            c.save(); c.translate(L.TX + x, f); c.rotate(MOVE[1]); c.translate(-L.TX, -f); on_back(k); c.restore(); FACE[0] = "review"
        else:
            keep_back(k)
    L.tag_on_back = tag_on_back

    def price(k, style, seed):
        if not on("1.1h") or FR.AT[1] >= 20:
            return keep_price(k, style, seed)
        f = FR.AT[1] // 2 * 2
        _turn(0 if f < 6 else SPIN.get(f, 180), "review"); old = P.TAG_ANG[0]; P.TAG_ANG[0] = SWAY.get(f, 0.0)
        try:
            if FACE[0] == "price":
                pr(k, style, seed)
            else:
                rv(k, -52, -404 - 24 * .885, .885, "A", ang=SWAY.get(f, 0.0))
        finally:
            P.TAG_ANG[0] = old; SQ[0], FACE[0] = 1.0, "review"
    P._price_tag = price
    ff, cast0 = S1.floor_frame, S1.s13b_cast

    def floor_frame(sid, cast, kw, **k2):
        if on(ROW) and sid in ("1.2", "1.3", "1.3c"):
            fn = L.pss.throne; free = dict(zip(fn.__code__.co_freevars, fn.__closure__ or ()))
            MOVE[:] = [kw.get("throne_dx", 0), free["rock"].cell_contents if "rock" in free else 0.0]
            try:
                return ff(sid, cast, dict(kw, tag=True), **k2)
            finally:
                MOVE[:] = [0, 0.0]
        return ff(sid, cast, kw, **k2)
    S1.floor_frame = floor_frame
    S1.s13b_cast = lambda t: hand(S1, t) if on("s1 1.3b-1.3b") else cast0(t)
