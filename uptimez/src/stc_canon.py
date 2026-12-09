"""Saved to Cloud on the canon: what the canon lacked, each with its sheet (grill 9 Dec 2026).
- the CLOUD: a character with a cold. Deadpan: dot eyes, a flat mouth, a red nose; never cute (no blush, no smile).
- the LAPTOP's screens for this film, on the v3 body (pt_canon_sheets): the button and the status lines it also says
  aloud. Every stamp is technically true (STORYLINE: the visual signature).
- Pam's doodle of Don with horns: s135's drawing, copied here unchanged so this film stands alone (a canon lock).
Usage: python3 stc_canon.py OUT_DIR"""
import math
import os
import sys
import cairo
import kit
from kit import INK, rect, ellipse, text
import pt_canon_sheets as ls

CLOUD = (1.0, 1.0, 1.0)
UNDER = (0.84, 0.89, 0.95)                       # its underside: one cooler tone, no gradient
NOSE = (0.90, 0.36, 0.34)
MOUTH = (0.35, 0.10, 0.10)
SKY = (0.62, 0.80, 0.94)
PRIV = (0.96, 0.62, 0.66)
PEN = (0.13, 0.20, 0.55)
RED = (0.86, 0.20, 0.18)
MARKER = "Permanent Marker"
BLOBS = [(-0.55, 0.10, 0.42), (-0.20, -0.25, 0.50), (0.25, -0.20, 0.48), (0.60, 0.12, 0.40), (0.0, 0.20, 0.55)]
FACES = ("asleep", "awake", "full", "tickle", "sneeze", "sniff")


# ------------------------------------------------------------------ the Cloud
def cloud(k, cx, cy, s, face="asleep", puff=1.0, seed=62, page=False, squash=1.0):
    """The Cloud about (cx, cy), s wide across its middle puffs. puff: how full it is (1.0 empty, 1.3 full).
    squash: its height against its width in the sneeze (0.8) and the breath in (1.12). page: PAM / PRIVATE on its cheek."""
    c = k.c
    u = s / 200.0                                                       # the face's unit: lines scale with the Cloud
    w, h = s * puff, s * squash
    edge = 3.0 * u
    for fill, dy, add, base in ((INK, 0.0, edge, 0), (UNDER, 0.0, 0.0, 0), (CLOUD, -0.04, -0.035 * s, 0)):
        for i, (bx, by, br) in enumerate(BLOBS):                        # one outline round all five: ink, the cool underside, the lit top
            ellipse(k, cx + bx * w, cy + (by + dy) * h, br * w + add, br * h * 0.85 + add, fill, seed + base + i,
                    shadow=False, outline=False)
    c.set_source_rgb(*INK); c.set_line_cap(1); c.set_line_join(1)
    ey, my = cy - 0.06 * h, cy + 0.17 * h
    ex = 0.20 * w
    for sx in (-1, 1):
        x = cx + sx * ex
        if face == "asleep":
            c.set_line_width(4.2 * u); c.move_to(x - 15 * u, ey); c.line_to(x + 15 * u, ey); c.stroke()
        elif face in ("tickle", "sneeze"):
            c.set_line_width(4.6 * u)
            c.move_to(x - sx * 15 * u, ey - 10 * u); c.line_to(x + sx * 7 * u, ey); c.line_to(x - sx * 15 * u, ey + 10 * u); c.stroke()
        else:
            c.arc(x, ey, (7.5 if face != "full" else 6.5) * u, 0, 2 * math.pi); c.fill()
    if face in ("tickle", "sneeze", "sniff", "full"):                   # the cold: a nose, only when it is coming or just gone
        ellipse(k, cx, cy + 0.045 * h, 7.5 * u, 5.5 * u, NOSE, seed + 40, shadow=False, lw=1.8 * u)
    c.set_source_rgb(*INK)
    if face == "sneeze":
        ellipse(k, cx, my + 10 * u, 30 * u, 25 * u, MOUTH, seed + 41, shadow=False, lw=3.0 * u)
    elif face == "tickle":
        ellipse(k, cx, my + 2 * u, 9 * u, 11 * u, MOUTH, seed + 42, shadow=False, lw=2.6 * u)
    elif face == "sniff":
        c.set_line_width(4.0 * u); c.move_to(cx - 13 * u, my + 2 * u)
        c.curve_to(cx - 5 * u, my - 4 * u, cx + 5 * u, my + 8 * u, cx + 13 * u, my + 2 * u); c.stroke()
    else:
        c.set_line_width(4.2 * u); c.move_to(cx - (9 if face == "full" else 15) * u, my); c.line_to(cx + (9 if face == "full" else 15) * u, my); c.stroke()
    if page:
        private_file(k, cx + 0.46 * w, cy + 0.16 * h, 46 * u, seed + 50, rot=0.32)


def private_file(k, x, y, w, seed, rot=0.0):
    """PAM / PRIVATE closed: the pink sheet (s131.private_file)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(rot)
    h = w * 1.2
    rect(k, -w / 2, -h / 2, w, h, PRIV, seed)
    text(k, "PAM", 0, -h * 0.12, w * 0.24, INK)
    text(k, "PRIVATE", 0, h * 0.16, w * 0.17, (0.7, 0.08, 0.12))
    c.restore()


# ------------------------------------------------------------------ Pam's doodle (s135, unchanged)
def wob(k, pts, closed=False, lw=4.5, col=PEN, fill=None, j=2.0, seed=0):
    c = k.c
    r = k.rng(7000 + seed)
    q = [(x + r.uniform(-j, j), y + r.uniform(-j, j)) for x, y in pts]
    c.move_to(*q[0])
    for x, y in q[1:]:
        c.line_to(x, y)
    if closed:
        c.close_path()
    if fill:
        c.set_source_rgb(*fill); c.fill_preserve()
    c.set_source_rgb(*col); c.set_line_width(lw)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


def circle_pts(cx, cy, rx, ry, n=28):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def doodle(k, cx, cy, s=1.0):
    c = k.c
    c.save(); c.translate(cx, cy); c.scale(s, s)
    wob(k, [(-48, -40), (-70, -118), (-22, -62)], closed=True, fill=RED, seed=1)
    wob(k, [(48, -40), (70, -118), (22, -62)], closed=True, fill=RED, seed=2)
    wob(k, [(-46, 58), (46, 58), (60, 150), (-60, 150)], closed=True, fill=(0.85, 0.85, 0.9), seed=3)
    wob(k, [(0, 60), (-12, 92), (0, 122), (12, 92)], closed=True, fill=RED, lw=3, seed=4)
    wob(k, [(55, 130), (100, 140), (128, 118), (120, 90), (100, 96)], lw=4, seed=5)
    wob(k, [(92, 84), (106, 90), (96, 104)], closed=True, fill=RED, lw=3, seed=6)
    wob(k, [(-60, 120), (-118, -10)], lw=4.5, seed=7)
    wob(k, [(-136, -6), (-130, -38), (-118, -10), (-112, -44), (-100, -16), (-96, -44)], lw=4, seed=8)
    wob(k, circle_pts(0, 0, 58, 62), closed=True, fill=(0.98, 0.86, 0.76), seed=9)
    wob(k, [(-24, -42), (-12, -50)], lw=3.5, seed=10)
    for sx in (-1, 1):
        wob(k, [(sx * 56, -12), (sx * 68, -6), (sx * 58, 2), (sx * 70, 8), (sx * 58, 16)], lw=3.5, seed=11 + sx)
    wob(k, [(-36, -20), (-10, -10)], lw=5, seed=13)
    wob(k, [(36, -20), (10, -10)], lw=5, seed=14)
    for sx in (-20, 20):
        c.set_source_rgb(*PEN); c.arc(sx, -2, 5, 0, 2 * math.pi); c.fill()
    wob(k, [(-24, 34), (-14, 26), (-4, 34), (6, 26), (16, 34), (24, 28)], lw=4, seed=15)
    for i, (x, y) in enumerate(((-86, -60), (86, -66), (-96, -30))):
        wob(k, [(x, y), (x + (8 if x > 0 else -8), y - 14)], lw=3.5, seed=20 + i)
    c.restore()


def scribble_text(k, s, x, y, size, col=PEN, rot=0.0):
    c = k.c
    c.save(); c.translate(x, y); c.rotate(rot)
    c.select_font_face(MARKER); c.set_font_size(size)
    e = c.text_extents(s)
    c.move_to(-e.width / 2 - e.x_bearing, e.height / 2); c.set_source_rgb(*col); c.show_text(s)
    c.restore()


def page(k, cx, cy, w=460, h=380, rot=0.0, s=1.0):
    """PAM / PRIVATE open: the doodle page of s135 (460 x 380 units), at scale s."""
    c = k.c
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(s, s)
    rect(k, -w / 2, -h / 2, w, h, kit.PAPER, 480)
    rect(k, -w / 2, -h / 2, w, 62, PRIV, 481, shadow=False)
    text(k, "PAM / PRIVATE", 0, -h / 2 + 32, 26, (0.7, 0.08, 0.12))
    doodle(k, 10, 58, 0.95)
    scribble_text(k, "BOSS", -160, -80, 34, rot=-0.12)
    wob(k, [(-150, -58), (-118, -30), (-82, -12)], lw=3.5, seed=30)
    wob(k, [(-96, -24), (-82, -12), (-98, -6)], lw=3.5, seed=31)
    wob(k, [(78, -112), (222, -112), (222, -62), (130, -62), (104, -40), (110, -62), (78, -62)], closed=True,
        fill=(1, 1, 1), lw=3.5, seed=32)
    scribble_text(k, "MAKE IT BOLD!", 150, -88, 19, rot=-0.04)
    c.restore()


# ------------------------------------------------------------------ the laptop's screens for this film
def _status(k, sx, sy, sw, sh, line, kind="ok", look=(0, 0), roll=None, bar=None):
    """The v3 face over one status card. kind: ok (a green tick: the stamp), warn (amber), plain."""
    c = k.c
    s = sw / 466
    ls.face3(k, sx + sw / 2, sy + 70 * s, s * 1.2, look=look, roll=roll)
    bx, by, bw, bh = sx + 18 * s, sy + sh - 104 * s, sw - 36 * s, 86 * s
    ls._box(c, bx, by, bw, bh, (1, 1, 1), r=10 * s)
    col = {"ok": ls.UI_GREEN, "warn": (0.93, 0.62, 0.12), "plain": ls.UI_GREY}[kind]
    c.set_source_rgb(*col); c.arc(bx + 44 * s, by + bh / 2, 24 * s, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(6 * s); c.set_line_cap(1); c.set_line_join(1)
    if kind == "ok":
        c.move_to(bx + 33 * s, by + bh / 2 + 1 * s); c.line_to(bx + 41 * s, by + bh / 2 + 9 * s); c.line_to(bx + 56 * s, by + bh / 2 - 9 * s); c.stroke()
    elif kind == "warn":
        c.move_to(bx + 44 * s, by + bh / 2 - 12 * s); c.line_to(bx + 44 * s, by + bh / 2 + 3 * s); c.stroke()
        c.arc(bx + 44 * s, by + bh / 2 + 12 * s, 3 * s, 0, 2 * math.pi); c.fill()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    size = 40 * s
    c.set_font_size(size)
    while c.text_extents(line).x_advance > bw - 96 * s:
        size -= 1; c.set_font_size(size)
    c.set_source_rgb(*INK); c.move_to(bx + 80 * s, by + bh / 2 + size * 0.35 - (8 * s if bar is not None else 0)); c.show_text(line)
    if bar is not None:
        ls._box(c, bx + 80 * s, by + bh - 24 * s, bw - 100 * s, 12 * s, (0.90, 0.90, 0.92), r=6 * s, lw=0)
        ls._box(c, bx + 80 * s, by + bh - 24 * s, (bw - 100 * s) * bar, 12 * s, col, r=6 * s, lw=0)


def ui_button(k, sx, sy, sw, sh, pressed=False, look=(0, 0)):
    c = k.c
    s = sw / 466
    ls.face3(k, sx + sw / 2, sy + 70 * s, s * 1.2, look=look)
    off = 4 * s if pressed else 0
    bx, by, bw, bh = sx + 48 * s, sy + sh - 110 * s + off, sw - 96 * s, 84 * s
    if not pressed:
        ls._box(c, bx, by + 6 * s, bw, bh, (0.12, 0.30, 0.58), r=14 * s, lw=0)
    ls._box(c, bx, by, bw, bh, (0.17, 0.42, 0.75) if pressed else (0.25, 0.55, 0.90), r=14 * s, lw=2.2)
    ls._ctext(c, "BACK UP ALL", bx + bw / 2, by + bh / 2, 40 * s, (1, 1, 1))


SCREENS = (("1 · the button", lambda k, *r: ui_button(k, *r)),
           ("2 · pressed (RUSH)", lambda k, *r: ui_button(k, *r, pressed=True, look=(0.6, 0.8))),
           ("3 · \"Saved to cloud.\"", lambda k, *r: _status(k, *r, "Saved to cloud", "ok")),
           ("4 · \"Storage: full.\"", lambda k, *r: _status(k, *r, "Storage: full", "warn", look=(0.9, -0.6), bar=1.0)),
           ("5 · \"Bless you.\"", lambda k, *r: _status(k, *r, "Bless you.", "plain", look=(0.9, -0.6))),
           ("6 · the stamp: Shared", lambda k, *r: _status(k, *r, "Shared: everyone", "ok")),
           ("7 · the eye-roll (once)", lambda k, *r: _status(k, *r, "Storage: full", "warn", roll=1.0, bar=1.0)))


# ------------------------------------------------------------------ sheets
def _sky(c, x, y, w, h):
    c.set_source_rgb(*SKY); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgb(0.80, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()


def cloud_sheet(out):
    surf, c, k = ls.base("THE CLOUD", "Storage with a cold · deadpan, never cute · v1")
    t, GREY = ls.t, ls.GREY
    t(c, "SIX FACES · the same dot eyes and flat mouth; the nose only when the cold shows", 20, 92, 10, bold=True)
    notes = {"asleep": "asleep · the default", "awake": "awake · a file arrived", "full": "full · puff 1.3, page stuck",
             "tickle": "tickle · ah…", "sneeze": "sneeze · ACHOO", "sniff": "sniff · after"}
    for i, f in enumerate(FACES):
        x = 20 + i * 196
        _sky(c, x, 100, 190, 170)
        ls.clip(c, x, 100, 190, 170)
        cloud(k, x + 95, 178, 84, f, puff=1.3 if f == "full" else (1.15 if f in ("tickle", "sneeze") else 1.0),
              page=f in ("full", "tickle", "sneeze"), squash=0.82 if f == "sneeze" else 1.0)
        c.restore()
        t(c, notes[f], x + 5, 264, 8.5, col=INK)
    t(c, "THE SNEEZE · four drawings into the seam (the last bar ends on 3; frame 0 is 4)", 20, 300, 10, bold=True)
    steps = [("1 · full, still", "full", 1.30, 1.0), ("2 · ah…  it lifts", "tickle", 1.22, 1.10),
             ("3 · ah…  higher, held", "tickle", 1.16, 1.20), ("4 · ACHOO: wide and flat", "sneeze", 1.50, 0.78)]
    for i, (lbl, f, puff, sq) in enumerate(steps):
        x = 20 + i * 222
        _sky(c, x, 308, 216, 190)
        ls.clip(c, x, 308, 216, 190)
        cloud(k, x + 108, 398 - (sq - 1) * 60, 80, f, puff=puff, squash=sq, page=True)
        c.restore()
        t(c, lbl, x + 5, 492, 8.5, col=INK)
    t(c, "SIZES · the same drawing at every size", 912, 300, 10, bold=True)
    _sky(c, 912, 308, 268, 190)
    cloud(k, 962, 360, 36, "asleep"); cloud(k, 1082, 400, 92, "awake")
    t(c, "in the window", 918, 492, 8.5, col=INK); t(c, "outside, full frame", 1040, 492, 8.5, col=INK)
    t(c, "RULES", 20, 532, 10, bold=True)
    y = 548
    for line in ["A cloud that stores the office's files and has a cold. It never looks at the camera and never reacts to people.",
                 "Five puffs, one outline, a cool underside. White on the sky; no blush, no smile, no eyelashes: it is weather, not a mascot.",
                 "Face: two dot eyes and a flat mouth. Asleep: two lines. The nose (red) only when the cold shows: full, tickle, sneeze, sniff.",
                 "Full: wider (puff 1.3), never taller; PAM / PRIVATE sticks to its right cheek and stays there until the sneeze.",
                 "The sneeze is a squash: it lifts and narrows on each ah…, then goes wide and flat. Paper leaves from the mouth, toward the camera.",
                 "It makes four sounds and no words: a snore, ah…, ACHOO, sniff. Lettered in the film's title type, not in a speech bubble."]:
        y = ls.wrap(c, "· " + line, 20, y, 9.4, 1150)
    surf.write_to_png(out)


def laptop_sheet(out):
    surf, c, k = ls.base("LAPTOP", "Saved to Cloud · its screens for this film on the v3 body · the status line is also its voice")
    t = ls.t
    t(c, "SEVEN SCREENS · one face, one card; the tick is the series' stamp: every one is technically true", 20, 92, 10, bold=True)
    for i, (lbl, fn) in enumerate(SCREENS):
        x, y = 20 + (i % 4) * 292, 100 + (i // 4) * 232
        ls.box(c, x, y, 286, 226, lbl)
        fn(k, *ls.laptop_body(k, x + 31, y + 14, 224))
    t(c, "RULES", 900, 344, 10, bold=True)
    y = 360
    for line in ["The v3 laptop unchanged: same body, same eyes, a flat mouth. It never smiles.",
                 "It says what the card says, flat, as the card appears. Nobody answers it.",
                 "Green tick: done. Amber: a warning nobody reads. Grey: manners.",
                 "Its pupils go to the window for the Cloud's lines (4, 5); to RUSH's hand when he presses.",
                 "The eye-roll: once, in the last bar, after RUSH says: Don't sneeze."]:
        y = ls.wrap(c, "· " + line, 900, y, 9.2, 280)
    surf.write_to_png(out)


def doodle_sheet(out):
    surf, c, k = ls.base("PAM / PRIVATE", "Pam's doodle of Don · a canon lock (STORYLINE): the drawing of S1v3.5, unchanged")
    t = ls.t
    t(c, "THE PAGE · open, as it lands on his desk and as he holds it", 20, 92, 10, bold=True)
    ls.box(c, 20, 100, 560, 470)
    page(k, 300, 335, s=1.12)
    t(c, "THE SAME PAGE AT THE FILM'S SIZES", 610, 92, 10, bold=True)
    for i, (lbl, s_) in enumerate((("held up beside the portrait", 0.50), ("on the desk", 0.34), ("slapping the lens: bigger than the frame", 0.80))):
        x = 610 + i * 196
        ls.box(c, x, 100, 190, 220, lbl)
        ls.clip(c, x, 100, 190, 206); page(k, x + 95, 200, s=s_, rot=(-0.06, 0.10, -0.18)[i]); c.restore()
    t(c, "CLOSED · the pink sheet, until it opens", 610, 352, 10, bold=True)
    ls.box(c, 610, 360, 190, 210, "in RUSH's armful, in the air")
    private_file(k, 705, 455, 110, 71, rot=-0.08)
    c.set_source_rgb(*SKY); c.rectangle(806, 360, 190, 196); c.fill()
    cloud(k, 890, 462, 84, "full", puff=1.3, page=True)
    t(c, "on the Cloud's cheek", 812, 566, 8.5, col=ls.GREY)
    t(c, "RULES", 1010, 352, 10, bold=True)
    y = 368
    for line in ["Blue ballpoint, wobbly; Permanent Marker for BOSS and MAKE IT BOLD!. Nothing else in the film is drawn this way.",
                 "Closed it is a pink sheet among white ones. It opens only twice: on the lens (frame 0) and on Don's desk.",
                 "Don is not hurt by it. He approves of it."]:
        y = ls.wrap(c, "· " + line, 1010, y, 9.2, 172)
    t(c, "READS AT 120 px?  the page at the size it has in the feed:", 20, 600, 10, bold=True)
    for i, s_ in enumerate((0.26, 0.20, 0.14)):
        page(k, 90 + i * 150, 680, s=s_)
    surf.write_to_png(out)


def main(out):
    os.makedirs(out, exist_ok=True)
    cloud_sheet(os.path.join(out, "uptimez-cloud-v1-sheet.png"))
    laptop_sheet(os.path.join(out, "uptimez-laptop-stc-v1-sheet.png"))
    doodle_sheet(os.path.join(out, "uptimez-doodle-v1-sheet.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
