"""The Double Agent 15b in two parts (30 Dec, Tomas "tvarkom" after the gates): what the gate review found, mended.
  5.4   Don swells at his own line and shrinks back at Mom's
  6.2   Pam brings the page up under his nose, he steps in and bends to read it
  6.7   she peels the star off her cardigan: it stays stuck to her finger; two shakes; back on, pressed flat (she wears it)
  7.3   the star is on Don's head behind the glass too (it lands there in 7.2, flies off in 7.4)
  0.1k  the robot takes the armrest out of Don's fist, sets it back: "klik"
Opt-in: only inside on(); the scene files stay as they are."""
import contextlib
import math

import kit

LEN67 = 1.7
TAKES_AT = {"6.2": 0.30, "7.2": 1.73, "7.3a": 0.30, "7.3b": 3.30}           # (31 Dec) her line on her picture, his after the star has landed, Father's after the mug
DOWN64 = [0.0, 0.0]                                    # tried 30 Dec (14, 44) and four more: the page leaves her fingers; put back


def _path(u, pts):
    from da_motion import ease, seg
    for (t0, a), (t1, b) in zip(pts, pts[1:]):
        if u < t1:
            e = ease(seg(u, t0, t1)); return tuple(p + (q - p) * e for p, q in zip(a, b))
    return pts[-1][1]


def s62_cast(t):
    import da_anim_s6 as S6
    from da_motion import ease, seg
    td = S6.drawn(t); L = S6.L

    def cast(k_):
        h = {}; dc = S6.SC["don"]
        step = ease(seg(td, 0.33, 0.6)); lean = 0.085 * ease(seg(td, 0.4, 0.67))
        dx_, df_ = S6.MARKS["don_counter"][0] + 24 + APART62[0] * step, S6.MARKS["don_counter"][1]; L.DON_FEET[0] = (dx_, df_)
        px, pf = 626 + S6._room6() + APART62[1], S6.F + 60
        S6.declare((("pam", "L", "pinch", "PINCH: the page held out to him"), ("pam", "R", "quiet", "quiet"), ("don", "L", "quiet", "quiet"), ("don", "R", "quiet", "quiet")), k_)
        S6.shadow(k_, dx_, df_ + 2, 40)
        o = _lean(S6, k_, dx_, df_, dc, lean, lambda: S6.rig_hands(k_, S6.don_rig(dx_, df_, "hard" if td >= 0.27 else "confused", (1, 0.1 + LOW62[2] * step)), dc, {}))
        h["don"] = S6._head(o, "don")
        S6.shadow(k_, px, pf + 2, 32)
        ox, oy = _path(td, UP62)                                   # from her side up to his nose, a little past it, then still
        T = (px - 40 - 16 + ox, pf - 122 - 4 + oy) if L.ELBOW_RULE[0] else (px - 70 + ox, pf - 138 + oy)
        op = S6.rig_hands(k_, lambda kk, a4: S6.pam_held(kk, px, pf, S6.SC["pam"], a4, "neutral", (-1, 0.3), mug=False, mouth="A" if S6.talking("6.2", t) else None),
                          S6.SC["pam"], {-1: S6.page_job((T[0] + LOW62[0] * step, T[1] + LOW62[1] * step))}, sex="f", skin=S6.FEMALE)
        h["pam"] = S6._head(op, "pam"); h["page"] = (T[0] - 10, T[1] + 20, 30)
        return h
    return cast


UP62 = [(0.0, (12.0, 46.0)), (0.33, (-4.0, -8.0)), (0.47, (0.0, 0.0))]
#            her fingertip from the star's place: up to it, on it, out with the star on it, two shakes, back, pressed, away
TIP67 = [(0.20, (26, 52)), (0.40, (0, 0)), (0.53, (0, 0)), (0.73, (20, 30)), (0.83, (30, 42)), (0.93, (18, 30)), (1.03, (30, 42)), (1.13, (20, 30)), (1.33, (0, 0)), (1.50, (0, 0)), (1.63, (26, 52))]


def s67_cast(t):
    import da_anim_s6 as S6
    import da_canon_arms as CA
    import da_hand_gate as g_
    td = S6.drawn(t)

    def cast(k_):
        from da_motion import ease, seg
        u = ease(seg(td, 0.0, 0.2)); px, pf = 626, S6.F + 60
        if td < 0.13:
            return S6.pam_close(k_, "A", "doubt", (0.7 - 0.7 * u, -0.7 + 0.7 * u))
        g_.arms_ok("6.7: her fingertip on the star on her own chest: the elbow folds as it must")
        on = 0.20 <= td < 1.63; M = S6.medal_at(px, pf); d = _path(td, TIP67) if on else (0, 0)
        stuck = 0.40 <= td < 1.33; mv = d if stuck else (0, 0)
        ang = -0.34 + (0.5 * min(1.0, math.hypot(*mv) / 30) if stuck else 0) + (0.34 * ease(seg(td, 1.33, 1.47)) if td >= 1.33 else 0)
        S6.declare((("pam", "L", "quiet", "quiet"), ("pam", "R", "pinch" if on else "quiet", "quiet -> the star's corner -> quiet")), k_, [("tape strip", (M[0] + mv[0] - 20, M[1] + mv[1] - 16, 44, 36))] if on else [])
        S6.shadow(k_, px, pf + 2, 32)
        face, look = ("doubt" if 0.73 <= td < 1.33 else "neutral"), ((0.4, 0.8) if 0.53 <= td < 1.33 else (-0.2, 1.0) if on else (-0.6, 0.0))
        tip = (M[0] + 9 * math.cos(-0.34) + d[0], M[1] + 9 * math.sin(-0.34) + d[1])
        CA.want(k_, 1, "PSTAR" if on else None, **(dict(at=tip) if on else {}))
        o = S6.rig_hands(k_, lambda kk, a4: S6.pam_held(kk, px, pf, S6.SC["pam"], a4, face, look, mug=False, mouth="M"), S6.SC["pam"], {}, sex="f", skin=S6.FEMALE)
        S6.medal(k_, M[0] + mv[0], M[1] + mv[1], ang=ang)
        if on:
            CA.top(k_, *tip, who="pam")
        return {"pam": S6._head(o, "pam")}
    return cast


@contextlib.contextmanager
def star_glass():
    """7.3: Don behind the glass still has her star on his head"""
    import da_anim_s6 as S6
    import da_anim_s7 as S7
    import da_layouts as L
    import cairo
    keep, don = L.s8r_floor, L.dp.don; H = []

    def d2(*a, **kw):
        o = don(*a, **kw); H.append((S6._head(o, "don"), a)); return o

    def floor(cast):
        del H[:]; L.dp.don = d2
        try:
            su = keep(cast)
        finally:
            L.dp.don = don
        if H and H[-1][0]:
            c = cairo.Context(su); c.scale(2, 2); k = kit.Ctx(c, 0); X, Y, R = H[-1][0][:3]
            c.translate(X + 0.09 * R, Y - 1.22 * R); z = 1.15 / S6.SC["don"]; c.scale(z, z); S6.medal(k, 0, 0, ang=.3); su.flush()
        return su
    S7._OUT.clear(); S7._S73.clear(); L.s8r_floor = floor
    try:
        yield
    finally:
        L.s8r_floor = keep; S7._OUT.clear(); S7._S73.clear()


def _lean(S6, k, x, f, s_, a, draw):
    return S6.tilted(k, x, f, 0.0, draw) if a < 1e-4 else bowed(k, x, f, s_, LEAN62[0] * a, draw)


APART62 = [-14.0, 16.0]; LEAN62 = [2.5]; LOW62 = [4.0, 12.0, 0.7]
BOW = dict(hip=98.0, pivot=-44.0)                             # his units (da_split.BOW72): the belt's height, the turn's point at his back


def bowed(k, x, f, s_, ang, draw):
    """he bends at the belt, his legs stand (31 Dec: "Donas svyra kaip lenta"): the legs whole up to the belt, then the top turned about its edge"""
    import da_hand_gate as g
    c = k.c; hy = f - BOW["hip"] * s_; px = x + BOW["pivot"] * s_ * (1 if ang >= 0 else -1)
    c.save(); c.rectangle(-5000, hy - 9 * s_, 10000, 5000); c.clip()
    with g.paused():
        g.layer("Don drawn twice: his legs, then his top turned at the belt")
        draw()
    c.restore(); c.save(); c.translate(px, hy); c.rotate(ang); c.translate(-px, -hy); c.set_antialias(1); c.rectangle(-5000, -5000, 10000, hy + 5000 + 1); c.clip(); c.set_antialias(0)   # (a soft edge left a pale line across his trousers)
    try:
        o = draw()
    finally:
        c.restore()
    return o


@contextlib.contextmanager
def acts54(t):
    """he draws himself up at his line and takes it back at hers; his feet stay where they are"""
    import da_anim_s5 as S5
    from da_motion import ease, seg
    td = S5.drawn(t); keep = S5.tilted
    up = ease(seg(td, 0.60, 0.80)); back = ease(seg(td, 3.05, 3.25)); ang = 0.075 * up - 0.185 * back

    def tilted(k, x, f, a, draw):
        s_ = S5.SC["don"] * 0.94
        return bowed(k, x, f, s_, ang, draw) if abs(ang) > 1e-4 else keep(k, x, f, 0.0, draw)
    mom0 = S5.L.mom; e = lambda a, b: ease(seg(td, a, b))
    lean = -.075 * e(2.5, 2.7) + .125 * e(3.3, 3.5) - .11 * e(4.0, 4.2); down = 5 * e(2.5, 2.7) - 9 * e(3.3, 3.5) + 6 * e(4.0, 4.2)

    def mom(k, mark, *a, **kw):                              # her line, three poses: down at him, up on "two", down again on "sweetheart"
        x, f = S5.L.MARKS[mark] if isinstance(mark, str) else mark; k.c.save(); k.c.translate(x, f + down); k.c.rotate(lean); k.c.translate(-x, -f)
        try:
            return mom0(k, mark, *a, **kw)
        finally:
            k.c.restore()
    S5.tilted, S5.L.mom = tilted, mom
    try:
        yield
    finally:
        S5.tilted, S5.L.mom = keep, mom0


@contextlib.contextmanager
def page63():
    """6.3: her hand comes in from the right, where she stands in the shots before and after"""
    import da_canon_arms as CA
    keep = CA.big

    def big(k, n, tip, ang, z, col, skin, **kw):
        return keep(k, n, (580 - tip[0], tip[1]), -180 - ang, z, col, skin, **kw)
    CA.big = big
    try:
        yield
    finally:
        CA.big = keep


ELB64 = [None]
STRIP64 = [(56.0, -92.0), (56.0, -92.0), 0.0]                    # the strip out of his pocket, then shown to her: on his own side of the gap


def star_insert(j, n=18):
    """6.4's end, close (31 Dec): the star goes onto her cardigan by the canon's row press_two (uptimez rules-hands-and-phones, "two fingertips
    pressing a sticker onto someone's coat, close-up, the hand from the frame's edge"), as 7.2's on his head. His reach across the two-shot
    laid his arm over hers; here only her chest is in the frame"""
    import cairo
    import da_anim_s6 as S6
    import da_canon_arms as CA
    import da_hand_gate as g
    import kit
    from da_motion import ease, frame, seg
    px, pf = 626, S6.F + 60; M = S6.medal_at(px, pf); u = j / float(n); come = ease(seg(u, 0.0, .34)); press = math.sin(math.pi * seg(u, .34, .62)); go = ease(seg(u, .66, 1.0)); Z = INS64["zoom"]
    at = (M[0] - 8 * (1 - come), M[1] + 62 * (1 - come)); done = u >= .36; H = {}

    def cast(k):
        with g.paused():
            o = S6.rig_hands(k, lambda kk, a4: S6.pam_held(kk, px, pf, S6.SC["pam"], a4, "neutral", (-.3, 1.0), mug=False), S6.SC["pam"], {}, sex="f", skin=S6.FEMALE)
        S6.medal(k, *(M if done else at)); H["p"] = k.c.user_to_device(*(M if done else at)); return {}
    su = frame(cast, (M[0] + INS64["off"][0], M[1] + INS64["off"][1], Z), tag=False, clips=0, office=dict(client="seated", sofia=False))
    c = cairo.Context(su); k = kit.Ctx(c, 0); X, Y = H["p"]
    CA.big(k, "pstar", (X - 14 - 60 * go, Y + 34 + 420 * go - 5 * press), INS64["ang"], INS64["hand"], (.97, .97, .95), kit.PEOPLE["DON"]["skin"])
    return su


INS64 = dict(zoom=13.0, off=(3.0, -6.0), ang=-72, hand=4.6)
PAGE64 = [(-18.0, -58.0)]                                   # the page's middle from his feet's mark: low at his front, as 6.8 opens


@contextlib.contextmanager
def page64():
    """6.4 (31 Dec, Tomas: "ranka kiaurai popieriu"): he has read the page in the insert and has it himself, low at his front in his far
    hand. Between him and her nothing hangs, so his other arm reaches her with the star free of any sheet; her hands are empty, as in 6.5
    and 6.7, and 6.8 opens with the page where it is here."""
    import da_anim_s6 as S6
    import da_canon_arms as CA
    import da_minutes as M_
    import kit
    from da_motion import ease, seg
    L = S6.L; keep = S6.s64_cast; jobs = dict(CA.JOBS), dict(CA.JOBS_PAM), set(CA.BUSY)
    CA.JOBS[("6.4", -1)] = "SHEET"; CA.JOBS_PAM.pop(("6.4", -1), None); CA.BUSY.add(("6.4", "don", -1))

    def s64_cast(t):
        td = S6.drawn(t)

        def cast(k_):
            h = {}; x0, f = S6.MARKS["don_counter"][0] + 24, S6.MARKS["don_counter"][1]; s_ = S6.SC["don"]; px, pf = 626 + S6._room6() + 90, S6.F + 60   # (his own close shot: she is past the frame's edge)
            M = S6.medal_at(px, pf); joy = td >= 0.47; x = x0 + 30; L.DON_FEET[0] = (x, f)
            has = td >= 0.6; pat = on_her = False                   # (it goes onto her in the close shot: star_insert)
            S6.declare((("don", "R", "pinch" if has else ("palm" if pat else "quiet"), "the strip of his tape, one pat"), ("don", "L", "sheet_hold", "SHEET_HOLD: the page, low at his front"),
                        ("pam", "L", "quiet", "quiet"), ("pam", "R", "quiet", "quiet")), k_)
            rig = S6.don_rig(x, f, "hard" if not joy else ("grin" if td < 1.4 else "happy"), (0.2, 1.0) if td < 0.3 else (1, 0.1 if td < 0.87 else 0.5))
            up = ease(seg(td, 0.6, 0.87)); u = ease(seg(td, 1.0, 1.27))
            tgt = (x + STRIP64[0][0] + (STRIP64[1][0] - STRIP64[0][0]) * u, f + STRIP64[0][1] - STRIP64[2] * up + (STRIP64[1][1] - STRIP64[0][1]) * u)
            hj, _ = M_.hold((x + PAGE64[0][0], f + PAGE64[0][1]), S6.PS, rig, s_, -1, L.MALE, lambda kk, cx, cy: S6.page_holes(kk, cx, cy, 0, -0.04), elbow=ELB64[0])
            dj = {-1: hj}
            if has:
                dj[1] = S6.S_pinch(tgt, rig, s_); tgt = (tgt[0] + dj[1]["miss"][0], tgt[1] + dj[1]["miss"][1])
            elif pat:
                dj[1] = dict(T=(M[0] - 16, M[1] + 2), pose="PALM", out=1, reach=True)
            S6.shadow(k_, px, pf + 2, 32)
            op = S6.rig_hands(k_, lambda kk, a4: S6.pam_held(kk, px, pf, S6.SC["pam"], a4, "neutral" if td < 1.27 else "doubt", (-1, 0.3) if td < 1.27 else (-0.3, 1.0), mug=False), S6.SC["pam"], {}, sex="f", skin=S6.FEMALE)
            h["pam"] = S6._head(op, "pam")
            if on_her:
                S6.medal(k_, *M)
            S6.shadow(k_, x, f + 2, 40); kit.MOUTH[0] = 0.8 if S6.talking("6.4", t) else None
            lay0, seen = CA.lay, []

            def lay(k, who, pose, side, *b, **kw):
                if side > 0 and who == "don" and k.c.get_target().get_width() > 100:
                    seen.append((k.c.get_matrix(), (who, pose, side) + b, kw))
                return lay0(k, who, pose, side, *b, **kw)
            CA.lay = lay; e = lambda a, b: ease(seg(td, a, b))
            # he pulls himself up as it dawns on him, bends to her with "Keep spying", comes back proud
            turn = -.05 * e(.4, .55) + .13 * e(1.05, 1.25) - .10 * e(1.7, 1.9); hop = 7 * math.sin(math.pi * seg(td, .4, .67)); k_.c.save(); k_.c.translate(x, f - hop); k_.c.rotate(turn); k_.c.translate(-x, -f)
            try:
                o = S6.rig_hands(k_, rig, s_, dj)
            except BaseException:
                k_.c.restore(); raise
            finally:
                kit.MOUTH[0] = None; CA.lay = lay0
            if 1 not in dj and seen:                         # his free arm hangs on our side of the page: whole, over its edge
                k_.c.save(); k_.c.set_matrix(seen[-1][0]); lay0(k_, *seen[-1][1], **seen[-1][2]); k_.c.restore()
            h["don"] = S6._head(o, "don")
            if has:
                S6.medal(k_, tgt[0], tgt[1], prop=True)
            if has or pat:
                S6._over(k_, tgt if has else M)
            k_.c.restore()
            return h
        return cast
    S6.s64_cast = s64_cast
    try:
        yield
    finally:
        S6.s64_cast = keep; CA.JOBS.clear(); CA.JOBS.update(jobs[0]); CA.JOBS_PAM.clear(); CA.JOBS_PAM.update(jobs[1]); CA.BUSY.clear(); CA.BUSY.update(jobs[2])


@contextlib.contextmanager
def shrug(t):
    """7.3: Father says "Let him play." with his shoulders: up and a little to the glass, held, down"""
    import da_anim_s7 as S7
    import dh_cast as dhc
    from da_motion import ease, seg
    td = S7.drawn(t); keep = dhc.father; u = ease(seg(td, 3.27, 3.6)) * (1 - ease(seg(td, 4.2, 4.53)))

    def father(k, *a, **kw):
        k.c.save(); k.c.translate(-SHRUG[0] * u, -SHRUG[1] * u)
        try:
            return keep(k, *a, **kw)
        finally:
            k.c.restore()
    if u > 0:
        dhc.father = father
    try:
        yield
    finally:
        dhc.father = keep


SHRUG = [9.0, 11.0]


def client_rest():
    """the Client's two hands at the desk (31 Dec, a fresh viewer: "a broken elbow, a sawn-off stub"): straight down at his sides, not folded back"""
    import da_73_test as T
    T.REST[0], T.LEFT[0] = (-122.0, 68.0), (-200.0, 54.0)


@contextlib.contextmanager
def on(sid, t):
    import da_anim_s6 as S6
    import da15_canon_shots as C15
    from da_motion import ease, seg
    keep = S6.s62_cast, S6.s67_cast; want = C15.WANT["6.4"]; dn = ease(seg(S6.drawn(t), 0.40, 0.67))
    if sid == "6.4":                                         # (both fresh viewers: "his hand comes out from under the page") she lowers it as he beams: his arm goes over it
        C15.WANT["6.4"] = (want[0] + DOWN64[0] * dn, want[1] + DOWN64[1] * dn)
    try:
        S6.s62_cast, S6.s67_cast = s62_cast, s67_cast
        import da_canon_arms as CA
        CA.NOFING.clear()
        import da_s8 as s8
        s8.HOT[0] = False; s8.PAM_HALL[0] = sid[:3] in ("7.3", "8.1"); view = s8.S8R_IN_GLASS
        if sid == "7.3" and t < 40 / 30.0:                   # (31 Dec, Tomas: "žaliuzės, kurios uždarytos") only bare floor stood in this corner of the glass: a shut blind.
            s8.S8R_IN_GLASS = (96, 256, 142.5, 253)          # Seen from the Client's side the hall stands further left: Don by his throne, small, behind him
        if sid == "7.3" and t < 98 / 30.0:                   # the Client points across that corner of the plan: her left hand is under it, not under his
            CA.NOFING.add(("7.3", -1))
        import da_gest15 as G15
        G15.set_(sid, S6.drawn(t))
        with (_both(star_glass(), shrug(t)) if sid == "7.3" else acts54(t) if sid == "5.4" else page63() if sid == "6.3" else page64() if sid == "6.4" else contextlib.nullcontext()):
            yield
    finally:
        S6.s62_cast, S6.s67_cast = keep; C15.WANT["6.4"] = want; CA.ACT.clear(); s8.S8R_IN_GLASS = view


def takes():
    """the mouths follow the takes at their new places"""
    import da_anim_s6 as S6
    import da_anim_s7 as S7
    for M in (S6, S7):
        for k, v in TAKES_AT.items():
            if k in M.TAKES and M.TAKES[k][-1] != v:
                M.TAKES[k] = M.TAKES[k][:-1] + (v,); M.ENV.pop(k, None)


@contextlib.contextmanager
def _both(a, b):
    with a, b:
        yield


# ---- 6.8: what each punch knocks out of the page (31 Dec: "the holes are not seen being made") ----------------------------------------------
PUNCH = {5: (.41, .476, -1), 12: (.568, .476, 1)}              # the drawing the hole opens in, the hole's place in the close crop, which way its disc flies


def discs(su, n):
    """the two round bits of paper, over the finished close drawing: out towards us, turning, then down; n: the drawing of the shot"""
    import cairo
    c = cairo.Context(su); W, H = 540, 960
    for a, (x, y, d) in PUNCH.items():
        u = n - a
        if not (0 <= u <= 5 and n < 17):
            continue
        X, Y = x * W + d * (78 + 46 * u), y * H - 96 - 70 * u + 26 * u * u; r = 33 + 3 * u
        c.save(); c.translate(X, Y); c.rotate(d * .5 * u); c.scale(1, abs(math.cos(.5 + 1.05 * u)) * .8 + .2)
        c.arc(0, 0, r, 0, 7); c.set_source_rgb(.985, .98, .96); c.fill_preserve(); c.restore(); c.set_source_rgb(.13, .11, .10); c.set_line_width(4); c.stroke()
        if u == 0:                                             # the hit: four short strokes round the fist
            c.set_line_cap(1); c.set_line_width(5)
            for q in (-2.5, -1.95, -1.2, -.65):
                c.move_to(x * W + 78 * math.cos(q), y * H + 78 * math.sin(q)); c.line_to(x * W + 108 * math.cos(q), y * H + 108 * math.sin(q)); c.stroke()
    return su


# ---- the two loops' joins (31 Dec, Tomas: "o kaip jie abu yra animation loop seamless") ----------------------------------------------------
def through(D, j, first):
    """part 1's end: she looks through the holes, blinks, and there is the film's own first drawing; the page comes past us and we are in it.
    first: that drawing itself, so the last picture leads into the first pixel for pixel"""
    import cairo
    import da_throne15 as T15
    import kit
    from da_motion import ease, seg
    k_ = j // 2
    if k_ < 9:
        return T15.mask(D, 17 + j)[1]
    lid = {9: .55, 10: 1.0, 11: 1.0, 12: .5}.get(k_, 0.0); p = ease(seg(k_, 14, 23.4)) if k_ > 14 else 0.0
    if k_ < 11:
        su = T15.mask(D, 17 + j)[1]; z, cx, cy = 1.0, 403.0, 430.0
    else:
        z = 1 + 4.6 * p ** 1.6; cx, cy = 403 - 133 * p, 430 + 50 * p; su = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960); c = cairo.Context(su); up = 150 * (1 - ease(seg(k_, 14, 20)))
        for y in range(int(up) + 1):                         # the wall goes on above it
            c.set_source_surface(first, 0, y); c.rectangle(0, y, 540, 1); c.fill()
        c.set_source_surface(first, 0, up); c.paint()
    c = cairo.Context(su); X = lambda x, y: (cx + (x - 403) * z, cy + (y - 430) * z); H = ((137, 430, 128), (403, 430, 128))
    if lid:                                                  # her lids, seen from inside
        for x, y, r in H:
            x_, y_ = X(x, y); c.save(); c.new_path(); c.arc(x_, y_, r * z, 0, 7); c.clip(); c.set_source_rgb(.10, .08, .08)
            c.new_path(); c.arc(x_, y_ - r * (3 - 2 * lid), 2 * r, 0, 7); c.fill(); c.rectangle(x_ - r, y_ + r * (1 - .55 * lid), 2 * r, 2 * r); c.fill()
            if lid >= 1:
                c.paint()
            c.restore()
    if k_ >= 11:
        c.save(); c.translate(cx, cy); c.scale(z, z); c.translate(-403, -430); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-3000, -3000, 6600, 7000)
        for x, y, r in H:
            c.new_sub_path(); c.arc(x, y, r, 0, 7)
        c.set_source_rgb(.955, .945, .92); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        c.save(); c.translate(540, 0); c.scale(-1, 1); c.select_font_face(kit.FONT, 0, 1); c.set_source_rgba(.13, .11, .10, .16)
        for t_, yy, sz in (("AGENDA:", 190, 52), ("WITHOUT", 690, 78), ("HIM", 780, 78)):
            c.set_font_size(sz); e = c.text_extents(t_); c.move_to(270 - e.x_advance / 2, yy); c.show_text(t_)
        c.restore()
        for x, y, r in H:
            c.set_source_rgba(0, 0, 0, .20); c.set_line_width(9); c.new_path(); c.arc(x, y, r - 4, 3.3, 5.6); c.stroke(); c.set_source_rgb(*kit.INK); c.set_line_width(4.2); c.new_path(); c.arc(x, y, r, 0, 7); c.stroke()
        c.restore()
    return su


STAR0 = dict(at=(347.4, 382.0), ang=.5, s=6.25, look=(0.0, 0.0))   # the star on his head in part 2's first drawing (measured by star0), and where the camera dives
ZOOM = [6.5, 3.8, 2.3, 1.45, 1.1]


HAND0 = [.22, -4.9, -2.8, 14.0]                               # her hand by it: scale, fingertip from the star's middle, the forearm's angle, as in that drawing


def star0(png):
    """where the star is in the first drawing: middle, angle, scale"""
    import cv2
    import numpy as np
    im = cv2.imread(png).astype(int); m = ((im[..., 2] > 215) & (im[..., 1] > 170) & (im[..., 0] < 70)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)))
    i = 1 + int(np.argmax(st[1:, 4])); dk = ((im.max(2) < 60) & (cv2.erode((lab == i).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)); n2, l2, s2, c2 = cv2.connectedComponentsWithStats(dk.astype(np.uint8)); k = 1 + int(np.argmax(s2[1:, 4]))
    r = cv2.minAreaRect(np.argwhere(lab == i)[:, ::-1].astype(np.float32)); return tuple(c2[k]), r, s2[k].tolist()


def star_wipe(j):
    """part 2's end: she takes the next star off the desk and it fills the picture (the camera comes out of it over his head: star_view)"""
    import cairo
    import da_anim_s6 as S6
    import da_canon_arms as CA
    import kit
    from da_motion import ease, seg
    k_ = j // 2; su = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960); c = cairo.Context(su); k = kit.Ctx(c, 0); W = kit.PEOPLE["PAM"]
    c.set_source_rgb(.655, .494, .306); c.paint(); b_ = (1, 1, 1.03, 1.1, 1.24, 1.45, 1.8)[min(k_, 6)]; c.save(); c.translate(270, 480); c.scale(b_, b_); c.translate(-270, -480); c.set_source_rgba(.35, .24, .13, .55); c.set_line_width(2)
    for y in (118, 300, 742, 905):
        c.move_to(0, y); c.curve_to(180, y - 7, 340, y + 8, 540, y - 3); c.stroke()
    c.new_path(); c.move_to(0, 700); c.line_to(150, 655); c.line_to(236, 960); c.line_to(0, 960); c.close_path(); c.set_source_rgb(.15, .39, .82); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(4); c.stroke(); c.restore()
    q = min(1.0, k_ / 6.0); s = (8.0, 8.0, 9.0, 11.5, 17.0, 26.0, STAR0["s"] * ZOOM[0])[min(k_, 6)]; far = min(1.0, max(0.0, (k_ - 1) / 5.0)); e = far ** 1.4
    a = .12 + (STAR0["ang"] - .12) * e; tx, ty = 270 - STAR0["look"][0] * s * e, 470 + 10 * e - STAR0["look"][1] * s * e; come = (1.0, .35, 0, 0, 0, 0, 0)[min(k_, 6)]
    c.save(); c.translate(tx, ty); c.scale(s, s); S6.medal(k, 0, 0, a); c.restore()
    if True:
        h = s * HAND0[0]; CA.big(k, "pstar", (tx + HAND0[1] * s - 330 * come, ty + HAND0[2] * s - 40 * come), HAND0[3], h, W["body"], W["skin"])
    return su
