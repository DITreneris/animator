"""Happy Compliance v12, stage 4: the 0:01 joke as three stills (D3 A, picked 14 Dec): the CENSORED bar flies in from
the right at Don's open robe; he snatches it shut, the razor stays at his jaw in the foam; the bar slaps the door
bauble instead. In the room, setup S1 (x2.5), under the app mock (happy-compliance-plan-v1.md, stage 4).

Hands (happy-compliance-hand-jobs-v1.md, S1 rows): the razor in `handle_grip` (canon_hands at film size: v6 under
20 px), the robe's edge in `clutch` (canon_hands.clutch, the thumb under the edge on the body's side). The rig's arms
end in no hand of their own: the two canon hands are drawn at their wrists after it (one hand per wrist).
The shut robe is new drawing, opt-in here (ROBE_SHUT): the costume's open front covered by the robe, one overlap line.

  python3 hc_stage4.py  ->  ../happy-compliance/hc_joke_stills_v1.png  (+ hc_joke_f1..f3.png, the bare frames)
"""
import math
import os

import cairo

import kit
import hc_canon as hc
import hc_room as HR
import hc_stage2 as S

OUT = os.path.join(os.path.dirname(__file__), "..", "happy-compliance")
W, H = 540, 960
ROBE_SHUT = [False]
RAZOR_V2 = [True]
RA2 = -0.35                # the razor v2 held head up, leaning toward the ear: it shaves down the cheek          # 14 Dec (Tomas "taip"): the razor read as "a phone", "a toothbrush", "a white lump" (6 cold
#   viewers): 1.6x, a dark handle against the white foam, a wide silver head with its black blade edge, and a wider
#   clean track shaved through the foam toward the head. False: don_xmas.razor and its foam as v11 drew them.
_BLOBS = [(-43, 14, 10), (-49, 27, 11), (-38, 40, 12), (-25, 48, 11), (-13, 51, 8), (-34, 22, 9), (-24, 36, 9),
          (-51, 41, 8), (-31, 31, 9), (-38, 7, 7), (-54, 16, 6), (-17, 42, 6)]     # don_xmas.foam_patch's blobs


def razor2(k, hand, s=1.0, ang=1.1):
    """The razor v2: the handle's bottom at `hand`, pointing along ang (0 = head up), 1.6x don_xmas.razor."""
    c = k.c
    hx, hy = hand
    S_ = 1.25 * s
    head = (hx + math.sin(ang) * 30 * S_, hy - math.cos(ang) * 30 * S_)          # the head's middle
    back = (head[0] - TRAIL[0][0], head[1] - TRAIL[0][1])                  # where the stroke began
    if FOAM_AT[0]:                                                       # the shaved track: as wide as the head,
        m, fx, fy = FOAM_AT[0]                                           # inside the foam only, behind the head
        dm = c.get_matrix()
        p0, p1 = dm.transform_point(*head), dm.transform_point(*back)
        inv = cairo.Matrix(*m); inv.invert()
        q0, q1 = inv.transform_point(*p0), inv.transform_point(*p1)
        c.save(); c.set_matrix(m)
        for bx, by, r in _BLOBS:
            c.arc(fx + bx, fy + by, r, 0, 2 * math.pi); c.new_sub_path()
        c.clip()
        c.set_source_rgb(*kit.PEOPLE["DON"]["skin"]); c.set_line_width(20 * S_); c.set_line_cap(0)
        if math.hypot(q1[0] - q0[0], q1[1] - q0[1]) > 0.5:
            c.move_to(*q0); c.line_to(*q1); c.stroke()
        c.restore()
    c.save(); c.translate(hx, hy); c.rotate(ang); c.scale(S_, S_)
    kit.rect(k, -3.6, -20, 7.2, 24, (0.10, 0.20, 0.42), 541, shadow=False, lw=1.6)        # the handle, dark
    kit.rect(k, -1.6, -25, 3.2, 6, (0.62, 0.64, 0.68), 542, shadow=False, lw=1.2)         # the neck
    kit.rect(k, -10, -34, 20, 9, (0.86, 0.88, 0.92), 543, shadow=False, lw=1.6)          # the head, silver
    c.set_source_rgb(*kit.INK); c.set_line_width(2.2)
    c.move_to(-9, -33.5); c.line_to(9, -33.5); c.stroke()                                 # the blade's edge
    c.restore()


FOAM_AT = [None]
TRAIL = [(0.0, 0.0)]       # B (Tomas 14 Dec): how far the razor's hand has moved since the stroke began (rig units):
#   the shaved track runs from where the head started to where it is now           # (matrix, x, y) of the foam just drawn: the razor's track is drawn into it


def _foam2(orig):
    def foam_patch(k, x, y, seed=0):
        orig(k, x, y, seed)
        if not RAZOR_V2[0]:
            return
        import don_xmas as dx
        c = k.c
        FOAM_AT[0] = (c.get_matrix(), x, y)
        c.save()
        for bx, by, r in _BLOBS:
            c.arc(x + bx, y + by, r, 0, 2 * math.pi); c.new_sub_path()
        c.clip()
        c.set_source_rgb(*dx.FOAM); c.set_line_width(9); c.set_line_cap(1)          # v11's thin track, foamed over
        c.move_to(x - 54, y + 18); c.line_to(x - 35, y + 47); c.stroke()
        c.restore()
    return foam_patch
SETUP = [st for st in S.SETUPS if st[0] == "S1"][0]
POSE_SNATCH = None                 # set in main(): the jaw arm as POSE_JAW, the other on the robe's edge (ik)


def _shut_hook(hook0):
    import don_xmas as dx

    def hook(k, name_, p, bt, seed):
        hook0(k, name_, p, bt, seed)
        u = float(ROBE_SHUT[0] or 0.0)
        if u <= 0:
            return
        c = k.c
        (xt, yt), (xm, ym), (xb, yb) = robe_edge(u, bt, dx.HEM)
        kit.cut(k, [(-44, bt - 2), (xt, yt), (xm, ym), (xb, yb), (-46, yb)], dx.ROBE, shadow=False,
                outline=False)                                            # the top flap, pulled across to its edge
        c.set_source_rgb(*dx.ROBE_DARK); c.set_line_width(2.2)
        c.move_to(-30, bt + 50); c.curve_to(-33, bt + 100, -30, bt + 140, -34, dx.HEM - 6); c.stroke()
        c.set_source_rgb(*dx.ROBE_LIGHT); c.set_line_width(7); c.set_line_cap(1)               # its lapel
        c.move_to(xt - 4, yt + 1); c.line_to(xm - 4, ym); c.line_to(xb - 4, yb - 1); c.stroke()
        c.set_source_rgb(*kit.INK); c.set_line_width(2)
        c.move_to(xt, yt + 2); c.line_to(xm, ym); c.line_to(xb, yb - 1); c.stroke()             # the flap's edge
        dx.dv.staff_badge(k, "DON", -31 + 12 * u, bt + 30, 26, 7.5)      # the badge rides on that lapel
    return hook


def ik_low(side, tx, ty, bt, ln=48):
    """pam_mf.ik's two-bone arm, but the elbow kept LOW (the razor stroke: the hand below the jaw read as a raised
    chicken-wing elbow with ik's outward rule)."""
    sx, sy = side * 40, bt + 14
    vx, vy = tx - sx, ty - sy
    D = min(math.hypot(vx, vy), 2 * ln - 0.5)
    angD = math.degrees(math.atan2(vx, vy))
    al = math.degrees(math.acos(D / (2 * ln)))
    best = None
    for sg in (1, -1):
        a1 = angD + sg * al
        ey = sy + math.cos(math.radians(a1)) * ln
        if best is None or ey > best[0]:
            best = (ey, a1, -2 * sg * al)
    return best[1], best[2]


def robe_edge(u, bt, hem):
    """The pulled flap's edge at u (0 open: the screen-left lapel's inner edge; 1 shut: over the other lapel), as
    three points (neck, above the waist, hem), turning about the neck: the robe follows the hand (A1 polish P3)."""
    lerp = lambda a, b: a + (b - a) * u
    return (lerp(-12, 6), bt - 2), (lerp(-22.6, 24), bt + 132), (lerp(-30, 31), hem + 2)


def edge_at(u, bt, hem, y):
    (xt, yt), (xm, ym), _ = robe_edge(u, bt, hem)
    return xt + (xm - xt) * (y - yt) / (ym - yt)


def don(k, x, feet, s, pose, face, look, shut, hand_jobs, chin=0):
    """Don with both canon hands drawn at his wrists after the rig: hand_jobs = (left, right), each "handle_grip",
    "clutch" or a people() row ("quiet")."""
    import don_xmas as dx
    import hands_ps as hp
    import hands_v4 as hv
    import canon_hands as ch
    from mf_canon import _skip_skin_balls
    rec = []
    hand0 = hp.hand

    def hand(k_, hx, hy, w, skin, seed, d, side):
        i = hp._N[0] % 2
        hp._N[0] += 1
        rec.append((i, k_.c.get_matrix(), hx, hy, w * 1.25, skin, d))
    hp.hand = hand
    foam0 = dx.foam_patch
    dx.foam_patch = _foam2(foam0)
    cost0 = dx._costume
    dx._costume = lambda badge=True, stain=True: _shut_hook(cost0(badge, stain))
    ROBE_SHUT[0] = shut
    try:
        with hc.jobs(DON=("quiet", "quiet")):
            out = dx.don(k, x, feet, s, pose=pose, face=face, look=look, razor_in_hand=False, chin=chin)
    finally:
        hp.hand, dx._costume, dx.foam_patch = hand0, cost0, foam0
        ROBE_SHUT[0] = False
    c = k.c
    for i, m, hx, hy, w, skin, d in rec:
        job = hand_jobs[i]
        arm = -1 if i == 0 else 1
        c.save(); c.set_matrix(m)
        if job == "handle_grip":                                         # the razor: back, the razor, front
            ra = RA2 if RAZOR_V2[0] else 1.1                             # the razor v2 head up; v11 at the jaw
            ax = math.atan2(-math.cos(ra), math.sin(ra))                 # the handle's axis (the razor's local -y)
            ox, oy = hv.wrist_anchor_v5b(0, 0, w * 0.62, ax, arm)
            gx, gy = hx - ox, hy - oy                                    # the grip, so its wrist is the arm's end
            hv.handle_grip_v5b(c, gx, gy, w * 0.62, ax, skin, arm, part="back")
            if RAZOR_V2[0]:
                razor2(k, (gx - math.sin(RA2) * 2, gy + math.cos(RA2) * 2), 1.0, ang=RA2)
            else:
                with _skip_skin_balls(dx, kit.PEOPLE["DON"]["skin"], (10 * s,)):
                    hc._SAVED["razor"](k, (gx - math.sin(ra) * 6, gy + math.cos(ra) * 6), s, ang=ra, seed=540)
            hv.handle_grip_v5b(c, gx, gy, w * 0.62, ax, skin, arm, part="front")
        elif job == "clutch":                                            # A1 polish: the robe pulled in the fist,
            px_, py_ = hx, hy                                            # three tension folds out from it first
            c.set_source_rgb(*dx.ROBE_LIGHT); c.set_line_width(2.6); c.set_line_cap(1)   # (the rig's own units: m is its matrix)
            for ang, ln in ((2.6, 30), (3.2, 34), (3.8, 26), (0.5, 24)):
                c.move_to(px_ + math.cos(ang) * 9, py_ + math.sin(ang) * 9)
                c.line_to(px_ + math.cos(ang) * ln, py_ + math.sin(ang) * ln + 4); c.stroke()
            ch.clutch(k, px_, py_, w * 0.8, skin, arm)
        else:
            hp.draw(k, job, hx, hy, w, skin, d, arm)
        c.restore()
    return out


SCALE = [1]
GUIDES = [True]          # the red dead-zone lines and the app mock on the stills; the film (hc_film) turns them off
MOUTH_CODE = [None]      # the film: a spoken mouth (iwry_mouths code) over Don's face


def frame(n, bars, shut, face, look, mouth=None, door_hit=False, tag="", pose=None, jobs=None, save=True, chin=0):
    """bars: [(centre (world), rot, alpha)]: the bar (alpha 1) and, on the path sheet, its earlier drawings (ghosts);
    mouth: kit.MOUTH's opening (A1 polish: the shock mouth 25-30 % smaller), None = the face's own"""
    import don_xmas as dx
    name, size, (cx, cy), *_ = SETUP
    z = S.ZOOM[size]
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * SCALE[0], H * SCALE[0])
    s_.set_device_scale(SCALE[0], SCALE[0])                              # 2: the 1080 master (hc_film master)
    c = cairo.Context(s_); c.set_source_rgb(1, 1, 1); c.paint(); k = kit.Ctx(c, 0)
    x, f = S.MARKS["DON_DOOR"]
    sd = S.height("DON", f) / S.H1["DON"]

    def don_fig(k_):
        pose_ = pose or (POSE_SNATCH if shut else dx.POSE_JAW)
        kit.MOUTH[0] = mouth
        try:
            out = don(k_, x, f, sd, pose_, face, look, shut, jobs or ("handle_grip", "clutch" if shut else "quiet"), chin)
        finally:
            kit.MOUTH[0] = None
        if MOUTH_CODE[0] and out:
            import iwry_mouths as im
            hx, hy = out["head"]
            k_.c.save(); k_.c.translate(hx, hy); k_.c.scale(sd, sd)
            im.don_mouth(k_, (0, 0), MOUTH_CODE[0], chin=chin)
            k_.c.restore()
    c.save(); HR.view(c, cx, cy, z)
    HR.room(k, door_barred=False, front=[don_fig])
    if door_hit:                                                         # try 2: the bar across the bauble's lower half,
        hx_, hy_ = HR.door_hook2()                                       # the red top, cap and ribbon showing above it
        HR.bar(k, hx_ + 1, hy_ + 5, HR.BAR_HERO[0], HR.BAR_HERO[1], rot=0.12, seed=1431)
    for (bx, by), rot, al in bars:                                       # a rigid graphic: no squash, no smear
        if al < 1.0:
            c.push_group()
        HR.bar(k, bx, by, HR.DOOR_BAR[0], HR.DOOR_BAR[1], rot=rot, seed=1200)
        if al < 1.0:
            c.pop_group_to_source(); c.paint_with_alpha(al)
    if door_hit:                                                         # the slap: a few impact strokes
        hx, hy = HR.door_hook2()
        c.set_source_rgb(*kit.INK); c.set_line_width(1.1); c.set_line_cap(1)
        for a in (-2.4, -1.9, -0.9, -0.4, 0.4):
            c.move_to(hx + math.cos(a) * 32, hy + math.sin(a) * 14); c.line_to(hx + math.cos(a) * 40, hy + math.sin(a) * 18); c.stroke()
    c.restore()
    if GUIDES[0]:
        c.set_source_rgba(*S.RED, 0.9); c.set_line_width(1.5)
        c.move_to(0, 720); c.line_to(W, 720); c.stroke(); c.rectangle(470, 380, 69, 480); c.stroke()
        S.mock_app(c)
    if save:
        s_.write_to_png(os.path.join(OUT, f"hc_joke_{tag or n}.png"))
    return s_


def main():
    global POSE_SNATCH
    import pam_mf as pm
    import don_xmas as dx
    S._measure()
    hc.enable()
    bt = -300 * kit.PEOPLE["DON"]["h"] + 78
    a2, b2 = pm.ik(1, 8, bt + 100)                                       # the screen-right hand on the robe's edge
    POSE_SNATCH = (dx.POSE_JAW[0], dx.POSE_JAW[1], a2, b2)
    x, f = S.MARKS["DON_DOOR"]
    chest = f - 0.62 * S.height("DON", f)
    boxers = f - 92 * S.height("DON", f) / S.H1["DON"]                   # try 2: the bar aims at the heart boxers
    path = [((984, 168), -1.15), ((952, 214), -1.45), ((938, 284), -1.52), ((926, 336), -1.0), ((905, boxers), 0.0)]
    # F08..F12 (try 2): in from the top right above his head, nose-down along his right side (narrow: clear of the
    # rail, which starts at world x 948 below y 260, and of his face), then flat onto the boxers
    knees = f - 64 * S.height("DON", f) / S.H1["DON"]           # the drop drawn above y 720 (it leaves below)
    shots = [
        ("12", [(path[-1][0], 0.0, 1.0)], False, "neutral", (0, 0), None),           # on the boxers, he shaves on
        ("16", [(path[-1][0], 0.0, 1.0)], False, "shock", (0.6, 1), 0.45),        # he sees it: eyes down, a small gasp
        ("20", [((905, boxers - 3), -0.22, 1.0)], True, "shock", (0.6, 1), 0.6),     # robe snatched; the bar tips
        ("24", [((910, knees), -0.75, 1.0)], True, "shock", (0.4, 1), 0.6),         # it drops (off the bottom next)
        ("33", [], True, "neutral", (0, 0), None),                                   # deadpan: as if nothing happened
    ]
    frames = [frame(i, bars, shut, face, look, mouth, False, tag="f" + i) for i, bars, shut, face, look, mouth in shots]
    trail = frame("path", [(p_, r_, 0.25 + 0.15 * i) for i, (p_, r_) in enumerate(path[:-1])] + [(path[-1][0], 0.0, 1.0)],
                  False, "neutral", (0, 0), None, False, tag="path")
    hc.disable()
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 6 * 300 + 7 * 24, 534 + 150)
    c = cairo.Context(sheet); c.set_source_rgb(*S.PAPER); c.paint()
    S.label(c, "HAPPY COMPLIANCE v12 · stage 4 · the 0:01 joke, A1 (Tomas 14 Dec), stills in S1 (x2.5), 30 fps", 24, 40, 22)
    caps = ("F08-12 path: above the rail", "F12 on the boxers", "F16 he sees it (gasp)", "F20 robe snatched, bar tips",
            "F24 the bar drops", "F33 deadpan")
    for i, (fr, t_) in enumerate(zip([trail] + frames, caps)):
        S.paste(c, fr, 24 + i * 324, 70, 300)
        S.label(c, t_, 24 + i * 324, 70 + 534 + 30, 15, bold=False)
    sheet.write_to_png(os.path.join(OUT, "hc_joke_a1_v1.png"))
    return
    frames = [frame(*sh) for sh in shots]
    hc.disable()
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 360 + 4 * 30, 640 + 140)
    c = cairo.Context(sheet); c.set_source_rgb(*S.PAPER); c.paint()
    S.label(c, "HAPPY COMPLIANCE v12 · stage 4 · the 0:01 joke, D3 A, three stills in S1 (x2.5)", 30, 40, 22)
    for i, (fr, t) in enumerate(zip(frames, ("frame 12: the bar flies in at his open robe",
                                             "frame 20: he snatches the robe shut, razor stays",
                                             "frame 27: the bar slaps the door bauble"))):
        S.paste(c, fr, 30 + i * 390, 70, 360)
        S.label(c, t, 30 + i * 390, 70 + 640 + 30, 15, bold=False)
    sheet.write_to_png(os.path.join(OUT, "hc_joke_stills_v1.png"))


def motion(outdir="/tmp/hc/joke_motion", n_frames=40):
    """A1 as motion v2 (Tomas 14 Dec, the review's P1-P5 + the razor stroke), frames 0..n-1 at 540, 30 fps:
    F00-07 shaving (a small razor stroke); F08-11 the bar in fast, F12-14 it stops with a 7 degree overshoot (P1);
    F13 eyes down, F14-15 the head dips (chin), F15 the small gasp (P2); F15-16 his free hand reaches across to the
    flap's edge, F17-21 pulls it: the flap turns about his neck with the fist, ease-out (P3); F20-23 the bar loses
    its hold at its right end and tips about the left (ease-in), F24-27 it drops straight down, accelerating and
    turning faster (P4); F28-31 eyes back to front, F33-34 one blink, deadpan to the end (P5)."""
    global POSE_SNATCH
    import pam_mf as pm
    import don_xmas as dx
    os.makedirs(outdir, exist_ok=True)
    S._measure(); hc.enable()
    bt = -300 * kit.PEOPLE["DON"]["h"] + 78
    GY = bt + 92                                          # where the fist takes the flap (below the badge)
    rest = pm.ik(1, 44, bt + 108)
    x, f = S.MARKS["DON_DOOR"]
    sc = S.height("DON", f) / S.H1["DON"]
    boxers = f - 92 * sc
    HW = HR.DOOR_BAR[0] / 2.0
    lerp = lambda a, b, u: a + (b - a) * u
    ease = lambda u: u * u * (3 - 2 * u)
    eout = lambda u: 1 - (1 - u) ** 3
    path = {7: ((1010, 150), -1.0), 8: ((976, 178), -1.25), 9: ((946, 232), -1.5), 10: ((932, 300), -1.35),
            11: ((914, boxers - 14), -0.45), 12: ((905, boxers + 2), 0.12), 13: ((905, boxers - 0.5), -0.04),
            14: ((905, boxers), 0.0)}
    pull = {16: 0.0, 17: 0.0, 18: 0.45, 19: 0.75, 20: 0.92, 21: 1.0}
    j0 = dx.POSE_JAW
    for n in range(n_frames):
        bars, face, look, mouth, chin = [], "neutral", (0, 0), None, 0.0
        u_robe = 0.0
        # the razor hand: a small stroke along the jaw while he shaves (F00-07), then still at the jaw
        u_st = ease(min(1.0, n / 7.0))                    # B: one clear stroke down the cheek, F00-07
        hand_y = lerp(bt + 7, bt + 44, u_st)           # 14 Dec: the stroke 1.5x longer (Tomas), from above the foam
        left = pm.ik(-1, -52, hand_y)
        TRAIL[0] = (0.0, hand_y - (bt + 7))
        right = (j0[2], j0[3]); jobs = ("handle_grip", "quiet")
        # the bar
        if n in path:
            p_, r_ = path[n]; bars = [(p_, r_, 1.0)]
        elif 14 < n <= 19:
            bars = [((905, boxers), 0.0, 1.0)]
        elif 20 <= n <= 23:                               # it loses its hold at the right end: tips about the left
            th = [0.04, 0.12, 0.27, 0.48][n - 20]
            px_, py_ = 905 - HW, boxers
            bars = [((px_ + HW * math.cos(th), py_ + HW * math.sin(th)), th, 1.0)]
        elif 24 <= n <= 28:                               # free fall: straight down, accelerating, turning faster
            tt = n - 23
            th = 0.48 + 0.10 * tt + 0.05 * tt * tt
            px_, py_ = 905 - HW, boxers
            cx0, cy0 = px_ + HW * math.cos(0.48), py_ + HW * math.sin(0.48)
            bars = [((cx0, cy0 + 8 * tt * tt), th, 1.0)]
        # the look and the face
        if n >= 13:
            look = (0.5, 1)
        if n >= 14:
            chin = -0.4 if n == 14 else -0.7               # the head dips toward it
        if n >= 15:
            face, mouth = "shock", 0.45
        if n >= 19:
            mouth = 0.55
        if n >= 28:
            k_ = min(1.0, (n - 27) / 4.0)
            look = (lerp(0.5, 0, k_), lerp(1, 0, k_)); chin = lerp(-0.7, 0, k_)
        if n >= 29:
            face, mouth = "neutral", None
        if n in (33, 34):
            face = "squint"                                # one blink
        # the free hand: reach across (F15-16), take the flap's edge and pull it (F17-21)
        if n == 15 or n == 16:
            u = (n - 14) / 2.0
            tx, ty = lerp(44, edge_at(0, bt, dx.HEM, GY) + 2, ease(u)), lerp(bt + 108, GY, ease(u))
            right = pm.ik(1, tx, ty); jobs = ("handle_grip", "palm" if n == 15 else "grab")
        elif n >= 17:
            u_robe = pull.get(n, 1.0)
            right = pm.ik(1, edge_at(u_robe, bt, dx.HEM, GY) + 2, GY); jobs = ("handle_grip", "clutch")
        pose = (left[0], left[1], right[0], right[1])
        s_ = frame(n, bars, u_robe, face, look, mouth, False, pose=pose, jobs=jobs, save=False, chin=chin)
        s_.write_to_png(os.path.join(outdir, "f%03d.png" % n))
    hc.disable()


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "motion":
        motion()
    else:
        main()
