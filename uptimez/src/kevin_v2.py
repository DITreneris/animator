"""KEVIN v2 (9 Dec 2026), after an outside review of v1: "a cute Halloween mascot, not a victim of corporate bureaucracy;
push the visual absurdity, not the horror". He is dead outside and still professionally motivated.
Over v1: the skull tilted 10 degrees (an intern expecting feedback), bigger highlights; a real seated silhouette (on the
floor, knees out, feet sticking out sideways: sat down for five minutes); the file clutched to his chest with both
hands, elbows out, the words clear; the INTERN badge 20 % bigger with a small TEMPORARY under it; the halo web replaced
by an irregular corner web with a tiny spider tenant; the jaw drop is gone (he never stops smiling). Optional, close-ups
only: a yellow URGENT note on the file, a stopped wristwatch.
kevin(k, x, y, s, pose): "sit" (y = the floor under him) or "stand" (y = the feet). Sheet: python3 kevin_v2.py OUT.png"""
import math
import sys
import cairo
import kit
from kit import INK, rect, ellipse, cut, text, file_sheet
import brand
from kevin_v1 import BONE, SOCKET, LANYARD, TIE, SHIRT, _bone

TILT = 10.0
NOTE = (0.98, 0.86, 0.30)


def skull(k, x, y, r=1.0, seed=70, lit=1.0, tilt=TILT, pivot=46):
    """(x, y) = the centre before the tilt; it tips about the neck (pivot px under the centre)."""
    c = k.c
    c.save(); c.translate(x, y + pivot * r); c.rotate(math.radians(tilt)); c.translate(0, -pivot * r); c.scale(r, r)
    cut(k, [(-22, 30), (22, 30), (20, 50), (-20, 50)], BONE, shadow=False, lw=2.2)
    ellipse(k, 0, 0, 56, 52, BONE, seed + 4)
    for sx in (-20, 20):
        ellipse(k, sx, -5, 14.5, 17.5, SOCKET, seed + 5 + sx, shadow=False, lw=1.6)
        ellipse(k, sx + 4, -11, 5.5, 5.5, (1, 1, 1), seed + 6 + sx, shadow=False, outline=False)   # eager: big highlights
        ellipse(k, sx - 5, 3, 2.2, 2.2, (1, 1, 1), seed + 7 + sx, shadow=False, outline=False)
    c.set_source_rgb(*INK); c.set_line_width(2.6); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(-5, 20); c.line_to(0, 12); c.line_to(5, 20); c.stroke()
    c.arc(0, 24, 27, 0.22, math.pi - 0.22); c.stroke()                               # a wider smile
    for i in range(-2, 3):
        c.move_to(i * 9, 45 + (2 - abs(i)) * 1.6); c.line_to(i * 9, 37 + (2 - abs(i)) * 1.6); c.stroke()
    c.restore()
    if lit < 1.0:
        c.save(); c.set_source_rgba(0.05, 0.05, 0.07, 0.62 * (1 - lit)); c.arc(x, y, 66 * r, 0, 2 * math.pi); c.fill(); c.restore()


def badge(k, x0, y0, w=56, name=None):
    """The Day One staff badge, INTERN large, TEMPORARY small under it (the contradiction is the joke)."""
    c = k.c
    h = w * 0.66
    rect(k, x0 + w / 2 - 7, y0 - 6, 14, 8, (0.45, 0.47, 0.52), 1701, shadow=False, lw=1.3)
    rect(k, x0, y0, w, h, (1, 1, 1), 1706, shadow=False, lw=1.6)
    c.set_source_rgb(*brand.GREEN); c.rectangle(x0 + 1.5, y0 + 1.5, w - 3, h * 0.26); c.fill()
    brand.mark(c, x0 + 3, y0 + 2, h * 0.22, zzz=False)
    small = "INTERN · TEMPORARY" if name else "TEMPORARY"                 # review 9 Dec: his name must read on the badge
    kit.text(k, name or "INTERN", x0 + w / 2, y0 + h * 0.56, w * (0.25 if name else 0.21), INK)
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * 0.085)
    e = c.text_extents(small); c.set_source_rgb(0.42, 0.45, 0.52)
    c.move_to(x0 + w / 2 - e.x_advance / 2, y0 + h * 0.88); c.show_text(small)


def spider(k, x, y, s=1.0, thread=40):
    c = k.c
    c.set_source_rgba(1, 1, 1, 0.75); c.set_line_width(1.0 * s); c.move_to(x, y - thread * s); c.line_to(x, y); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(1.3 * s); c.set_line_cap(1)
    for i in range(4):
        a = 0.5 + i * 0.42
        for sx in (-1, 1):
            c.move_to(x, y); c.line_to(x + sx * 9 * s * math.cos(a - 0.9), y + 9 * s * math.sin(a - 0.9)); c.stroke()
    c.arc(x, y, 4.2 * s, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(1, 1, 1); c.arc(x - 1.3 * s, y - 1 * s, 0.9 * s, 0, 7); c.arc(x + 1.3 * s, y - 1 * s, 0.9 * s, 0, 7); c.fill()


def corner_web(k, x, y, s=1.0, flip=1):
    """An irregular web in a corner (x, y), opening down and to the side (flip 1 = to the right), and its tenant."""
    c = k.c
    c.set_source_rgba(1, 1, 1, 0.62); c.set_line_width(1.2)
    angs = [0.05, 0.36, 0.62, 1.02, 1.30, 1.52]
    lens = [150, 118, 162, 104, 140, 96]
    ends = []
    for a, L in zip(angs, lens):
        ex, ey = x + flip * math.cos(a) * L * s, y + math.sin(a) * L * s
        ends.append((a, L)); c.move_to(x, y); c.line_to(ex, ey); c.stroke()
    for f in (0.34, 0.60, 0.86):
        for i in range(len(ends) - 1):
            (a0, L0), (a1, L1) = ends[i], ends[i + 1]
            p0 = (x + flip * math.cos(a0) * L0 * f * s, y + math.sin(a0) * L0 * f * s)
            p1 = (x + flip * math.cos(a1) * L1 * f * s, y + math.sin(a1) * L1 * f * s)
            m = ((p0[0] + p1[0]) / 2 - flip * 5 * s, (p0[1] + p1[1]) / 2 - 5 * s)      # each strand sags toward the corner
            if (i + int(f * 10)) % 5 == 3:
                continue                                                 # a torn cell: nobody maintains it
            c.move_to(*p0); c.curve_to(m[0], m[1], m[0], m[1], p1[0], p1[1]); c.stroke()
    spider(k, x + flip * 74 * s, y + 96 * s, s * 1.5, thread=24)


def kevin(k, x, y, s=1.0, pose="sit", seed=70, final="FINAL (3)", final_size=15, lit=1.0, tilt=TILT, urgent=False, watch=False):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    if pose == "sit":
        hip = -8                                                         # on the floor: the knees out and up, the feet
        for sx in (-1, 1):                                               # sticking out sideways
            _bone(k, sx * 14, hip, sx * 66, hip - 40, seed=seed); _bone(k, sx * 66, hip - 40, sx * 98, hip + 4, seed=seed)
            c.save(); c.translate(sx * 104, hip + 2); c.rotate(sx * 0.5)
            ellipse(k, sx * 8, -6, 8, 15, BONE, seed + 40 + sx, shadow=False, lw=2); c.restore()
    else:
        hip = -104
        _bone(k, -14, hip, -16, hip + 52, seed=seed); _bone(k, -16, hip + 52, -18, -6, seed=seed)
        _bone(k, 14, hip, 16, hip + 52, seed=seed); _bone(k, 16, hip + 52, 18, -6, seed=seed)
        for sx in (-1, 1):
            ellipse(k, sx * 24, -3, 15, 6, BONE, seed + 40 + sx, shadow=False, lw=2)
    _bone(k, 0, hip, 0, hip - 132, 8, seed=seed)
    for i in range(4):
        yy = hip - 54 - i * 19
        for col, lw in ((INK, 7), (BONE, 4)):
            c.set_source_rgb(*col); c.set_line_width(lw)
            c.move_to(-28 + i * 2, yy + 8); c.curve_to(-22, yy - 6, 22, yy - 6, 28 - i * 2, yy + 8); c.stroke()
    ellipse(k, 0, hip - 4, 28, 13, BONE, seed + 1)
    sh = hip - 124
    fy = sh + 70                                                         # the file clutched to his chest
    fw, fh = max(116, final_size * 7.7), 66
    for sx in (-1, 1):                                                   # elbows out and up: protecting it
        _bone(k, sx * 30, sh, sx * 72, sh + 40, seed=seed); _bone(k, sx * 72, sh + 40, sx * (fw / 2 + 1), fy + 4, seed=seed)
    file_sheet(k, 0, fy, fw, fh, "", seed + 2, rot=-0.06)
    text(k, final, 0, fy + 5, final_size, INK)
    c.set_source_rgb(*INK); c.set_line_width(1.3)                        # the paper creased under his grip
    for sx in (-1, 1):
        for j in (-1, 0, 1):
            c.move_to(sx * (fw / 2 - 12), fy + 4 + j * 9); c.line_to(sx * (fw / 2 - 23), fy + 4 + j * 15); c.stroke()
    for sx in (-1, 1):                                                   # four long finger bones over each edge
        for j in range(4):
            _bone(k, sx * (fw / 2 + 3), fy - 12 + j * 9, sx * (fw / 2 - 13), fy - 10 + j * 9, 4, seed=seed)
    if urgent:
        c.save(); c.translate(-fw / 2 + 22, fy - fh / 2 + 1); c.rotate(-0.14)
        rect(k, -17, -10, 34, 20, NOTE, seed + 30, shadow=False, lw=1.4); text(k, "URGENT", 0, 1, 6.5, (0.7, 0.1, 0.1)); c.restore()
    if watch:
        c.save(); c.translate(-63, sh + 46); c.rotate(-0.75)
        rect(k, -7, -11, 14, 22, (0.35, 0.25, 0.18), seed + 31, shadow=False, lw=1.3)
        ellipse(k, 0, 0, 8, 8, (0.92, 0.9, 0.82), seed + 32, shadow=False, lw=1.3)
        c.set_source_rgb(*INK); c.set_line_width(1.1); c.move_to(0, 0); c.line_to(0, -5); c.move_to(0, 0); c.line_to(3.5, 1); c.stroke()
        c.restore()
    cut(k, [(-24, sh - 6), (-4, sh - 12), (-9, sh + 12)], SHIRT, shadow=False, lw=2)
    cut(k, [(24, sh - 6), (4, sh - 12), (9, sh + 12)], SHIRT, shadow=False, lw=2)
    cut(k, [(-5, sh - 8), (5, sh - 8), (8, sh + 14), (1, sh + 21), (-6, sh + 13)], TIE, shadow=False, lw=2)
    c.set_source_rgb(*LANYARD); c.set_line_width(3.2)
    c.move_to(-15, sh - 6); c.line_to(22, sh + 8); c.stroke()
    c.move_to(15, sh - 6); c.line_to(30, sh + 8); c.stroke()
    c.save(); c.translate(26, sh + 12); c.rotate(0.10); badge(k, -28, 0, 56); c.restore()   # over the file's top corner,
    c.restore()                                                                          # clear of the words
    top = hip - 186
    skull(k, x, y + top * s, s, seed, lit, tilt)
    return {"head": (x, y + top * s)}


def sheet(out):
    import pt_canon_sheets as ls
    import rush_v3 as rv
    import canon_hands
    import kevin_v1
    t, wrap, box, clip, GREY = ls.t, ls.wrap, ls.box, ls.clip, ls.GREY
    surf, c, k = ls.base("KEVIN", "Intern · dead outside, still professionally motivated · v2")
    DARK = (0.11, 0.11, 0.13)
    box(c, 20, 76, 250, 470, fill=DARK)
    clip(c, 20, 76, 250, 470); corner_web(k, 20, 76, 1.0); kevin(k, 145, 512, 0.96, "sit"); c.restore()
    t(c, "IN THE CAVE · WAITING", 28, 540, 8.5, bold=True, col=(1, 1, 1))
    t(c, "HEIGHT LINE-UP", 290, 92, 10, bold=True)
    box(c, 290, 100, 330, 250)
    clip(c, 290, 100, 330, 250)
    with canon_hands.people():
        rv.rush(k, 400, 336, 0.62, "stand", "neutral")
    kevin(k, 520, 336, 0.58, "stand")
    c.restore()
    t(c, "RUSH v3 · KEVIN v2 (same scale: RUSH's height)", 296, 345, 8.5, col=GREY)
    t(c, "THE REVEAL: darkness → lamp → the smile → nobody moves", 640, 92, 10, bold=True)
    for i, (lbl, lit, beam) in enumerate((("dark", 0.0, 0), ("the lamp arrives", 0.45, 1), ("the smile", 1.0, 2), ("hold (awkward silence)", 1.0, 2))):
        x, y = 640 + i * 136, 100
        box(c, x, y, 130, 150, None, fill=DARK); t(c, lbl, x + 5, y + 144, 8.5, col=(0.8, 0.8, 0.8))
        clip(c, x, y, 130, 134)
        if beam:
            c.set_source_rgba(1.0, 0.95, 0.6, 0.16 if beam == 1 else 0.32)
            c.move_to(x - 10, y + 134); c.line_to(x + 130, y + (70 if beam == 1 else 0)); c.line_to(x + 130, y + 134); c.fill()
        kevin(k, x + 66, y + 150, 0.50, "sit", lit=lit)
        if i == 0:
            c.set_source_rgba(0.05, 0.05, 0.07, 0.78); c.rectangle(x, y, 130, 134); c.fill()
        c.restore()
    t(c, "WHAT STAYS HIS (alive or not)", 640, 268, 10, bold=True)
    box(c, 640, 276, 538, 96)
    clip(c, 640, 276, 538, 96)
    c.save(); c.translate(662, 292); c.rotate(-0.06); badge(k, 0, 0, 84); c.restore()
    cut(k, [(800, 294), (826, 286), (820, 318)], SHIRT, shadow=False, lw=2)
    cut(k, [(866, 294), (840, 286), (846, 318)], SHIRT, shadow=False, lw=2)
    cut(k, [(827, 292), (839, 292), (844, 330), (834, 340), (825, 328)], TIE, shadow=False, lw=2)
    file_sheet(k, 960, 314, 96, 56, "", 94, rot=-0.05); text(k, "FINAL (3)", 960, 316, 14, INK)
    c.save(); c.translate(1090, 312)
    rect(k, -30, -18, 60, 36, NOTE, 95, shadow=False, lw=1.6); text(k, "URGENT", 0, 1, 12, (0.7, 0.1, 0.1)); c.restore()
    c.restore()
    t(c, "INTERN, and TEMPORARY", 668, 366, 8.5, col=GREY); t(c, "collar, short green tie", 790, 366, 8.5, col=GREY)
    t(c, "FINAL (3), never let go", 918, 366, 8.5, col=GREY); t(c, "optional: close-ups", 1052, 366, 8.5, col=GREY)
    t(c, "POSES", 290, 380, 10, bold=True)
    cells = (("sit · the cave, his tenant", "sit", {}, True), ("stand", "stand", {}, False),
             ("extras: URGENT, a stopped watch", "sit", dict(urgent=True, watch=True), True))
    for i, (lbl, pose, kw, dark) in enumerate(cells):
        x, y = 290 + i * 150, 388
        box(c, x, y, 144, 200, None, fill=DARK if dark else (1, 1, 1))
        t(c, lbl, x + 5, y + 194, 7.6, col=(0.8, 0.8, 0.8) if dark else GREY)
        clip(c, x, y, 144, 186)
        if i == 0:
            corner_web(k, x + 144, y, 0.55, flip=-1)
        kevin(k, x + 72, y + (176 if pose == "sit" else 180), 0.52, pose, **kw)
        c.restore()
    x, y = 290 + 3 * 150, 388
    box(c, x, y, 144, 200, "phone size: plain · extras")
    kevin(k, x + 40, y + 120, 0.24, "sit"); kevin(k, x + 104, y + 120, 0.24, "sit", urgent=True, watch=True)
    t(c, "COLOURS", 290, 612, 10, bold=True)
    for i, (nm, col) in enumerate((("bone", BONE), ("sockets", SOCKET), ("lanyard", LANYARD), ("tie", TIE), ("collar", SHIRT), ("note", NOTE), ("cave", DARK))):
        x = 290 + i * 66
        c.set_source_rgb(*col); c.rectangle(x, 620, 58, 30); c.fill()
        c.set_source_rgb(0.8, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, 620, 58, 30); c.stroke()
        t(c, nm, x, 664, 8.5, bold=True); t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 676, 7.5, col=GREY)
    wrap(c, "WHO HE IS — The intern who was sent to Downloads for the final, sat down to wait five minutes, and is still "
            "there. Not a ghost and not a warning: an employee. He is dead outside and still professionally motivated. "
            "What happened to him is Pam's story to tell in a later episode (about 17).", 290, 704, 9.5, 600)
    wrap(c, "RULES — Never blinks. Never stops smiling. Never moves on his own (the light moves, the camera moves). Never "
            "lets go of the file. Never explains what happened. Always looks ready to help: the head tilted 10°. "
            "Everyone treats his condition as an ordinary administrative inconvenience. Nothing over the skull; the "
            "words FINAL (3) never covered; the web in a corner, never a halo.", 900, 400, 9.5, 280)
    wrap(c, "RUNNING GAGS (from the review, not canon until used) — restructuring: still holding FINAL (3). AI replaces "
            "staff: still an intern. Performance review: exceeds expectations in patience. HR finds him: internship "
            "extended.", 900, 560, 9.5, 280, col=GREY)
    t(c, "WHAT CHANGED (v1 → v2)", 20, 580, 10, bold=True)
    box(c, 20, 588, 250, 176, fill=DARK)
    clip(c, 20, 588, 250, 176)
    kevin_v1.kevin(k, 80, 744, 0.52, "sit"); kevin(k, 192, 748, 0.52, "sit")
    c.restore()
    t(c, "v1", 70, 604, 9, col=(0.8, 0.8, 0.8)); t(c, "v2", 188, 604, 9, col=(0.8, 0.8, 0.8))
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1] if len(sys.argv) > 1 else "uptimez-kevin-v2-sheet.png")
