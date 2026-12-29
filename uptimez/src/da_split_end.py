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


def main(step, tmp, plain=False, canon=False, desk=False, gem=False):
    import da_split as D
    os.makedirs(tmp, exist_ok=True)
    wrap = contextlib.nullcontext() if plain else D.review_front()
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

            def still(name, u, mouth, blink):
                s8.HOLD_GOT.clear()
                s8.PAM_RIGHT[0] = cu.by_handle((s8.HOLD_AT[0] + PAM_DX * u, s8.HOLD_AT[1] + PAM_DY * u), 1.0, out=1,
                                               name="big mug", got=s8.HOLD_GOT)
                s8._pam_lib = lambda k, kw: lib(k, dict(kw, mouth=mouth) if mouth else kw)
                try:
                    RC._still(blink).convert("RGB").save(os.path.join(tmp, name))
                finally:
                    s8._pam_lib = lib
            still("pam_mid.png", 0.5, None, False)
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
                im.resize((540, 960), Image.LANCZOS).save(os.path.join(tmp, "%s_%02d.png" % (name, i)))
        print("pull %d, push %d" % (len(pull) + n0, len(push)))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], "plain" in sys.argv[3:], "canon" in sys.argv[3:], "desk" in sys.argv[3:], "gem" in sys.argv[3:])
