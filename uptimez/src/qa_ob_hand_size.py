"""The hand's size against its owner's head, on every drawing (The Onboarding v21, hands plan v2, steps 1 and 3).

Tomas, 7 Dec: "KODEL TAM PACIAM ZMOGUI SKIRTINGAI PAISAI RANKAS". Read-only: nothing drawn changes. Every call of a
hand function is logged with its size in the canon's units, and every head with its width, both in device pixels; a
hand belongs to the person whose skin colour it is drawn in (every cast skin is its own colour).

The canon's units (bp_hand_rows_films.py, the canon's own sheet of rows): `hands_ps.draw` w, `clutch` w, `pinch` w,
`tap_insert` w, `handle_grip` w, `board_two` w; `wrap_palm` is drawn at 0.8 w, so its w / 0.8; `phone_grip` at
s = w / 17 x 0.62, so its s x 17 / 0.62. Male 17, female 15. Only the outermost hand call counts (hands_v4.draw calls
hands_ps.draw; tap_insert draws a finger with it).

  python3 qa_ob_hand_size.py ob      every drawing of The Onboarding (ob_anim)       -> /tmp/hs/ob.json
  python3 qa_ob_hand_size.py ps      Pick a Side, every shot at 3 times                -> /tmp/hs/ps.json
  python3 qa_ob_hand_size.py da      The Double Agent, scenes 1-7, every shot, 3 times -> /tmp/hs/da.json
  python3 qa_ob_hand_size.py rv      Approved. (E16), every board v4 still in film order -> /tmp/hs/rv.json + the gate
                                     (H4, 15 Dec: one size per person, Father included; inserts not measured)
"""
import importlib
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = "/tmp/hs"

# (module, function, size parameter, factor to the canon's w)
HAND_FNS = [
    ("hands_ps", "draw", "w", 1.0), ("hands_v4", "draw", "w", 1.0), ("of_cast", "ps_hand", "w", 1.0),
    ("hands_v6", "clutch", "w", 1.0), ("of_cast", "clutch", "w", 1.0), ("hands_v6", "wrap_palm", "w", 1 / 0.8),
    ("hands_v9_pinch", "draw", "w", 1.0), ("hands_v4", "tap_insert", "w", 1.0),
    ("hands_v4", "handle_grip_v5b", "w", 1.0), ("of_cast", "handle_grip", "w", 1.0),
    ("hands_v4", "phone_grip", "s", 17 / 0.62), ("of_cast", "phone_grip", "s", 17 / 0.62),
    ("hand_lib_v4", "draw", "w", 1.0), ("hand_lib_v4", "draw_lr", "w", 1.0),
    ("hand_lib_v3", "draw", "w", 1.0), ("hand_lib_v3", "draw_lr", "w", 1.0),
    ("hands_v14_sheet", "sheet_hold", "w", 1.0), ("hands_v10_insert", "tap_insert_v10", "w", 1.0),
    ("of_cast", "cartoon_hand", "w", 1.0), ("client_ps", "hand", "w", 1.0), ("of_cast", "quiet_hand", "w", 1.25),
]
REC = []            # this drawing: dicts
_DEPTH = [0]


def _scale(c):
    xx, yx, xy, yy, _x0, _y0 = c.get_matrix()
    return math.sqrt(abs(xx * yy - xy * yx))


def _ctx(a0):
    return getattr(a0, "c", a0)


def _replace(old, new):
    for m in list(sys.modules.values()):
        d = getattr(m, "__dict__", None)
        if not d:
            continue
        for k, v in list(d.items()):
            try:
                if v is old:
                    setattr(m, k, new)
                elif isinstance(v, dict):
                    for kk, vv in list(v.items()):
                        if vv is old:
                            v[kk] = new
                elif isinstance(v, list):
                    for i, vv in enumerate(v):
                        if vv is old:
                            v[i] = new
            except Exception:
                pass


def _who(skin):
    try:
        return tuple(round(float(x), 3) for x in skin[:3])
    except Exception:
        return None


def _surf(c):
    """the target surface's size (E16, 15 Dec: fits and masks draw hands on scratch surfaces the frame never shows)"""
    try:
        t = c.get_target()
        return (t.get_width(), t.get_height())
    except Exception:
        return None


def _hand_wrap(name, f, param, factor):
    import inspect
    sig = inspect.signature(f)

    def w(*a, **kw):
        _DEPTH[0] += 1
        try:
            if _DEPTH[0] == 1:
                try:
                    b = sig.bind_partial(*a, **kw)
                    size = b.arguments.get(param)
                    skin = b.arguments.get("skin", None)
                    c = _ctx(a[0])
                    x, y = c.user_to_device(*([b.arguments[p] for p in ("x", "y")] if "x" in b.arguments
                                              else [b.arguments.get("hx", 0), b.arguments.get("hy", 0)]))
                    if size is not None:
                        REC.append(dict(kind="hand", fn=name, g=b.arguments.get("g") or b.arguments.get("pose"),
                                        part=b.arguments.get("part"), skin=_who(skin),
                                        w=round(float(size) * factor * _scale(c), 2), at=(round(x), round(y)),
                                        arm=b.arguments.get("arm", b.arguments.get("side")), edge=b.arguments.get("edge"),
                                        body_x=(c.user_to_device(b.arguments["body_x"], 0)[0] if b.arguments.get("body_x") is not None else None),
                                        d=(list(c.user_to_device_distance(*b.arguments["d"])) if b.arguments.get("d") is not None else None),
                                        mirror=c.get_matrix()[0] < 0, surf=_surf(c),
                                        caller=_caller()))
                except Exception as e:                                           # never break the drawing
                    REC.append(dict(kind="err", fn=name, err=str(e)))
            return f(*a, **kw)
        finally:
            _DEPTH[0] -= 1
    w.__wrapped_hs__ = f
    return w


SKIP = ("qa_ob_hand_size.py", "hands_ps.py", "hands_v4.py", "hands_v6.py", "hands_v9_pinch.py", "canon_hands.py",
        "hands_lr.py", "of_cast.py", "kit.py", "contextlib.py", "ob_hands.py", "hand_lib_v4.py", "hand_lib_v3.py",
        "da_arms.py", "rv_hands.py", "inspect.py")


def _caller():
    f = sys._getframe(2)
    while f is not None:
        b = os.path.basename(f.f_code.co_filename)
        if b not in SKIP:
            return "%s:%d %s" % (b, f.f_lineno, f.f_code.co_name)
        f = f.f_back
    return "?"


def _heads():
    import kit
    oe, oc = kit.ellipse, kit.cut

    def ellipse(k, cx, cy, rx, ry, fill, seed, **kw):
        if fill is not None and len(fill) == 3 and rx >= 38 and 0.85 < rx / max(ry, 1e-6) < 1.18 and _DEPTH[0] == 0:
            c = k.c
            x, y = c.user_to_device(cx, cy)
            REC.append(dict(kind="head", skin=_who(fill), w=round(2 * rx * _scale(c), 2), at=(round(x), round(y)),
                            surf=_surf(c)))
        return oe(k, cx, cy, rx, ry, fill, seed, **kw)

    def cut(k, pts, fill, *a, **kw):
        try:
            if fill is not None and len(fill) == 3 and len(pts) >= 20 and _DEPTH[0] == 0:
                xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
                bw, bh = max(xs) - min(xs), max(ys) - min(ys)
                if 70 <= bw <= 130 and 0.8 < bh / bw < 1.4:
                    c = k.c
                    x, y = c.user_to_device((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2)
                    REC.append(dict(kind="head", skin=_who(fill), w=round(bw * _scale(c), 2), at=(round(x), round(y)),
                                    surf=_surf(c)))
        except Exception:
            pass
        return oc(k, pts, fill, *a, **kw)
    _replace(oe, ellipse)
    _replace(oc, cut)
    try:                                                   # 20 Dec (step 9, H13): client_of builds the Client by exec into
        import client_of as cof                            # a plain dict, which _replace never sees: his head went unlogged
        g = getattr(getattr(cof, "client", None), "__globals__", None)
        if isinstance(g, dict) and g is not vars(cof):
            for kk, vv in list(g.items()):
                if vv is oe:
                    g[kk] = ellipse
                elif vv is oc:
                    g[kk] = cut
    except Exception:
        pass


def install():
    for mn, fn, param, factor in HAND_FNS:
        try:
            m = importlib.import_module(mn)
        except Exception:
            continue
        f = getattr(m, fn, None)
        if f is None or hasattr(f, "__wrapped_hs__"):
            continue
        _replace(f, _hand_wrap("%s.%s" % (mn, fn), f, param, factor))
    _heads()


def _cards():
    """every bank card drawn (ob_anim.card): its corner in device px, for the held-thing check"""
    import ob_anim as A
    if hasattr(A.card, "__wrapped_hs__"):
        return
    o = A.card

    def card(k, cx, cy, ang, w, arm, side=1):
        x, y = k.c.user_to_device(cx + A.CARD_SHIFT[0], cy + A.CARD_SHIFT[1])
        REC.append(dict(kind="held", what="card", at=(x, y), w=w * _scale(k.c)))
        return o(k, cx, cy, ang, w, arm, side)
    card.__wrapped_hs__ = o
    A.card = card


def drawing():
    out = list(REC); REC.clear()
    return out


# ---------------------------------------------------------------- films
def run_ob(every=1):
    A = importlib.import_module("ob_anim")
    install()
    _cards()
    res = []
    for s in A.T["shots"]:
        for n in range(s["n0"], s["n0"] + s["nd"], every):
            REC.clear()
            A.still(n / 12.0 + 1e-4, 540)
            res.append(dict(shot=s["shot"], n=n, t=round(n / 12.0, 3), rec=drawing()))
    return res


def run_ps():
    import ps_film as P
    P.OUT = "/tmp/hs/ps_tiles"; os.makedirs(P.OUT, exist_ok=True)
    install()
    res = []
    sids = list(P.DUR.keys())
    items = [(sid, round(P.DUR[sid] * f, 3), "") for sid in sids for f in (0.15, 0.5, 0.85)]
    o_draw = P.drawing

    def drawing_(sid, t):
        REC.clear()
        r = o_draw(sid, t)
        res.append(dict(shot=sid, t=t, rec=drawing()))
        return r
    P.drawing = drawing_
    P.STILLS[1] = items
    try:
        P.stills(1)
    except Exception as e:
        print("ps stills:", e)
    return res


def run_da():
    """each scene's own build() (its setup, its context managers), sampled at 2 drawings a second; whatever the build
    does after its drawing loop (the mix, the encode) is cut off."""
    res = []
    for i in range(1, 8):
        M = importlib.import_module("da_anim_s%d" % i)
        install()
        o = M.render_shot

        def rs(sid, t, _o=o):
            REC.clear()
            r = _o(sid, t)
            res.append(dict(shot=sid, t=round(t, 3), rec=drawing()))
            return r
        M.render_shot = rs
        M.FPS = 2
        n0 = len(res)
        try:
            M.build()
        except BaseException as e:
            print("da s%d: build stopped after drawing (%s)" % (i, type(e).__name__))
        print("da s%d: %d drawings" % (i, len(res) - n0))
    return res


FRAME_RV = (540, 960)


def run_rv():
    """E16 board v4: every still of rv_board4_all.ORDER, drawn once by its own still()."""
    AL = importlib.import_module("rv_board4_all")
    A6 = importlib.import_module("rv_board4_act6")
    install()
    import rv_props as RP                                       # the robot's screen draws Don's whole rig as its picture:
    o_screen = RP.screen                                        # nothing inside it is a person in the room
    if not hasattr(o_screen, "__wrapped_hs__"):
        def screen(*a, **kw):
            _DEPTH[0] += 1
            try:
                return o_screen(*a, **kw)
            finally:
                _DEPTH[0] -= 1
        screen.__wrapped_hs__ = o_screen
        _replace(o_screen, screen)
    res = []
    for row in AL.ORDER:
        for sid in row:
            REC.clear()
            A6.still(sid)
            rec = [r for r in drawing() if r.get("surf") in (None, FRAME_RV)]   # the frame's own surface only
            import rv_gemini_hands as gh                        # 20 Dec (step 9): a person whose hands are a Gemini
            painted = {w for w, _p in gh.PASTED}                # cut-out in this still is sized by the paint (looked at
            rec = [r for r in rec if not (r["kind"] == "hand" and WHO.get(tuple(r["skin"] or ())) in painted)]  # 4x)
            res.append(dict(shot=sid, rec=rec, painted=sorted(painted)))
    return res


# ---------------------------------------------------------------- the gate (Tomas 7 Dec 17:41: one size per person)
WHO = {(0.93, 0.76, 0.65): "father", (0.96, 0.78, 0.66): "don", (1.0, 0.86, 0.67): "pam", (0.9, 0.69, 0.55): "client", (0.87, 0.67, 0.52): "sofia"}
TARGET = {"father": 0.244, "don": 0.244, "client": 0.303, "pam": 0.215, "sofia": 0.215}     # hand w (canon units) / head width (the Client: v21's, 18:40)
TOL, JUMP = 0.08, 0.05
HEAD_LOCAL = {"father": 100.0, "don": 100.0, "pam": 100.0, "sofia": 100.0, "client": 97.0 * 1.10}   # head width in each rig's own units
NOT_LR = ("hands_v9_pinch.draw", "hands_v6.clutch")                         # hands_lr does not see these: side checked here


PAIR_BY_HEAD_W = [False]     # opt-in (rv mode): the other films' gates unchanged


def _pairs(res):
    out = []
    for d in res:
        heads = {}
        for r in d["rec"]:
            if r["kind"] == "head" and WHO.get(tuple(r["skin"] or ())):
                heads.setdefault(WHO[tuple(r["skin"])], []).append(r)
        for r in d["rec"]:
            if r["kind"] != "hand" or not WHO.get(tuple(r["skin"] or ())):
                continue
            who = WHO[tuple(r["skin"])]
            best = None
            for h in heads.get(who, []):
                dd = math.hypot(h["at"][0] - r["at"][0], h["at"][1] - r["at"][1])
                if PAIR_BY_HEAD_W[0]:                                     # E16: the robot's screen shows Don's small
                    dd = dd / h["w"]                                      # face; the nearest head in head widths, not px
                    if dd < 4.5 and (best is None or dd < best[0]):
                        best = (dd, h)
                elif dd < 4.5 * h["w"] and (best is None or dd < best[0]):
                    best = (dd, h)
            out.append((d, r, who, best[1] if best else None))
    return out


def check(res, quiet=False):
    faults = []
    last = {}
    inserts = {}
    seen_ = {}                                                            # 8 Dec: a person none of whose hands was matched
    for d, r, who, h in _pairs(res):                                      # to a head is NOT measured: that is a fault, not
        if h is not None:                                                 # a pass (the Client's head went unlogged and the
            seen_[who] = seen_.get(who, 0) + 1                            # gate printed 0)
    for who in TARGET:
        if any(w_ == who for _d, _r, w_, _h in _pairs(res)) and not seen_.get(who):
            faults.append(("UNMEASURED", "-", None, who, "no hand of his was matched to his head: nothing was checked", None))
    for d, r, who, h in _pairs(res):
        if not (-40 <= r["at"][0] <= 580 and -40 <= r["at"][1] <= 1000):
            continue                                                      # out of the frame: not seen
        if h is None:
            inserts.setdefault((d["shot"], d.get("n")), []).append((who, r))
            continue
        ratio = r["w"] / h["w"]
        off = ratio / TARGET[who] - 1
        if abs(off) > TOL:
            faults.append(("SIZE", d["shot"], d.get("n"), who, r["fn"], round(ratio, 3), "%+.0f%%" % (100 * off), r.get("caller")))
        k = (who, r["fn"], r.get("part"))
        if k in last and last[k][0] != d["shot"] and abs(ratio / last[k][1] - 1) > JUMP:
            faults.append(("JUMP", last[k][0] + ">" + d["shot"], d.get("n"), who, r["fn"], round(last[k][1], 3), round(ratio, 3), r.get("caller")))
        last[k] = (d["shot"], ratio)
        if r["fn"] in NOT_LR and r.get("arm") is not None and r.get("d"):
            arm = r["arm"] * (-1 if r.get("mirror") else 1)
            n_ = math.hypot(*r["d"]) or 1.0
            ex = r["at"][0] - r["d"][0] / n_ * 0.6 * h["w"]
            if abs(ex - h["at"][0]) > 0.15 * h["w"] and (ex > h["at"][0]) != (arm > 0):
                faults.append(("SIDE", d["shot"], d.get("n"), who, r["fn"], arm, r.get("caller")))
        if r["fn"].endswith("phone_grip") and r.get("body_x") is not None:
            if (r["body_x"] - r["at"][0]) * (h["at"][0] - r["at"][0]) < 0 and abs(h["at"][0] - r["at"][0]) > 0.15 * h["w"]:
                faults.append(("THUMB", d["shot"], d.get("n"), who, r["fn"], r.get("caller")))
    for d in res:                                                         # a held thing starts at its hand's contact
        import hands_v9_pinch as h9                                       # (canon "Holding": in the hand's coordinates,
        pins = []                                                         # from the pads). 7 Dec: 7.1's card was drawn
        for r in d["rec"]:                                                # in the scene and the hand dragged onto it
            if r["kind"] == "hand" and (r.get("g") in ("pinch", "grip", "hold", "reach") or r["fn"] == "hands_v9_pinch.draw") and r.get("d"):
                n_ = math.hypot(*r["d"]) or 1.0
                pins.append((r["at"][0] + r["d"][0] / n_ * h9.RIM_X * r["w"], r["at"][1] + r["d"][1] / n_ * h9.RIM_X * r["w"], r["w"]))
        for r in d["rec"]:
            if r["kind"] == "held":
                best = min((math.hypot(r["at"][0] - px, r["at"][1] - py) / pw for px, py, pw in pins), default=None)
                if best is None or best > 0.15:
                    faults.append(("HELD", d["shot"], d.get("n"), r["what"], "no pinch" if best is None else "%.2f w off the pads" % best, ""))
    for (shot, n), L in inserts.items():                                  # an insert: two people's hands keep their ratio
        ws = {}
        for who, r in L:
            if r.get("part") == "front":
                continue
            ws.setdefault(who, r["w"])
        if False and len(ws) == 2:                                      # 18:40: off. His insert hands keep v21's reviewed sizes
            #                                                           (tap 27, clutch 26, palm 54); the ratio made them huge
            (a, wa), (b, wb) = sorted(ws.items())
            want = (TARGET[a] * HEAD_LOCAL[a]) / (TARGET[b] * HEAD_LOCAL[b])
            if abs((wa / wb) / want - 1) > TOL:
                faults.append(("INSERT", shot, n, a + "/" + b, round(wa / wb, 3), "want %.3f" % want))
    if not quiet:
        c = {}
        for f in faults:
            key = (f[0], f[1], f[3], f[4] if f[0] != "INSERT" else "", f[-1] if f[0] in ("SIZE", "SIDE", "THUMB", "JUMP") else "")
            c[key] = c.get(key, 0) + 1
        for k_, v in sorted(c.items(), key=str):
            print("  %-6s %-10s %-7s %-24s %-40s x%d" % (k_[0], k_[1], k_[2], k_[3], k_[4], v))
    return faults


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    film = sys.argv[1]
    if film == "check":                                   # the gate on The Onboarding: every drawing
        res = run_ob()
        json.dump(res, open(os.path.join(OUT, "ob.json"), "w"))
        f = check(res)
        print("hand size gate: %d faults" % len(f))
        sys.exit(1 if f else 0)
    if film == "plant_card":                              # the held-thing check must fail a card 25 px off the pads
        import ob_anim
        ob_anim.CARD_SHIFT[:] = [25.0, 0.0]
        res = [d for d in run_ob(every=3) if d["shot"] in ("7.1", "7.2")]
        f = [x for x in check(res, quiet=True) if x[0] == "HELD"]
        print("plant (card off the pads): %d HELD faults" % len(f))
        sys.exit(0 if f else 1)
    if film == "plant_blind":                             # the gate must fail when a person's heads are not logged
        res = run_ob(every=12)                            # (8 Dec: it printed 0 with the Client unmeasured)
        for d in res:
            d["rec"] = [r for r in d["rec"] if not (r["kind"] == "head" and WHO.get(tuple(r["skin"] or ())) == "client")]
        f = [x for x in check(res, quiet=True) if x[0] == "UNMEASURED"]
        print("plant (the Client's heads not logged): %d UNMEASURED faults" % len(f))
        sys.exit(0 if f else 1)
    if film == "plant":                                   # the gate must fail v21's sizes before the fix (7 Dec 17:40):
        import ob_anim                                    # Pam as big as Don, the Client 24 % bigger
        import ob_hands as oh
        oh.TARGET["pam"], oh.TARGET["client"] = 0.244, 0.244
        f = check(run_ob(every=12), quiet=True)
        print("plant (v21 sizes): %d faults" % len(f))
        sys.exit(0 if f else 1)
    if film == "rv":                                      # E16 (H4): the gate on every board v4 still
        PAIR_BY_HEAD_W[0] = True
        res = run_rv()
        json.dump(res, open(os.path.join(OUT, "rv.json"), "w"))
        f = check(res)
        print("hand size gate (E16): %d faults" % len(f))
        sys.exit(1 if f else 0)
    res = {"ob": run_ob, "ps": run_ps, "da": run_da}[film]()
    json.dump(res, open(os.path.join(OUT, film + ".json"), "w"))
    nh = sum(1 for d in res for r in d["rec"] if r["kind"] == "hand")
    nd = sum(1 for d in res for r in d["rec"] if r["kind"] == "head")
    ne = sum(1 for d in res for r in d["rec"] if r["kind"] == "err")
    print(film, len(res), "drawings,", nh, "hands,", nd, "heads,", ne, "errors")
