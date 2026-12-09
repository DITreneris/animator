"""Day One v4 on the canon front desk (fs_set4), Tomas's grill picks of 9 Dec:
- the front desk v4 shell without later episodes' props (no OUR FIRST CLIENT portrait, Mom, HR robot, SHRED, confetti,
  Pam's taped plan, Mom's counter things); the glass door and UPTIMEZ FIND screen (empty search) stay; DON's door stays;
- the machine on its canon mark on the counter by Pam (770, F-166, 0.62), drawn by day1_anim_v4.machine;
- Don's desk, the partition and the railway are Day One's own props in zone B (set exception: "day one, before the
  throne"); Pam's desk is gone, she sits behind the counter and comes out round its LEFT end;
- the gag's close-ups stay as drawn; only what is behind them changes.
Day One's world is drawn through T: its scale 1.0 people become 0.60 (front desk Don), Don's mark 430,840 -> 440,F+26.
Sheets only, nothing rendered: python3 day1_fd_sheets.py out_dir"""
import os
import sys
import math
import cairo
import kit
import brand
import set_ob as st
import fs_set as fs
import fs_set3 as s3
import fs_set4 as s4
import day1_anim_v4 as film
import day1_sb_v3 as sb
import day1_machine_sheet_v5 as m
from kit import INK, rect
from charsheets import corp, wrap

F = st.FLOOR
S = 0.60
DON0 = (430, 840)
DON1 = (440, F + 26)
MACH = (770, F - 166, 0.62)                                # the canon mark on the counter (for the record: too high, below)
# Grill pick 2 (9 Dec): a low cabinet in front of the counter, the machine on it at her ear, as in the close-up.
# The cabinet and the machine are drawn through the close-up's own geometry: Day One's counter and machine relative to
# Sofía at SOF_A, scaled 0.6 about her feet. So the wide and the close-up cannot disagree.
SOF_MACH = (852, F + 58)                                   # her mark at the machine; the cabinet's middle lands at ~720


def T(x, y):
    return DON1[0] + S * (x - DON0[0]), DON1[1] + S * (y - DON0[1])


def Tinv(x, y):
    return DON0[0] + (x - DON1[0]) / S, DON0[1] + (y - DON1[1]) / S


def shell(k):
    """The front desk v4 without the later episodes."""
    c = k.c
    old = st.W
    st.W = s4.WW
    try:
        st.stage(k, open_=0.85, decor=False, back=False)
    finally:
        st.W = old
    brand.mark(c, 300, 230, 56, zzz=False)
    fs.screen(k, "query", *s3.SCR)
    x, y, w, h = s3.SCR                                    # the search is empty on day one: blank the typed word
    sc = w / 150.0
    bx, by, bw, bh = x + 8 * sc, y + 21 * sc, w - 16 * sc, 18 * sc
    c.set_source_rgb(1, 1, 1); c.rectangle(bx + 1.5, by + 1.5, bw - 3, bh - 3); c.fill()
    c.set_source_rgb(*INK); c.rectangle(bx + 6 * sc, by + 3 * sc, 1.6 * sc, 12 * sc); c.fill()
    s4.office_door(k)


def machine_cabinet(k, state="waiting"):
    c = k.c
    c.save(); c.translate(*SOF_MACH); c.scale(S, S); c.translate(-sb.SOF_A[0], -sb.SOF_A[1])
    film.dk.counter(k, -60, 200, sb.COUNTER)
    film.machine(k, m.MX, sb.COUNTER, 1.0, state)
    c.restore()


def machine_on_counter(k, state="waiting"):
    c = k.c
    x, y, s = MACH
    c.save(); c.translate(x, y); c.scale(s, s); c.translate(-m.MX, 0)
    film.machine(k, m.MX, 0, 1.0, state)
    c.restore()


PAM_UP = 50                                                # she stands up behind the counter for her beats (point, mug): shoulders and arm over its top


def pam_behind(k, pose="type", face="neutral", look=(0, 0)):
    x, f, s = s4.HOME["pam"]
    if pose != "type":
        f -= PAM_UP
    film.person(k, "PAM", x, f, s, pose=pose, face=face, look=look, seed=44)


def counter_front(k):
    c = k.c
    s4.counter(k)
    c.save(); c.translate(s4.DX, 0); s3.monitor(k, 300, F - 190, 1.0); c.restore()


class DayOneOnly:
    """day1_anim_v4.world with its own room switched off: wall, floor, sign, Pam's desk, the left counter and machine.
    What is left is zone B (Don's desk, the robot, the partition, the railway, the train) and the people in front."""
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


def room(k, t, sof_at=None, sof_pose="stand", sof_face="neutral", sof_look=(1, 0), pam=None):
    """The whole room at Day One time t (v3 seconds). sof_at: (x, feet) in set coordinates to override her place (at
    the machine). pam: None = behind the counter; or (x, feet, pose) in set coordinates = out front."""
    c = k.c
    with film.Looks():
        stt = film.av2.state(t)
    shell(k)
    if pam is None:
        pam_behind(k, "type" if stt["pam_pose"] == "type" else "point_l", stt["pam_face"], stt["pam_look"])
    counter_front(k)
    stt = dict(stt)
    stt["pam"] = sb.PAM if pam is None else Tinv(pam[0], pam[1])
    if pam is not None:
        stt["pam_pose"] = pam[2]
    if sof_at is not None:
        stt["sof"] = (-999, 0)                             # drawn by hand below, at her front-desk mark
    c.save(); c.translate(*DON1); c.scale(S, S); c.translate(-DON0[0], -DON0[1])
    old_hooks = (film.kit.BADGE_HOOK, film.mt.SofProxy.BADGE_HOOK)
    film.kit.BADGE_HOOK = sb.person_badge                  # as day1_anim_v2's frame does: the staff badges, her DAY 1 sticker
    film.mt.SofProxy.BADGE_HOOK = lambda k_, bt, seed: sb.day1_sticker(k_, 2, bt + 30)
    try:
        with film.Looks(), DayOneOnly():
            film.world(k, stt)
    finally:
        film.kit.BADGE_HOOK, film.mt.SofProxy.BADGE_HOOK = old_hooks          # Looks swaps sb.state for sb_state, and av2.state eases it
    c.restore()
    machine_cabinet(k, stt["cm"])
    if sof_at is not None:
        x, f = sof_at
        s4.shadow(k, x, f + 2, 30)
        P = film.mt.SofProxy
        P.BADGE_HOOK = lambda k_, bt, seed: sb.day1_sticker(k_, 2, bt + 30)
        try:
            P.sofia(k, x, f, S, sof_pose, sof_face, look=sof_look, seed=7, folder="tuck")
        finally:
            P.BADGE_HOOK = None


def cam(c, cx, cy, z):
    c.translate(270, 480); c.scale(z, z); c.translate(-cx, -cy)


def frame(t, camera, **kw):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_rgb(*kit.WALL); c.paint()
    c.save(); cam(c, *camera); room(k, t, **kw); c.restore()
    return s



def sheet_set(d):
    Z = 1.2
    W1, H1 = int(s4.WW * Z), int(960 * Z)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W1 + 40, H1 + 170)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "DAY ONE v4 · on the front desk v4 (no later episodes)", 20, 52, 32, kit.INK, True)
    wrap(c, "9:00. No portrait, Mom, HR robot, shredder or confetti; the search is empty. The machine on a low cabinet in "
            "front of the counter, by Pam, at Sofía's ear (as in the close-up). Zone B is Day One's: Don's desk, the partition (DON 2.0 behind it), the railway. Pam behind the "
            "counter. Sofía at the machine.", 20, 86, 17, W1)
    c.save(); c.translate(20, 150); c.scale(Z, Z); c.rectangle(0, 0, s4.WW, 960); c.clip()
    room(k, 4.0, sof_at=SOF_MACH, sof_pose="stand", sof_look=(1, -0.3))
    for z, name, x0, x1, col in [("A", "arrivals (empty on day one)", 0, 280, (0.20, 0.45, 0.85)),
                                 ("B", "Day One's: Don's desk, partition, railway", 280, 570, (0.85, 0.30, 0.25)),
                                 ("C", "the counter: Pam and the machine", 570, s4.WW, (0.20, 0.60, 0.35))]:
        c.set_source_rgba(*col, 0.12); c.rectangle(x0, F + 100, x1 - x0, 60); c.fill()
        c.set_source_rgb(*col); c.select_font_face("Inter", 0, 1); c.set_font_size(30); c.move_to(x0 + 10, F + 142); c.show_text(z)
        c.set_font_size(14); c.move_to(x0 + 40, F + 138); c.show_text(name)
    c.restore()
    p = os.path.join(d, "day1_fd_set_v2.png"); s.write_to_png(p); return p


def camera_row(d):
    """Three real camera frames on the new room, at feed-ready 540x960, side by side."""
    shots = [("9:00 · Sofía at the machine, Pam behind", 4.0, (790, 720, 2.6), dict(sof_at=SOF_MACH, sof_look=(1, -0.3))),
             ("9:02 · Sofía and Don", 4.0, (T(362, 630)[0], T(362, 630)[1], 2.15 / S), {}),
             ("9:10 · Pam stands up and points", 9.8, (560, 690, 1.5), {})]
    W2 = 3 * 270 + 4 * 16
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, 480 + 90)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    for i, (lbl, t, camv, kw) in enumerate(shots):
        f = frame(t, camv, **kw)
        x = 16 + i * (270 + 16)
        c.save(); c.translate(x, 70); c.scale(0.5, 0.5); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(13); c.move_to(x, 58); c.show_text(lbl)
    corp(c, "Camera tests on the new room (270 px, feed size)", 16, 32, 20, kit.INK, True)
    p = os.path.join(d, "day1_fd_cams_v3.png"); s.write_to_png(p); return p


def handover(d):
    """The hardest beat on the new room: Pam comes out round the counter's LEFT end with the mug, to Sofía by the
    robot. Four moments, one camera (the film's 18.8 shot moved onto this room)."""
    sx, sf_ = T(*sb.SOF_C)
    steps = [("behind the counter", 18.6, None),
             ("round the left end", 18.7, (572, F + 22, "stand")),
             ("mid-step", 18.75, (548, F + 62, "stand")),
             ("the mug to Sofía", 19.0, T(585, 948) + (film.PAM_GIVE,))]
    camv = (520, 730, 1.9)
    W2 = 4 * 220 + 5 * 14
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W2, 391 + 90)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "Blocking: Pam's way out with the mug (the counter's left end only)", 14, 32, 20, kit.INK, True)
    for i, (lbl, t, pam) in enumerate(steps):
        f = frame(t, camv, pam=pam)
        x = 14 + i * (220 + 14)
        c.save(); c.translate(x, 70); c.scale(220 / 540, 220 / 540); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(13); c.move_to(x, 58)
        c.show_text("%d · %s" % (i + 1, lbl))
    p = os.path.join(d, "day1_fd_handover_v1.png"); s.write_to_png(p); return p


def gag_vs_room(d, closeup_png):
    """The gag's close-up as it is (rough cut 8, the contact frame) beside the same moment on the new room."""
    cu = cairo.ImageSurface.create_from_png(closeup_png)
    wide = frame(4.0, (SOF_MACH[0] - 70, SOF_MACH[1] - 160, 3.6), sof_at=SOF_MACH, sof_look=(1, -0.3))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2 * 270 + 3 * 16, 480 + 90)
    c = cairo.Context(s); c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    corp(c, "The gag's geometry: close-up as built vs the new room", 16, 32, 20, kit.INK, True)
    for i, (lbl, im) in enumerate((("the close-up now (0.77 s, contact)", cu), ("the cabinet in the new room, same moment", wide))):
        x = 16 + i * (270 + 16)
        c.save(); c.translate(x, 70); c.scale(270 / im.get_width(), 270 / im.get_width()); c.set_source_surface(im, 0, 0); c.paint(); c.restore()
        c.set_source_rgb(*kit.INK); c.select_font_face("Inter", 0, 1); c.set_font_size(13); c.move_to(x, 58); c.show_text(lbl)
    p = os.path.join(d, "day1_fd_gag_vs_room_v2.png"); s.write_to_png(p); return p


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(d, exist_ok=True)
    print(sheet_set(d)); print(camera_row(d)); print(handover(d))
    if len(sys.argv) > 2:
        print(gag_vs_room(d, sys.argv[2]))
