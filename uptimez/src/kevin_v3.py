"""KEVIN v3 (9 Dec 2026), after the second outside review: v2 "tapo pernelyg mielas, vaikiskas" (two highlights per
socket = kawaii, a puppy's head tilt, a sitting baby's legs, a nappy for a pelvis, teddy-bear feet). v3 = v1's face
and v2's props on an adult's body: deadpan, a forgotten employee, not a mascot. The situation is funny, not he.
- the skull upright and a little angular: cheekbones, a squarer jaw, sockets a little smaller with ONE small highlight,
  a restrained row of teeth for a grin;
- an adult's skeleton to RUSH's proportions: collarbones, shoulders and elbows low, a pelvis with its two openings;
- sitting like a grown man who sat down to wait: one knee up, the other leg out along the floor, long angular feet;
- the file on his lap, both hands on its lower corners, the words clear; the INTERN / TEMPORARY badge, the collar and
  the green tie, the corner web with its spider and the reveal by light are kept from v2. No more accessories.
kevin(k, x, y, s, pose): "sit" (y = the floor) or "stand" (y = the feet). Sheet: python3 kevin_v3.py OUT.png"""
import math
import sys
import kit
from kit import INK, ellipse, cut, text, file_sheet
from kevin_v1 import BONE, SOCKET, LANYARD, TIE, SHIRT, _bone
from kevin_v2 import badge, corner_web


def skull(k, x, y, r=1.0, seed=70, lit=1.0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(r, r)
    cut(k, [(-25, 28), (25, 28), (22, 54), (-22, 54)], BONE, shadow=False, lw=2.2)                # a squarer jaw
    cut(k, [(-38, -50), (-14, -58), (14, -58), (38, -50), (52, -24), (51, 6), (45, 22), (29, 32), (-29, 32), (-45, 22),
            (-51, 6), (-52, -24)], BONE, lw=2.6)                                                   # cheekbones, not a ball
    for sx in (-20, 20):
        ellipse(k, sx, -6, 12.5, 14.5, SOCKET, seed + 5 + sx, shadow=False, lw=1.6)
        ellipse(k, sx + 3.5, -10, 2.8, 2.8, (1, 1, 1), seed + 6 + sx, shadow=False, outline=False)   # one small highlight
    c.set_source_rgb(*INK); c.set_line_width(2.4); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(-4.5, 19); c.line_to(0, 12); c.line_to(4.5, 19); c.stroke()
    c.move_to(-21, 38); c.curve_to(-10, 41, 10, 41, 21, 38); c.stroke()                            # the grin: his teeth
    for i in range(-2, 3):
        c.move_to(i * 8.4, 33.5); c.line_to(i * 8.4, 46); c.stroke()
    c.set_line_width(1.6)
    for sx in (-1, 1):                                                                             # under each cheekbone
        c.move_to(sx * 41, 16); c.line_to(sx * 32, 25); c.stroke()
    c.restore()
    if lit < 1.0:
        c.save(); c.set_source_rgba(0.05, 0.05, 0.07, 0.62 * (1 - lit)); c.arc(x, y, 64 * r, 0, 2 * math.pi); c.fill(); c.restore()


def _foot(k, x, y, ang, L=36):
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang)
    cut(k, [(-5, -6), (L, -3), (L + 5, 3), (-5, 6)], BONE, shadow=False, lw=2.0)                    # long and angular
    c.restore()


def kevin(k, x, y, s=1.0, pose="sit", seed=70, final="FINAL (3)", final_size=15, lit=1.0):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    if pose == "sit":
        hip = -14
        _bone(k, 14, hip, 72, hip - 6, seed=seed); _bone(k, 72, hip - 6, 126, hip + 6, seed=seed)   # one leg out along the floor,
        _foot(k, 128, hip + 6, -math.pi / 2 + 0.25)                                                 # the toes up
        _bone(k, -14, hip, -80, hip - 74, seed=seed); _bone(k, -80, hip - 74, -88, hip + 6, seed=seed)   # one knee up, beside the file,
        _foot(k, -90, hip + 8, math.pi - 0.06)                                                      # the foot flat
    else:
        hip = -108
        for sx in (-1, 1):
            _bone(k, sx * 14, hip, sx * 16, hip + 54, seed=seed); _bone(k, sx * 16, hip + 54, sx * 17, -8, seed=seed)
            _foot(k, sx * 17, -6, 0.0 if sx > 0 else math.pi, 30)
    _bone(k, 0, hip, 0, hip - 126, 8, seed=seed)                          # the spine
    cut(k, [(-31, hip - 14), (-18, hip - 25), (0, hip - 18), (18, hip - 25), (31, hip - 14), (23, hip + 3), (9, hip + 11),
            (0, hip + 4), (-9, hip + 11), (-23, hip + 3)], BONE, shadow=False, lw=2.2)              # a pelvis, not an oval
    for sx in (-1, 1):
        ellipse(k, sx * 12, hip - 5, 5, 6, SOCKET, seed + 60 + sx, shadow=False, lw=1.2)
    for i in range(4):                                                    # ribs
        yy = hip - 52 - i * 18
        for col, lw in ((INK, 7), (BONE, 4)):
            c.set_source_rgb(*col); c.set_line_width(lw)
            c.move_to(-27 + i * 2, yy + 8); c.curve_to(-21, yy - 6, 21, yy - 6, 27 - i * 2, yy + 8); c.stroke()
    sh = hip - 122
    _bone(k, -34, sh + 2, 34, sh + 2, 7, seed=seed)                       # collarbones: shoulders, low and level
    fy = sh + 68
    fw, fh = max(112, final_size * 7.5), 64
    for sx in (-1, 1):                                                    # the elbows down by his ribs, the hands on
        _bone(k, sx * 34, sh + 2, sx * 58, sh + 50, seed=seed)            # the file's lower corners
        _bone(k, sx * 58, sh + 50, sx * (fw / 2 - 6), fy + fh / 2 + 2, seed=seed)
    file_sheet(k, 0, fy, fw, fh, "", seed + 2, rot=-0.04)
    text(k, final, 0, fy + 4, final_size, INK)
    for sx in (-1, 1):                                                    # finger bones up over the lower corners
        for j in range(4):
            xx = sx * (fw / 2 - 5 - j * 7)
            _bone(k, xx, fy + fh / 2 + 3, xx - sx * 1.5, fy + fh / 2 - 9, 4, seed=seed)
    cut(k, [(-24, sh - 8), (-4, sh - 14), (-9, sh + 10)], SHIRT, shadow=False, lw=2)
    cut(k, [(24, sh - 8), (4, sh - 14), (9, sh + 10)], SHIRT, shadow=False, lw=2)
    cut(k, [(-5, sh - 10), (5, sh - 10), (8, sh + 12), (1, sh + 19), (-6, sh + 11)], TIE, shadow=False, lw=2)
    c.set_source_rgb(*LANYARD); c.set_line_width(3.2)
    c.move_to(-15, sh - 8); c.line_to(-34, sh + 10); c.stroke()
    c.move_to(15, sh - 8); c.line_to(-22, sh + 10); c.stroke()
    c.save(); c.translate(-28, sh + 13); c.rotate(-0.07); badge(k, -26, 0, 52, name="KEVIN"); c.restore()
    c.restore()
    top = sh - 58
    skull(k, x, y + top * s, s, seed, lit)
    return {"head": (x, y + top * s)}


def sheet(out):
    import pt_canon_sheets as ls
    import rush_v3 as rv
    import canon_hands
    import kevin_v1, kevin_v2
    t, wrap, box, clip, GREY = ls.t, ls.wrap, ls.box, ls.clip, ls.GREY
    c0 = None
    surf, c, k = ls.base("KEVIN", "Intern · a forgotten employee, still waiting with the final · v3")
    DARK = (0.11, 0.11, 0.13)
    box(c, 20, 76, 250, 470, fill=DARK)
    clip(c, 20, 76, 250, 470); corner_web(k, 20, 76, 1.0); kevin(k, 136, 520, 0.92, "sit"); c.restore()
    t(c, "IN THE CAVE · WAITING", 28, 540, 8.5, bold=True, col=(1, 1, 1))
    t(c, "HEIGHT LINE-UP", 290, 92, 10, bold=True)
    box(c, 290, 100, 330, 250)
    clip(c, 290, 100, 330, 250)
    with canon_hands.people():
        rv.rush(k, 400, 336, 0.62, "stand", "neutral")
    kevin(k, 520, 336, 0.60, "stand")
    c.restore()
    t(c, "RUSH v3 · KEVIN v3 (same scale, an adult's build)", 296, 345, 8.5, col=GREY)
    t(c, "THE REVEAL: darkness → lamp → he is there → nobody moves", 640, 92, 10, bold=True)
    for i, (lbl, lit, beam) in enumerate((("dark", 0.0, 0), ("the lamp arrives", 0.45, 1), ("he is there", 1.0, 2), ("hold (nobody asks)", 1.0, 2))):
        x, y = 640 + i * 136, 100
        box(c, x, y, 130, 150, None, fill=DARK); t(c, lbl, x + 5, y + 144, 8.5, col=(0.8, 0.8, 0.8))
        clip(c, x, y, 130, 134)
        if beam:
            c.set_source_rgba(1.0, 0.95, 0.6, 0.16 if beam == 1 else 0.32)
            c.move_to(x - 10, y + 134); c.line_to(x + 130, y + (70 if beam == 1 else 0)); c.line_to(x + 130, y + 134); c.fill()
        kevin(k, x + 62, y + 132, 0.44, "sit", lit=lit)
        if i == 0:
            c.set_source_rgba(0.05, 0.05, 0.07, 0.78); c.rectangle(x, y, 130, 134); c.fill()
        c.restore()
    t(c, "WHAT STAYS HIS (alive or not)", 640, 268, 10, bold=True)
    box(c, 640, 276, 538, 96)
    clip(c, 640, 276, 538, 96)
    c.save(); c.translate(672, 290); c.rotate(-0.06); badge(k, 0, 0, 84, name="KEVIN"); c.restore()
    cut(k, [(850, 294), (876, 286), (870, 318)], SHIRT, shadow=False, lw=2)
    cut(k, [(916, 294), (890, 286), (896, 318)], SHIRT, shadow=False, lw=2)
    cut(k, [(877, 292), (889, 292), (894, 330), (884, 340), (875, 328)], TIE, shadow=False, lw=2)
    file_sheet(k, 1060, 314, 110, 58, "", 94, rot=-0.04); text(k, "FINAL (3)", 1060, 316, 15, INK)
    c.restore()
    t(c, "INTERN, and TEMPORARY", 676, 366, 8.5, col=GREY); t(c, "collar, short green tie", 838, 366, 8.5, col=GREY)
    t(c, "FINAL (3), never let go", 1010, 366, 8.5, col=GREY)
    t(c, "POSES", 290, 380, 10, bold=True)
    for i, (lbl, pose, dark) in enumerate((("sit · the cave, his tenant", "sit", True), ("stand", "stand", False), ("sit · on white", "sit", False))):
        x, y = 290 + i * 150, 388
        box(c, x, y, 144, 200, None, fill=DARK if dark else (1, 1, 1))
        t(c, lbl, x + 5, y + 194, 8.5, col=(0.8, 0.8, 0.8) if dark else GREY)
        clip(c, x, y, 144, 186)
        if i == 0:
            corner_web(k, x + 144, y, 0.5, flip=-1)
        kevin(k, x + (68 if pose == "sit" else 72), y + (178 if pose == "sit" else 180), 0.50 if pose == "sit" else 0.50, pose)
        c.restore()
    x, y = 290 + 3 * 150, 388
    box(c, x, y, 144, 200, "phone size (270 px tile)")
    kevin(k, x + 66, y + 130, 0.30, "sit")
    t(c, "COLOURS", 290, 612, 10, bold=True)
    for i, (nm, col) in enumerate((("bone", BONE), ("sockets", SOCKET), ("lanyard", LANYARD), ("tie", TIE), ("collar", SHIRT), ("cave", DARK))):
        x = 290 + i * 66
        c.set_source_rgb(*col); c.rectangle(x, 620, 58, 30); c.fill()
        c.set_source_rgb(0.8, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, 620, 58, 30); c.stroke()
        t(c, nm, x, 664, 8.5, bold=True); t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 676, 7.5, col=GREY)
    wrap(c, "WHO HE IS — The intern who was sent to Downloads for the final, sat down to wait, and is still there: motionless, "
            "patient, professionally obedient, unaware that anything is odd. He does not try to be funny. What is funny is "
            "that he exists and nobody asks. What happened to him is Pam's story to tell in a later episode (about 17).",
         290, 704, 9.5, 600)
    wrap(c, "RULES — Deadpan, never cute: the skull upright, one small highlight per socket, no head tilt, no baby "
            "proportions, no teddy-bear pose; and never horror. Never blinks, never moves on his own (the light and the "
            "camera move), never lets go of the file, never explains. His grin is his teeth. Everyone treats his "
            "condition as an ordinary administrative inconvenience. Nothing over the skull; FINAL (3) never covered; "
            "the web in a corner. No more accessories.", 900, 400, 9.5, 280)
    t(c, "WHAT CHANGED (v1 → v2 → v3)", 20, 580, 10, bold=True)
    box(c, 20, 588, 250, 176, fill=DARK)
    clip(c, 20, 588, 250, 176)
    kevin_v1.kevin(k, 52, 748, 0.32, "sit"); kevin_v2.kevin(k, 128, 750, 0.30, "sit"); kevin(k, 206, 752, 0.30, "sit")
    c.restore()
    for lbl, xx in (("v1", 44), ("v2 (too cute)", 96), ("v3", 200)):
        t(c, lbl, xx, 604, 9, col=(0.8, 0.8, 0.8))
    surf.write_to_png(out)


if __name__ == "__main__":
    sheet(sys.argv[1] if len(sys.argv) > 1 else "uptimez-kevin-v3-sheet.png")
