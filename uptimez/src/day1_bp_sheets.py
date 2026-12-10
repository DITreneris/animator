"""Day One v4 in the Blueprint office (DITreneris/uptimez canon room), grill picks of 9 Dec. Sheets only, no render.
- The room: day1_bp_layers.py, run in the uptimez checkout, draws it with the canon's own bp_set functions, minus
  the later episodes. Two layers per camera: back (behind Pam) and desk (over her).
- The coffee cabinet stands where FILES / LOST FILES stands (x 540, against the wall). The machine and the gag are
  drawn by the opening's own code (day1_motion_test_v4.frame with its ROOM hook) through G: Day One's coordinates
  about Sofía at the machine (SOF_A) to her mark in the room (SOF_MACH), scale 0.6. So the wide and the close-up are
  one geometry, not two.
- Zone B: v3's group (Don's desk, the robot on his right, the partition, the railway) through T, scale 0.6, Don at
  x 410: left of the coffee corner.
- Pam at her canon home behind the desk (694, 418), the desk drawn over her.
python3 day1_bp_sheets.py out_dir"""
import os
import sys
import math
import subprocess
import tempfile
import cairo
import kit
import day1_anim_v4 as film
import day1_sb_v3 as sb
import day1_machine_sheet_v5 as m
from charsheets import corp, wrap

mt = film.mt
S = 0.6
LAYERS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "day1_bp_layers.py")
UPTIMEZ_SRC = os.environ.get("UPTIMEZ_SRC", "/home/claude/uptimez/src")

DON_B = (410, 446)                     # where Day One's Don (430, 840) lands: behind his desk, left of the coffee corner
SOF_MACH = (640, 452)                  # Sofía's mark at the machine (room)
PAM_HOME = (694, 418)                  # bp_set.PAM
CAB_W, CAB_FEET = 70, 438               # the coffee cabinet, Day One units half-width and its feet (room y)


def T(x, y):
    return DON_B[0] + S * (x - 430), DON_B[1] + S * (y - 840)


def G(x, y):
    return SOF_MACH[0] + S * (x - sb.SOF_A[0]), SOF_MACH[1] + S * (y - sb.SOF_A[1])


def apply_T(c):
    c.translate(*DON_B); c.scale(S, S); c.translate(-430, -840)


def apply_G(c):
    c.translate(*SOF_MACH); c.scale(S, S); c.translate(-sb.SOF_A[0], -sb.SOF_A[1])


def room_cam(c, W, H, cam):
    cx, cy, z = cam
    c.translate(W / 2.0, H / 2.0); c.scale(z, z); c.translate(-cx, -cy)


HI = [1]                        # opt-in: 2 draws native 1080 (layers at scale 2, every surface with device scale 2)


def hi(surface):
    if HI[0] != 1:
        surface.set_device_scale(HI[0], HI[0])
    return surface


def layers(W, H, cams):
    d = tempfile.mkdtemp(prefix="bpl_")
    args = ["python3", LAYERS, d, str(W), str(H), str(HI[0])]
    for cx, cy, z in cams:
        args += [str(cx), str(cy), str(z)]
    subprocess.run(args, check=True, env=dict(os.environ, UPTIMEZ_SRC=UPTIMEZ_SRC), capture_output=True)
    return [(hi(cairo.ImageSurface.create_from_png(os.path.join(d, "back_%d.png" % i))),
             hi(cairo.ImageSurface.create_from_png(os.path.join(d, "desk_%d.png" % i)))) for i in range(len(cams))]


def cabinet(k):
    """The coffee cabinet, in Day One's units about the machine: the canon desk's colours (bp_set TOP, FRONT), a top
    plane, a door seam, a knob, a contact shadow. Its top is the counter top the close-up was built on (sb.COUNTER)."""
    TOP, FRONT, DARK = (0.93, 0.89, 0.80), (0.50, 0.44, 0.38), (0.38, 0.33, 0.29)
    x0, x1, top = m.MX - CAB_W, m.MX + CAB_W, sb.COUNTER
    feet = sb.SOF_A[1] + (CAB_FEET - SOF_MACH[1]) / S
    c = k.c
    c.save(); c.set_source_rgba(0.506, 0.455, 0.388, 0.20); c.translate((x0 + x1) / 2 + 10, feet + 4); c.scale(CAB_W * 1.1, 9)
    c.arc(0, 0, 1, 0, 2 * math.pi); c.fill(); c.restore()
    kit.cut(k, [(x0 + 6, top - 14), (x1 + 6, top - 14), (x1, top), (x0, top)], TOP, shadow=False, lw=2.6)
    kit.rect(k, x0, top, x1 - x0, feet - top, FRONT, 5101, shadow=False, lw=2.8)
    kit.rect(k, x0, top, x1 - x0, 9, DARK, 5102, shadow=False, lw=1.8)
    c.set_source_rgba(*DARK, 0.9); c.set_line_width(2.2)
    c.move_to((x0 + x1) / 2, top + 16); c.line_to((x0 + x1) / 2, feet - 8); c.stroke()
    for xx in ((x0 + x1) / 2 - 12, (x0 + x1) / 2 + 12):
        kit.ellipse(k, xx, top + (feet - top) * 0.42, 5, 5, DARK, 5103, shadow=False, lw=1.4)


def gag_world(k, st):
    """What the opening draws, minus the room: the cabinet, the machine (mt's, through dk.coffee_maker), Sofía."""
    cabinet(k)
    film.dk.coffee_maker(k, sb.CM_X, sb.COUNTER, 1.0, st["cm"])
    sx, sf = st["sof"]
    P = mt.SofProxy
    P.BADGE_HOOK = lambda k_, bt, seed: sb.day1_sticker(k_, 2, bt + 30)
    try:
        P.sofia(k, sx, sf, 1.0, st["sof_pose"], st["sof_face"], look=st["sof_look"], lag=st["sof_lag"], seed=7, folder="none")
    finally:
        P.BADGE_HOOK = None


def draw_gag(surf, W, H, cam, f):
    """The opening's frame f, in the room: one geometry with the close-up (mt.frame through its ROOM hook)."""
    def camfn(c, sh):
        room_cam(c, W, H, cam); c.translate(sh / cam[2], 0); apply_G(c)
    mt.ROOM[0] = {"cam": camfn, "world": gag_world}
    try:
        with film.Looks():
            mt.frame(f, surf)
    finally:
        mt.ROOM[0] = None


def draw_b(k, t, sof_here):
    """Zone B at Day One time t (v3 seconds): v3's world without its room, without Pam at home, without the left
    counter and machine; Sofía only if she is not at the machine."""
    with film.Looks():
        stt = dict(film.av2.state(t))
    if not sof_here:
        stt["sof"] = (-5000, 0)
    old_hooks = (kit.BADGE_HOOK, mt.SofProxy.BADGE_HOOK)
    kit.BADGE_HOOK = sb.person_badge
    mt.SofProxy.BADGE_HOOK = lambda k_, bt, seed: sb.day1_sticker(k_, 2, bt + 30)
    try:
        with film.Looks(), DayOneOnly():
            film.world(k, stt)
    finally:
        kit.BADGE_HOOK, mt.SofProxy.BADGE_HOOK = old_hooks
    return stt


class DayOneOnly:
    SKIP = {100, 101, 102, 732}

    def __enter__(self):
        self.old = (film.rect, film.pt42.wall_sign, film.kit.desk, film.dk.thermos, film.dk.counter, film.dk.coffee_maker, film.person)
        r0, d0, p0 = film.rect, film.kit.desk, film.person
        film.rect = lambda k, x, y, w, h, col, seed, *a, **kw: None if seed in self.SKIP else r0(k, x, y, w, h, col, seed, *a, **kw)
        film.pt42.wall_sign = lambda *a, **kw: None
        film.kit.desk = lambda k, x, *a, **kw: None if x == 640 else d0(k, x, *a, **kw)
        film.dk.thermos = lambda *a, **kw: None
        film.dk.counter = lambda *a, **kw: None
        film.dk.coffee_maker = lambda *a, **kw: None
        film.person = lambda k, name, x, *a, **kw: None if (name == "PAM" and x == sb.PAM[0]) else p0(k, name, x, *a, **kw)
        return self

    def __exit__(self, *a):
        (film.rect, film.pt42.wall_sign, film.kit.desk, film.dk.thermos, film.dk.counter, film.dk.coffee_maker, film.person) = self.old


def frame(W, H, cam, lay, t, gag_f=0, sof_at_machine=True):
    back, desk = lay
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_surface(back, 0, 0); c.paint()
    with film.Looks():
        stt = dict(film.av2.state(t))
    c.save(); room_cam(c, W, H, cam)
    film.person(k, "PAM", PAM_HOME[0], PAM_HOME[1], S, pose="type" if stt["pam_pose"] == "type" else stt["pam_pose"],
                face=stt["pam_face"], look=stt["pam_look"], seed=44)
    c.restore()
    c.set_source_surface(desk, 0, 0); c.paint()
    c.save(); room_cam(c, W, H, cam); apply_T(c)
    draw_b(k, t, not sof_at_machine)
    c.restore()
    if sof_at_machine:
        draw_gag(s, W, H, cam, gag_f)
    return s


def contact_f():
    return mt.HIT - 1


def sheets(d):
    os.makedirs(d, exist_ok=True)
    out = []
    # 1. the whole room, 16:9, the canon's S0 camera, 9:00 (frame 0 of the loop: her hand on its way to the button)
    W, H = 960, 540
    cam = (480, 270, 1.0)
    lay = layers(W, H, [cam])[0]
    f = frame(W, H, cam, lay, 4.0, gag_f=0)
    Z = 1.2
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * Z) + 40, int(H * Z) + 150)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "DAY ONE v4 · in the Blueprint office (uptimez canon, bp_set.py)", 20, 50, 30, kit.INK, True)
    wrap(c, "9:00, frame 0 of the loop. The room is the canon's own drawing, minus what arrives later: HR robot, Mom, "
            "0 FOUND, OUR FIRST CLIENT, the Client, ARCHIVE, the taped plan; the search is empty. The coffee cabinet "
            "stands in FILES' place. Zone B: Don's desk, DON 2.0 behind the partition, the railway.", 20, 82, 16, int(W * Z))
    c.save(); c.translate(20, 128); c.scale(Z, Z); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
    p = os.path.join(d, "day1_bp_room_v1.png"); s.write_to_png(p); out.append(p)
    # 2. four vertical cameras, feed size
    W, H = 540, 960
    gx, gy = G(mt.CAM[0], mt.CAM[1])
    shots = [("CAM01 · coffee: Sofía, machine, Pam", (600, 360, 2.5), 4.0, dict(gag_f=0)),
             ("CAM02 · the gag at contact (0.77 s)", (gx, gy, mt.CAM[2] / S), 4.0, dict(gag_f=contact_f())),
             ("CAM03 · 9:02 Sofía and Don", (T(362, 630)[0], T(362, 630)[1], 2.15 / S), 4.0, dict(sof_at_machine=False)),
             ("CAM04 · 9:10 everyone", (510, 320, 1.45), 9.8, dict(sof_at_machine=False))]
    lays = layers(W, H, [cam for _, cam, _, _ in shots])
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4 * 270 + 5 * 14, 480 + 84)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "Four cameras on the office, 270 px (feed size)", 14, 30, 20, kit.INK, True)
    for i, ((lbl, cam, t, kw), lay) in enumerate(zip(shots, lays)):
        f = frame(W, H, cam, lay, t, **kw)
        x = 14 + i * (270 + 14)
        c.save(); c.translate(x, 70); c.scale(0.5, 0.5); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(12); c.move_to(x, 58); c.show_text(lbl)
        if i == 1:
            f.write_to_png(os.path.join(d, "day1_bp_contact_540.png"))
    p = os.path.join(d, "day1_bp_cams_v1.png"); s.write_to_png(p); out.append(p)
    return out


if __name__ == "__main__":
    for p in sheets(sys.argv[1] if len(sys.argv) > 1 else "."):
        print(p)
