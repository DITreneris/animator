"""15b's ending drawn again with the throne's ticket (13 Dec): 8.1's pull-back, the held S8 still (lids open and shut)
and 9.1's push, as da_roughcut.frames_89 builds them for v21, but with da_split.review_front() round every drawing, so
the throne's front carries REVIEW TOMORROW instead of $49,999 (Tomas's 15a pick: replace the tag, not two).

  python3 da_split_end.py s8r  DIR [plain]   -> DIR/da_s8r_frame0_v5.png (frame 0)
  python3 da_split_end.py rest DIR [plain]   -> DIR/da_s8_final_v17.png, shut.png, pull_NN.png, push_NN.png (540x960)
  python3 da_split_end.py pam  DIR           -> DIR/pam_mid.png, pam_low[_talk][_blink].png (the last line's stills)

Two steps in two processes (da_s8r.still's flags must not leak into S8, as in v21's own build). "plain" draws without
the ticket: the check that this route reproduces v21's files."""
import os
import sys
import contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
PAM_DX, PAM_DY = 24.0, 4.0                                         # her grip moved from her chin out to her side (S8 units): lower,
                                                                   # the mug went behind the propped-up plan
sys.path.insert(0, HERE)


def _gem_on(D):
    import da_canon15
    import da_gem_hands as GH
    import da_hand_gate; da_hand_gate.install()             # (its wrap goes under the painted hands, not round them)
    da_canon15.setup(); GH.install(); GH.ON[0] = True; GH.staging(); GH.frame("8")
    __import__("da_canon_arms").install()


HD = "HD" in os.environ                                            # the 1080 build: hd_*.png beside the 540 ones; Pam's close stills drawn through the close camera


def close_frame(draw, scale=2):
    """da_s8._frame through da_split.s81_cam's close camera, 1080x1920 (the 540 build cuts the same picture out of the whole still)"""
    import cairo
    import kit
    import da_split as D
    D.LOW81[0] = True; cx, cy, z = D.s81_cam(1.0); s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s)
    c.translate(540, 960); c.scale(2 * z, 2 * z); c.translate(-cx, -cy); draw(kit.Ctx(c, 0)); return s


CLIP8 = (60.0, -158.0, 3.4, 1.35)                                  # the clip from the robot's mark: x, y, size, angle
STAR8 = (66.0, 742.0)
LEANS = {"a0": (.018, .5), "a1": (.042, 1.0), "a2": (.080, 2.5), "a3": (.098, 3.5),
         "c1": (.010, 0.0, .12), "c2": (-.015, 0.0, .35), "c3": (-.040, -1.0, .65), "c4": (-.060, -2.0, .92), "c5": (-.070, -2.5, 1.08), "c6": (-.065, -2.0, 1.0)}   # angle, down, her mug's lift
TOAST = 36.0                                                       # "Others take notes.": she raises the mug (31 Dec: a lean alone is no act)


def main(step, tmp, plain=False, canon=False, desk=False, gem=False):
    import da_split as D
    os.makedirs(tmp, exist_ok=True)
    if "low" in sys.argv[3:]:                                      # (30 Dec, 15b part 2) the clip that held the seat is gone: the
        import dh_props as P_                                      # seat stays down, the back and the crown up, as after 7.4
        chair_ = P_.ceo_chair
        P_.ceo_chair = lambda *a, **kw: chair_(*a, **dict(kw, seat_drop=1.0))
    if "seat" in sys.argv[3:]:                                     # (31 Dec) he is still in it: 7.4's own drawing on the hall's floor (he stood
        import da_s8 as s8_; s8_.HOT[0] = False; s8_.PAM_HALL[0] = True
        import da_canon_arms as CA_                                # beside a throne he had just fallen in), and her arms at the desk by their bones
        CA_.DESK[0], CA_.PHI[0], CA_.BEND[0] = (60, 60, 10, 44, -53, 20), 50, 38
        if step == "s8r":
            import da_s8r as R_, da_drop15 as DP_, da_throne15 as T_, dh_props as P_
            held_ = R_._don_held

            def seated(k, x, feet, s, *a, **kw):
                n = 88; DP_.settled(k, x, feet, s); (hx, hy, r) = DP_.frame(n)[3]; z = s / DP_.PX
                at_ = (x + (hx - DP_.BASE[0]) * z, feet + (hy + r - DP_.BASE[1]) * z, r * z); T_.rim(k.c, *at_, n); T_._face(k.c, *at_, 40, 69)

            def nobody(k, sol):
                k.c.save(); k.c.new_path(); k.c.rectangle(0, 0, 0, 0); k.c.clip()
                try:
                    return held_(k, sol)
                finally:
                    k.c.restore()
            R_.JOBS_V4 = tuple(j_ for j_ in R_.JOBS_V4 if "clutch" not in j_); R_.JOBS_V2 = tuple(j_ for j_ in R_.JOBS_V2 if "clutch" not in j_)   # (no hand on the armrest any more)
            import da_anim_s6 as S6_, sofia_da as sd_, da_layouts as L_
            rob_ = R_._robot_v2

            def clipped(k, *a, **kw):                              # (31 Dec, G2b: "a prop keeps its state") the clip it pulled out, in its free hand,
                rob_(k, *a, **kw); x_, f_, s_ = R_.ROBOT; old = sd_.CLIPS_V2[0]; sd_.CLIPS_V2[0] = True
                try:
                    sd_.paperclip(k, x_ + CLIP8[0], f_ + CLIP8[1], CLIP8[2], CLIP8[3])
                finally:
                    sd_.CLIPS_V2[0] = old
            R_._robot_v2 = clipped; R_.roll_on_floor = lambda k: S6_.medal(k, STAR8[0], STAR8[1], .1)   # her star where it fell in 7.4; no roll there
            P_.ceo_chair = seated; R_._don_held = nobody; R_.clutch_v4 = R_.pad_piping = R_.review_tag_on_back = lambda *a, **kw: None
    wrap = contextlib.nullcontext() if plain or (step == "s8r" and "seat" in sys.argv[3:]) else D.review_front()   # (the seated drawing carries its own ticket)
    with wrap:
        if step == "s8r":
            import da_s8r as R8
            if gem:                                                # (28 Dec) frame 0 with the painted hands, as the film draws
                D.CANON15[0] = True                                # its first shot now (the seam)
                _gem_on(D)
            assert R8.still(tmp, badges=False), "S8r: start and end differ"
            return
        import da_s8 as s8
        import da_push91 as pu
        import da_roughcut as RC
        from PIL import Image
        s8.OUT = tmp                                               # S8 puts S8r's frame 0 (the file) behind the glass
        pu.V[0] = RC.S8V
        pu.setup(tmp)
        if canon:                                                  # (13 Dec, Tomas "A": the hands canon, da_canon15)
            import da_canon15
            da_canon15.setup()
        if gem:
            _gem_on(D)
        if desk:                                                   # (13 Dec, Tomas's picks: the desk on the canon) Pam's
            import da_layouts as dl_                               # mug out to her side by its handle, the Client's hands
            import da_81_mug_test as M_                            # at rest (da15_canon_shots)
            import da_73_test as T73_
            M_.ON[0] = True; dl_.rig_hands = M_.rig_hands
            if "seat" in sys.argv[3:]:
                __import__("da_acts15b").client_rest()
            T73_.ON[0] = True; T73_.MODE[0] = "wide"; s8.client_over_desk = T73_.client_over_desk
        if gem:                                                    # (28 Dec: those imports set the hands' edition again)
            import client_ob
            import hands_ps as hp
            import da_canon_arms as CA
            cod = s8.client_over_desk

            def his(k):                                            # (the meeting before him puts hands_ps.draw back bare: his row
                cur = hp.draw                                      # is painted here, round his own drawing only)
                hp.draw = lambda k_, g_, x, y, w, skin, d=(1.0, 0.0), arm=1, *a_, **kw: (
                    CA.chand(k_, x, y, w, skin, 0, d, arm) if g_ == "client" else cur(k_, g_, x, y, w, skin, d, arm, *a_, **kw))
                try:
                    return cod(k)
                finally:
                    hp.draw = cur
            s8.client_over_desk = his
            client_ob.CANON_HANDS[0] = ("client", "client")
        if step == "pam":                                          # (13 Dec, Tomas /grill-me: "Pam owns the last line") the
            import kit                                             # held still again with her mug lowered from her chin,
            import da_cups as cu                                   # her mouth shut and open, Father's lids open and shut
            lib = s8._pam_lib
            if HD:
                s8._frame = close_frame

            def still(name, u, mouth, blink):
                s8.HOLD_GOT.clear()
                s8.PAM_RIGHT[0] = cu.by_handle((s8.HOLD_AT[0] + PAM_DX * u, s8.HOLD_AT[1] + PAM_DY * u), 1.0, out=1,
                                               name="big mug", got=s8.HOLD_GOT)
                s8._pam_lib = lambda k, kw: lib(k, dict(kw, mouth=mouth) if mouth else kw)
                try:
                    RC._still(blink).convert("RGB").save(os.path.join(tmp, ("hd_" if HD else "") + name))
                finally:
                    s8._pam_lib = lib
            still("pam_mid.png", 0.5, None, False)
            if "seat" in sys.argv[3:]:                             # (31 Dec) close on her now: she leans to it on "take sides", back on "take notes"
                import pm_ps as pm_
                p0 = pm_.pam
                phi0 = CA_.PHI[0]; only = os.environ.get("LEVELS", "").split()
                for lv, (ang, dy, *up) in LEANS.items():
                    if only and lv not in only:
                        continue
                    up = up[0] if up else 0.0; CA_.PHI[0] = phi0 + TOAST * up    # (her arm goes by its bones: the upper arm lifts, the mug with it)
                    def leaned(k, x, f, *a, ang=ang, dy=dy, **kw):
                        c = k.c; c.save(); c.translate(x, f - 60 + dy); c.rotate(ang); c.translate(-x, -(f - 60))
                        try:
                            return p0(k, x, f, *a, **kw)
                        finally:
                            c.restore()
                    pm_.pam = leaned
                    try:
                        for nm, mouth in (("low", None), ("low_talk", "A")):
                            still("pam_%s_%s.png" % (nm, lv), 1.0, mouth, False)
                    finally:
                        pm_.pam = p0
                        CA_.PHI[0] = phi0
                if "leans" in sys.argv[3:]:
                    return
            for nm, mouth in (("low", None), ("low_talk", "A")):
                for bl in (False, True):
                    still("pam_%s%s.png" % (nm, "_blink" if bl else ""), 1.0, mouth, bl)
            return
        RC._still(False).convert("RGB").save(os.path.join(tmp, pu.FILES[RC.S8V][0]))
        RC._still(True).convert("RGB").save(os.path.join(tmp, "shut.png"))
        pull = pu.pull81(tmp)
        push = pu.main(tmp)
        n0 = int(round(RC.HOLD0 * RC.FPS))
        for name, seq in (("pull", [pull[0]] * n0 + pull), ("push", push)):
            for i, im in enumerate(seq):
                if HD:                                             # (31 Dec) the 1080 build: the drawing as it is, 2x
                    im.save(os.path.join(tmp, "hd_%s_%02d.png" % (name, i)))
                    continue
                im.resize((540, 960), Image.LANCZOS).save(os.path.join(tmp, "%s_%02d.png" % (name, i)))
        print("pull %d, push %d" % (len(pull) + n0, len(push)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], "plain" in sys.argv[3:], "canon" in sys.argv[3:], "desk" in sys.argv[3:], "gem" in sys.argv[3:])
