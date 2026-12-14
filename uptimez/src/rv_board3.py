"""Approved. (episode 16): board v3, the frames script v6 changes (14 Dec, Tomas "proceed" after the S1 picks).

Opt-in, around rv_layouts and rv_board as they are (board v2 and K1 v8 / K2 v6 rebuild unchanged without this module):
  CROWN   D4 A: the REVIEW ticket hangs at the crown where the price hung (E15 as built: da_split.review_front's point,
          chair-local (-52, -404) and 0.885 of the chair's scale), its word from script v6's states (TOMORROW / TODAY);
          nothing at the crown while the tag is in the gripper or under the caster; the $49,999 is not drawn
  BADGES  D7 A: people's name badges off (E15's da_set.no_badges; the HR card stays)
  MERGE   script v6's folds as keys of one shot: 2.1 = 2.1 + 2.2, 2.6 = 2.6 + 2.7, 5.4 = 5.4 + 5.5; 3.10 and 4.5 out
  NUDGE   D6 A: 4.1 b/c, a new insert: the Client's card on the throne's seat; b: Don's fingertip from the frame's left
          edge pushes its corner, the card crooked; c: Father's fingertip from the right edge, the card straight again.
          Row tap_insert (hands_v4: point_t with a cuffed wrist stub from the nearest edge; rules row "A tap ... in an
          insert", lessons 38, 134, 145, 200-201, 222)
  KEYS    K1 v9 and K2 v7: K1 v8 / K2 v6 drawn again under CROWN and BADGES (K1: no price, the tag is under the caster;
          K2: REVIEW TODAY at the crown, Don without his badge)

  python3 rv_board3.py keys           -> ../the-review/rv_K1_v9.png, rv_K2_v7.png
  python3 rv_board3.py frames 1 ... 7 -> /tmp/rv_board3/<label>.png (every frame's checks, as rv_board)
  python3 rv_board3.py sheets         -> ../the-review/rv_board3_changes_v1.png, rv_board_act<N>_v3.png
"""
import contextlib
import copy
import math
import os
import sys

import rv_hands as _rh
_rh.CANON[0] = True                                             # Tomas 14 Dec "A": the canon's current edition, before
                                                                # rv_layouts imports (its rh.setup() runs at import)
import rv_scenes as sc
ORIG_HANDS = copy.deepcopy(sc.HANDS)
ORIG_TEXT = copy.deepcopy(sc.TEXT)                            # v5's job lists, before script v6 drops the cut shots
import rv_scenes6 as s6

s6.amend()
_TM6 = s6.timing2()
s6.install()                                                    # rv_scenes' records are script v6's from here on
sc.TIMING = s6.TIMING2

import rv_layouts as L                                          # noqa: E402  (reads sc at import)
import rv_board as B                                            # noqa: E402
import rv_props as pr                                           # noqa: E402

EP = L.EP
CACHE = "/tmp/rv_board3"
WORD = [None]                                                   # the crown's word for the frame being drawn
K1, K2 = os.path.join(EP, "rv_K1_v9.png"), os.path.join(EP, "rv_K2_v7.png")


def word_for(sid):
    tag = sc.states()[sid]["tag"]
    return tag.split(" ")[1] if tag.startswith("crown ") else None


@contextlib.contextmanager
def crown(word):
    import dh_props as dhp
    keep = dhp._price_tag

    def ticket(k, style, seed):
        if word:
            pr.review_tag(k, -52, -404 - 24 * 0.885, 0.885, word)
    dhp._price_tag = ticket
    try:
        yield
    finally:
        dhp._price_tag = keep


@contextlib.contextmanager
def look(word):
    import da_set as ds
    with crown(word), ds.no_badges():
        yield


# ---- the folds and the nudge ------------------------------------------------------------------------------------------
ACTS = {a: [s for s in L.ACTS[a] if s in sc.TEXT] for a in L.ACTS}
_specs = L.specs


def card_nudge():
    """4.1 b/c, OUT (14 Dec, the canon audit: tap_insert is "a tap on a screen", tested from the bottom edge; a card
    nudged from the side is not a row: silhouettes first). Kept for the record, not in specs()."""
    import hands_v4 as hv
    import dh_cast as dc
    import kit
    cx, cy = L.TX, L.SEAT_Y - 2
    S_ = 0.62
    W_ = 15.0
    don_skin = kit.PEOPLE["DON"]["skin"]
    shirt = (0.95, 0.95, 0.93)

    def key(who, ang):
        def draw(k):
            import ps_set as pss
            L.nc._room(k, pam_behind=False)
            L.drawn(lambda: pss.throne(k))
            c = k.c
            def card_and_hand():
                px_ = cx + 50 * S_                                 # it tips on its bottom-right corner, which stays on the seat
                c.save(); c.translate(px_, cy); c.rotate(-ang); c.translate(-px_, -cy)
                pr.name_card(k, cx, cy, S_)
                c.restore()
                ty = cy - 54 * S_                                  # the card's top edge, at its corner
                # the row's own function (hands_v4.tap_insert) draws its point_t through hands_v4._ORIG, past the
                # hand gate; for this call its hand goes through hands_ps.draw, where the gate logs it
                import hands_ps as hp_
                saved = hv._ORIG

                def via_gate(*a):
                    hv._ORIG = saved
                    try:
                        return hp_.draw(*a)
                    finally:
                        hv._ORIG = patched
                patched = dict(saved, draw=via_gate)
                hv._ORIG = patched
                try:
                    if who == "don":                               # his fingertip on the top-left corner, from the left
                            # the top-left corner after the tip about the bottom-right one
                        ox, oy = cx - 44 * S_ - px_, -58 * S_
                        tx = px_ + ox * math.cos(-ang) - oy * math.sin(-ang)
                        ty_ = cy + ox * math.sin(-ang) + oy * math.cos(-ang)
                        hv.tap_insert(k, tx - 3, ty_ + 2, "left", W_, don_skin, cuff=shirt)
                    else:                                          # Father's, on the top-right corner, from the right
                        tx = cx + 40 * S_
                        hv.tap_insert(k, tx + 2, ty + 4, "right", W_, dc.SKIN_F, cuff=dc.VELVET)
                finally:
                    hv._ORIG = saved
            L.drawn(card_and_hand)
            return {}
        return dict(cam=(cx, cy - 4, 4.1), draw=draw, glows=[], lights=[(cx, cy - 40, 160, 0.6)], search=False,
                    insert=True)
    return [key("don", 0.20), key("father", 0.0)]


def specs(sid):
    # a folded shot's keys keep their old shot for the checks and the camera search (its cast and signs are that shot's)
    old = lambda o: [dict(one, _sid=o) for one in _specs(o)]
    if sid == "2.1":
        return _specs("2.1") + old("2.2")
    if sid == "2.6":
        return _specs("2.6") + old("2.7")
    if sid == "5.4":
        return [dict(one, _crown="out") for one in _specs("5.4")] + old("5.5")
    if sid == "4.1":                                            # (14 Dec, Tomas "1 A") the nudge by its row: the fingertip
        return _specs("4.1") + card_nudge()                     # on the card's top corner, from the side edge
    out = []
    for one in _specs(sid):
        if "file" in one:
            one = dict(one, file=one["file"].replace("rv_K1_v8.png", "rv_K1_v9.png").replace("rv_K2_v6.png", "rv_K2_v7.png"))
        out.append(one)
    return out


def hands_v6():
    """the gate's declared hands for the merged keys (each key keeps the job list its old shot had)"""
    H = sc.HANDS if isinstance(sc.HANDS, dict) else {}
    old = copy.deepcopy(s6.HANDS)
    old.update({"2.1a": ORIG_HANDS.get("2.1", []), "2.1b": ORIG_HANDS.get("2.2", []),
                "2.6c": ORIG_HANDS.get("2.7", []), "5.4b": ORIG_HANDS.get("5.5", []),
                "4.1a": ORIG_HANDS.get("4.1", []),
                "4.1b": sc._h("don: -, point_t"), "4.1c": sc._h("father: -, point_t")})
    for lab in ("5.3", "5.4b", "5.11"):                         # the papers by sheet_hold (one prop, one hold)
        old[lab] = [(w_, s_, "sheet_hold" if j_ == "pinch" else j_, r_ if j_ != "pinch" else "sheet_hold")
                    for w_, s_, j_, r_ in old[lab]]
    H.clear(); H.update(old)
    sc.HANDS = H
    L.sc.HANDS = H


@contextlib.contextmanager
def arms_53(sid):
    """5.3 (14 Dec, sheet_hold try 2 of 2): Father's forearm lower (-75 for -125) so his hand meets the invoice's SIDE edge,
    as the row says; held from below, the four fingers covered UNPAID (try 1)."""
    import rv_poses as rpo
    keep = rpo.father_folding
    if sid != "5.3":
        yield
        return

    def ff(*a, **kw):
        if kw.get("arms") == (-30, -125, 30, -26):
            kw["arms"] = (-30, -75, 30, -26)
        return keep(*a, **kw)
    rpo.father_folding = ff; L.rpo.father_folding = ff
    try:
        yield
    finally:
        rpo.father_folding = keep; L.rpo.father_folding = keep


def install():
    import da_hand_gate as g_                                   # the canon table's rows merged since episode 15 wrote its
    for row in ("sheet_hold", "tap_insert", "press_two", "wrap_palm", "board_two", "handle_grip"):   # gate's list
        if row not in g_.CANON_JOBS:
            g_.CANON_JOBS += (row,)
    L.SHEET_HOLD[0] = True
    import rv_client_flat as cf                                 # (14 Dec, Tomas "darom") the lying Client by the canon
    L.client_flat = cf.client_flat
    L.ACTS.clear(); L.ACTS.update(ACTS)
    L.specs = specs
    hands_v6()
    _render = L.render

    def render(sid, spec=None):
        spec = spec or specs(sid)[0]
        o = spec.get("_sid")
        # 5.4a (the invoice insert): the crown is 87 % behind the invoice; COVER: whole or out, so out
        w = None if spec.get("_crown") == "out" else word_for(sid)
        if not o:
            with look(w), arms_53(sid):
                return _render(sid, spec)
        # a folded key is drawn and checked as its old shot (its stage, text and the props' states as of the
        # shot it now belongs to), then those aliases are taken out again
        keep_states = sc.states
        sc.STAGE[o] = s6.v5_STAGE[o]; sc.TEXT[o] = s6.v5.TEXT.get(o) or ORIG_TEXT[o]
        sc.states = lambda: dict(keep_states(), **{o: keep_states()[sid]})
        try:
            with look(w):
                return _render(o, spec)
        finally:
            sc.states = keep_states; sc.STAGE.pop(o, None); sc.TEXT.pop(o, None)
    L.render = render
    B.CACHE = CACHE


def keys():
    import rv_keys as rk
    with look(None):                                            # K1: the tag is under the caster (1.1, 7.2)
        rk.k1(out=K1)
    with look(word_for("6.2")):                                 # K2: REVIEW TODAY at the crown
        rk.k2(out=K2)
    print("wrote", K1, K2)


CHANGED = ["1.2", "1.4", "3.7b", "3.7c", "3.7d", "4.2", "4.1b", "4.1c", "2.1b", "5.3", "5.4b", "5.11", "6.2", "1.1a"]


def sheets():
    from PIL import Image, ImageDraw
    B.sheets()                                                  # the act sheets under the app mock and the cold sheets
    for a in range(1, 8):
        p2, p3 = os.path.join(EP, "rv_board_act%d_v2.png" % a), os.path.join(EP, "rv_board_act%d_v3.png" % a)
        if os.path.exists(p2):
            im = Image.open(p2); d = ImageDraw.Draw(im)
            d.rectangle((0, 0, im.width, 60), fill=(246, 244, 238))
            d.text((30, 26), "APPROVED. · board v3 (script v6, 61.8 s) · act %d · each frame at 270 under the app mock "
                   "(G3)" % a, fill=(20, 20, 20), font=B._font(15))
            im.save(p3); os.remove(p2)
    f13 = B._font(14)
    labs = [l_ for l_ in CHANGED if os.path.exists(os.path.join(CACHE, l_ + ".png"))]
    cols, tw, th = 5, 360, 640
    nr = (len(labs) + cols - 1) // cols
    S = Image.new("RGB", (20 + cols * (tw + 20), 60 + nr * (th + 40)), (246, 244, 238)); d = ImageDraw.Draw(S)
    d.text((20, 20), "APPROVED. board v3: the frames script v6 changes (no app mock; full board in rv_board_act<N>_v3)",
           fill=(20, 20, 20), font=B._font(16))
    for i, lab in enumerate(labs):
        x, y = 20 + (i % cols) * (tw + 20), 50 + (i // cols) * (th + 40)
        S.paste(Image.open(os.path.join(CACHE, lab + ".png")).convert("RGB").resize((tw, th)), (x, y))
        d.text((x, y + th + 6), lab, fill=(20, 20, 20), font=f13)
    out = os.path.join(EP, "rv_board3_changes_v1.png")
    S.save(out); print("wrote", out)


if __name__ == "__main__":
    install()
    if sys.argv[1] == "keys":
        keys()
    elif sys.argv[1] == "frames":
        f = B.frames([int(a) for a in sys.argv[2:]])
        for lab, m in f:
            print("FAIL %-6s %s" % (lab, m))
        sys.exit(1 if f else 0)
    else:
        sheets()
