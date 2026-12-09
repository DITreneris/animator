"""How Sofía Survived Day One v4: covers A/B/C (docs/rules-covers.md: one emotion, one conflict, one object, a headline
of 2-4 words; faces about a quarter of the width; drawn with the film's own rigs in the canon Blueprint office, at
2x, never a cropped film frame; the brand not at all). The old cover (day1_thumbnail.png) is v3's Sofía, eleven words.
  A  DAY ONE.               the coffee machine's fist on her hoop: shock; her vs the machine; the fist.
  B  I APPROVE EVERYTHING.  Don blissful beside her side-eye; her vs her boss; his smile.
  C  CAN YOU HELP ME?       the desk robot asks the new hire; her half-lidded look; her vs the robot; the robot.
The headline is thumb_ss3.headline's drawing (Lilita One, ink stroke, a soft shadow).
Usage: python3 thumb_day1_v4.py outdir [A|B|C ...]"""
import os
import sys
import cairo
import kit
import day1_film_bp as b

W, H = 1080, 1920
INK = (0.13, 0.11, 0.10)
r, film, bps = b.r, b.film, b.bps


def headline(c, lines, y, size=150, col=(1.0, 0.86, 0.15)):
    for i, txt in enumerate(lines):
        c.select_font_face("Lilita One"); s_ = size; c.set_font_size(s_)
        e = c.text_extents(txt)
        while e.x_advance > 960:
            s_ -= 4; c.set_font_size(s_); e = c.text_extents(txt)
        x = 540 - e.x_advance / 2; yy = y + i * size * 1.02
        c.move_to(x + 8, yy + 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
        c.move_to(x, yy); c.text_path(txt)
        c.set_source_rgb(*INK); c.set_line_width(24); c.set_line_join(1); c.stroke_preserve()
        c.set_source_rgb(*col); c.fill()


FACE = [None]                   # the cover's pick for Sofía's face (from the 120 px strip), None = the film's
_face0 = film.mt.s4.face
film.mt.s4.face = lambda k, x, y, kind="neutral", look=(0, 0), seed=0: _face0(k, x, y, FACE[0] or kind, look, seed)


def headline2(c, small, big, y):
    """Review 9 Dec, point 01 (Tomas: "She Survived Day One"): the small line over the dominant one."""
    headline(c, [small], y, size=92, col=(1, 1, 1))
    headline(c, [big], y + 176, size=196)


def shot(f, cam):
    """Film frame f's staging, seen by the cover's own camera (room x, y, zoom at 540 wide), drawn at 1080x1920."""
    P = b.plan(f)
    cam2 = (cam[0], cam[1], cam[2] * 2)
    lay = bps.layers(W, H, [cam2])[0]
    b.MUTE[0] = True
    b.HEADS.clear(); undo = b._hook(); talk = b._talk(P)
    try:
        if P["kind"] == "gag":
            s = r.frame(W, H, cam2, lay, P["t"], gag_f=P["gag_f"])
        else:
            film.av2.RAW_T = P["raw"]
            s = r.frame(W, H, cam2, lay, P["t"])
    finally:
        undo(); talk()
    return s


COVERS = {"A": (25, None, ["DAY ONE."], 470),
          "B": (110, None, ["I APPROVE", "EVERYTHING."], 400),
          "C": (585, None, ["CAN YOU", "HELP ME?"], 400)}
CAMS = {"A": (588, 300, 3.7), "B": (312, 286, 3.3), "C": (598, 322, 3.3)}   # framed by hand: faces a quarter of the width, wall behind the title


def main(out, which):
    os.makedirs(out, exist_ok=True)
    for n in which:
        f, _, lines, ty = COVERS[n]
        cam = CAMS.get(n) or b.plan(f)["cam"]
        s = shot(f, cam)
        headline(cairo.Context(s), lines, ty)
        p = os.path.join(out, "day1_cover_v4%s.png" % n)
        s.write_to_png(p); print(p, cam)


def a2(out, face="surprised", name="day1_cover_v4A2.png"):
    """A polished (review 9 Dec + Tomas): SHE SURVIVED / DAY ONE., the figures raised and cut at the waist, the fist
    bigger in the frame, the hit and its star kept (the film's gag), the note on the machine kept (Tomas)."""
    FACE[0] = face
    s = shot(25, A2_CAM)
    FACE[0] = None
    headline2(cairo.Context(s), "SHE SURVIVED", "DAY ONE.", 345)
    p = os.path.join(out, name); s.write_to_png(p); print(p)
    return p


A2_CAM = (592, 323, 3.6)     # the note whole on the left, her face right of centre, her hair just under the title


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "strip":
        for fc in ("surprised", "horrified", "curious", "eyebrow", "unimpressed"):
            a2(sys.argv[1], fc, "a2_%s.png" % fc)
        sys.exit()
    if len(sys.argv) > 2 and sys.argv[2] == "A2":
        a2(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else "surprised"); sys.exit()
    main(sys.argv[1], sys.argv[2:] or list("ABC"))
