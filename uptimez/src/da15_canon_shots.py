"""15b's shots redrawn on the hands canon (13 Dec 2026, Tomas's picks one by one; the hand jobs 15b v2 page):

  6.6   s66c   the Client's own arm holds the rolled plan (C2: `fist`, the roll level, the title whole)
  7.2   s72c   Pam takes the star off her cardigan (`pinch`), the insert 7.2i presses it onto his bowed head
               (`press_two`), then her hand hangs; her other hand holds the mask page by its corner (`pinch`)
  7.3   s73c   close: the Client sits 40 px further back and points at bay 7 with his own arm (camera 20 px left, 1.5);
               a cut to the wide (no zoom-out: he moves between them); wide: his hands at rest on the desk, Pam's mug
               held out by its handle on her own arm's end (`handle_grip`, the canon's film-size v6)
  8.1, 8.1h, 9.1   the same desk pose (da_split_end "desk": the stills drawn again)

The drawing lives in the modules the stills were made with (approved stills: da_66_test C2, da_72_medium_test,
da_72_insert_test, da_73_test, da_81_mug_test); this file only says which one draws which drawing of each shot.
Opt-in: da_split.EPISODES uses these names for 15b only while ON[0] (da_split sets it for 15b)."""

ON = [False]
IN = [False]                  # (re-entry: a drawer here draws the v21 shot through da_split again)
MAP = {"s6_shot:6.6": "s66c", "s72_surface": "s72c", "s73_surface": "s73c"}

# 7.2's moments, in the shot's own time (t as s72_surface gets it; the star goes on at t_stick ~ 1.19)
T72_PICK = (0.60, 1.10)       # her hand on the star at her cardigan, taking it off
T72_INS = (1.10, 1.65)        # the insert 7.2i (held on the stuck drawing, the pads pressing)
T72_INS_AT = 1.36             # the drawing the insert is made from (the star already on his head)
T73_CUT = 1.72                # 7.3: close until here, then the wide (v21 zoomed out from 1.72 to 2.05)


def s66c(t):
    import da_66_test as T
    return T.still(t, True)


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
    try:
        return T73.still(t, True)
    finally:
        S7_.REACH_LIFT[0] = None
        D.ZOOM73 = keepz
        dl.rig_hands = keep_rh; M.ON[0] = False
