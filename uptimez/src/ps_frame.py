"""PICK A SIDE v9, framing (Tomas, 28 Dec: "why do the characters fill 20 % of the screen", "dead zone TikTok and YT",
"the first frame's door looks five metres high"; "taisyk, palik 89 % robot"). Opt-in: install() after ps_cast_canon's.

  the door   1.42 of Don (was 1.77): the building canon's door is 2.4 m to his 1.75; the guard (1.27) still walks through
  the zones  faces, boxes and what the joke needs inside y 96-720, off the buttons (x > 470, y 380-860)
  the size   the wides closer; nobody and nothing rescaled: only the cameras and the frame's height move"""
import math
DOOR_H = 326
RIGHT_61 = 44                                                 # 6.1: Don a step right, both his hands in the frame
UP_61 = 90                                                   # 6.1 / 6.1b: the whole frame up, off the caption
CLOSE_42 = (1.20, (396, 686), (324, 410))                    # 4.2: the phone fills the frame, the photo fills the phone: size, where the
                                                             # finger's tip sits now, where it sat
PHOTO_42 = (24, 164, 492, 616)                               # the photo's window on the screen
CAM = {"1.1": (112, 640, 2.05), "6.2": (112, 640, 2.05), "1.2a": (140, 632, 1.95), "2.1": (623, 905, 1.38), "2.4": (521, 767, 1.75),
       "2.5": (420, 750, 1.5), "3.1": (489.5, 801, 1.56), "3.1c": (589.5, 748, 2.65), "3.6": (177, 735, 1.45), "5.1": (130, 640, 1.9), "5.3a": (182, 660, 1.5),
       "5.3c": (251, 797, 1.62), "5.3b": (262, 760, 1.95), "5.6": (540, 823, 2.0)}
PAN_32 = (1.5, 0.30, 1.75)                                   # 3.2: closer, along the row from the guard to Sofia


PAN_54 = ((593, 832, 2.6), (962, 556, 2.6), 0.34, 0.66)     # 5.4a: close on Don, then his look carries us over the tape to DON · CEO (was one far wide)
ARM_55 = [14, -106]                                       # her arm with the page: the upper arm down, the forearm across to it (pairs library, sofia_client H)
LOW = dict(base=None, d=(-25, 35))                             # 5.5, 5.6: her arm lower, the card's edge off her lips
LEFT_55 = (35, 9)                                              # 5.5 stops short of the tape; 5.6 is the one crossing; 5.5b lands it


# the half empty frames (Tomas, 28 Dec: "ar turi ziurovai ziureti i 50 proc. tuscia ekrana?"): closer, people cut at the knee, the bare floor
# and the wall out. (x, y, times): the point of the old frame that becomes the middle, in old screen units; how much closer.
RE = {"1.1": (282, 489, 1.22), "6.2": (282, 489, 1.22), "1.2a": (291, 500, 1.2), "1.3": (246, 540, 1.25), "1.4a": (300, 495, 1.1), "2.1": (282, 513, 1.12),
      "2.1b": (312, 430, 1.1), "2.2": (252, 520, 0.84), "2.3": (279, 560, 1.22), "2.5": (300, 465, 1.36), "2.7": (369, 510, 1.55), "2.8": (246, 500, 1.45), "2.9": (279, 429, 1.65),
      "2.9b": (369, 510, 1.55), "2.10": (226, 515, 1.38), "2.11": (281, 485, 1.16), "3.3": (356, 495, 1.5), "3.4": (324, 480, 1.22), "3.5": (273, 400, 1.3),
      "3.6": (210, 440, 1.36), "3.7": (225, 495, 1.38), "5.1": (204, 435, 1.48), "5.3a": (258, 465, 1.12), "5.3b": (223, 541, 0.82), "1.4t": (286, 470, 0.93), "5.3c": (254, 440, 1.12), "2.10c": (288, 480, 0.92), "5.4": (270, 470, 0.92), "5.5": (240, 495, 1.15), "5.7": (300, 480, 1.12)}
NO_MARK = ("2.3", "2.7", "2.9b", "2.10", "2.11", "3.3", "5.4", "5.6")  # the floor's DON cut by the frame's edge there: out
ROB_53C = (190, 1050, 2.7)                                    # 5.3c: the robot near us, between them (it stood there in 5.3a and stands there in 5.3b)
DON_36 = 199                                                  # 3.6: Don in front of the door's edge, the guard over his shoulder


def big_words(t):
    """2.1c: DON | DAD as big as the two halves of the floor allow, each arrow under its word"""
    import kit, ps_scenes as ps

    def draw(k):
        c = k.c; c.set_source_rgb(*kit.FLOOR); c.paint()
        kit.cut(k, [(222, 960), (318, 960), (300, 0), (240, 0)], ps.pss.TAPE, shadow=False, lw=2.4)
        c.set_source_rgba(1, 1, 1, 0.40); c.set_line_width(4); c.move_to(252, 950); c.line_to(256, 10); c.stroke()

        def mark(x, y, word, d, u):
            c.save(); c.translate(x, y); c.rotate(0.05 * d); c.select_font_face("Permanent Marker", 0, 1); c.set_font_size(100); c.set_source_rgb(0.08, 0.08, 0.10)
            e = c.text_extents(word); q = 196 / e.x_advance; n = max(0, min(3, int(round(u * 4.8)))); c.scale(q, q * 1.5); c.move_to(-e.x_advance / 2, 0); c.show_text(word[:n]); c.scale(1 / q, 1 / q / 1.5)
            v = max(0.0, min(1.0, (u - 0.6) / 0.4))
            if v > 0:
                c.set_line_width(17); c.set_line_cap(1); c.move_to(-80 * d, 80); c.line_to(d * (-80 + 160 * v), 80); c.stroke()
                if v >= 1:
                    c.move_to(d * 80, 80); c.line_to(d * 36, 42); c.move_to(d * 80, 80); c.line_to(d * 36, 118); c.stroke()
                c.set_line_cap(0)
            c.restore()
        mark(118, 440, "DON", -1, 1.0); mark(424, 440, "DAD", 1, min(1.0, t / 0.35))
        return {}
    return ps.S("2.1c", "screen", draw=draw)


def install():
    import kit, ps_checks as pc, ps_film as pf, ps_scenes as ps, ps_film_end as fe, ps_gem_hands as PG, ps_set as pss, set_ob as sto
    x, y, w, h = sto.DOOR
    sto.DOOR = (x, y + h - DOOR_H, w, DOOR_H); pss.GY0, pss.GH = sto.DOOR[1], DOOR_H
    pss.TORN_ROT[0] = 1.45; ps.NARROW_SHOT["2.5"] = 110; ps.DON_OVER = tuple(ps.DON_OVER) + ("2.5",); ps.AVOID_SHOT["2.5"] = [(110, 286, 540, 720)]; ps.NARROW_SHOT["2.3"] = 90; ps.AVOID_SHOT["6.1"] = [(150, 654, 540, 960)]
    ps.AVOID_SHOT["2.3"] = [(214, 100, 540, 720)]; ps.AVOID_SHOT["1.4"] = [(270, 100, 540, 720)]; ps.NARROW_SHOT["1.4"] = 96; ps.AVOID_SHOT["3.4"] = [(270, 300, 540, 720)]; ps.AVOID_SHOT["2.9"] = [(385, 100, 540, 720)]
    pf.BEATS_23[0] = ((0.35, 0.75, 112), (0.75, 1.15, 124), (1.15, 1.55, 113)); fe.SOF_53A[0] = 291; pf.SHOT_FN["2.1c"] = big_words
    ps.S2 = CAM["1.1"]; pf.DY_56 = 0; PG.SH61[0] = -UP_61
    shot0 = pf.shot_at

    def key(sid, t):
        if sid == "5.3":
            return "5.3a" if t < fe.A_53 else "5.3c" if t < fe.B_53 else "5.3b"
        return "3.1c" if sid == "3.1" and t >= pf.MOM_31 else sid

    def shot_at(sid, t):
        P5 = ps.sp.sbc.POSES; P5["chest"] = (LOW["base"][0], LOW["base"][1], *ARM_55) if sid in ("5.5", "5.6") else LOW["base"]
        if sid != "5.3":
            pss.DOOR_OPEN[0] = 0.0
        sh = shot0(sid, t); q = key(sid, t)
        if sid == "3.6":                                       # Don 25 to the left: his face off the buttons
            sh = dict(sh, cast=lambda k: {"don": ps.don(k, (DON_36, ps.F + 150), "thumbs", "grin", (0, -0.3), chin=1)[1]})
        if sid == "5.4" and t < pf.WIDE_54:
            a, b, t0, t1 = PAN_54; u = pf.ease((t - t0) / (t1 - t0)); sh = dict(sh, cam=tuple(m + (n - m) * u for m, n in zip(a, b)))
        if sid == "5.5":
            ps.STEP_55[2] -= LEFT_55[0]; sh = dict(sh, cam=(sh["cam"][0] - LEFT_55[1], sh["cam"][1], sh["cam"][2]))
        if sid == "5.3" and sh["room"].get("blind") == "rehung":   # broken until Pam hangs it (5.6)
            sh = dict(sh, room=dict(sh["room"], blind="torn"))
        if q in CAM and sh["cam"] != "screen":
            sh = dict(sh, cam=CAM[q])
        if q == "3.1c":                                      # the floor's DON would be cut by the frame's edge
            sh = dict(sh, room=dict(sh["room"], mark=False))
        if sid in ("6.1", "6.1b"):
            fx, fy, z = sh["cam"]; fg0 = sh["fg"]

            def fg(k):
                k.c.save(); k.c.translate(RIGHT_61, -UP_61)
                try:
                    return {n: (v[0] + RIGHT_61, v[1] - UP_61, v[2]) for n, v in fg0(k).items()}
                finally:
                    k.c.restore()
            sh = dict(sh, cam=(fx, fy + UP_61 / z, z), fg=fg)
        if sid == "4.2":
            d0 = sh["draw"]

            def draw(k):
                ph0 = ps.rp.phone_screen

                def full(k_, *a, **kw):                       # 4.1's post, close: the phone's black edge, Don's name, the photo, #TeamDon
                    import of_ui as ui
                    c = k_.c; m = c.get_matrix(); up = ps.INS_UP.get("4.2", 0)

                    def rr(x, y, w, h, r):
                        c.new_path(); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.arc(x + w - r, y + r, r, 1.5 * math.pi, 2 * math.pi)
                        c.arc(x + w - r, y + h - r, r, 0, 0.5 * math.pi); c.arc(x + r, y + h - r, r, 0.5 * math.pi, math.pi); c.close_path()
                    c.set_matrix(M0[0]); c.translate(0, up); c.set_source_rgb(0.20, 0.04, 0.07); c.paint()
                    rr(6, 34, 528, 880, 46); c.set_source_rgb(0.05, 0.05, 0.07); c.fill(); rr(24, 52, 492, 844, 30); c.set_source_rgb(1, 1, 1); c.fill()
                    c.save(); c.translate(24, 50); c.scale(4.92, 4.92); ui.status(c); ui.avatar(c, 9, 16.6, 5.0, (0.16, 0.20, 0.42), "D")
                    ui.txt(c, "Don", 17, 19.9, 9.6, ui.TXT, True); c.restore()
                    c.save(); c.rectangle(*PHOTO_42); c.clip(); c.set_matrix(m); ph0(k_, *a, **kw); c.restore()
                    c.save(); c.set_matrix(M0[0]); c.translate(24, up); c.scale(4.92, 4.92)
                    ui.txt(c, "#TeamDon", 4, 172.5, 14.0, ui.TXT, True, 0.0, font="Lilita One")
                    c.restore(); c.set_matrix(m)
                M0 = [k.c.get_matrix()]; ps.rp.phone_screen = full
                pr0 = pc.protect                              # the story spot is the heel and the fingertip, not his whole hand
                pc.protect = lambda c, n, x0, y0, x1, y1: pr0(c, n, x0, y0, x0 + 120, y0 + 118)
                z_, a_, b_ = CLOSE_42; k.c.save(); k.c.translate(*a_); k.c.scale(z_, z_); k.c.translate(-b_[0], -b_[1])
                try:
                    return d0(k)
                finally:
                    k.c.restore(); ps.rp.phone_screen = ph0; pc.protect = pr0
            sh = dict(sh, draw=draw)
        if sid in NO_MARK and isinstance(sh.get("room"), dict):
            sh = dict(sh, room=dict(sh["room"], mark=False))
        if q == "5.3c":
            def near_robot(k):
                x, y, z_ = ROB_53C; c = k.c; c.save(); c.translate(x, y); c.scale(z_, z_)
                try:
                    h = ps.robot(k, (0, 0), arms=((-14, 0), (14, 0)), look=(0, -1))[1]
                finally:
                    c.restore()
                return {"robot": (x + h[0] * z_, y + h[1] * z_, h[2] * z_)}
            sh = dict(sh, fg=near_robot)
        rq = {"5.3b": "5.3b", "1.4": "1.4a"}.get(q, q)
        if sid == "1.4" and not (0.5 <= t and sh["cam"][2] > 2.55 and sh["cam"][0] < 210) or sid == "5.4" and t < pf.WIDE_54:
            rq = "1.4t" if sid == "1.4" and sh["cam"][0] > 360 and sh["cam"][2] > 2.4 else None
        if sid == "2.10" and sh["cam"][2] > 3:
            rq = "2.10c"
        if rq in RE and sid != "3.2":
            rx, ry, rz = RE[rq]
            if sid == "2.1":                                 # close on Don's tape under their three faces, out as they jump apart
                u = pf.ease((t - 0.34) / 0.22); rx, ry, rz = (a + (b - a) * u for a, b in zip((234, 456, 1.42), RE["2.1"]))
            if sh["cam"] != "screen":
                a_, b_, z0 = sh["cam"]; sh = dict(sh, cam=(a_ + (rx - 270) / z0, b_ + (ry - 480) / z0, z0 * rz))
            else:
                d2 = sh["draw"]

                def near(k):
                    k.c.save(); k.c.translate(270, 480); k.c.scale(rz, rz); k.c.translate(-rx, -ry)
                    try:
                        return d2(k)
                    finally:
                        k.c.restore()
                sh = dict(sh, draw=near)
        if sid == "3.2" and t >= 0.07:
            d1 = sh["draw"]; s_, a, b = PAN_32; u = pf.ease((t - a) / (b - a))

            def pan(k):
                c = k.c; c.set_source_rgb(0.08, 0.08, 0.09); c.paint(); c.save()
                c.translate(-18 * s_ - (504 * s_ - 540) * u, 420 - 482 * s_); c.scale(s_, s_)
                try:
                    return d1(k)
                finally:
                    c.restore()
            sh = dict(sh, draw=pan)
        return sh
    pf.shot_at = shot_at; pf.CAMS.clear()
    o5 = pf.SCENES[5]; o5.remove("5.5b"); o5.insert(o5.index("5.6") + 1, "5.5b")
    sof0 = ps.sofia

    def sofia(k, where, pose="stand", *a, **kw):              # 5.6: the invitation still in her hand (5.5's own hold)
        if PG.SID[0] != "5.6":
            return sof0(k, where, pose, *a, **kw)
        PG.SID[0] = "5.5"
        try:
            o, h = sof0(k, where, "chest", *a, **kw); ps.sp.cv_coo(k, o["hands"][0][0] + 4, o["hands"][0][1] + 10, 0.75)
        finally:
            PG.SID[0] = "5.6"
        return o, h
    ps.sofia = sofia
    import ps_holds; ps.fg_56 = ps_holds.fg_56               # Pam holds the blind in front of her
    import ps_hands_all; ps_hands_all.install()
    import ps_story; ps_story.install()
    import ps_life; ps_life.install()
    import ps_don_faces; ps_don_faces.install()
    import ps_cut10; ps_cut10.install()
    import ps_talk10; ps_talk10.install()
    import ps_sofia_faces; ps_sofia_faces.install()
    P_ = ps.sp.sbc.POSES; ch = P_["chest"]
    LOW["base"] = ch
