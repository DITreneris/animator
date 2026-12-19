"""Approved. (E16): the Gemini hands of the cast on board v4 (hands plan v1, 19 Dec; Tomas: "tinka" on step 4).

Rule (rules-hands rows `sofia_hands`, `client_hands`, `guard_clasp`; Coming to the Meeting ledger 44): a rest pose's
hands are ONE Gemini cut-out, laid in the rig's own coordinates, with the rig's own hands off (`ctm_big_hands.no_hands`),
so no coded hand shows under it. The cut-out holds only for the pose it was painted on.

  SOFIA_STAND   Sofía (`sofia_da`, E16's CEO suit) in pose "stand": both hands = `ctm_big_hands` "sofia" (S2, red
                manicure). In E16: 5.1, 6.3a. Opt-in, set by rv_board4.

The hand gate does not see a cut-out (it is pasted, not drawn by hands_ps): the shots list those hands as "-".
"""
SOFIA_STAND = [False]
_ORIG = {}


def install():
    import sofia_da as sd
    import ctm_big_hands as BH
    if "sofia" in _ORIG:
        return
    _ORIG["sofia"] = sd.sofia

    def sofia(k, x, feet, s=1.0, pose="hold", *a, **kw):
        if not SOFIA_STAND[0] or pose != "stand":
            return _ORIG["sofia"](k, x, feet, s, pose, *a, **kw)
        with BH.no_hands():
            o = _ORIG["sofia"](k, x, feet, s, pose, *a, **kw)
        BH._paste(k, "sofia", x, feet, s)
        return o
    sd.sofia = sofia


def uninstall():
    import sofia_da as sd
    if "sofia" in _ORIG:
        sd.sofia = _ORIG.pop("sofia")
