"""Raises for Everyone v5: every v5 layer switched on and off in one place, in the one order that works.

  1 the festive tablecloth (tg_props5.cloth_table, Tomas 13 Dec: sheet v2 "proceed") in place of tg_set.table;
    it goes first, because tg_canon wraps whatever tg_set.table is (its hands-on-the-table pass);
  2 the canon hands (tg_canon, edition 2026-12-11b, M1);
  3 the canon office behind the party (tg_room, W1 v2, XD 420);
  and the props of joke A's v8 (Tomas 13 Dec): the turkey's legs at Don's held size (1.0), Don's sticky note on the
  form (on the table and in the insert).
disable() undoes them in reverse. tg5_regress's LEAK check proves nothing stays behind."""
_SAVED = {}


SAFE_APPS = (40, 118, 452, 780)          # TikTok, Reels and Shorts together (lesson 170), minus the rail's x 470, less the
#                                          engine's push (x1.03) and v2's punches (to x1.06), which grow a box afterwards
CAM_FIX = {"s10a": (0.0, -20.0),                      # screen px. The robot's visor off the rail (x > 470, y 380-860)
           "s3": (0.0, -170.0), "s7": (0.0, -190.0),   # /grill-me 1A: Pam's form (70x88) over y 720
           "s6": (-65.0, -70.0), "s10b": (0.0, -80.0), "s11": (0.0, -80.0),   # the form / leg above the captions
           "s8a": (130.0, -75.0), "s8c": (130.0, 0.0)}   # /grill-me 2A: the mirrored point, his left hand in frame


CAM_PAN = {"s8a": (0.62, 0.22)}           # (start, length) in the shot: the pan follows his point (the tear ends at 17.65)


def _move(move0):
    from kit import ease
    def move(name, t, tl, d):
        cx, cy, z, dx, dy, r = move0(name, t, tl, d)
        fx, fy = CAM_FIX.get(name, (0.0, 0.0))
        if name in CAM_PAN:
            p0, pl = CAM_PAN[name]
            v = ease(min(1.0, max(0.0, (tl - p0) / pl)))
            fx = fx * v                         # the pan is sideways; the lift holds from the shot's start
        return cx, cy, z, dx + fx, dy + fy, r
    return move


def enable():
    if _SAVED:
        return
    import tg_canon
    import tg_props5 as tp
    import tg_room
    import tg_set as ts
    import tg_sb as sb
    import tg_anim4                          # noqa: F401  captures tg_set's sign/banner and xb.speech on import:
    #                                          loaded before any v5 layer, so it never holds one of ours
    import tg_anim as ta                     # v4's polish layer captures tg_set.turkey on import (_turkey0) and puts
    #                                          it back after every panel: loaded here first, so it captures the
    #                                          original (never our wrap), and its copy is switched below as well
    _SAVED["ta_turkey0"] = ta._turkey0
    _SAVED["table"], _SAVED["turkey"], _SAVED["form_flat"] = ts.table, ts.turkey, ts.form_flat
    _SAVED["form_insert"] = sb.form_insert
    ts.table = tp.cloth_table
    t0, f0, i0 = ts.turkey, ts.form_flat, sb.form_insert
    ts.turkey = lambda k, x, y, legs=2, s=1.0, seed=0: tp.turkey(k, x, y, legs, s, seed, base=t0)   # legs at 1.0
    ta._turkey0 = ts.turkey
    ts.form_flat = lambda k, x, y, s=1.0, ang=-0.1: tp.form_flat(k, x, y, s, ang, base=f0)          # Don's note
    sb.form_insert = lambda k, t: tp.form_insert(k, t, base=i0)
    _SAVED["signed_form"] = sb.signed_form
    sb.signed_form = tp.signed_form          # Tomas 13 Dec: the robot signs with the canon's hand (pinch, in an insert)
    import json
    import os
    import tg_animatic as an                 # the lips: v5's visemes (only Don's first line moved: 1.5 s, A1)
    _SAVED["vis"] = an.VIS
    an.VIS = json.load(open(os.path.join(an.HERE, "tg_visemes_v5.json")))
    import xmas_bubbles as xb                # the dead zones (13 Dec, Tomas: "dead zone TIKTOK ir YT shorts"): every
    _SAVED["xb_safe"] = xb.SAFE              # bubble inside the three apps' common area (lesson 170), off the rail
    xb.SAFE = SAFE_APPS
    import tg_anim4 as a4                    # and two v4 framings: s10a's robot visor and s11's robot under the rail
    _SAVED["a4_move"] = a4.move
    a4.move = _move(a4.move)
    import kit                               # the repo's Don faces (tg5_don_faces.chain): the rigs' own face drawers,
    import tg5_don_faces                     # chained; every name not theirs falls through unchanged
    _SAVED["face_draw"] = kit.face_draw
    kit.face_draw = tg5_don_faces.chain(kit.face_draw)
    tg_canon.enable()
    tg_room.enable()


def disable():
    if not _SAVED:
        return
    import tg_canon
    import tg_room
    import tg_set as ts
    tg_room.disable()
    tg_canon.disable()
    import tg_animatic as an
    an.VIS = _SAVED.pop("vis")
    import xmas_bubbles as xb
    xb.SAFE = _SAVED.pop("xb_safe")
    import kit
    kit.face_draw = _SAVED.pop("face_draw")
    import tg_anim4 as a4
    a4.move = _SAVED.pop("a4_move")
    import tg_sb as sb
    import tg_anim as ta
    ta._turkey0 = _SAVED.pop("ta_turkey0")
    ts.table, ts.turkey, ts.form_flat = _SAVED.pop("table"), _SAVED.pop("turkey"), _SAVED.pop("form_flat")
    sb.form_insert = _SAVED.pop("form_insert")
    sb.signed_form = _SAVED.pop("signed_form")
