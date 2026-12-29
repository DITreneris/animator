"""PICK A SIDE v10: the cut (Tomas 28 Dec 13:57 "tinka" on the stills and on Don's faces). The approved stills of ps_end10, moving, in the film's
own timeline. install() last, after ps_don_faces; CUT is the whole film's order. ps_mix10.py is its sound."""
import math, os
import cairo
CUT = {1: ["1.1", "1.2a", "1.3", "1.4"],
       2: ["2.1T", "2.1b", "2.1c", "2.2", "2.3", "2.5N", "2.6", "2.7", "2.8K", "2.9", "2.9L", "2.9K", "2.9b", "2.10", "2.10R"],
       3: ["3.1R", "3.2P", "3.3", "3.4", "3.5L", "3.6"],
       4: ["4.1", "4.2D", "4.3", "4.4D", "4.4E", "5.2"],      # v17: he writes her name at Father's table (still the club), only then the guard is at our door with it
       5: ["5.1", "5.3G", "5.3c", "5.4C", "5.5S", "5.6", "5.7A"],
       6: ["6.1E", "6.2u"]}
LEN = {"1.3": 2.75, "2.1T": 1.90, "2.2": 2.20, "2.3": 1.65, "2.5N": 2.75, "2.6": 2.0, "2.7": .90, "2.8K": 1.0, "2.9": 2.35, "2.9L": .55, "2.9K": .80, "2.9b": 1.25, "2.10": .87, "2.10R": 1.35,
       "3.1R": 2.75, "3.2P": 1.40, "3.3": 2.40, "3.5L": 2.0, "3.6": 1.10, "4.1": .60, "4.2D": 1.20, "4.3": 2.65, "4.4D": 1.65, "4.4E": 1.25, "5.1": 1.10, "5.2": 1.30,
       "5.3G": 3.45, "5.3c": 1.10, "5.4C": 3.30, "5.5S": 1.55, "5.6": .73, "5.7A": 1.35, "6.1E": 6.80, "6.2u": .9334}
WARP = {"4.2D": 1.70 / 1.20, "4.4D": 1.0 / .80, "4.4E": 1.35 / 1.15, "5.2": 1.6 / 1.3, "5.1": 1.4 / 1.0, "5.5S": 1.25, "2.1T": 2.2 / 1.9}      # v12: the same moves, quicker
T22_12 = dict(see=.30, want=.60, push=.90, turn=(.96, 1.26), me=1.32, eye=1.72, fall=1.86, end=2.20)
ALIAS = {"5.3c": ("5.3", 1.25), "6.2u": ("6.2", .4667), "2.9L": ("2.9b", -20.0)}       # the hand-over alone; the blind's way up alone, into 1.1's first drawing
RELINE = {}      # v20: "Her too." is said over Pam in the post again (the stills of 13:37), no second shot of Father
LINES = {"2.5N": ('DON: "General Pam? Your step!"', [("v16_step", .15)]), "2.10": ('DON: "And you?"', [("2.10a", .15)]), "2.10R": ('ROBOT: "Both."', [("2.10b", .62)]),
         "3.1R": ('ROBOT: "Smile. Recording." · MOM: "Chin up, Donnie."', [("3.1a", .12), ("3.1b", 1.42)]), "4.4D": ('FATHER: "Her too."', [("v10_her", .38)]),
         "5.3G": ('ROBOT: "Access denied." · ROBOT: "Welcome."', [("v10_denied", .30), ("5.3", 2.62)]), "5.4C": ('ROBOT: "Border breach. One CEO."', [("v10_ceo", 1.30)]), "6.1E": ('DON: "Everyone\'s with me."', [("6.1", .30)]),
         "1.3": (None, [("v10_who", .95)]), "4.3": (None, [("4.3a", .15), ("4.3b", 1.25)]), "5.6": (None, []), "2.9": (None, [("2.9", .62)]), "2.9b": (None, [("2.9b", .10)])}
BOX = {("2.5N", "General Pam? Your step!"): (14, 268, 150, 346, "up"), ("2.10R", "Both."): (330, 512, 430, 558), ("3.1R", "Smile. Recording."): (330, 640, 520, 712), ("3.1R", "Chin up, Donnie."): (230, 250, 372, 326),
       ("5.3G", "Access denied."): (318, 270, 480, 342, "up"), ("5.3G", "Welcome."): (196, 622, 352, 668), ("5.4C", "Border breach. One CEO."): (296, 110, 500, 214, "up"), ("6.1E", "Everyone's with me."): (10, 330, 150, 408, "up")}
MOVES = {   # ps_life.K for the new shots: one move each, never two on one drawing
    "2.1T": {"mom": [(.55, 0, 1), (.7, 0, .985), (.9, 1.2, 1.01), (1.1, 1.0, 1)]},
    "2.5N": {"don": [(.05, 0, .98), (.25, 1.4, 1.015), (.5, 1.1, 1), (1.0, 1.1, .988), (1.2, 2.0, 1.01), (1.8, 1.8, 1), (1.92, .6, .985), (2.1, 0, 1), (2.35, 0, 1), (2.55, -.8, .985)], "pam": [(1.15, 0, 1), (1.4, 1.4, 1.006), (1.9, 1.2, 1), (2.3, .8, .996), (2.6, 1.2, 1.003)]},
    "2.10R": {"mom": [(.3, 0, 1), (.45, 0, .985), (.65, -1.0, 1.01), (.9, -.8, 1)], "don": [(.7, 0, 1), (.82, 0, .985), (1.0, -1.4, 1.01), (1.2, -1.1, 1)]},
    "3.1R": {"mom": [(1.3, 0, 1), (1.42, 0, .985), (1.62, -1.8, 1.012), (1.9, -1.5, 1), (2.15, -1.5, .99), (2.35, -.6, 1.004)], "don": [(.9, 0, 1), (1.05, 1.2, 1.006), (1.4, .9, 1), (2.0, .9, .994), (2.2, 1.8, 1.004)]},
    "3.2P": {"don": [(0, 5.5, .95), (.10, 6.0, .935), (.28, -2.4, 1.05), (.45, -1.3, 1)], "mom": [(0, -2.2, .985), (.22, -2.6, .97), (.42, 2.6, 1.025), (.6, .8, 1.006)], "sofia": [(0, -4.5, .985), (.36, -5.0, .965), (.56, 2.4, 1.03), (.74, 1.4, 1.006)], "pam": [(0, 4.5, .98), (.16, 5.0, .96), (.34, -3.6, 1.035), (.5, -1.0, 1.006)]},      # v25: they pull themselves up for the picture, one after another (gate M4: nobody moved); the pose at the flash is the old one
    "5.4C": {"don": [(.12, 0, 1), (.25, -1.2, 1), (.4, -1.0, 1), (.55, 0, 1), (2.95, 0, .97), (3.12, -1.6, 1.01), (3.3, -1.3, 1)], "robot": [(1.45, 0, 1), (1.6, -1.4, .99), (2.0, -1.0, 1.006), (2.5, -1.6, 1)]},
    "6.1E": {"don": [(.15, 0, .985), (.35, -1.2, 1.012), (.7, -.9, 1), (1.2, -.9, .988), (1.45, 1.0, 1.006), (1.8, .8, 1), (2.6, .8, .97), (2.75, 0, 1.015), (3.0, 0, 1), (3.7, 0, .98), (3.9, 1.6, 1.012), (4.2, 1.3, 1), (4.8, 1.3, 1), (5.4, .6, .985), (5.6, 0, .965)],
             "pam": [(.9, 0, 1), (1.1, 1.2, 1.004), (1.6, .9, 1), (3.0, .9, .992), (3.3, -.6, 1.004), (4.4, -.4, 1), (4.7, .8, 1.004), (5.4, .6, 1)], "sofia": [(.6, 0, 1), (.8, -1.2, 1.006), (1.2, -.9, 1), (2.9, -.9, .99), (3.1, .6, 1.004), (5.0, .4, 1), (5.2, 1.2, 1.004)],
             "mom": [(1.2, 0, 1), (1.4, 0, .988), (1.65, -.9, 1.006), (2.0, -.7, 1), (4.0, -.7, .99), (4.3, .5, 1.004), (5.8, .3, 1), (6.0, -.6, .99)]}}
CLICK = {"2.8K": (.55,), "2.9K": (.42,), "5.5S": (.34, .82)}  # her heels down: the picture and the sound from one place
UP_54, UP_61E = 55, 52
HER_AT = (44, 572)
K_13 = [(.70, 0, 1), (.84, 0, .97), (1.02, -4.2, 1.045), (1.30, -3.4, 1.02), (1.50, -3.4, .98), (1.70, 4.4, 1.05), (2.05, 3.6, 1.025), (2.25, 3.4, 1.0), (2.42, 0, .99), (2.55, 0, 1)]     # 1.3: he leans to one side, then to the other: which of you?
WALK_51 = .42
CLOSE_61 = (5.45, 6.50)
BOOTH = {0: (1.32, -277, -210), 1: (1.75, -50, -466)}       # v22: nearer the table: only a strip of it (was 1.25 and 1.40)
HIT_12, SQ_12, SHAKE_12 = .25, ((0, .86), (1, .86), (2, 1.05), (3, .985)), (15, -9, 5, -2)      # 1.2a: the blind lands: he is pressed down, held 2 drawings, springs back; the camera drops with it
ARMS_29 = [((-172, 0), (172, 0)), ((-78, -14), (78, 14))]
REACH_CAN, CAN_S, CAN_TILT, GRIP_CAN, IN_CAN = (70, 50), 1.05, .25, .95, (-4, 2, 18, -104)
DON_44 = (92, 430, 3.1)
THUMBS = (-34, 122, 8, 0)                                      # his thumb up: one, at his chest, the other arm down: library D, cell 12
SLIDE_51 = (.55, .80)                                       # the glass slides
FLASH_P, TAP_A, HEART_L = 0.80, 0.67, 0.55
SCROLL_L = 56                                              # v25, 3.5L: the feed pushed up once and let go: still one heart
LEAN_43 = [(1.22, 0, 1), (1.36, -.08, 1), (1.64, 1, 1), (2.05, .85, 1), (2.36, 1.0, 1), (2.65, .5, 1)]     # v25, 4.3: he leans in over the table to say it: nearer, lower
E = dict(turn=1.95, drop=(2.45, 2.80), back=(3.05, 3.50), claw=(3.60, 3.80), give=(3.90, 4.12), dip=(4.45, 4.62), reel=(4.66, 5.10), away=(5.55, 6.02))      # v12: hope, his hand out, the line instead
PIC = [None]
FLOOR_13 = (.722, .635, .502)
TAP_13, TAPS_13, DIM = [0.0], (.20, .42, 2.34, 2.54), .19


def ease(u):
    u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)


def r_(t, a, b):
    return ease((t - a) / (b - a))


def mix(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def key(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if t <= b:
            return mix(p, q, ease((t - a) / (b - a)))
    return keys[-1][1]


def long_tape(k, pss, F, lo, hi):
    """the tape from dy = lo to hi, on past the world's edge (ps_scenes._floor_on's own lines)"""
    c = k.c; c.save(); c.rectangle(-500, F + lo - (5 if lo <= 0 else 0), 2500, hi - lo + 5); c.clip(); at = lambda y: (pss.LINE_X + 34 * (y - F) / 160, 8.5 + 11.5 * (y - F) / 160); (a, p), (b, q) = at(F), at(1600)
    c.new_path(); c.move_to(a - p, F); c.line_to(a + p, F); c.line_to(b + q, 1600); c.line_to(b - q, 1600); c.close_path(); c.set_source_rgb(*pss.TAPE); c.fill_preserve(); c.set_source_rgb(.30, .22, .02); c.set_line_width(2.4); c.stroke()
    c.set_source_rgba(1, 1, 1, .35); c.set_line_width(1.5); c.move_to(a - 1, F + 4); c.line_to(b - 40, 1598); c.stroke(); c.restore()


def guard_phone(PG, team_photo):
    """gem_hands/guard_phone_cu.png has the old photo painted on its screen: ours over it, through the same corners -> guard_phone_v10.png"""
    import cv2, numpy as np, of_ui, ps_ui
    src, out = (os.path.join(PG.OUT, n) for n in ("guard_phone_cu.png", "guard_phone_v10.png")); a = cv2.imread(src, -1).astype(np.float32); H, W = a.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([(0, 0), (1040, 0), (1040, 2160), (0, 2160)]), np.float32(PG.QUAD)); keep = ps_ui._PHOTO[0]; r = []
    for col in (None, 0, 1):
        if col is None:
            ph = team_photo()
        else:
            ph = cairo.ImageSurface(cairo.FORMAT_RGB24, 184, 184); q = cairo.Context(ph); q.set_source_rgb(col, col, col); q.paint()
        ps_ui._PHOTO[0] = ph; s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1040, 2160); c = cairo.Context(s); c.scale(10, 10); of_ui.full(c, 0, 0, 104, 216, ps_ui.post); s.flush(); r.append(cv2.warpPerspective(np.ndarray((2160, 1040, 4), np.uint8, s.get_data())[..., :3].copy(), M, (W, H), flags=cv2.INTER_AREA).astype(np.float32))
    ps_ui._PHOTO[0] = keep; m = np.clip((r[2] - r[1]).mean(2) / 255, 0, 1)[..., None]; a[..., :3] = a[..., :3] * (1 - m) + r[0] * m; cv2.imwrite(out, a.round().astype(np.uint8))


def install():
    import kit, ps_scenes as ps, ps_film as pf, ps_gem_hands as PG, ps_life, ps_end10 as E10, ps_cast_canon as CC, don_ps as dp, don_v4 as dv, robot_ps as rp, ps_ui, dh_cast as dc, ps_don_canon as DC
    pss = ps.pss; F = ps.F; X = ps.tape_x; ss = ps.sp.ss; fn = E10.shots()["fn"]; words, sof, phone, accept, strip, R5 = (fn[n] for n in ("words", "sof", "phone", "accept", "strip", "R5"))
    ph0, ac0 = phone, accept; phone = lambda *a, **kw: ph0(*a, **kw)["draw"]; accept = lambda *a, **kw: ac0(*a, **kw)["draw"]
    dp.LEG_SHOE[0] = dv.SHOE; pf.A_43, pf.B_43 = .72, 1.15; torn = dict(blind="torn", tape=True, spun=True, mark=False); ps_life.K["2.5"] = MOVES["2.5N"]
    ps_life.K.update(MOVES); ps_life.BOX.update(BOX); ps_life.STILL.update({"2.8K", "2.9K", "3.5L", "4.2D", "4.4D", "4.4E", "5.7A"}); ps_life.BOX.pop(("2.10", "Both."), None)

    def shot(sid, cam, room, cast, fg=None):
        return dict(ps.S(sid, cam, room, cast), own_cam=True, **({"fg": fg} if fg else {}))

    # 2.1T: the tape runs out by itself between them: Mom does not move, Pam hops, Sofia is already planning
    def tape(t):
        t *= WARP["2.1T"]
        end = -4 + 300 * r_(t, .12, 1.75); hop = max(0.0, min(1.0, (t - .72) / .30)); q = ease(hop)

        def cast(k):
            c = k.c; long_tape(k, pss, F, 0, max(0, end)); h = {}; _, h["mom"] = ps.mom(k, (X(14), F + 14), "folded", "stern", (0, 1))
            x0, y0 = X(56) + 20 + 42 * q, F + 56 - 22 * math.sin(math.pi * hop); c.save(); c.translate(x0, y0); c.rotate(.10 * math.sin(math.pi * hop)); c.translate(-x0, -y0)
            pam_ = lambda: h.__setitem__("pam", ps.pam(k, (x0, y0), "cup_mid", "doubt" if t > .55 else "neutral", (-1, .8))[1]); c.restore()

            def pam():
                c.save(); c.translate(x0, y0); c.rotate(.10 * math.sin(math.pi * hop)); c.translate(-x0, -y0); pam_(); c.restore()

            def roll():
                r = .46 + .0015 * end; c.save(); c.translate(X(end) + 2, F + end - 6); c.scale(r, r); c.rotate(-end * .09)
                for col, lw in ((kit.INK, 30), (pss.TAPE, 25)):
                    c.set_source_rgb(*col); c.set_line_width(lw); c.new_path(); c.arc(0, 0, 26, 0, 7); c.stroke()
                c.set_source_rgb(.80, .62, .10); c.set_line_width(2); c.new_path(); c.arc(0, 0, 21, .6, 5.2); c.stroke(); c.restore()
            for f in ((roll, pam) if end < 58 else (pam, roll) if end < 96 else (pam,)):
                f()
            late = end > 110; _, h["sofia"] = sof(k, (X(96) - 74, F + 96), "stand", "smile" if late else "eyebrow", (1, 1), lean=2.0 * r_(t, 1.15, 1.35))
            if end >= 96:
                roll()
            return h
        return shot("2.1T", (X(60) - 4, F - 46, 2.45), dict(blind="torn", tape=False, spun=False, mark=False), cast)

    # 2.5N: he salutes; she drinks; nothing comes
    def general(t):
        def cast(k):
            h = {}; keep = PG.SID[0]; up = t < 1.92; PG.SID[0] = "2.5" if up else keep
            _, h["don"] = ps.don(k, (X(120) - 176, F + 118), "salute" if up else "stand", "grin", (1, 0)); PG.SID[0] = keep; CC.SIP[0] = .88 * r_(t, 1.20, 1.55)
            try:
                _, h["pam"] = ps.pam(k, (X(110) - 62, F + 106), "cup_mid", "quiet", (-1, 0) if .5 < t < 2.3 else (1, 0))
            finally:
                CC.SIP[0] = 0.0
            return h
        return shot("2.5N", (X(110) - 118, F - 58, 2.15), torn, cast)

    # the heel: close on the floor
    def heel(sid, t):
        if sid == "2.8K":
            u = r_(t, .30, .55); legs = ((0, 0), (20 * u, 9 * math.sin(math.pi * max(0, min(1, (t - .30) / .25))))); dx = -40 + 6 * u; z = 6.55 + .45 * t
        else:
            u = r_(t, .12, .42); legs = ((0, 0), (20 + 4 * u, 5 * math.sin(math.pi * max(0, min(1, (t - .12) / .30))))); dx = -34 + 29 * u; z = 6.8

        def cast(k):
            sof(k, (X(90) + dx, F + 90), legs=legs); c = k.c; t0 = CLICK[sid][0]
            if t0 <= t < t0 + .2:                            # the click: three short strokes at the heel
                x, y = X(90) + dx + legs[1][0] - 1, F + 91.5; c.set_source_rgb(*kit.INK); c.set_line_width(.9); c.set_line_cap(1); g = 1 + 5 * (t - t0)
                for a in (.45, 1.2, 1.95):
                    c.move_to(x + 5 * g * math.cos(a), y + 5 * g * math.sin(a)); c.line_to(x + 9 * g * math.cos(a), y + 9 * g * math.sin(a)); c.stroke()
                c.set_line_cap(0)
            return {}
        return shot(sid, (X(90) - 14 + (7 * r_(t, .12, .42) if sid == "2.9K" else 0), F + 72, z), R5, cast)

    # 2.10R: it rolls onto the line and stops in the middle; 3.1R: the stick goes up, the other claw lifts his chin
    def on_line(t):
        def cast(k):
            h = {}; words(k, don=(-34, 152, .62), dad=(38, 152, .62)); _, h["mom"] = ps.mom(k, (X(15) + 131, F + 15), "folded", "unimpressed", (-1, 0)); u = r_(t, 0, .42); rk = 4 * math.exp(-9 * max(0, t - .42)) * math.cos(22 * (t - .42)) if t > .42 else 0
            _, h["don"] = ps.don(k, (X(110) - 98, F + 110), "stand", "confused", (1, 0)); _, h["robot"] = ps.robot(k, (X(110) + 86 * (1 - u) + rk * .4, F + 112), arms=((-8 - rk, 0), (8 - rk, 0)), tilt=.10 * math.sin(math.pi * min(1, t / .42)) - .012 * rk, look=(-1, 0) if t < .55 else (0, 0)); return h
        return shot("2.10R", (X(110), F - 74, 1.75), R5, cast)

    def selfie(t):
        up, ch = r_(t, .05, .28), r_(t, .32, .55)

        def cast(k):
            h = {}; words(k, don=(-34, 152, .62), dad=(38, 152, .62)); _, h["mom"] = ps.mom(k, (X(15) + 131, F + 15), "folded", "unimpressed", (-1, 0)); dx = X(110) - 98
            _, h["don"] = ps.don(k, (dx + 24 * ch, F + 110 - 6 * ch), "stand", "grin", (.3 * ch, -1 * ch), chin=ch); kw = dict(selfie=.9 * r_(t, .10, .34), tele=.03) if up > .4 else {}
            _, h["robot"] = ps.robot(k, (X(110), F + 112), arms=(mix((-8, 0), (-112, -58), ch), mix((8, 0), (176, 0), up)), **kw); return h
        return shot("3.1R", (X(110), F - 74, 1.75), R5, cast)

    # 3.2P: the phone's camera, live; the flash; the picture holds
    def ui(k, t):
        c = k.c; live = t < FLASH_P
        if live:
            c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.set_line_cap(1)
            for x, y, a, b in ((26, 110, 1, 1), (514, 110, -1, 1), (26, 806, 1, -1), (514, 806, -1, -1)):
                c.move_to(x, y + 46 * b); c.line_to(x, y); c.line_to(x + 46 * a, y); c.stroke()
            c.arc(270, 872, 40, 0, 7); c.stroke(); c.arc(270, 872, 30 - 7 * r_(t, FLASH_P - .2, FLASH_P - .05), 0, 7); c.fill()
            if int(t * 2.5) % 2 == 0:
                c.set_source_rgb(.9, .1, .12); c.arc(52, 142, 10, 0, 7); c.fill()
            c.select_font_face("Inter", 0, 1); c.set_font_size(26); c.set_source_rgb(1, 1, 1); c.move_to(70, 151); c.show_text("REC")
        a = 1 - (t - FLASH_P) / .28
        if not live and a > 0:
            c.set_source_rgba(1, 1, 1, min(1, a * 1.15)); c.paint()
        return {}

    def pcast(k):
        h = {}; f = F; _, h["mom"] = ps.mom(k, (X(12) + 10, f + 12), "folded", "stern", (-.6, 0)); _, h["pam"] = ps.pam(k, (X(30) - 66, f + 34), "cup_mid", "neutral", (.9, .1)); _, h["sofia"] = sof(k, (X(40) + 88, f + 46), "stand", "eyebrow", (1, 0), None, False)
        _, h["don"] = ps.don(k, (X(60) - 160, f + 56), "thumbs", "grin", (0, -.2), chin=1); return h
    PCAM = (X(60) - 40, F - 74, 1.6)

    def photo(t):
        if t < FLASH_P:
            return shot("3.2P", PCAM, torn, pcast, fg=lambda k: ui(k, t))

        def draw(k):                                          # the picture taken: it sits back on the screen, a white border round it
            c = k.c; u = r_(t, FLASH_P + .05, FLASH_P + .35); z = 1 - .10 * u - .015 * r_(t, FLASH_P + .35, LEN["3.2P"]); c.set_source_rgb(.10, .10, .12); c.paint(); c.save(); c.translate(270, 470); c.rotate(-.025 * u); c.scale(z, z); c.translate(-270, -480)
            c.set_source_rgb(1, 1, 1); c.rectangle(-12 * u, -12 * u, 540 + 24 * u, 960 + 24 * u); c.fill(); c.set_source_surface(pic(), 0, 0); c.paint(); c.restore(); ui(k, t); return {}
        return ps.S("3.2P", "screen", draw=draw)

    def pic():
        if PIC[0] is None:
            sid, t, last, ns, ro, cur = PG.SID[0], PG.T[0], dict(ps.LAST[0]), ps.NO_SHIFT[0], ps.ROOM_OWN[0], ps.CUR_SHOT[0]; hi = ps.HIRES[0]; PG.use("3.2P", .80); ps.HIRES[0] = max(2, hi); ps.NO_SHIFT[0] = ps.ROOM_OWN[0] = True
            try:
                PIC[0] = E10.PIC[0] = ps.render(shot("3.2P", PCAM, torn, pcast))[0]
            finally:
                PG.use(sid, t); ps.LAST[0] = last; ps.NO_SHIFT[0], ps.ROOM_OWN[0], ps.CUR_SHOT[0], ps.HIRES[0] = ns, ro, cur, hi
        return PIC[0]

    def team_photo(w=184, h=184):                              # one picture in every phone: the one we saw taken
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w * 6, h * 6); s.set_device_scale(6, 6); c = cairo.Context(s); c.scale(w / 540, h / 540); c.set_source_surface(pic(), 0, -205); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); return s
    rp.team_photo = team_photo; ps_ui._PHOTO[0] = None; done = [False]; old41 = pf.SHOT_FN["4.1"]

    def club(t):                                              # 4.1: the same picture on the guard's phone
        if not done[0]:
            guard_phone(PG, team_photo); PG.GUARD_PHONE[0] = "guard_phone_v10.png"; done[0] = True
        return old41(t)
    pf.SHOT_FN["4.1"] = club

    # 3.5L: posted; one heart; his own
    def liked(t):
        """one heart, his own: straight in on that one line, and it stays (v12: nobody read it)"""
        pic(); up = r_(t, 0, .22); hb = 0.0 if t < HEART_L else 1 + .45 * math.exp(-9 * (t - HEART_L)) * math.cos(16 * (t - HEART_L)); on = t >= HEART_L + .13; d = phone(270, 470, .92 + .04 * r_(t, .2, .8), None, on, heart=hb, bg=(.20, .20, .24), up=SCROLL_L * (r_(t, 1.12, 1.36) - r_(t, 1.44, 1.70)) if 1.12 < t < 1.69 else 0.0); u = r_(t, .72, 1.0)

        def draw(k):
            c = k.c; c.set_source_rgb(.20, .20, .24); c.paint(); c.save(); z = 1 + .27 * u + .02 * r_(t, 1.0, 2.0); c.translate(270 - 6 * u, 470 + 130 * u); c.scale(z, z); c.translate(-(270 - 50 * u), -(470 + 370 * u)); c.translate(0, 960 * (1 - up)); d(k); c.restore(); return {}
        return ps.S("3.5L", "screen", draw=draw)

    # Dad's phone: in on Sofia, Don out of his own post; Pam too; past Don, away
    def dad(sid, t):
        t0 = t; t *= WARP[sid]; t += 1.35 if sid == "4.4E" else 0; pic(); rest = (430, 1010)
        if sid == "4.2D":
            v = key([(0, (270, 470, .92)), (.50, (272, 470, .94)), (1.05, (395, 470, 1.75)), (1.7, (398, 470, 1.82))], t); f = key([(.10, rest), (.42, (330, 600)), (.55, (300, 560)), (1.05, (330, 560)), (1.7, (330, 560))], t); up = 0
        else:
            v = key([(0, (398, 470, 1.82)), (.12, (398, 470, 1.82)), (.50, (196, 455, 2.3)), (2.06, (194, 455, 2.42)), (3, (194, 455, 2.42))], t); f = key([(0, (380, 560)), (.12, (330, 560)), (.50, (400, 560)), (.75, (330, 560)), (1.35, (300, 580)), (3, (300, 580))], t); up = 0
            if sid == "4.4E":                                 # v17: past Pam to his son's hopeful face; it is there for half a second; one flick and he is gone
                q = t0; v = key([(0, (194, 455, 2.42)), (.30, DON_44), (.36, DON_44), (.97, tuple(DON_44[:2]) + (3.42,)), (2, tuple(DON_44[:2]) + (3.42,))], q); f = key([(0, (300, 580)), (.30, (400, 760)), (.95, (400, 760)), (1.12, (380, 420)), (2, (400, 440))], q); up = 1000 * r_(q, .97, 1.16)
        d_ = phone(*v, f, False, up=min(up, 846))
        if sid == "4.4D" and t0 >= .38:                       # v20: his voice from beside the phone: the tail runs out at the left edge
            def d_(k, d0=d_):
                h = d0(k); import speech; kk = speech.Ctx(k.c, 0); _r, size, font, _w, _h = speech._metrics(kk, "Her too.", False); c = k.c; c.select_font_face(font, 0, speech._weight(font)); c.set_font_size(size); w = c.text_extents("Her too.").x_advance
                x0, y0 = HER_AT; speech._paint(kk, (x0, y0, x0 + w + 28, y0 + size * 1.15 + 18), (-16, y0 + 30), ["Her too."], size, font, False); return h
        return ps.S(sid, "screen", draw=d_)

    # 5.1 (v17): he stands there with it, the other arm at his side (guard library D, cell 1); the glass slides open for him. No knock: that arm read as a bag
    def door(t):
        import ps_film_end as fe
        e = fe.e; o_ = .85 * r_(t, *SLIDE_51)

        def cast(k):
            o = e.through_glass(k, lambda: e.guard_at(k, e.sto.DOOR[0] + e.sto.DOOR[2] / 2 - 4), o_); return {"guard": (o["head"][0], o["head"][1], 40 * e.GS)}
        w = min(1.0, t / WALK_51); w = 1 - (1 - w) ** 1.6; CC.XF51[0] = None if w >= 1 else (e.sto.DOOR[0] + e.sto.DOOR[2] / 2 - 4, F - 5, .86 + .14 * w, -30 * (1 - w) - 7 * abs(math.sin(2 * math.pi * w)), 1.6 * math.sin(2 * math.pi * w), 15 * (1 - w))      # v19: he comes up to the glass, two steps
        pss.DOOR_OPEN[0] = o_; return shot("5.1", (158, F - 150, 1.4), dict(blind="torn", tape=True, spun=True), cast)

    def oil(c):                                               # the brass oiler of robot_ps, facing right, its handle a tall loop: (0, 0) is the middle of the handle's bar; returns the spout's tip
        BR, BD, IN = (.86, .62, .20), (.62, .42, .12), kit.INK; c.save(); c.translate(48, 19); c.set_line_join(1); c.set_line_cap(1)
        c.new_path(); c.move_to(-18, -37); c.curve_to(-34, -46, -48, -44, -48, -32); c.line_to(-48, -8); c.curve_to(-48, 3, -36, 4, -20, -3)
        for col, lw in ((IN, 9.5), (BD, 5.4)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.stroke_preserve()
        c.new_path(); c.move_to(4, -40); c.curve_to(14, -68, 38, -72, 52, -52)
        for col, lw in ((IN, 7), (BR, 3.4)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.stroke_preserve()
        c.new_path(); c.move_to(-22, 2); c.line_to(22, 2); c.line_to(22, -24); c.curve_to(19, -42, -19, -42, -22, -24); c.close_path(); c.set_source_rgb(*BR); c.fill_preserve(); c.set_source_rgb(*IN); c.set_line_width(2.4); c.stroke()
        c.rectangle(-18, -25, 36, 20); c.set_source_rgb(.97, .95, .88); c.fill_preserve(); c.set_source_rgb(*IN); c.set_line_width(1.6); c.stroke(); c.select_font_face("Lilita One"); c.set_font_size(16); c.move_to(-c.text_extents("OIL").x_advance / 2, -9.5); c.show_text("OIL"); c.restore(); return 100, -33

    # 5.3G: not let in; the oil; let in
    def gate(t):
        a, b = 1.50, 1.90; u = r_(t, a, b); fall = max(0.0, min(1.0, (t - 2.20) / .20)); n = 2 if t > a + .08 else 1; down = (-4, 2, 4, -2); reach = (-4, 2) + REACH_CAN; take_ = t > 2.48; tip = [None]

        def cast(k):
            c = k.c; h = {}; gx, gf, gs = 118, F + 40, ps.GUARD_S; cs = 1.4 * (.25 + .75 * r_(t, 1.48, 1.66)); pose = mix(mix(down, IN_CAN, r_(t, 1.24, 1.42)), reach, u)      # into his jacket, behind the card; out with an oil can
            if n == 2:                                        # v19: guard library D, cell 15: the forearm out level, the fist upright round the can's own handle; the can goes with the fist
                PG.CAN_FIST[0] = True; c.push_group(); dc.guard(k, gx, gf, gs, pose=pose); c.pop_group(); m, x_, y_, w_, d_, _s = PG.G[1]
                L = math.hypot(*d_); d_ = (d_[0] / L, d_[1] / L); an = math.atan2(d_[1], d_[0]); c.save(); c.set_matrix(m); X_, Y_ = c.user_to_device(x_ + GRIP_CAN * w_ * d_[0], y_ + GRIP_CAN * w_ * d_[1]); c.restore(); X_, Y_ = c.device_to_user(X_, Y_); an = an * CAN_TILT if an < 0 else min(an, .7)
                c.save(); c.translate(X_, Y_); c.rotate(an); c.scale(CAN_S, CAN_S); tx, ty = oil(c); c.restore(); tip[0] = (X_ + CAN_S * (tx * math.cos(an) - ty * math.sin(an)), Y_ + CAN_S * (tx * math.sin(an) + ty * math.cos(an)))
            else:
                PG.CAN_FIST[0] = False
            if tip[0] and t > 1.88 and t < 2.42:                          # one drop: it swells on the spout, hangs, falls; its eyes go down with it
                q = 1.15 * CAN_S * (.35 + .65 * r_(t, 1.88, 2.10)); x, y = tip[0]; y += 104 * fall ** 1.6; c.save(); c.translate(x, y); c.scale(q, q * (1 + .25 * fall)); c.new_path(); c.move_to(0, 0); c.curve_to(10, 15, 9, 27, 0, 27); c.curve_to(-9, 27, -10, 15, 0, 0); c.close_path(); c.set_source_rgb(.07, .06, .06); c.fill()
                c.set_source_rgba(1, 1, 1, .75); c.arc(3, 18, 2.2, 0, 7); c.fill(); c.restore()
            o = dc.guard(k, gx, gf, gs, pose=pose)
            if t > 1.24:                                      # his elbow, one piece of cloth: the two sleeves left a notch under it
                import dh_cast as dh; co = dh.co; a_ = math.radians(pose[2]); ex, ey = gx + gs * (co.SH[0] + co.LN1 * math.sin(a_)), gf + gs * (co.BT + 26 + co.LN1 * math.cos(a_)); r_e = 21.5 * gs
                f_ = math.radians(pose[2] + pose[3]); c.new_path(); c.arc(ex, ey, r_e, math.pi / 2 - f_ + math.pi / 2 - .1, math.pi / 2 - a_ + math.pi / 2 + .1); c.set_source_rgb(*dh.SUIT); c.arc(ex, ey, r_e, 0, 7); c.fill()
            CC.HOLD_53G[0](k); h["guard"] = (o["head"][0], o["head"][1], 40 * gs); v = r_(t, 2.45, 2.7); wob = 3 * math.sin(9 * t) if .25 < t < 1.45 else 0; j = 5 * abs(math.sin(math.pi * (t - 2.45) / .3)) if 2.45 < t < 3.05 else 0
            _, h["robot"] = ps.robot(k, (330 - 46 * r_(t, 0, .22) + 42 * r_(t, 1.45, 1.85), F + 58 - j), arms=(mix(mix((-84 + wob, -6), (-14, -8), r_(t, 1.58, 1.85)), (-150, -14), v), mix(mix((84 - wob, 6), (14, 8), r_(t, 1.58, 1.85)), (150, 14), v)), look=(-1, -.3) if t < 1.60 else (1.3, -2.2 + 4.2 * fall), visor="heart" if take_ else "barrier" if t < 1.55 else None); return h
        return shot("5.3G", mix((206, F - 96, 1.76), (232, F - 96, 1.66), r_(t, 1.45, 1.9)), dict(blind="torn", tape=False, spun=True, mark=False, silhouette=False), cast)

    # 5.4C: nobody looks: his foot; it is there at once
    def ceo(t):
        kn = r_(t, .62, .88) * (1 - r_(t, 2.75, 2.98)); bal = kn > .25; look = (-1, 0) if t < .28 else (1, 0)

        def cast(k):
            words(k, don=(-34, 158, .62), dad=(38, 158, .62)); dp.LEG[0] = dict(pf.LEG_54, box=42) if kn > 0 else None; kw = dict(knee=kn, lean=-.05 * kn) if kn > 0 else {}
            try:
                _, d = ps.don(k, (X(120) - 52, F + 120), "balance" if bal else "stand", "shock", look, **kw)
            finally:
                dp.LEG[0] = None
            h = {"don": d}
            if t >= 1.08:
                u = r_(t, 1.08, 1.30); _, h["robot"] = ps.robot(k, (X(60) + 112 + 120 * (1 - u), F + 60), arms=(mix((-10, 0), (-100, -20), r_(t, 1.18, 1.36)), (8, 0)), tilt=-.10 * u, visor="barrier", look=(-1, 0))
            return h
        return shot("5.4C", (X(110) + 6, F - 66 + UP_54, 1.8), R5, cast)      # v19: the foot over the line above the app's caption

    # 5.5S: two steps over the line: the foot over and down, the weight onto it, the other foot after
    def cross(t):
        t *= WARP["5.5S"]
        body, rear, front = 0.0, (0, 0), (0, 0); L_ = 36
        for i, t0 in enumerate((.16, .76)):
            a, b, c_, d = t0, t0 + .26, t0 + .40, t0 + .60
            if t >= a:
                lead = r_(t, a, b); go = .30 * lead + .70 * r_(t, b - .04, c_ + .06); body = i * L_ + L_ * go; fol = r_(t, c_ - .02, d)
                front = (L_ * lead - L_ * go, 8 * math.sin(math.pi * max(0, min(1, (t - a) / (b - a))))); rear = (-L_ * go + L_ * fol, 7 * math.sin(math.pi * max(0, min(1, (t - c_ + .02) / (d - c_ + .02)))))
        moving = rear != (0, 0) or front != (0, 0); bob = -1.6 * math.sin(math.pi * ((body / L_) % 1)); done = t > 1.40

        def cast(k):
            words(k); _, h = sof(k, (X(70) - 30 + body, F + 70 + bob), "stand", "smile", (1, .4) if not done else (-1, 0), (rear, front) if moving else None, True, 3.0 * min(1, t / .2) * (1 - r_(t, 1.3, 1.5))); return {"sofia": h}
        return shot("5.5S", (X(70) + 4, F - 26, 2.3), R5, cast)

    # 5.6: Pam hangs the blind back; her phone buzzes; 5.7A: she accepts
    old56 = pf.SHOT_FN["5.6"]

    def blind(t):
        return dict(old56(.2), cast=lambda k: {}, story=["pam"])

    def yes(t):
        ok = t >= TAP_A; jx = (3 if int(round(t * 15)) % 2 else -3) if t < .28 else 0; u = r_(t, .28, .56); push = 6 * r_(t, .56, .63); return ps.S("5.7A", "screen", draw=accept(ok, (190 * (1 - u) - push * .3, 420 * (1 - u) - push), jx))

    # 6.1E: everyone is on Dad's side but him; the robot comes back; for the line
    def end(t):
        b0, b1 = E["back"]; r0, r1 = E["reel"]; a0, a1 = E["away"]; reel = r_(t, r0, r1); gone = reel >= 1; claw_dy = 118; dr = r_(t, *E["drop"]); gv = r_(t, *E["give"]); up_ = max(dr if t < E["drop"][0] else 0, 0)

        def cast(k):
            c = k.c; h = {}
            if not gone:                                      # both ends run into its claw
                long_tape(k, pss, F, claw_dy * reel, 460 - (460 - claw_dy) * reel)
            words(k, don=(-34, 176, .62), dad=(30, 176, .62)); _, h["mom"] = ps.mom(k, (X(12), F + 12), "folded", "unimpressed", (-1, .3) if t < 4.6 else (.6, 1))
            _, h["pam"] = ps.pam(k, (X(40) + 116, F + 36), "cup_mid", "quiet", (-1, 0)); _, h["sofia"] = sof(k, (X(50) + 58, F + 48), "stand", "smile", (-1, 0), None, True)
            if t < E["give"][0]:                              # the thumbs sink, one slow way, and are thumbs no longer
                p = "thumbs" if dr <= 0 else mix(THUMBS, (-8, 0, 8, 0), dr); hk = ("thumb", "relax") if dr < .45 else None
            else:                                             # his hand out to it: the canon's D8, the whole arm; it stays out
                p, hk = (-8, 0) + mix((8, 0), (24, 42), gv), None
            DC.GIVE[0] = t >= E["give"][0] and gv > .5
            try:
                _, h["don"] = ps.don(k, (X(130) - 97, F + 140), p, "smug", (0, 0), hands=hk)
            finally:
                DC.GIVE[0] = False
            xr, near, fr = X(150) + 108, X(130) + 82, F + 140
            del PG.BAR[:]                                     # the fist of a roll in Don's hand, from an earlier shot: not here
            if t < b0:                                       # it was on the line; it goes to Dad's side while he says it
                u = r_(t, .35, 1.45); _, h["robot"] = ps.robot(k, (X(150) + 2 + 106 * u, fr), arms=((-8, 0), (8, 0)), look=(1, 0), tilt=.06 + .05 * math.sin(math.pi * u))
            elif t < a0:                                      # back to the line; its claw out to him; down to the line instead
                u = r_(t, b0, b1); cl = r_(t, *E["claw"]); g = r_(t, *E["dip"]); arm = mix(mix((-8, 0), (-58, -34), cl), (-30, -10), g)
                o, h["robot"] = ps.robot(k, (xr + (near - xr) * u, fr - 4 * u), arms=(arm, (8, 0)), look=(-1, 0) if t < E["dip"][0] else (-1, 1), tilt=-.05 * u - .05 * math.sin(math.pi * u) - .05 * g)
                if reel > .05:
                    dp.tape_roll(k, *o["hands"][0][:2], .30 + .32 * reel)
            else:
                u = r_(t, a0, a1); o, h["robot"] = ps.robot(k, (near + (xr + 40 - near) * u, fr - 4 * (1 - u)), arms=((-30, -10), (8, 0)), look=(1, 0), tilt=.08 * u + .05 * math.sin(math.pi * u)); dp.tape_roll(k, *o["hands"][0][:2], .62)
            return h
        u = r_(t, *CLOSE_61); cam = mix((X(100) - 9, F - 62 + UP_61E, 1.72), (X(100) - 59, F + 16, 3.7), u)      # v22: in on him and his empty hand as it rolls off
        return shot("6.1E", cam, R5 | dict(tape=False), cast)      # v19: the tape in its claw above the caption, Pam above the buttons

    # 2.9: its eye drops to the heel first; the signal; then the words. 2.9L: she looks at it too, and then...
    def breach(t):
        def cast(k):
            a = ((-8, 0), (8, 0)); u, v = r_(t, .24, .40), r_(t, .50, .64); w = r_(t, 2.05, 2.30); bo = 7 * math.exp(-9 * max(0, t - .64)) * math.cos(24 * (t - .64)) if t > .64 else 0      # v22: both arms up, then down to either side: a barrier; it bounces once
            a = tuple(mix(mix(mix(p, q, u), r, v), p, 0) for p, q, r in zip(a, *ARMS_29)); a = ((a[0][0] + bo, a[0][1]), (a[1][0] - bo, a[1][1]))
            _, h = ps.robot(k, (300, F + 60 - 6 * pf.loud("2.9", t)), arms=a, visor="barrier" if t >= .42 else None, look=(0, 0) if t < .10 else (.5, 2.0), tilt=.05 * r_(t, .10, .24)); return {"robot": h}
        b = pf.BOARD["2.9"]; return ps.S("2.9", b["cam"], b["room"], cast)
    # 3.3 (v22): it asks, leans over to his side and brings the phone down to him: 3.4 takes it from there
    def asks(t):
        b = pf.BOARD["3.3"]

        def cast(k):
            x, y = ps.at("rob_tape"); p = ps.PHONE_34; g = r_(t, .84, 1.06); u = .42 * r_(t, 1.04, 1.30) + .58 * r_(t, 2.18, 2.42)      # the pole in; the same hand down; the pole out again to his side, where 3.4 begins
            q = dict(selfie=.6 * (1 - g) + .06) if g < 1 else dict(selfie=.06 + (p["sel"] - .06) * u, tele=pf.TELE_33); arm = (mix((-95, 0), p["arms"][0], g), mix((120, 40), p["arms"][1], g))
            _, h = ps.robot(k, (x, y - 6 * pf.loud("3.3", t)), phone="public", visor="ask", arms=arm, tilt=-.05 * r_(t, 1.04, 1.34), phone_s=.34 + (p["s"] - .34) * g, look=(-r_(t, 1.04, 1.2), 0), **q); return {"robot": h}
        return ps.S("3.3", b["cam"], b["room"], cast)
    # 1.2a: the blind lands and he feels it
    old12 = pf.SHOT_FN["1.2a"]

    def lands(t):
        sh = old12(t); n = int(round((t - HIT_12) * 15 - .25)); c0 = sh["cast"]
        if n < 0:
            return sh
        h = dict(SQ_12).get(n, 1.0)

        def cast(k):
            don0, bo0, done = ps.don, dp.blind_over, [None]

            def don(k_, where, *a, **kw):                     # he and the blind over him, one squash about his feet
                x, f = ps.at(where) if isinstance(where, str) else where; k_.c.save(); k_.c.translate(x, f); k_.c.scale(1 + (1 - h) * .7, h); k_.c.translate(-x, -f); done[0] = (x, f); return don0(k_, where, *a, **kw)

            def over(k_, *a, **kw):
                try:
                    return bo0(k_, *a, **kw)
                finally:
                    k_.c.restore()
            ps.don, dp.blind_over = don, over
            try:
                r = c0(k)
            finally:
                ps.don, dp.blind_over = don0, bo0
            x, f = done[0]; X_, Y_, R_ = r["don"]; return dict(r, don=(x + (X_ - x) * (1 + (1 - h) * .7), f + (Y_ - f) * h, R_))
        return dict(sh, cast=cast)
    # 1.3: one foot under the blind cannot keep still
    def cuffs(k, waist):
        c = k.c; a = TAP_13[0]
        if not a:
            return cuf0(k, waist)
        cu0 = dv.cut

        def cut_(k_, pts, col, *q, **kw):
            if col is dv.SHOE and pts[0][0] > 0:
                dv.SOLE = FLOOR_13
                c.set_source_rgb(*FLOOR_13); c.rectangle(9, -16, 47, 19); c.fill(); c.save(); c.translate(8, 0); c.rotate(-a); c.translate(-8, 0); cu0(k_, pts, col, *q, **kw); c.set_source_rgb(*keep); c.set_line_width(2.6); c.move_to(10, -1); c.line_to(52, -1); c.stroke(); c.restore(); return None
            return cu0(k_, pts, col, *q, **kw)
        keep = dv.SOLE; dv.cut = cut_
        try:
            return cuf0(k, waist)
        finally:
            dv.cut, dv.SOLE = cu0, keep
    cuf0 = dv._cuffs; dv._cuffs = cuffs; s13 = pf.SHOT_FN["1.3"]

    def tapping(t):
        v = [q for q in TAPS_13 if q <= t < q + .20]; TAP_13[0] = 0.0; sh = s13(t); fg = sh["fg"]

        def fg_(k):
            TAP_13[0] = .30 if v and t - v[0] < .13 else 0.0
            x, y = ps_story.DON_13[0] * 540, ps_story.DON_13[1] * 960; d_, h_ = ps_life.ev(K_13, t, LEN["1.3"]) if t < 2.55 else (0.0, 1.0); import ps_talk10 as TK13; h_ -= .02 * TK13.OPEN.get("don", 0.0); a = math.radians(d_); q = 1 + (1 - h_) * .6; c = k.c; c.save(); c.translate(x, y); c.rotate(a); c.scale(q, h_); c.translate(-x, -y)
            try:
                r = fg(k); hu, hv, R = r["don"]; hu, hv = (hu - x) * q, (hv - y) * h_; return dict(r, don=(x + hu * math.cos(a) - hv * math.sin(a), y + hu * math.sin(a) + hv * math.cos(a), R))
            finally:
                TAP_13[0] = 0.0; c.restore()
        return dict(sh, fg=fg_)

    # v12: the chair a fifth less loud in every shot, its price only where he finds it
    import colorsys
    for m in {dp, pss.dp}:
        for n in [n for n in dir(m) if n.startswith("GOLD")]:
            v = getattr(m, n)
            if isinstance(v, tuple) and len(v) == 3:
                h_, s_, v_ = colorsys.rgb_to_hsv(*v); setattr(m, n, colorsys.hsv_to_rgb(h_, s_ * (1 - DIM), v_ * .94))
    tag1 = pss.price_tag; pss.price_tag = lambda k, *a, **kw: tag1(k, *a, **kw) if PG.SID[0] == "2.2" else None
    pss.TAPE = (1.0, .83, .08)
    import ps_story; ps_story.T22.update(T22_12); pf.SPIN_22 = T22_12["turn"]
    dy = ps.P["sof_heel"][1]; ps.P["sof_heel"] = (X(dy) - 30, dy)          # 2.7, 2.9b: both feet on Don's side, the heel at the line, as in the close shots; it was all on the tape
    pf.SHOT_FN.update({"2.1T": tape, "2.5N": general, "2.8K": lambda t: heel("2.8K", t), "2.9K": lambda t: heel("2.9K", t), "2.10R": on_line, "3.1R": selfie, "3.2P": photo, "3.5L": liked, "4.2D": lambda t: dad("4.2D", t), "4.4D": lambda t: dad("4.4D", t), "4.4E": lambda t: dad("4.4E", t),
                       "5.1": door, "5.3G": gate, "5.4C": ceo, "5.5S": cross, "5.6": blind, "5.7A": yes, "6.1E": end, "2.9": breach, "1.3": tapping, "1.2a": lands, "3.3": asks})
    pf.OLD10 = ({n: list(v) for n, v in pf.SCENES.items()}, dict(pf.DUR), {k: dict(v) for k, v in pf.TIMING.items()}, {k: list(v) for k, v in pf.TAKE_AT.items()})   # the v9 cut: ps_mix10 takes its sounds from it
    for n, v in CUT.items():
        pf.SCENES[n] = list(v)
    pf.DUR.update(LEN)
    for sid in (s for v in CUT.values() for s in v):
        old = pf.TIMING.get(sid) or dict(shot=sid, line=None, takes=[]); line, tk = LINES.get(sid, (old["line"], None)); line = old["line"] if tk and not line else line
        if tk is not None:
            pf.TIMING[sid] = dict(old, line=line, takes=[a for a, _ in tk]); pf.TAKE_AT[sid] = [b for _, b in tk]
        else:
            pf.TIMING[sid] = dict(old, line=line); pf.TAKE_AT.setdefault(sid, [])
    pf.TAKE_AT["2.10"] = [.15, 9.0]                           # s210 asks when the answer comes: not in this shot any more
    don2 = ps.don; DC.THUMB_D12[0] = 1.25; PG.FORCE.pop(("3.4", "don", "relax", -1), None)

    def don_thumbs(k, at, pose="stand", *a, **kw):            # every thumbs-up of the film from one place
        if PG.SID[0] == "3.4" and isinstance(pose, tuple):    # the thumb on the phone's side
            pose = (-8, 0, 24 + .25 * (pose[2] - 48), -112); kw["hands"] = ("relax", "thumb")
        elif pose == "thumbs":
            pose = THUMBS; kw["hands"] = ("thumb", "relax")
        return don2(k, at, pose, *a, **kw)
    ps.don = don_thumbs; cast14 = ps.cast_14

    def trio(k):                                              # 1.4b (v17): they stand as in the next shot (Sofia, Mom, Pam), and his roll comes in to Mom's feet, where the line starts
        t = PG.T[0]
        if t < pf.LOOK_14 - .05:
            return cast14(k)
        fp, fm, fs = ps.FACES_14[0]; lk = ps.LOOK_14[0]; h = {}; c = k.c; look = (-1, .6) if t < 2.5 else (.1, 1)
        _, h["pam"] = ps.pam(k, (452, F + 20), "cup_mid", fp, look); _, h["mom"] = ps.mom(k, (380, F + 16), "folded", fm, look); _, h["sofia"] = ps.sofia(k, (310, F + 24), "hip_out", fs, look)
        u = min(1.0, max(0.0, (t - 2.27) / .30)); x = 215 + (382 - 215) * (1 - (1 - u) ** 2); r = .46; c.save(); c.translate(x, F + 26); c.scale(r, r); c.rotate(x * .08)
        for col, lw in ((kit.INK, 30), (pss.TAPE, 25)):
            c.set_source_rgb(*col); c.set_line_width(lw); c.new_path(); c.arc(0, 0, 26, 0, 7); c.stroke()
        c.set_source_rgb(.80, .62, .10); c.set_line_width(2); c.new_path(); c.arc(0, 0, 21, .6, 5.2); c.stroke(); c.restore(); return h
    ps.FLAT_43[0] = 262; ps.BOOTH_PART_V4[0] = pf.CLOSE_43V5 = BOOTH[0]; ps.FATHER_BIG = BOOTH[1]; pf.TELE_33 = -1.05; import ps_spring; ps_spring.install()
    ps.cast_14 = trio; sh0 = pf.shot_at; fa0 = dc.father; NOD = [False]; import ps_talk10 as TK

    def father(*a, **kw):                                     # 4.3, 4.3h (v19): his head goes with his words, one slow blink after them
        if PG.SID[0] != "4.3" or NOD[0]:                      # the rig calls itself twice for the nod: only the outer call sets it
            return fa0(*a, **kw)
        NOD[0] = True; d = 3.4 * TK.OPEN.get("father", 0.0); c = a[0].c; c.save(); u_, h_ = ps_life.ev(LEAN_43, PG.T[0], LEN["4.3"]) if PG.T[0] >= LEAN_43[0][0] else (0.0, 1.0); fx_, fy_ = a[1], a[2]; py_ = fy_; c.translate(fx_, py_ + 66 * u_); c.rotate(.012 * u_); c.scale(1 + .07 * u_, 1 + .07 * u_); c.translate(-fx_, -py_); c.translate(0, d)      # v20: the whole of him, behind the table (the rig's own nod cut his chin flat)
        try:
            return fa0(*a, **kw)
        finally:
            c.restore(); NOD[0] = False
    dc.father = father; import client_ps as cps; cl0 = cps.cast_client

    def client(k, *a, **kw):                                  # "That one.": the same
        c = k.c; c.save(); c.translate(0, 3.0 * TK.OPEN.get("client", 0.0) if PG.SID[0] == "4.3" else 0)
        try:
            return cl0(k, *a, **kw)
        finally:
            c.restore()
    cps.cast_client = client

    def shot_at(sid, t):                                      # 1.4: the wall beside his mouth, for two rows (rules-bubbles, `reframe`)
        sh = sh0(sid, t)
        if sid == "1.2a" and t >= HIT_12:
            n = int(round((t - HIT_12) * 15 - .25)); x, y, z = sh["cam"]; sh = dict(sh, cam=(x, y - (SHAKE_12[n] if n < len(SHAKE_12) else 0) / z, z))
        if sid == "3.6":                                     # v17: nobody at the door yet: the guard comes once, with the invitation
            sh = dict(sh, room=dict(sh["room"], silhouette=False))
        if sid == "1.4" and t < pf.LOOK_14 - .05 and sh["cam"] != "screen":
            u = ease((t - .20) / .30); x, y, z = sh["cam"]; sh = dict(sh, cam=(x - 92 * u / z, y + 6 * u / z, z * (1 - .07 * u)))
        return sh
    pf.shot_at = shot_at
    import ps_frame as FR; FR.RE["3.6"] = (296, 634, 2.15); draw0 = pf.drawing; re0 = FR.RE["2.9b"]

    def drawing(sid, t):
        if sid in ALIAS:
            sid, dt = ALIAS[sid]; t += dt; PG.use(sid, t)
        keep = ps.P["sof_heel"]
        if sid == "2.9b" and t >= 0:                         # she stands where the push has left her
            ps.P["sof_heel"] = (keep[0] + 25, keep[1]); FR.RE["2.9b"] = (re0[0] + 82, re0[1], re0[2])
        try:
            return draw0(sid, t)
        finally:
            ps.P["sof_heel"] = keep; FR.RE["2.9b"] = re0
    pf.drawing = drawing
