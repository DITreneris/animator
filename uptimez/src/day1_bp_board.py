"""Day One v4 in the Blueprint office: the whole middle as a board of stills on the new room (no render).
Each v3 shot at its middle moment; the camera carried over about Don (v3's world -> room), except where the
machine's move to the right changes who stands where (OVERRIDE). Bubbles and cards are not drawn yet.
python3 day1_bp_board.py out.png"""
import sys
import cairo
import kit
import day1_anim_v4 as film
import day1_bp_room as r
import day1_bp_sheets as bps
from charsheets import corp, wrap

OVERRIDE = {5.6: (415, 345, 2.8), 7.6: (415, 345, 2.8),   # Don and DON 2.0: both heads (v3's frame aimed at a robot further right)
            12.2: (490, 375, 2.5), 14.4: (490, 375, 2.5),   # Sofía asks DON 2.0; DON 2.0 answers "Pam?"
            18.8: (505, 380, 2.4),                          # the mug from Pam to Sofía: both whole
            16.8: (467, 360, 2.9),                         # "Perfect.": DON 2.0
            17.8: (718, 318, 3.4),                         # Pam at her desk with her thermos (v3's x 730 is the coffee corner)
            20.2: (535, 365, 2.0),                         # Don, DON 2.0, the machine and Sofía: nobody cut
            22.8: (410, 390, 2.3)}                         # Don, the button AND the train on its track: the train is the cause                         # 17:00: Sofía at the machine, DON 2.0 beside her


def room_cam(cam):
    cx, cy, z = cam
    x, y = r.about_don(cx, cy)
    return (x, y, z / r.SC["DON"])


def shots():
    out = [("0:00 the gag (opening)", None, 4.0, 0), ("0:00.8 contact", "gag", 4.0, film.mt.HIT - 1)]
    for t0, t1, cam, bub, ding in film.SHOTS:
        if t1 <= 3.0 or t0 >= 23.6:
            continue
        keep = [(a, b) for a, b in film.KEEP if a < t1 and b > t0]
        if not keep:
            continue
        a, b = max(keep[0][0], t0), min(keep[-1][1], t1)
        t = (a + b) / 2
        c = cam(t) if callable(cam) else cam
        rc = OVERRIDE.get(t0, room_cam(c))
        words = " / ".join(x[2].replace("\n", " ") for x in bub) or ("DING" if ding else "")
        out.append(("%.1f %s" % (t0, words), rc, t, None))
    # the ending, as v4 cuts it: the machine pours (E1), the train leaves with the button, the note drops (E2)
    r.setup_gag()
    mx, my = bps.G(film.m.MX, 700)
    ev = dict(film.EVENING)
    out.append(("E1 the machine pours", (mx + 10, my - 10, 3.0 / r.SC["SOFIA"]), 24.9, ("E1", 0.6)))
    tc = OVERRIDE.get(22.8, room_cam((520, 585, 2.0)))       # the same camera as the press: the button does not jump
    out.append(("train: his hand still on it", tc, 23.5, ("TR", 0.08)))
    out.append(("train leaves with the button", tc, 23.5, ("TR", 0.85)))
    gx, gy = bps.G(film.mt.CAM[0], film.mt.CAM[1])
    gc = (gx, gy, film.mt.CAM[2] / r.SC["SOFIA"])
    out.append(("E2 she reaches", gc, 24.9, ("E2", 0.35)))
    out.append(("E2 the note drops", gc, 24.9, ("E2", 0.6)))
    return out


TRAVEL = 1.40     # rad: the wagon at the track's right end, as far from his pressing hand as the track goes


def special(tag, u):
    """The ending's state for a room frame: (st_over, mach, sof_pose)."""
    ez = film.ez
    if tag == "E1":
        return dict(film.EVENING, sof=(-5000, 0), pam=film.sb.PAM), dict(state="approved", flap=ez(u / 0.25)), None
    if tag == "TR":
        go = ez(max(0.0, (u - 0.18) / 0.82)) ** 1.5
        return dict(train=film.sb.TRAIN_5PM - TRAVEL * go, pressed=u < 0.12, don_press=True, don_pose=film.anim.key((film.sb.DON_PRESS_ARM[0], film.sb.DON_PRESS_ARM[1], 35, -115)),   # his other hand on his hip: it is not the one that 'got' the button
                    rob_look=(0.3 + 0.7 * go, 0.8), rob_eyes="wide" if u > 0.3 else "neutral"), None, None
    reach = (-78, 8, 8, 0)
    drop = u >= 0.45
    slam = min(1.0, max(0.0, (u - 0.45) / 0.09))
    if not drop:
        pose = tuple(a + (b - a) * ez(u / 0.4) for a, b in zip(film.mt.REST, reach)); face, look = "smile", (-1, 0.6)
    else:
        v = ez((u - 0.5) / 0.15)
        pose = tuple(a + (b - a) * v for a, b in zip(reach, film.mt.DOWN)); face, look = "surprised", (-1, 0.5)
    st = dict(film.EVENING, sof=film.sb.SOF_A, sof_pose="press", sof_named="press", sof_face=face, sof_look=look, sof_lag=(0, 0))
    return st, dict(state="waiting" if slam >= 1 else "approved", flap=1.0 - slam), pose


def main(path):
    r.setup_gag()
    gx, gy = bps.G(film.mt.CAM[0], film.mt.CAM[1])
    gagcam = (gx, gy, film.mt.CAM[2] / r.SC["SOFIA"])
    items = shots()
    cams = [gagcam if c in (None, "gag") else c for _, c, _, _ in items]
    lays = bps.layers(540, 960, cams)
    cols, tw = 6, 200
    th = int(tw * 960 / 540)
    rows = (len(items) + cols - 1) // cols
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * (tw + 12) + 12, rows * (th + 34) + 90)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "DAY ONE v4 · the whole film on the Blueprint office (board v2, no bubbles)", 12, 34, 22, kit.INK, True)
    wrap(c, "v3's shots at their middle moment, heights from the v4 sheet, depth scale, no partition. The 17:00 "
            "shots follow the machine to the right.", 12, 60, 13, cols * (tw + 12))
    for i, ((lbl, cam, t, gf), lay, rc) in enumerate(zip(items, lays, cams)):
        if isinstance(gf, tuple):
            so, mach, pose = special(*gf)
            f = r.frame(540, 960, rc, lay, t, st_over=so, mach=mach, sof_pose=pose)
        else:
            f = r.frame(540, 960, rc, lay, t, gag_f=gf)
        f.write_to_png("/tmp/bpr/tile_%02d.png" % (i + 1))
        x = 12 + (i % cols) * (tw + 12); y = 90 + (i // cols) * (th + 34)
        c.save(); c.translate(x, y + 18); c.scale(tw / 540, tw / 540); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(11); c.move_to(x, y + 12)
        c.show_text("%d · %s" % (i + 1, lbl[:34]))
    s.write_to_png(path)
    return path


if __name__ == "__main__":
    print(main(sys.argv[1]))
