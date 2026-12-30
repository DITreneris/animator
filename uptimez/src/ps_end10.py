"""PICK A SIDE v10 (the outside audit, 28 Dec): new shots as stills first. Each: fn(k) on the office's own stage, (cam, room, cast, say)."""
import math, os
import cairo

TAP57 = [(212, 486), (150, 590), .16, .26]                    # 5.7: the fingertip on ACCEPT, then off it; size; lean
DAD_SKIN = (170, 196, 238)                                   # Father's face (B, G, R): the finger on the phone is his
PIC = [None]                                                 # 3.2's own picture, as the phones show it


def shots():
    import ps_scenes as ps, ps_film as pf, ps_gem_hands as PG, robot_ps as rp, kit, ps_film_end as fe
    pss = ps.pss; F = ps.F; X = ps.tape_x; ss = ps.sp.ss
    R5 = dict(blind="rehung", tape=True, spun=True, mark=False)

    def words(k, don=(-24, 118, .5), dad=(30, 118, .5)):         # DON <- | -> DAD on the floor, both whole
        c = k.c
        for w, (dx, dy, s), d in (("DON", don, -1), ("DAD", dad, 1)):
            x = X(dy) + dx; c.save(); c.translate(x, F + dy); c.scale(s, s * .55); c.select_font_face("Permanent Marker", 0, 1); c.set_font_size(52); c.set_source_rgb(.08, .08, .10); e = c.text_extents(w)
            c.move_to(-e.x_advance if d < 0 else 0, 0); c.show_text(w); a = d * (e.x_advance + 10); b = a + d * 40; c.set_line_width(7); c.set_line_cap(1); c.move_to(a, -18); c.line_to(b, -18)
            c.move_to(b, -18); c.line_to(b - d * 18, -34); c.move_to(b, -18); c.line_to(b - d * 18, -2); c.stroke(); c.set_line_cap(0); c.restore()

    def sof(k, at, pose="stand", face="smile", look=(0, 0), legs=None, card=False, lean=0.0):
        keep = PG.SID[0]; PG.SID[0] = "5.6" if card else keep; ss.LEGS[0] = legs
        try:
            return ps.sofia(k, at, pose, face, look, lean) if lean else ps.sofia(k, at, pose, face, look)
        finally:
            ss.LEGS[0] = None; PG.SID[0] = keep
    H = {}

    def heel(legs, z=6.8, dx=-20):
        def cast(k):
            sof(k, (X(90) + dx, F + 90), legs=legs); return {}
        return dict(cam=(X(90) - 14, F + 72, z), room=R5 | dict(mark=False), cast=cast)
    H["K1"] = heel(None, dx=-40); H["K2"] = heel(((0, 0), (20, 0)), dx=-34); H["K3"] = heel(((0, 0), (24, 0)), dx=-14)

    def cross(dx, legs, face, look, lean):
        def cast(k):
            words(k); o, h = sof(k, (X(70) + dx, F + 70), "stand", face, look, legs, True, lean); return {"sofia": h}
        return dict(cam=(X(70) + 4, F - 26, 2.3), room=R5, cast=cast)
    H["S1"] = cross(-34, ((0, 0), (30, 10)), "smile", (1, .4), 4); H["S2"] = cross(46, None, "smile", (-1, 0), 0)

    def both(chin):
        def cast(k):
            h = {}; words(k, don=(-34, 152, .62), dad=(38, 152, .62))
            _, h["mom"] = ps.mom(k, (X(15) + 118, F + 15), "folded", "unimpressed", (-1, 0)); rx = X(110)
            dx = X(110) - 98
            if not chin:
                _, h["don"] = ps.don(k, (dx, F + 110), "stand", "confused", (1, 0)); _, h["robot"] = ps.robot(k, (rx, F + 112), arms=((-8, 0), (8, 0)))
            else:                                               # one arm the selfie stick, the other lifts his chin
                o, h["don"] = ps.don(k, (dx + 24, F + 104), "stand", "grin", (.3, -1), chin=1); _, h["robot"] = ps.robot(k, (rx, F + 112), arms=((-112, -58), (176, 0)), selfie=.9, tele=.03)
            return h
        return dict(cam=(X(110) + 0, F - 74, 1.75), room=R5, cast=cast)
    H["R1"] = both(False); H["R2"] = both(True)

    def ceo(k, n=1):
        words(k, don=(-34, 158, .62), dad=(38, 158, .62)); import don_ps as dp; dp.LEG[0] = pf.LEG_54
        try:
            _, d = ps.don(k, (X(120) - 52, F + 120), "balance" if n < 2 else "stand", "shock", (1, -.2), knee=1.0 if n < 2 else 0.0, lean=-.05 if n < 2 else 0.0)
        finally:
            dp.LEG[0] = None
        if n == 0:                                           # nobody sees him, he thinks
            return {"don": d}
        _, r = ps.robot(k, (X(60) + 112, F + 60), arms=((-100, -20), (8, 0)), tilt=-.10, visor="barrier", look=(-1, 0)); return {"don": d, "robot": r}
    H["C1"] = dict(cam=(X(110) + 6, F - 66, 1.8), room=R5, cast=ceo); H["C0"] = dict(H["C1"], cast=lambda k: ceo(k, 0)); H["C2"] = dict(H["C1"], cast=lambda k: ceo(k, 2))

    def end(n):
        def cast(k):
            h = {}; tape = n < 4; words(k, don=(-34, 176, .62), dad=(38, 176, .62))
            _, h["mom"] = ps.mom(k, (X(12), F + 12), "folded", "unimpressed", (-1, .3))
            _, h["pam"] = ps.pam(k, (X(40) + 116, F + 36), "cup_mid", "quiet", (-1, 0)); _, h["sofia"] = sof(k, (X(50) + 58, F + 48), "stand", "smile", (-1, 0), None, True)
            dx = (X(130) - 104, F + 126); f, lk = {1: ("smug", (0, 0)), 2: ("shock", (1, 0)), 3: ("grin", (1, 0)), 4: ("crushed", (1, .5))}[n]
            _, h["don"] = ps.don(k, dx, "thumbs" if n == 1 else "stand", f, lk)
            if n in (1, 2):
                _, h["robot"] = ps.robot(k, (X(150) + 108, F + 140), arms=((-8, 0), (8, 0)), look=(1, 0), tilt=.06)
            elif n == 3:
                _, h["robot"] = ps.robot(k, (X(130) - 34, F + 134), arms=((-60, -40), (8, 0)), look=(-1, 0), tilt=-.05)
            else:
                o, h["robot"] = ps.robot(k, (X(150) + 108, F + 140), arms=((-60, -40), (8, 0)), look=(1, 0), tilt=.08); import don_ps as dp; dp.tape_roll(k, *o["hands"][0][:2], .62)
            return h
        return dict(cam=(X(100) + 8, F - 62, 1.72), room=R5 | dict(tape=n < 4), cast=cast)
    for n in (1, 2, 3, 4):
        H["E%d" % n] = end(n)
    H["E5"] = H["E4"]
    def photo(k):                                               # 3.2: only he believes it
        h = {}; f = F
        _, h["mom"] = ps.mom(k, (X(12) + 10, f + 12), "folded", "stern", (-.6, 0)); _, h["pam"] = ps.pam(k, (X(30) - 66, f + 34), "cup_mid", "neutral", (.9, .1)); _, h["sofia"] = sof(k, (X(40) + 88, f + 46), "stand", "eyebrow", (1, 0), None, False)
        _, h["don"] = ps.don(k, (X(60) - 160, f + 56), "thumbs", "grin", (0, -.2), chin=1); return h
    H["P"] = dict(cam=(X(60) - 40, F - 74, 1.6), room=dict(blind="torn", tape=True, spun=True, mark=False), cast=photo, ui="camera")

    def bribe(n):
        def cast(k):
            import dh_cast as dc; h = {}; c = k.c; gx, gf, gs = 118, F + 40, ps.GUARD_S; cs = 1.4
            down = (-4, 2, 4, -2); reach = (-4, 2, 58, 74)
            if n == 2:
                keep = c.get_matrix(); c.push_group(); o = dc.guard(k, gx, gf, gs, pose=reach); c.pop_group(); hx, hy = max(o["hands"], key=lambda q: q[0])[:2]
                c.save(); c.translate(hx, hy); c.scale(-1, 1); rp.oil_can(k, -rp.CAN_HANDLE[0] * cs - 4, -rp.CAN_HANDLE[1] * cs + 12, cs, 0, label=False); c.scale(-1, 1); c.select_font_face('Lilita One'); c.set_font_size(19); c.set_source_rgb(.97, .95, .88); c.rectangle(rp.CAN_HANDLE[0] * cs + 4 - 24, -rp.CAN_HANDLE[1] * cs + 12 - 33, 48, 25); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2); c.stroke(); c.move_to(rp.CAN_HANDLE[0] * cs + 4 - c.text_extents('OIL').x_advance / 2, -rp.CAN_HANDLE[1] * cs + 12 - 14); c.show_text('OIL'); c.restore()
            o = dc.guard(k, gx, gf, gs, pose=reach if n == 2 else down); h["guard"] = (o["head"][0], o["head"][1], 40 * gs)
            if n < 3:
                _, h["robot"] = ps.robot(k, (284 if n == 1 else 326, F + 58), arms=((-84, -6), (84, 6)) if n == 1 else ((-150, -14), (150, 14)), look=(-1, -.3), visor="barrier" if n == 1 else "heart")
            return h
        return dict(cam=(232 if n == 2 else 206, F - 96, 1.66 if n == 2 else 1.76), room=dict(blind="torn", tape=False, spun=True, mark=False, silhouette=False), cast=cast)
    H["G1"] = bribe(1); H["G2"] = bribe(2)
    # --- Dad's phone: the same post, Don pushed out of it
    import of_ui as ui
    PX, PY, PW, PH = 24, 164, 492, 560

    def phone(cx, cy, z, finger=None, liked=False, up=0.0, heart=1.0, bg=(.20, .04, .07)):
        """the photo's own point (cx, cy) in the middle of the window, z times"""
        def draw(k):
            c = k.c; c.set_source_rgb(*bg); c.paint()

            def rr(x, y, w, h, r):
                c.new_path(); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.arc(x + w - r, y + r, r, 1.5 * math.pi, 2 * math.pi); c.arc(x + w - r, y + h - r, r, 0, .5 * math.pi); c.arc(x + r, y + h - r, r, .5 * math.pi, math.pi); c.close_path()
            rr(6, 34, 528, 880, 46); c.set_source_rgb(.05, .05, .07); c.fill(); rr(24, 52, 492, 844, 30); c.set_source_rgb(1, 1, 1); c.fill()
            c.save(); c.translate(24, 50); c.scale(4.92, 4.92); ui.status(c); c.restore(); c.save(); c.rectangle(24, 98, 492, 798); c.clip(); c.translate(0, -up)
            if up:                                           # the next post in the feed, grey, coming up
                c.set_source_rgb(.88, .88, .90); c.new_path(); c.arc(68, 912, 25, 0, 7); c.fill(); rr(108, 896, 190, 30, 12); c.fill(); c.rectangle(24, 954, 492, 560); c.fill()
            c.save(); c.translate(24, 50); c.scale(4.92, 4.92); ui.avatar(c, 9, 16.6, 5.0, (.16, .20, .42), "D"); ui.txt(c, "Don", 17, 19.9, 9.6, ui.TXT, True); c.restore()
            c.save(); c.rectangle(PX, PY, PW, PH); c.clip(); c.translate(PX + PW / 2, PY + PH / 2); c.scale(z, z); c.translate(-cx, -cy); c.set_source_surface(PIC[0], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
            c.save(); c.translate(24, 0); c.scale(4.92, 4.92); ui.txt(c, "#TeamDon", 4, 161, 13.0, ui.TXT, True, 0.0, font="Lilita One")
            c.save(); c.translate(8.5, 171); c.scale(.8 * (heart or .8), .8 * (heart or .8)); c.set_source_rgb(*((.88, .20, .30) if heart else (.70, .70, .74))); c.new_path(); c.move_to(0, 4); c.curve_to(-7, -1, -5, -8, 0, -4); c.curve_to(5, -8, 7, -1, 0, 4); c.fill(); c.restore(); ui.txt(c, "1" if heart else "0", 15, 173.5, 8, ui.TXT, True)
            if liked:
                ui.txt(c, "Liked by Don", 25, 173.5, 8, ui.TXT, True)
            c.restore(); c.restore()
            if finger:
                PG.paste(c, os.path.join(PG.OUT, "dad_tap.png"), finger[0], finger[1], PG.TAP_Q / 6, PG.TAP_A, (150 * 6, 76 * 6))
            return {}
        return dict(cam="screen", room={}, cast=None, draw=draw)
    H["D1"] = phone(270, 470, .92); H["D2"] = phone(395, 470, 1.75, (330, 560)); H["D3"] = phone(196, 455, 2.3, (330, 560)); H["D4"] = phone(136, 520, 1.9, (330, 600))
    H["L"] = phone(270, 470, .92, None, True)

    def accept(ok, off=(0, 0), jx=0.0):
        import ps_hands_all as HA, pam_mf
        def draw(k):
            k.c.set_source_rgb(.55, .48, .40); k.c.paint(); k.c.translate(jx, 0); PG.paste(k.c, os.path.join(PG.OUT, "pam_phone_ok.png" if ok else "pam_phone_cu.png"), 0, 0, HA.PH57[0], 0.0, HA.PH57[1])
            if ok:                                            # pressed: the hand is gone, the tick alone
                return {}
            x, y = TAP57[1 if ok else 0]; x += off[0]; y += off[1]; c = k.c; q, an = TAP57[2], TAP57[3]      # the phone lies in her RIGHT hand: her LEFT one presses, from her own side, the sleeve on it
            c.save(); c.translate(x, y); c.rotate(an); c.scale(-q, q); c.translate(-900, -456)
            for col, g in ((kit.INK, 34), (pam_mf.PURPLE, 0)):
                c.set_source_rgb(*col); c.new_path(); c.move_to(1370 - g, 2390 - g); c.line_to(2400 + g, 2060 - g); c.line_to(3700 + g, 5600); c.line_to(2300 - g, 5900); c.close_path(); c.fill()
            c.restore(); PG.paste(c, os.path.join(PG.OUT, "pam_tap.png"), x, y, q, an, (150 * 6, 76 * 6), flip=True)
            c.save(); c.translate(x, y); c.rotate(an); c.scale(-q, q); c.translate(-900, -456)
            for col, g in ((kit.INK, 34), (pam_mf.PURPLE, 0)):       # the cuff over the wrist's end
                c.set_source_rgb(*col); c.new_path(); c.move_to(1330 - g, 2330 - g); c.line_to(2360 + g, 1990 - g); c.line_to(2500 + g, 2400 + g); c.line_to(1470 - g, 2740 + g); c.close_path(); c.fill()
            c.restore(); return {}
        return dict(cam="screen", room={}, cast=None, draw=draw)
    H["A1"] = accept(False); H["A2"] = accept(True)
    def strip(k, to):
        """the tape laid so far: from the wall to dy = to"""
        c = k.c; c.save(); c.rectangle(-500, F - 5, 2500, to + 5); c.clip(); pss.tape_line(k, False); c.restore()

    def lay(n):                                                 # low, at their shoes: the roll runs out by itself from the wall toward us
        import don_ps as dp, kit
        def cast(k):
            c = k.c; end_ = (30, 62, 220)[n - 1]; strip(k, end_)
            ps.mom(k, (X(14), F + 14), "folded", "stern", (0, 1))
            px = {1: 20, 2: 58, 3: 62}[n]; x0, y0 = X(56) + px, F + 56; c.save()
            if n == 2:
                c.translate(x0, y0 - 8); c.rotate(.09); c.translate(-x0, -y0)
            ps.pam(k, (x0, y0), "cup_mid", "doubt", (-1, .8)); c.restore()
            if n == 2:
                c.set_source_rgb(*kit.INK); c.set_line_width(2.0); c.set_line_cap(1)
                for i in (-1, 0, 1):
                    x = x0 - 38 + i * 7; c.move_to(x, y0 + 5); c.line_to(x + 5, y0 - 3); c.stroke()
            def roll():                                      # the roll alone, no torn tongue: the tape comes off behind it
                r = .46 + .0015 * end_; c.save(); c.translate(X(end_) + 2, F + end_ - 6); c.scale(r, r)
                for col, lw in ((kit.INK, 30), (pss.TAPE, 25)):
                    c.set_source_rgb(*col); c.set_line_width(lw); c.new_path(); c.arc(0, 0, 26, 0, 7); c.stroke()
                c.set_source_rgb(.80, .62, .10); c.set_line_width(2); c.new_path(); c.arc(0, 0, 21, .6, 5.2); c.stroke(); c.restore()
            if n < 3:
                roll()
            sof(k, (X(96) - 74, F + 96), "stand", "smile" if n == 3 else "eyebrow", (1, 1))
            return {}
        return dict(cam=(X(60) - 4, F - 46, 2.45), room=dict(blind="torn", tape=False, spun=False, mark=False), cast=cast)
    for n in (1, 2, 3):
        H["T%d" % n] = lay(n)

    def general(n):
        import ps_cast_canon as CC, bb_life, kit
        def cast(k):
            h = {}; keep = PG.SID[0]; PG.SID[0] = "2.5" if n == 1 else keep; o, h["don"] = ps.don(k, (X(120) - 176, F + 118), "salute" if n == 1 else "stand", {1: "grin", 2: "grin", 3: "crushed"}[n], (1, 0)); PG.SID[0] = keep; CC.SIP[0] = .88 if n > 1 else 0.0
            try:
                _, h["pam"] = ps.pam(k, (X(110) - 62, F + 106), "cup_mid", "quiet", (.9, .3) if n < 3 else (1, 0))
            finally:
                CC.SIP[0] = 0.0
            return h
        return dict(cam=(X(110) - 118, F - 58, 2.15), room=dict(blind="torn", tape=True, spun=True, mark=False), cast=cast)
    for n in (1, 2, 3):
        H["N%d" % n] = general(n)
    say = {"R1": [("BOTH.", (330, 512, 430, 558), (304, 535), 1)], "R2": [("SMILE. RECORDING.", (330, 640, 520, 712), (305, 560), 1), ("Chin up, Donnie.", (230, 250, 372, 326), (404, 402), 0)],
           "C1": [("BORDER BREACH. ONE CEO.", (340, 110, 500, 214), (414, 330), 1)], "E1": [("Everyone's with me.", (10, 330, 150, 408), (80, 452), 0)],
           "N1": [("General Pam?", (14, 268, 150, 346), (112, 398), 0)], "G1": [("ACCESS DENIED.", (318, 270, 480, 342), (408, 385), 1)], "G2": [("WELCOME.", (196, 622, 352, 668), (384, 562), 1)]}
    for n, v in say.items():
        H[n]["say"] = v
    H["fn"] = dict(words=words, sof=sof, phone=phone, accept=accept, strip=strip, R5=R5)
    return H


def draw(sid, ui=True):
    import ps_scenes as ps, ps_gem_hands as PG
    H = shots(); q = H[sid]
    if q["cam"] == "screen" and PIC[0] is None:
        PIC[0] = draw("P", ui=False)[0]
    PG.use("x" + sid, 0.5)
    sh = ps.S("x" + sid, "screen", draw=q["draw"]) if q["cam"] == "screen" else dict(ps.S("x" + sid, q["cam"], q["room"], q["cast"]), own_cam=True); import ps_checks as pc; pc.install_scene(ps); pc.begin(); im, m = ps.render(sh)
    import speech
    k = ps.Ctx(cairo.Context(im), 0); c = k.c
    if ui and q.get("ui"):                                          # the phone's camera: its corners, REC, the shutter
        c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.set_line_cap(1)
        for x, y, a, b in ((26, 110, 1, 1), (514, 110, -1, 1), (26, 806, 1, -1), (514, 806, -1, -1)):
            c.move_to(x, y + 46 * b); c.line_to(x, y); c.line_to(x + 46 * a, y); c.stroke()
        c.arc(270, 872, 40, 0, 7); c.stroke(); c.arc(270, 872, 30, 0, 7); c.fill(); c.set_source_rgb(.9, .1, .12); c.arc(52, 142, 10, 0, 7); c.fill()
        c.select_font_face("Inter", 0, 1); c.set_font_size(26); c.set_source_rgb(1, 1, 1); c.move_to(70, 151); c.show_text("REC")
    for text, box, tip, mono in q.get("say", ()):
        speech.ROBOT[0] = bool(mono); rows, size, font, _w, _h = speech._metrics(k, text, bool(mono), box[2] - box[0] - 20); speech._paint(k, box, tip, rows, size, font, bool(mono))
    speech.ROBOT[0] = False; return im, m


def cut_tap(b=(168, 216, 255), out="pam_tap.png"):
    """the one canon hand on a screen (client_tap_big), in Pam's own skin"""
    import cv2, numpy as np, ps_gem_hands as PG
    m = cv2.imread(os.path.join(PG.OUT, "client_tap_big.png"), -1).astype(np.float32); a = np.array([122, 165, 229], np.float32); sk = m[..., 2] - m[..., 0] > 40
    b = np.array(b, np.float32); med = np.median(m[(m[..., 3] > 250) & sk][:, :3], 0); m[..., :3] = np.where(sk[..., None], np.clip(m[..., :3] / med * b, 0, 255), m[..., :3]); cv2.imwrite(os.path.join(PG.OUT, out), m.round().astype(np.uint8))


def don_s_dad():
    """Father's invitations: Pam and Sofia are not his daughters (Tomas, 28 Dec 13:30): from DON'S DAD, on the phone's pictures"""
    import shutil, ps_gem_hands as PG
    for n in ("pam_phone_cu.png", "pam_phone_ok.png"):
        p = os.path.join(PG.OUT, n); q = p.replace(".png", "_dad.png")
        if not os.path.exists(q):
            shutil.copy(p, q)                                 # the picture as it was
        m = cairo.ImageSurface.create_from_png(q); c = cairo.Context(m); c.translate(683, 1048); c.rotate(math.radians(-7.4)); c.set_source_rgb(1, 1, 1); c.rectangle(-205, -88, 410, 215); c.fill()
        c.select_font_face("Lilita One"); c.set_source_rgb(.10, .11, .15)
        for w, size, y in (("DON'S", 92, -8), ("DAD", 142, 112)):
            c.set_font_size(size); e = c.text_extents(w); c.move_to(-e.x_advance / 2, y); c.show_text(w)
        m.write_to_png(p)


if __name__ == "__main__":
    cut_tap(); cut_tap(DAD_SKIN, "dad_tap.png"); don_s_dad()
