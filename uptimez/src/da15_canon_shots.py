"""15b's shots redrawn on the hands canon (13 Dec 2026, Tomas's picks one by one; the hand jobs 15b v2 page):

  6.6   s66c   the Client's own arm holds the rolled plan (C2: `fist`, the roll level, the title whole)
  the minutes (6.1, 6.2, 6.3, 6.4, 6.8, 6.8b, 7.2): ONE hold in every shot, da_minutes (the canon's `sheet_hold`, the
               sheet on along the forearm; Tomas 14 Dec: "tinka, judam"). 6.8: Don holds them the whole shot (pokes the
               holes, holds them out, puts the mask on Pam's face); 6.8b: that pose held, her eyes in the holes; 7.2: the
               mask lowered, hanging from Pam's hand at her side
  7.2   s72c   Pam takes the star off her cardigan (`pinch`), the insert 7.2i presses it onto his bowed head
               (`press_two`), then her hand hangs
  7.3   s73c   close: the Client sits 40 px further back and points at bay 7 with his own arm (camera 20 px left, 1.5);
               a cut to the wide (no zoom-out: he moves between them); wide: his hands at rest on the desk, Pam's mug
               held out by its handle on her own arm's end (`handle_grip`, the canon's film-size v6)
  8.1, 8.1h, 9.1   the same desk pose (da_split_end "desk": the stills drawn again)

The drawing lives in the modules the stills were made with (approved stills: da_66_test C2, da_72_medium_test,
da_72_insert_test, da_73_test, da_81_mug_test); this file only says which one draws which drawing of each shot.
Opt-in: da_split.EPISODES uses these names for 15b only while ON[0] (da_split sets it for 15b)."""

ON = [False]
IN = [False]                  # (re-entry: a drawer here draws the v21 shot through da_split again)
import contextlib
import math

MAP = {"s6_shot:6.8": "s68c", "s6_shot:6.8b": "s68bc", "s6_shot:6.1": "s61c", "s6_shot:6.2": "s62c", "s6_shot:6.3": "s63c", "s64_surface": "s64c", "s6_shot:6.6": "s66c", "s01c_surface": "s01cc", "s72_surface": "s72c", "s73_surface": "s73c"}

# 7.2's moments, in the shot's own time (t as s72_surface gets it; the star goes on at t_stick ~ 1.19)
T72_PICK = (0.60, 1.10)       # her hand on the star at her cardigan, taking it off
T72_INS = (1.10, 1.65)        # the insert 7.2i (held on the stuck drawing, the pads pressing)
T72_INS_AT = 1.36             # the drawing the insert is made from (the star already on his head)
T73_CUT = 1.72   # 7.3: close until here, then the wide (v21 zoomed out from 1.72 to 2.05)
T73_INS_AT = 2.45            # (Tomas 13 Dec /grill-me: the take's insert from 2.45 s, was 2.5)


def prepare():
    """Import the picked shots' modules before the first frame: each one draws its setup passes on import, and a gate
    reset after that drops them. Imported lazily inside a frame, those passes were counted as hands of the frame (13 Dec:
    6.6's "two left hands" / "thumb turned away" were da_66_test's import, not the frame)."""
    import da_66_test, da_72_medium_test, da_72_insert_test, da_73_test, da_81_mug_test   # noqa: F401
    import da_minutes, da_hold_gate   # noqa: F401
    import hands_lr as lr
    del lr.LOG[:], lr.ARMS[:]         # (14 Dec) the setup passes' own hands (38 776 of them) stayed in the log and were
    lr.CUTS.clear()                   # checked with the film's first frame: "two left hands (with hand 7134)" on 0.1c, 6.1


MINUTES = [True]      # (Tomas 14 Dec) the minutes held ONE way in every shot: da_minutes (the canon's sheet_hold, the sheet
                      # on along the forearm). False: each shot's own hold, as before 14 Dec.
WANT = {"6.1": (-15.6, 49.6), "6.2": (3.0, 6.0), "6.4": (3.0, 6.0)}   # the sheet's middle from each shot's own target T
SIZE = {"6.1": 0.44}                                                   # (6.1's sheet at 6.4's size: Tomas 14 Dec, C)
ELBOW = {"7.2": "down"}
WANT72 = [(-30.0, 40.0)]   # 7.2: the mask lowered at her side (from her screen-left shoulder); None: at her face
SOL = {}


@contextlib.contextmanager
def minutes_s6(sid):
    """Scene 6's shots give the page to her hand through S6.page_job and draw with S6.rig_hands: inside this, a page job
    is solved by da_minutes for the rig that draws it."""
    import da_anim_s6 as S6
    import da_minutes as M
    import da_layouts as L
    import da_hand_gate as g_
    keep_pj, keep_rh = S6.page_job, S6.rig_hands

    def pj(T, s=0.44, ang=0.05):
        s2 = SIZE.get(sid, s)
        return dict(_minutes=dict(want=(T[0] + WANT[sid][0], T[1] + WANT[sid][1]), s=s2, ang=ang))

    def rh(k, draw, scale, jobs, **kw):
        jobs = dict(jobs)
        for arm, j in list(jobs.items()):
            if isinstance(j, dict) and "_minutes" in j:
                m = j["_minutes"]

                def page(kk, cx, cy, m=m):
                    L.dpr.minutes(kk, cx, cy, m["s"], m["ang"])
                    g_.prop(kk, "page", cx - 40 * m["s"] - 4, cy - 60 * m["s"] - 4, 80 * m["s"] + 8, 120 * m["s"] + 8)
                kw2 = {q: v for q, v in kw.items() if q != "skin"}
                jobs[arm], sol = M.hold(m["want"], m["s"], draw, scale, arm, kw.get("skin", L.MALE), page,
                                        out=-1 if arm < 0 else 1, elbow=ELBOW.get(sid), **kw2)
                SOL[sid] = (tuple(round(q) for q in m["want"]), tuple(round(q) for q in sol["centre"]), round(sol["m"], 1),
                            round(math.degrees(math.atan2(sol["d"][1], sol["d"][0]))))
        return keep_rh(k, draw, scale, jobs, **kw)
    S6.page_job, S6.rig_hands = pj, rh
    try:
        yield
    finally:
        S6.page_job, S6.rig_hands = keep_pj, keep_rh


def s64c(t):
    import da_split as D
    with minutes_s6("6.4"):
        return D.s64_surface(t)


def s6_page(sid):
    def draw(t):
        import da_split as D
        with minutes_s6(sid):
            return D._draw_new0("s6_shot:" + sid, t)                  # (IN is set: the scene file's own shot)
    return draw


s61c = s6_page("6.1")
s62c = s6_page("6.2")


def s63c(t):
    import da_split as D
    import da_anim_s6 as S6
    keep = S6.MIN63[0]
    S6.MIN63[0] = True
    try:
        return D._draw_new0("s6_shot:6.3", t)
    finally:
        S6.MIN63[0] = keep


def s66c(t):
    import da_66_test as T66
    return T66.still(t, True)


def s72c(t):
    import da_72_medium_test as M
    if T72_INS[0] <= t < T72_INS[1]:
        import da_72_insert_test as I
        u = (t - T72_INS[0]) / (T72_INS[1] - T72_INS[0])
        keep = I.TIP[0]
        I.TIP[0] = keep - 1.2 * min(1.0, u * 3)                  # the pads press in a little, then hold
        try:
            return I.still(T72_INS_AT, 6.5, 100, off=(-12, 15))
        finally:
            I.TIP[0] = keep
    return M.still(t, "pick" if T72_PICK[0] <= t < T72_PICK[1] else "after")


T01_POINT = (1.30, 3.39)     # 0.1 (drawn time): the drawings where his forearm is above level (measured: it rises past
                             # level at 1.33 and falls past it at 3.40)
_JOB01 = [None]


def s01cc(t):
    """0.1c on the canon's order (hand jobs 15b v2, row 0.1c): `quiet` while the arm travels, `point` while the forearm
    is above level, `quiet` again as it falls. v8 held an open `palm` the whole time and its thumb jumped across the hand
    as the forearm crossed level, twice.
    The thumb is right in every drawing (Anatomy first: raised, toward the head; hanging, toward the body), so its side
    HAS to change at level. It changes in the drawing where the hand changes job (a new shape, hands_lr's "new pose"),
    never inside one shape. A pose kept under level was tried and dropped: the thumb ends under the pointing hand and
    the arm goes straight (STRAIGHT 149 deg). The first drawing after the seam is a new pose too: there his other hand
    takes the place in the drawing order (measured: hand 0 at (408, 550), then at (287, 530))."""
    import da_split as D
    import hands_lr as lr
    from da_anim_s1 import drawn
    td = drawn(t + 0.9)
    job = "held" if td < 0.90 else ("point" if T01_POINT[0] <= td < T01_POINT[1] else "quiet")
    if t < 1e-6:
        _JOB01[0] = None
    if _JOB01[0] is not None and job != _JOB01[0]:
        lr.CUTS.add(lr._FRAME[0])
    _JOB01[0] = job
    D.POSE01[0] = None if job == "held" else job
    try:
        return D.s01c_surface(t)
    finally:
        D.POSE01[0] = None


def s73c(t):
    import da_split as D
    import da_73_test as T73
    import da_81_mug_test as M
    import da_layouts as dl
    keepz = D.ZOOM73
    close = t < T73_CUT
    T73.MODE[0] = "close" if close else "wide"
    T73.DX[0] = -40.0
    D.ZOOM73 = (keepz[0], keepz[1], keepz[2], 98.0, 99.0) if close else (0.0, 0.0, 1.0, -2.0, -1.0)   # held, no zoom
    import da_anim_s7 as S7_
    M.ON[0] = t >= S7_.INS[1]                                         # (the held-mug pose only once she holds it: during the
    keep_rh = dl.rig_hands; dl.rig_hands = M.rig_hands                # reach the scene draws the mug on the desk itself)
    import da_s8 as s8_
    S7_.REACH_LIFT[0] = s8_.DESK_TOP_Y + M.WRIST_Y[0]                 # her reach goes over the plan's top edge, not across it
    keep_ins, keep_fn = S7_.INS, S7_.s73_insert                       # (Tomas 13 Dec: the insert from 2.45 s, so the two frames
    S7_.INS = (T73_INS_AT, keep_ins[1])                               # of the old cup grip at 2.47 are not drawn; the insert's
    S7_.s73_insert = lambda u: keep_fn(max(0.0, u - (keep_ins[0] - T73_INS_AT)))   # own clock unchanged: its 1st frame held)
    try:
        return T73.still(t, True)
    finally:
        S7_.REACH_LIFT[0] = None
        S7_.INS, S7_.s73_insert = keep_ins, keep_fn
        D.ZOOM73 = keepz
        dl.rig_hands = keep_rh; M.ON[0] = False


def s68c(t):
    """6.8 (Tomas 14 Dec, /grill-me A A A A and "Tinka"): Don holds the minutes the whole shot (the hand-over is the cut),
    pokes the holes, holds them out and puts the mask on Pam's face; his holding hand is the canon's sheet_hold."""
    import da_split as D
    import da_anim_s6 as S6
    keep = S6.HANDOVER68[0]
    S6.HANDOVER68[0] = True
    try:
        return D._draw_new0("s6_shot:6.8", t)
    finally:
        S6.HANDOVER68[0] = keep


T68B = 2.70          # 6.8b: 6.8's last pose held, in 6.8's camera (Tomas: the medium shot), her eyes moving in the holes


def s68bc(t):
    import da_split as D
    import da_anim_s6 as S6
    keep, keep_p = S6.HANDOVER68[0], S6.PEEK68[0]
    S6.HANDOVER68[0] = True
    S6.PEEK68[0] = (-1, 0.0) if t < 0.2 else ((1, 0.0) if t < 0.4 else (-1, 0.0))
    try:
        return D._draw_new0("s6_shot:6.8", T68B)
    finally:
        S6.HANDOVER68[0], S6.PEEK68[0] = keep, keep_p
