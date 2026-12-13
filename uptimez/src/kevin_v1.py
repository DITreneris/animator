"""KEVIN v1, the canon intern (9 Dec 2026): the skeleton behind the DOWNLOADS door, still holding FINAL (3).

Tomas: "KEVIN kanon pasidarysim ir itrauksim i istorija ateityje, kad PAM pasakotu, kas atsitiko KEVIN" (about
episode 17). So he is a character, not a prop: the things that will let a living KEVIN be recognised later are fixed
here: the INTERN badge on the green lanyard (the Day One staff badge, mini mark), a loose shirt collar with a short
green tie, and FINAL (3) held with both hands. Built on dlx_kit.kevin (v10's drawing) to the Don v4 sheet standard: the
skull a third of the figure, a friendly face (round sockets with a highlight, a smile, never damaged), no prop over it.
kevin(k, x, y, s, pose): pose "sit" (y = the seat) or "stand" (y = the feet). Sheet: python3 kevin_v1.py OUT.png"""
import math
import sys
import cairo
import kit
from kit import INK, rect, ellipse, cut, text, file_sheet
import brand
import don_v4 as dv

BONE = (0.97, 0.95, 0.88)
SOCKET = (0.18, 0.16, 0.16)
LANYARD = (0.17, 0.71, 0.45)
TIE = (0.20, 0.55, 0.40)
SHIRT = (0.95, 0.95, 0.97)


def _bone(k, x0, y0, x1, y1, w=9, seed=70):
    c = k.c
    c.set_line_cap(1)
    c.set_source_rgb(*INK); c.set_line_width(w + 4); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    c.set_source_rgb(*BONE); c.set_line_width(w); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    for (px, py) in ((x0, y0), (x1, y1)):
        ellipse(k, px, py, w * 0.75, w * 0.75, BONE, seed + int(px) % 50, shadow=False, lw=2)


def skull(k, x, y, r=1.0, seed=70, lit=1.0, jaw=0.0):
    """(x, y) = the skull's centre; r scales it (1 = 56 px wide). jaw 0..1 drops the jaw (a gasp)."""
    c = k.c
    c.save(); c.translate(x, y); c.scale(r, r)
    cut(k, [(-22, 30), (22, 30), (20, 50 + 10 * jaw), (-20, 50 + 10 * jaw)], BONE, shadow=False, lw=2.2)   # the jaw
    ellipse(k, 0, 0, 56, 52, BONE, seed + 4)
    for sx in (-20, 20):
        ellipse(k, sx, -4, 14, 16, SOCKET, seed + 5 + sx, shadow=False, lw=1.6)
        ellipse(k, sx + 4, -9, 4, 4, (1, 1, 1), seed + 6 + sx, shadow=False, outline=False)
    c.set_source_rgb(*INK); c.set_line_width(2.6); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(-5, 20); c.line_to(0, 12); c.line_to(5, 20); c.stroke()                 # the nose
    c.arc(0, 26, 24, 0.30, math.pi - 0.30); c.stroke()                               # the smile
    for i in range(-2, 3):                                                           # teeth
        c.move_to(i * 8, 44 + (2 - abs(i)) * 1.2); c.line_to(i * 8, 36 + (2 - abs(i)) * 1.2); c.stroke()
    c.restore()
    if lit < 1.0:
        c.save(); c.set_source_rgba(0.05, 0.05, 0.07, 0.55 * (1 - lit)); c.arc(x, y, 62 * r, 0, 2 * math.pi); c.fill(); c.restore()


def kevin(k, x, y, s=1.0, pose="sit", seed=70, cobwebs=False, final="FINAL (3)", final_size=15, lit=1.0, jaw=0.0):
    c = k.c
    top = -184 if pose == "sit" else -288                                # the skull's centre above the origin
    if cobwebs:                                                          # behind the skull, never across it
        c.set_source_rgba(1, 1, 1, 0.7); c.set_line_width(1.2)
        for i in range(6):
            a = -math.pi / 2 - 0.8 + i * 0.32
            c.move_to(x, y + top * s); c.line_to(x + math.cos(a) * 170 * s, y + top * s + math.sin(a) * 170 * s); c.stroke()
        for r in (60, 110, 160):
            c.arc(x, y + top * s, r * s, -math.pi / 2 - 0.8, -math.pi / 2 + 0.8); c.stroke()
    c.save(); c.translate(x, y); c.scale(s, s)
    if pose == "sit":
        hip = 0
        _bone(k, -14, 0, -44, -50, seed=seed); _bone(k, -44, -50, -64, 8, seed=seed)      # knees up
        _bone(k, 14, 0, 44, -50, seed=seed); _bone(k, 44, -50, 66, 8, seed=seed)
    else:
        hip = -104
        _bone(k, -14, hip, -16, hip + 52, seed=seed); _bone(k, -16, hip + 52, -18, -6, seed=seed)
        _bone(k, 14, hip, 16, hip + 52, seed=seed); _bone(k, 16, hip + 52, 18, -6, seed=seed)
        for sx in (-1, 1):                                               # feet
            ellipse(k, sx * 24, -3, 15, 6, BONE, seed + 40 + sx, shadow=False, lw=2)
    _bone(k, 0, hip, 0, hip - 132, 8, seed=seed)                         # the spine
    for i in range(4):                                                   # ribs
        yy = hip - 54 - i * 19
        for col, lw in ((INK, 7), (BONE, 4)):
            c.set_source_rgb(*col); c.set_line_width(lw)
            c.move_to(-28 + i * 2, yy + 8); c.curve_to(-22, yy - 6, 22, yy - 6, 28 - i * 2, yy + 8); c.stroke()
    ellipse(k, 0, hip - 4, 28, 13, BONE, seed + 1)                       # the pelvis
    sh = hip - 124
    fy = sh + 100                                                        # the file's centre, in the lap
    fw = max(112, final_size * 7.4)
    _bone(k, -30, sh, -58, sh + 60, seed=seed); _bone(k, -58, sh + 60, -fw / 2 + 2, fy, seed=seed)   # both hands on the file
    _bone(k, 30, sh, 58, sh + 60, seed=seed); _bone(k, 58, sh + 60, fw / 2 - 2, fy, seed=seed)
    file_sheet(k, 0, fy, fw, 92, "", seed + 2, rot=-0.05)
    text(k, final, 0, fy + 4, final_size, INK)
    for sx in (-1, 1):                                                   # finger bones over the sheet's edges only:
        for j in range(3):                                               # the words stay clear
            _bone(k, sx * (fw / 2 + 2), fy - 10 + j * 9, sx * (fw / 2 - 9), fy - 9 + j * 9, 4, seed=seed)
    # what stays his when he is alive again: the collar, the short green tie, the lanyard and the INTERN badge
    cut(k, [(-24, sh - 6), (-4, sh - 12), (-9, sh + 12)], SHIRT, shadow=False, lw=2)
    cut(k, [(24, sh - 6), (4, sh - 12), (9, sh + 12)], SHIRT, shadow=False, lw=2)
    cut(k, [(-5, sh - 8), (5, sh - 8), (8, sh + 14), (1, sh + 21), (-6, sh + 13)], TIE, shadow=False, lw=2)
    c.set_source_rgb(*LANYARD); c.set_line_width(3.2)
    c.move_to(-15, sh - 6); c.line_to(-30, sh + 22); c.stroke()
    c.move_to(15, sh - 6); c.line_to(-24, sh + 22); c.stroke()
    c.save(); c.translate(-27, sh + 26); c.rotate(-0.10); dv.staff_badge(k, "INTERN", -23, 0, 46, 9); c.restore()
    c.restore()
    skull(k, x, y + top * s, s, seed, lit, jaw)
    return {"head": (x, y + top * s)}


def sheet(out):
    import pt_canon_sheets as ls
    import rush_v3 as rv
    import canon_hands
    c0, t, wrap, box, clip, GREY = None, ls.t, ls.wrap, ls.box, ls.clip, ls.GREY
    surf, c, k = ls.base("KEVIN", "Intern · sent for the final, still holding it · v1")
    DARK = (0.11, 0.11, 0.13)
    box(c, 20, 76, 250, 470, fill=DARK)
    clip(c, 20, 76, 250, 470); kevin(k, 145, 505, 1.30, "sit", cobwebs=True); c.restore()
    t(c, "IN THE CAVE · SITTING", 28, 540, 8.5, bold=True, col=(1, 1, 1))
    t(c, "HEIGHT LINE-UP", 290, 92, 10, bold=True)
    box(c, 290, 100, 330, 250)
    clip(c, 290, 100, 330, 250)
    with canon_hands.people():
        rv.rush(k, 400, 336, 0.62, "stand", "neutral")
    kevin(k, 520, 336, 0.58, "stand")
    c.restore()
    t(c, "RUSH v3 · KEVIN v1 (same scale: RUSH's height)", 296, 345, 8.5, col=GREY)
    t(c, "THE FACE", 640, 92, 10, bold=True)
    for i, (lbl, lit, jaw) in enumerate((("smile (always)", 1.0, 0.0), ("before the lamp finds him", 0.25, 0.0),
                                         ("in the beam", 1.0, 0.0), ("jaw drop (not used yet)", 1.0, 1.0))):
        x, y = 640 + i * 136, 100
        box(c, x, y, 130, 120, lbl, fill=DARK if i in (1, 2) else (1, 1, 1))
        if i in (1, 2):
            t(c, lbl, x + 5, y + 114, 8.5, col=(0.8, 0.8, 0.8))
        clip(c, x, y, 130, 104)
        if i == 2:
            c.set_source_rgba(1.0, 0.95, 0.6, 0.35); c.move_to(x, y + 104); c.line_to(x + 130, y + 10); c.line_to(x + 130, y + 104); c.fill()
        skull(k, x + 65, y + 50, 0.78, 70, lit, jaw)
        c.restore()
    t(c, "WHAT STAYS HIS (alive or not)", 640, 248, 10, bold=True)
    box(c, 640, 256, 538, 94)
    clip(c, 640, 256, 538, 94)
    c.save(); c.translate(700, 290); c.rotate(-0.08); dv.staff_badge(k, "INTERN", -30, 0, 60, 12); c.restore()
    cut(k, [(800, 276), (826, 268), (820, 300)], SHIRT, shadow=False, lw=2)
    cut(k, [(866, 276), (840, 268), (846, 300)], SHIRT, shadow=False, lw=2)
    cut(k, [(827, 274), (839, 274), (844, 312), (834, 322), (825, 310)], TIE, shadow=False, lw=2)
    file_sheet(k, 960, 296, 96, 58, "", 94, rot=-0.05); text(k, "FINAL (3)", 960, 298, 14, INK)
    c.restore()
    t(c, "badge on a green lanyard", 664, 344, 8.5, col=GREY); t(c, "collar, short green tie", 790, 344, 8.5, col=GREY)
    t(c, "FINAL (3), both hands", 918, 344, 8.5, col=GREY)
    t(c, "POSES", 290, 380, 10, bold=True)
    for i, (lbl, pose, kw) in enumerate((("sit · the cave", "sit", dict(cobwebs=True)), ("stand", "stand", {}),
                                         ("sit · dim", "sit", dict(lit=0.25)), ("phone size (270 px tile)", "sit", {}))):
        x, y = 290 + i * 150, 388
        box(c, x, y, 144, 200, None, fill=DARK if i in (0, 2) else (1, 1, 1))
        t(c, lbl, x + 5, y + 194, 8.5, col=(0.8, 0.8, 0.8) if i in (0, 2) else GREY)
        clip(c, x, y, 144, 186)
        if i == 3:
            kevin(k, x + 72, y + 130, 0.30, "sit")
        else:
            kevin(k, x + 72, y + (166 if pose == "sit" else 180), 0.62 if pose == "sit" else 0.52, pose, **kw)
        c.restore()
    t(c, "COLOURS", 290, 612, 10, bold=True)
    for i, (nm, col) in enumerate((("bone", BONE), ("sockets", SOCKET), ("lanyard", LANYARD), ("tie", TIE), ("collar", SHIRT), ("cave", DARK))):
        x = 290 + i * 66
        c.set_source_rgb(*col); c.rectangle(x, 620, 58, 30); c.fill()
        c.set_source_rgb(0.8, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, 620, 58, 30); c.stroke()
        t(c, nm, x, 664, 8.5, bold=True); t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 676, 7.5, col=GREY)
    wrap(c, "WHO HE IS — The intern who was sent to Downloads for the final and is still there, holding FINAL (3). Friendly, "
            "patient, proud of his file. What happened to him is Pam's story to tell in a later episode (about 17).",
         290, 704, 9.5, 600)
    wrap(c, "RULES — Always smiling; round sockets with a highlight; never damaged, never scary. Nothing over the skull "
            "(cobwebs behind it). The badge reads INTERN, never his name. He does not move on his own; the light moves "
            "over him. A head a third of the figure; RUSH's height standing.", 900, 612, 9.5, 280)
    t(c, "WHAT CHANGED (v10 → v1)", 20, 580, 10, bold=True)
    box(c, 20, 588, 250, 176, fill=DARK)
    clip(c, 20, 588, 250, 176)
    import dlx_kit
    dlx_kit.kevin(k, 80, 738, 0.62, cobwebs=False); kevin(k, 192, 742, 0.62, "sit")
    c.restore()
    t(c, "v10", 70, 604, 9, col=(0.8, 0.8, 0.8)); t(c, "v1", 188, 604, 9, col=(0.8, 0.8, 0.8))
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1] if len(sys.argv) > 1 else "uptimez-kevin-v1-sheet.png")
