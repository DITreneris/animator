"""Covers for "Raises for Everyone" v5 (1080x1920), drawn with the film's v5 world (tg_v5 on: canon hands, the canon
office, the cloth) and its rigs; no film frame is cropped. Three concepts (rules-covers.md §0, one emotion / conflict /
object each):
  A  "RAISES FOR EVERYONE!"  joke A: Don smug, the turkey leg flies into his hand without a look; Pam and Sofia stunned
  B  "H.R., BACK ME UP."     the robot's green verdict (a check icon, not the word) and Don's shock; Pam smirks
  C  "RAISES FOR EVERYONE*"  Don beams and pushes the form at us: the asterisk is the catch; Pam's verdict stare
Usage: python3 thumb_tg5.py A|B|C out.png [--plain]   (--plain: no title, for the face strips)"""
import sys
import math
import cairo
import kit
import tg_v5
tg_v5.enable()
import tg_set as ts
import tg_sb as sb
import don_tg as dt
import robot_tg as rt
import tg_a5 as A
import tg_anim as ta

TITLE = {"A": "RAISES FOR\nEVERYONE!", "B": "H.R., BACK\nME UP.", "C": "RAISES FOR\nEVERYONE*"}
FACES = {}
T_A = 0.80                                   # joke A: the leg a beat from his open hand                                   # overridden by the face strips: FACES[(concept, who)] = face


def face(cn, who, default):
    return FACES.get((cn, who), default)


def _title(c, text, y0=150, size=118):
    """The film's joke type (Lilita One), yellow on a dark outline, the series' cover slam. Inside y 240 at 1080."""
    c.save(); c.identity_matrix()
    c.select_font_face("Lilita One", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        e = c.text_extents(ln)
        x = 540 - e.x_advance / 2
        y = y0 + i * size * 0.98
        c.move_to(x, y); c.text_path(ln)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgb(0.16, 0.10, 0.08); c.set_line_width(22); c.stroke_preserve()
        c.set_source_rgb(1.0, 0.86, 0.25); c.fill()
    c.restore()


def concept_a(k, cn):
    """Joke A at the moment the leg is about to land in his hand: A.draw with Pam and Sofia moved in beside him."""
    room0, face0 = sb.room, A.face_at

    def room(k_, t_):
        room0(k_, t_)
        sb.pam(k_, x=640, face=face(cn, "pam", "stare"), look=(-0.9, -0.3))   # his catch hand is at x 445:
        #                                                     Pam watches from his other side; no room for Sofia
    sb.room = room
    x1 = ts.TABLE_X1
    ts.TABLE_X1 = x1 + 120                   # cover only: the table runs on past the right edge (its end showed)
    A.face_at = lambda t: face(cn, "don", "smug")     # 120 px strip: wink read flat
    try:
        A.draw(k, T_A)
    finally:
        sb.room, A.face_at, ts.TABLE_X1 = room0, face0, x1


def _tick(k, lines, col):
    """B only: the robot's ACCURATE. as an icon (rules-covers §1.5), a fat green tick on its screen."""
    c = k.c
    c.save(); c.translate(0, 2)
    c.move_to(-22, 0); c.line_to(-6, 15); c.line_to(24, -16)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(*col, 0.35); c.set_line_width(19); c.stroke_preserve()
    c.set_source_rgb(0.02, 0.04, 0.08); c.set_line_width(14); c.stroke_preserve()
    c.set_source_rgb(*col); c.set_line_width(9); c.stroke()
    c.restore()


def concept_b(k, cn):
    sb.room(k, 0)
    sb.pam(k, x=452, face=face(cn, "pam", "smirk"), look=(0.9, 0))
    word0 = rt._word
    rt._word = _tick
    try:
        rt.robot(k, 607, ts.FEET_BACK, 1.0, "stand", "accurate", look=(-0.6, 0), seed=97)
    finally:
        rt._word = word0
    dt.don(k, 545, sb.DON_FEET, 1.0, sb.POSE_TAP_DOWN, face(cn, "don", "snap"), look=(0.8, -0.2), seed=98)
    ts.table(k, 1, props=True, form_at=(470, ts.TABLE_TOP + 10))


def concept_c(k, cn):
    sb.room(k, 0)
    sb.pam(k, x=455, face=face(cn, "pam", "stare"), look=(0.9, 0))
    dt.don(k, 540, sb.DON_FEET, 1.0, sb.POSE_SLAP_DOWN, face(cn, "don", "beam"), look=(0, 0.2), seed=98)
    ts.table(k, 2, props=True, form_at=sb.FORM0)


CONCEPT = {"A": (concept_a, (566.0, 515.0, 1.72)), "B": (concept_b, (542.0, 505.0, 1.8)),
           "C": (concept_c, (532.0, 515.0, 1.85))}
TITLE_Y = {"A": 420, "B": 340, "C": 420}       # the title's first baseline at 1080


def render(cn, out=None, plain=False, cam=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf); c.scale(2, 2)
    k = kit.Ctx(c, 0)
    fn, cam0 = CONCEPT[cn]
    c.save(); ts.with_cam(c, cam or cam0)
    fn(k, cn)
    c.restore()
    ta.vignette(c)
    if not plain:
        _title(c, TITLE[cn], TITLE_Y[cn])
    if out:
        surf.write_to_png(out)
    return surf


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], plain="--plain" in sys.argv)
