"""Approved. (E16): the night sheet on the canon room, 14 Dec. Tomas: "padarom nakties lapa".

E16 is one night (script v2, 28 Nov). The night look is the one already reviewed for this episode: rv_night.grade with
the settings rv_night_cast locked at v6 (28 Nov, after cold round 6: LOCK_CAST, FALLOFF 0.32, GLASS_HI 0.12, the warm
rim on the throne only, the moon patch from the glass door, the vignette). It was built for the old front desk; here
it runs on the canon room's day frames (rv_set_bp.still) with the room's own colours and sources:

  wall / floor   painted in the night colours from the start (bp_set.WALL, FLOOR_C, OCHRE patched while the day
                 frame is drawn), so contact shadows and soft edges sit on night, not on day colours keyed later;
                 the grade then finds wall and floor by those colours for its fall-off and the cast shade
  the glass door bp_set's entrance (18, F-214, 116, 214): its glass goes dark (the street at night), its moon patch
  Don's office   OFFICE_GLASS: the office lights are off, the glass goes dark (as rv_night_cast.office_dark)
  daylight       bp_set._ambience (the window's warm wash and its blind bars) is not drawn: at night they read
                 as pale stripes over the night wall (rv_night BARS were removed in v3 for the same reading);
                 the lower wall's 4 % band is not drawn either (half-matched, it read as a lit strip): the canon
                 night keeps only its rail line (bp_frame._night)
  sources        Pam's monitor (s3.monitor at 676), the machine (its front warm, its lamp), the robot's face

Nothing in rv_night, rv_night_cast, bp_set or rv_set_bp changes; a frame that does not call night() is the day frame.

  python3 rv_night_bp.py   ->  ../the-review/rv_night_sheet_v1.png (+ the 270 px row)
"""
import os
import math
import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import rv_board3 as b3
b3.install()
import kit
import bp_set as bs
import bp_frame as bp
import rv_night as rn
import rv_night_cast as rnc
import rv_set_bp as S
import rv_props2 as p2
rp2 = p2

EP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-review")
F = bs.F
GLASS_DOOR = (18, F - 214, 116, 214)
MON = (676, 318)                                   # Pam's monitor, its screen's middle
MACH_X, MACH_BASE, MACH_S = S.MARKS["machine"]
ROBOT_FACE = (248, 392)
THRONE = S.MARKS["throne"]


def _darken(k, rect, a):
    x, y, w, h = rect
    k.c.set_source_rgba(*bp.NIGHT_SHADOW, a); k.c.rectangle(x, y, w, h); k.c.fill()


V2 = [False]   # opt-in (night sheet v1 review 7.5/10, Tomas "darom, ka reikia"): the things on the floor and the desk
               # fall off like the room, Pam's face gets her monitor's light, contact shadows deeper, the dial stronger,
               # the robot's glow only where the robot is. The people's lock (LOCK_CAST) is not touched.
PAM_FACE = (694, 267, 26, 30)                      # world: the middle of Pam's face and its half-size (at her mark)
GLASS_SPARES_PAM = [False]   # opt-in (15 Dec, review 3 "Pam see-through"): the office glass's dark not on Pam
FACE_LIFT = 0.15                                   # +15 % face luminance (the review's figure)
TOP_DARK = 0.86                                    # the desk top: colour x0.86 = about -10 % luminance in frame (0.90 gave -7 %)
TAPE_V = 0.82                                      # the tape -18 % value
TAPE_S = 0.90                                      # and -10 % saturation
SHADOW_MORE = 0.15                                 # contact shadows +15 %


def glows(robot=True):
    mx, mb, ms = MACH_X, MACH_BASE, MACH_S
    return [(MON[0], MON[1], 40, 28, bp.NIGHT_MONITOR, 0.45),
            (mx, mb - 60 * ms, 46, 36, bp.NIGHT_MONITOR, 0.26),
            (mx, mb - 20 * ms, 44, 24, bp.NIGHT_WARM, 0.32),
            (mx - 38 * ms, mb - 108 * ms, 10, 10, (0.35, 1.0, 0.45), 0.45)] + (        # its lamp (green: running)
            [(ROBOT_FACE[0], ROBOT_FACE[1], 34, 28, bp.NIGHT_MONITOR, 0.26)] if robot else [])


def lights():
    gx, gy, gw, gh = GLASS_DOOR
    return [(gx + gw / 2, F - 100, 240, 1.0), (MON[0], MON[1], 200, 0.9), (MACH_X, MACH_BASE - 60, 180, 0.7),
            (ROBOT_FACE[0], ROBOT_FACE[1], 140, 0.5), (THRONE[0], F - 200, 160, 0.4)]


def _hsv_scale(col, v, sat):
    m = sum(col) / 3.0
    return tuple(min(1.0, max(0.0, (m + (c_ - m) * sat) * v)) for c_ in col)


PAM_VISIBLE = [False]   # 21 Dec, opt-in (E16 v9, outside review 2: "Pam's legs bleed through the desk"): her mask
                        # only where she is seen (the set drawn with and without her); False: her whole figure, as before
_VIS = {}


def _pam_visible(cam):
    key = tuple(round(v, 3) for v in cam)
    if key not in _VIS:
        def shot(with_pam):
            sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
            k = kit.Ctx(cairo.Context(sf), 0)
            keep = S.pam
            if not with_pam:
                S.pam = lambda k_: None
            try:
                S.scene(k, cam)
            finally:
                S.pam = keep
            sf.flush()
            return np.ndarray((960, sf.get_stride() // 4, 4), np.uint8, sf.get_data())[:, :540, :3].astype(np.int16)
        d = np.abs(shot(True) - shot(False)).max(axis=2) > 6
        if len(_VIS) > 64:
            _VIS.clear()
        _VIS[key] = d
    return _VIS[key]


def _pam_mask(cam):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    k = kit.Ctx(cairo.Context(s), 0)
    k.c.save(); S.R.view(k.c, *cam); S.pam(k); k.c.restore(); s.flush()
    m = np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540, 3].astype(np.float64) / 255.0
    if PAM_VISIBLE[0]:
        m = m * _pam_visible(cam)
    return m


def _face_lift(s, cam):
    """Pam's face in her monitor's light: a screen of NIGHT_MONITOR on Pam's own pixels, inside her face's ellipse,
    soft at its edge; the amount set so the face's mean luminance rises by FACE_LIFT."""
    fx, fy, rx, ry = PAM_FACE
    cx, cy, z = cam
    px, py = 270 + (fx - cx) * z, 480 + (fy - cy) * z
    yy, xx = np.mgrid[0:960, 0:540]
    d = ((xx - px) / (rx * z)) ** 2 + ((yy - py) / (ry * z)) ** 2
    if d.min() > 1:
        return None
    m = _pam_mask(cam) * np.clip(1.3 - d, 0, 1).clip(0, 1)
    s.flush()
    a = np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540, :]
    rgb = a[:, :, 2::-1].astype(np.float64) / 255.0
    lum = lambda x: (x[..., 0] * 0.2126 + x[..., 1] * 0.7152 + x[..., 2] * 0.0722)
    sel = m > 0.5
    before = lum(rgb)[sel].mean()
    col = np.array(bp.NIGHT_MONITOR)
    lo, hi = 0.0, 1.0
    for _ in range(18):                                      # find the screen amount that lifts the face by FACE_LIFT
        al = (lo + hi) / 2
        out = 1 - (1 - rgb) * (1 - col * al * m[..., None])
        if lum(out)[sel].mean() < before * (1 + FACE_LIFT):
            lo = al
        else:
            hi = al
    a[:, :, 2] = (out[:, :, 0] * 255).round().astype(np.uint8)
    a[:, :, 1] = (out[:, :, 1] * 255).round().astype(np.uint8)
    a[:, :, 0] = (out[:, :, 2] * 255).round().astype(np.uint8)
    s.mark_dirty()
    return before, lum(out)[sel].mean(), al


RIM_LOOK = [False]   # opt-in (board v4): the throne's rim pass drawn with the episode's ticket, as the frame shows it;
                     # off, the rim pass draws the bare canon throne (its $49,999 card): the alpha is the same, but the
                     # sign recorder (COVER / EDGE) saw a $49,999 card the frame never shows


def _rim(k_):
    if RIM_LOOK[0]:
        import rv_board3 as b3
        with b3.look(S.PROPS_STATE.get("tag", "TODAY")):
            return __import__("dh_props").ceo_chair(k_, *THRONE)
    return __import__("dh_props").ceo_chair(k_, *THRONE)


def night(cam, before=None, robot=False):
    """The day still under cam (props v2 on), its glass dark, then the locked E16 night grade on it."""
    keep_amb, keep_band = bs._ambience, bs._wall_band
    bs._ambience = lambda k_: None                                       # no daylight: the window's bars are the day's

    def rail_only(k_):                                                   # the canon night keeps the rail, not the band
        x0, w = bs._span()                                               # (bp_frame._night: a NIGHT_SHADOW line at F-72)
        k_.c.set_source_rgba(*bp.NIGHT_SHADOW, 0.22); k_.c.set_line_width(1.1)
        k_.c.move_to(x0, F - 72); k_.c.line_to(x0 + w, F - 72); k_.c.stroke()
    bs._wall_band = rail_only
    keep_cols = bs.WALL, bs.FLOOR_C, bs.OCHRE
    bs.WALL, bs.FLOOR_C, bs.OCHRE = rn.NIGHT_WALL, rn.NIGHT_FLOOR, rn.NIGHT_FLOOR   # painted night, not keyed after:
    import ps_set
    keep_v2 = bs.TOP, ps_set.TAPE, ps_set.TAPE_D, bs._contact, rp2.DIAL_V2[0], bs.SHADE
    if V2[0]:
        bs.SHADE = bp.NIGHT_SHADOW                           # the room's shade colour: a day brown, on the night floor
                                                             # it lightened (contact shadows, board lines); night's own
        bs.TOP = tuple(v * TOP_DARK for v in bs.TOP)
        ps_set.TAPE, ps_set.TAPE_D = _hsv_scale(ps_set.TAPE, TAPE_V, TAPE_S), _hsv_scale(ps_set.TAPE_D, TAPE_V, TAPE_S)
        orig = keep_v2[3]

        def contact_more(k_, x, y, w):                       # the same shadow, then 15 % of it again over itself
            orig(k_, x, y, w)
            k_.c.push_group(); orig(k_, x, y, w); k_.c.pop_group_to_source(); k_.c.paint_with_alpha(SHADOW_MORE)
        bs._contact = contact_more
        rp2.DIAL_V2[0] = True
    try:                                                                 # contact shadows and soft edges then sit on
        s = S.still(cam)                                                 # the night colours (keyed, they went pale)
    finally:
        bs._ambience, bs._wall_band = keep_amb, keep_band
        bs.WALL, bs.FLOOR_C, bs.OCHRE = keep_cols
        bs.TOP, ps_set.TAPE, ps_set.TAPE_D, bs._contact, rp2.DIAL_V2[0], bs.SHADE = keep_v2
    k = kit.Ctx(cairo.Context(s), 0)
    k.c.save(); S.R.view(k.c, *cam)
    gx, gy, gw, gh = GLASS_DOOR
    _darken(k, (gx + 8, gy + 8, gw - 16, gh - 14), 0.72)                # the street at night, through the door
    if GLASS_SPARES_PAM[0]:                                              # opt-in (E16 board v4, 15 Dec): Pam sits in
        s.flush()                                                        # front of the glass: keep her own pixels out
        keep_px = np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540, :].copy()   # of its dark
    _darken(k, bs.OFFICE_GLASS, 0.55)                                    # Don's office, lights off
    if GLASS_SPARES_PAM[0]:
        s.flush()
        pm = _pam_mask(cam)[..., None]
        if pm.max() > 0:
            cur = np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540, :]
            cur[:] = (cur * (1 - pm) + keep_px * pm).round().astype(np.uint8)
            s.mark_dirty()
    if before:
        before(k)
    k.c.restore()
    fy = 480 + (F - cam[1]) * cam[2]
    keep = (kit.WALL, rn.DAY_FLOOR, rn.FALLOFF[0], rn.GLASS_HI[0], rn.RIM_SEEN[0], rn.FLOOR_END[0], rn.CAST_LIGHT[0])
    kit.WALL, rn.DAY_FLOOR = rn.NIGHT_WALL, rn.NIGHT_FLOOR              # the masks find them; the remap is identity
    rn.FALLOFF[0], rn.GLASS_HI[0], rn.RIM_SEEN[0], rn.FLOOR_END[0], rn.CAST_LIGHT[0] = 0.32, 0.12, True, False, rnc.LOCK_CAST
    try:
        rn.grade(s, cam, fy, glows(robot or not V2[0]), rim=_rim,
                 lights=lights(), after=lambda c_: rn.moon_patch(c_, cam, door=GLASS_DOOR, floor=F))
    finally:
        (kit.WALL, rn.DAY_FLOOR, rn.FALLOFF[0], rn.GLASS_HI[0], rn.RIM_SEEN[0], rn.FLOOR_END[0],
         rn.CAST_LIGHT[0]) = keep
    if V2[0]:
        LAST_FACE[0] = _face_lift(s, cam)
    return s


LAST_FACE = [None]


def _png(s):
    s.flush()
    a = np.ndarray((960, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :540, :]
    return Image.fromarray(a[:, :, [2, 1, 0]].copy(), "RGB")


def dial_insert(needle):
    """the 3.3/3.5/5.11b/6.9b insert at night: the machine's panel filling the frame, lit by its own lamp and dial."""
    cam = (MACH_X + 36 * MACH_S, MACH_BASE - 108 * MACH_S, 9.0)
    return night(cam)


def sheet(out, v2=False):
    V2[0] = v2
    S.PROPS_V2[0] = True
    tiles = []
    try:
        for name, ((cx, cy, z), _) in S.CAMS_V3.items():
            tiles.append(("%s night" % name, _png(night((cx, cy, z)))))
            if V2[0] and LAST_FACE[0]:
                print("face lift %s: %.1f -> %.1f (+%.0f %%), screen %.2f" % (name, LAST_FACE[0][0], LAST_FACE[0][1],
                      100 * (LAST_FACE[0][1] / LAST_FACE[0][0] - 1), LAST_FACE[0][2]))
        L = S.CAMS_V3["L"][0]
        for st in ("neutral", "tilt", "fixed"):
            S.PROPS_STATE["chair"] = st
            tiles.append(("L · chair %s" % st, _png(night(L))))
        S.PROPS_STATE["chair"] = "neutral"
        for n in ("green", "yellow", "orange", "red"):
            S.PROPS_STATE["needle"] = n
            tiles.append(("insert · needle %s" % n, _png(dial_insert(n))))
        S.PROPS_STATE["needle"] = "green"
    finally:
        S.PROPS_V2[0] = False
        V2[0] = False
    tw, th = 270, 480                                      # the feed size: what a phone shows
    per = 7
    rows = (len(tiles) + per - 1) // per
    W = 20 + per * (tw + 14)
    Sh = Image.new("RGB", (W, 60 + rows * (th + 50)), (246, 244, 238))
    d = ImageDraw.Draw(Sh)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 18); f = ImageFont.truetype("DejaVuSans.ttf", 13)
    d.text((20, 18), ("APPROVED. (E16) night sheet v2 (the review's fixes) ·" if v2 else "APPROVED. (E16) night sheet v1 ·") + " cameras v3, props v2, the locked E16 night grade (rv_night, "
                     "N v6 settings) on the canon room · every tile at 270 px (phone size)", fill=(0, 0, 0), font=fb)
    for i, (lab, im) in enumerate(tiles):
        x0, y0 = 20 + (i % per) * (tw + 14), 56 + (i // per) * (th + 50)
        Sh.paste(im.resize((tw, th), Image.LANCZOS), (x0, y0))
        d.text((x0, y0 + th + 6), lab, fill=(0, 0, 0), font=f)
    Sh.save(out)
    for lab, im in tiles:                                  # full size for the eye check
        im.save(("/tmp/rv_night2_%s.png" if v2 else "/tmp/rv_night_%s.png") % lab.replace(" ", "_").replace("·", ""))
    print("wrote", out)


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["v2"]:
        sheet(os.path.join(EP, "rv_night_sheet_v2.png"), v2=True)
    else:
        sheet(os.path.join(EP, "rv_night_sheet_v1.png"))
