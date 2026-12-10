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
NOSE = (0.80, 0.50, 0.47)                       # v2: 30 % smaller and duller: a cold, not a clown
MOUTH = (0.35, 0.10, 0.10)
SKY = (0.62, 0.80, 0.94)
PRIV = (0.96, 0.62, 0.66)
PRIV2 = (0.90, 0.66, 0.67)                      # v2: an office sheet, not a card
PEN = (0.13, 0.20, 0.55)
RED = (0.86, 0.20, 0.18)
MARKER = "Permanent Marker"
BLOBS = [(-0.58, 0.12, 0.40), (-0.24, -0.27, 0.47), (0.22, -0.17, 0.53), (0.63, 0.15, 0.36), (0.02, 0.20, 0.56)]   # v2: lopsided, as weather is
FACES = ("asleep", "awake", "full", "tickle", "sneeze", "sniff")
POSE = {"rest": (1.00, 1.00), "full": (1.30, 1.00), "in1": (1.18, 1.12), "in2": (1.10, 1.22), "sneeze": (1.55, 0.80)}
# (width, height) against the empty Cloud. Review 9 Dec: the sneeze was a pancake (1.85 x 0.62); it now keeps its body.
# The same five puffs in every pose: they stretch, they are never redrawn.
SHEET = 380 / 230.0                              # PAM / PRIVATE closed: half the open sheet's width, all its height


# ------------------------------------------------------------------ the Cloud
def cloud(k, cx, cy, s, face="asleep", puff=1.0, seed=62, page=False, squash=1.0, lift=0.0):
    """The Cloud about (cx, cy), s wide across its middle puffs. puff: how full it is (1.0 empty, 1.3 full).
    squash: its height against its width in the sneeze (0.8) and the breath in (1.12). page: PAM / PRIVATE on its cheek."""
    c = k.c
    u = s / 200.0                                                       # the face's unit: lines scale with the Cloud
    w, h = s * puff, s * squash
    edge = 3.0 * u
    for fill, add in ((INK, edge), (UNDER, 0.0)):                      # one outline round all five, then the cool underside
        for i, (bx, by, br) in enumerate(BLOBS):
            ellipse(k, cx + bx * w, cy + by * h, br * w + add, br * h * 0.85 + add, fill, seed + i, shadow=False, outline=False)
    c.save(); c.new_path()                                              # v3 (set review 10 Dec): the lit top inside the same
    for bx, by, br in BLOBS:                                            # silhouette, raised, so the cool tone is a crescent under
        c.save(); c.translate(cx + bx * w, cy + by * h); c.scale(br * w - 1.0 * u, br * h * 0.85 - 1.0 * u)  # it, not a grey rim
        c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.clip()
    for i, (bx, by, br) in enumerate(BLOBS):
        ellipse(k, cx + bx * w, cy + (by - 0.075) * h, br * w, br * h * 0.85, CLOUD, seed + i, shadow=False, outline=False)
    c.restore()
    c.set_source_rgb(*INK); c.set_line_cap(1); c.set_line_join(1)
    ey, my = cy - 0.06 * h, cy + 0.17 * h
    ex = 0.20 * w
    shut = face in ("asleep", "tickle", "sneeze")                       # v2: the sneeze is in the body; the eyes only shut
    for sx in (-1, 1):
        x = cx + sx * ex
        if shut:
            c.set_line_width(4.0 * u); c.move_to(x - 13 * u, ey); c.line_to(x + 13 * u, ey); c.stroke()
        else:
            c.arc(x, ey, 5.8 * u, 0, 2 * math.pi); c.fill()            # v2: 23 % smaller
    if face in ("tickle", "sneeze", "sniff", "full"):                   # the cold: a nose, only when it is coming or just gone
        ellipse(k, cx, cy + 0.045 * h, 5.2 * u, 3.8 * u, NOSE, seed + 40, shadow=False, lw=1.5 * u)
    c.set_source_rgb(*INK)
    if face == "sneeze":
        ellipse(k, cx, my + 8 * u, 24 * u, 17 * u, MOUTH, seed + 41, shadow=False, lw=2.8 * u)
    elif face == "tickle":
        ellipse(k, cx, my + 2 * u, 7 * u, 8 * u, MOUTH, seed + 42, shadow=False, lw=2.4 * u)
    else:                                                               # every other face, the sniff too: a flat mouth
        c.set_line_width(4.0 * u); c.move_to(cx - 13 * u, my); c.line_to(cx + 13 * u, my); c.stroke()
    if page:                                                            # lift 0..1: one corner comes up; the rest stays stuck
        private_file(k, cx + 0.46 * w, cy + 0.13 * h, 40 * u, seed + 50, rot=0.32, curl=lift)


def private_file(k, x, y, w, seed, rot=0.0, curl=0.0):
    """PAM / PRIVATE closed: the open sheet (460 x 380) folded once, so w wide and w * 380 / 230 high.
    curl 0..1: its top outer corner comes away and shows the white inside; the rest has not moved."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(rot)
    h = w * SHEET
    pink = PRIV2 if V2[0] else PRIV
    if curl <= 0.01:
        rect(k, -w / 2, -h / 2, w, h, pink, seed)
    else:
        d = w * (0.25 + 0.55 * curl)                                    # how much of the corner has let go
        kit.cut(k, [(-w / 2, -h / 2), (w / 2 - d, -h / 2), (w / 2, -h / 2 + d), (w / 2, h / 2), (-w / 2, h / 2)], pink, lw=2.2)
        kit.cut(k, [(w / 2 - d, -h / 2), (w / 2, -h / 2 + d), (w / 2 - d * 0.92, -h / 2 + d * 0.92)], kit.PAPER, shadow=False, lw=2.0)
    text(k, "PAM", 0, -h * 0.10, w * 0.24, INK)
    text(k, "PRIVATE", 0, h * 0.10, w * 0.17, (0.7, 0.08, 0.12))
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
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if not V2[0]:
        c.stroke(); return
    c.new_path()                                                        # v2: a ballpoint presses unevenly, stroke by stroke
    pts2 = q + ([q[0]] if closed else [])
    for i in range(len(pts2) - 1):
        c.set_line_width(lw * r.uniform(0.72, 1.18))
        c.move_to(*pts2[i]); c.line_to(*pts2[i + 1]); c.stroke()


def circle_pts(cx, cy, rx, ry, n=28):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


V2 = [True]                                      # v2 picked 9 Dec (v1 kept for the record): horns 15 % smaller, a real pen's
                                                 # uneven pressure, BOSS and MAKE IT BOLD! bigger, the pink duller


HORNS_V3 = [True]                                # v3 is the film's (Tomas 10 Dec: tinka): his horns, eyes and vest
HORN_PTS = [(18.2, -46.8), (23.6, -52.6), (28.8, -57.8), (33.3, -62.8), (36.6, -67.8), (38.0, -73.0), (41.4, -66.3), (43.5, -58.6), (43.4, -50.7), (40.4, -43.3), (33.8, -37.2)]


def doodle(k, cx, cy, s=1.0):
    c = k.c
    c.save(); c.translate(cx, cy); c.scale(s, s)
    hy = -106 if V2[0] else -118
    hx = 66 if V2[0] else 70
    if HORNS_V3[0]:                                 # v3 (Tomas 10 Dec): the horns Don puts on (stc_horns "D"), in her pen:
        for sx, seed in ((-1, 1), (1, 2)):          # curved, the tip turning in; a third bigger than the real ones
            wob(k, [(sx * (33 + (x - 26) * 1.4), -51 + (y + 42) * 1.4) for x, y in HORN_PTS], closed=True, fill=RED, seed=seed)
    else:
        wob(k, [(-48, -40), (-hx, hy), (-22, -62)], closed=True, fill=RED, seed=1)
        wob(k, [(48, -40), (hx, hy), (22, -62)], closed=True, fill=RED, seed=2)
    if HORNS_V3[0]:                                 # v3: his vest, open over the shirt (he wears no tie in the loop films)
        wob(k, [(-46, 58), (46, 58), (60, 150), (-60, 150)], closed=True, fill=(0.97, 0.96, 0.93), seed=3)
        for sx, seed in ((-1, 4), (1, 30)):
            wob(k, [(sx * 46, 58), (sx * 13, 58), (sx * 19, 150), (sx * 60, 150)], closed=True, fill=(0.42, 0.50, 0.80), lw=3.5, seed=seed)
            wob(k, [(sx * 13, 58), (sx * 27, 74), (sx * 15, 82)], lw=3, seed=seed + 1)          # the collar's point
    else:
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
    if HORNS_V3[0]:                                 # v3: his big round eyes, under the same angry brows
        for sx, seed in ((-21, 31), (21, 32)):
            wob(k, circle_pts(sx, 0, 14, 14), closed=True, fill=(1, 1, 1), lw=3, j=1.0, seed=seed)
            c.set_source_rgb(*PEN); c.arc(sx + (2 if sx < 0 else -2), 1, 5.5, 0, 2 * math.pi); c.fill()
        wob(k, [(-40, -25), (-7, -12)], lw=5.5, seed=13)
        wob(k, [(40, -25), (7, -12)], lw=5.5, seed=14)
    else:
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
    rect(k, -w / 2, -h / 2, w, 62, PRIV2 if V2[0] else PRIV, 481, shadow=False)
    text(k, "PAM / PRIVATE", 0, -h / 2 + 32, 26, (0.7, 0.08, 0.12))
    if V2[0]:
        c.set_source_rgba(0, 0, 0, 0.13); c.set_line_width(1.6)         # the fold stays in the open sheet
        c.move_to(0, -h / 2 + 3); c.line_to(0, h / 2 - 3); c.stroke()
        c.set_source_rgba(1, 1, 1, 0.55); c.move_to(1.8, -h / 2 + 3); c.line_to(1.8, h / 2 - 3); c.stroke()
        c.save(); c.rectangle(-w / 2 + 6, -h / 2, w - 12, h - 6); c.clip()   # ink cannot leave the paper
        doodle(k, 10, 46, 0.84)                                         # lowest line 172 of 190: 18 units of paper under it
        c.restore()
    else:
        doodle(k, 10, 58, 0.95)
    scribble_text(k, "BOSS", -160, -80, 44 if V2[0] else 34, rot=-0.12)
    wob(k, [(-150, -58), (-118, -30), (-82, -12)], lw=3.5, seed=30)
    wob(k, [(-96, -24), (-82, -12), (-98, -6)], lw=3.5, seed=31)
    if V2[0]:
        wob(k, [(40, -120), (226, -120), (226, -56), (126, -56), (102, -34), (108, -56), (40, -56)], closed=True,
            fill=(1, 1, 1), lw=3.5, seed=32)
        scribble_text(k, "MAKE IT BOLD!", 133, -89, 22, rot=-0.03)
    else:
        wob(k, [(78, -112), (222, -112), (222, -62), (130, -62), (104, -40), (110, -62), (78, -62)], closed=True,
            fill=(1, 1, 1), lw=3.5, seed=32)
        scribble_text(k, "MAKE IT BOLD!", 150, -88, 19, rot=-0.04)
    c.restore()


# ------------------------------------------------------------------ the laptop's screens for this film
CARD = (18, 110, 92)                             # the card: side margin, its top above the screen's bottom, its height (466-wide units)


def _card(c, sx, sy, sw, sh, s, fill=(1, 1, 1), dy=0.0):
    bx, by, bw, bh = sx + CARD[0] * s, sy + sh - CARD[1] * s + dy, sw - 2 * CARD[0] * s, CARD[2] * s
    ls._box(c, bx, by, bw, bh, fill, r=6 * s, lw=2.0)
    return bx, by, bw, bh


def _status(k, sx, sy, sw, sh, line, kind="ok", look=(0, 0), roll=None, bar=None):
    """The v3 face over one status card: a notification of dull company software. Every card is the same box, the
    same icon circle, the same baseline. kind: ok (a green tick: the series' stamp), warn (amber), plain (grey)."""
    c = k.c
    s = sw / 466
    ls.face3(k, sx + sw / 2, sy + 70 * s, s * 1.2, look=look, roll=roll)
    bx, by, bw, bh = _card(c, sx, sy, sw, sh, s)
    col = {"ok": ls.UI_GREEN, "warn": (0.93, 0.62, 0.12), "plain": ls.UI_GREY}[kind]
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(13 * s)
    c.set_source_rgb(*ls.GREY); c.move_to(bx + 76 * s, by + 22 * s); c.show_text("UptimeZ Backup")          # the app's name, as such software prints it
    c.move_to(bx + bw - 26 * s, by + 23 * s); c.set_font_size(15 * s); c.show_text("×")
    iy = by + bh * 0.56
    c.set_source_rgb(*col); c.arc(bx + 40 * s, iy, 22 * s, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(5.5 * s); c.set_line_cap(1); c.set_line_join(1)
    if kind == "ok":
        c.move_to(bx + 30 * s, iy + 1 * s); c.line_to(bx + 37 * s, iy + 8 * s); c.line_to(bx + 51 * s, iy - 8 * s); c.stroke()
    elif kind == "warn":
        c.move_to(bx + 40 * s, iy - 11 * s); c.line_to(bx + 40 * s, iy + 3 * s); c.stroke()
        c.arc(bx + 40 * s, iy + 11 * s, 2.8 * s, 0, 2 * math.pi); c.fill()
    else:
        c.arc(bx + 40 * s, iy - 9 * s, 2.8 * s, 0, 2 * math.pi); c.fill()
        c.move_to(bx + 40 * s, iy - 2 * s); c.line_to(bx + 40 * s, iy + 11 * s); c.stroke()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(36 * s)
    c.set_source_rgb(*INK); c.move_to(bx + 76 * s, by + 62 * s); c.show_text(line)                         # one size, one baseline
    ls._box(c, bx + 76 * s, by + bh - 16 * s, bw - 96 * s, 7 * s, (0.90, 0.90, 0.92), r=3.5 * s, lw=0)      # the progress line every card has
    dim = col if kind == "warn" else tuple(0.90 + (v - 0.90) * 0.38 for v in col)      # only "full" keeps a loud line
    ls._box(c, bx + 76 * s, by + bh - 16 * s, (bw - 96 * s) * (1.0 if bar is None else bar), 7 * s, dim, r=3.5 * s, lw=0)


def ui_button(k, sx, sy, sw, sh, pressed=False, look=(0, 0)):
    """BACK UP ALL in the card's own box. Pressed: 6 units down, its ledge gone, a dark line inside its top edge."""
    c = k.c
    s = sw / 466
    ls.face3(k, sx + sw / 2, sy + 70 * s, s * 1.2, look=look)
    off = 6 * s if pressed else 0
    if not pressed:
        bx, by, bw, bh = _card(c, sx, sy, sw, sh, s, fill=(0.12, 0.30, 0.58), dy=6 * s)
    bx, by, bw, bh = _card(c, sx, sy, sw, sh, s, fill=(0.17, 0.42, 0.75) if pressed else (0.25, 0.55, 0.90), dy=off)
    if pressed:
        c.set_source_rgba(0, 0, 0, 0.30); c.set_line_width(4 * s)
        c.move_to(bx + 8 * s, by + 4 * s); c.line_to(bx + bw - 8 * s, by + 4 * s); c.stroke()
    ls._ctext(c, "BACK UP ALL", bx + bw / 2, by + bh / 2, 40 * s, (1, 1, 1))


SCREENS = (("1 · the button", lambda k, *r: ui_button(k, *r)),
           ("2 · pressed (RUSH)", lambda k, *r: ui_button(k, *r, pressed=True, look=(0.6, 0.8))),
           ("3 · \"Saved to cloud.\"", lambda k, *r: _status(k, *r, "Saved to cloud", "ok")),
           ("4 · \"Storage: full.\"", lambda k, *r: _status(k, *r, "Storage: full", "warn", look=(0.9, -0.6))),
           ("5 · \"Bless you.\"", lambda k, *r: _status(k, *r, "Bless you.", "plain", look=(0.9, -0.6))),
           ("6 · the stamp: \"Shared.\"", lambda k, *r: _status(k, *r, "Shared: everyone", "ok")),
           ("7 · the eye-roll (once)", lambda k, *r: _status(k, *r, "Storage: full", "warn", look=(0, -1.25))))


# ------------------------------------------------------------------ sheets
def _sky(c, x, y, w, h):
    c.set_source_rgb(*SKY); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgb(0.80, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()


def opening(k, cx, cy, s, t):
    """PAM / PRIVATE between closed (t 0) and open (t 1), about its fold at cx: one sheet folded once, pink outside.
    Closed it lies on the right of the fold, exactly half the open width. The cover swings on the fold: to 90 degrees
    it shows its pink outside over the right half, past 90 its inside (the drawing's left half) on the left."""
    c = k.c
    w, h = 460 * s, 380 * s
    if t <= 0.02:
        private_file(k, cx + w / 4, cy, w / 2, 71); return
    c.save(); c.rectangle(cx, cy - h, w, 2 * h); c.clip()               # the right half of the inside
    page(k, cx, cy, s=s); c.restore()
    co = math.cos(min(t, 1.0) * math.pi)
    rise = 16 * s * math.sin(min(t, 1.0) * math.pi)                     # the free edge comes toward us mid-swing
    if co > 0.02:                                                       # the cover's outside, still over the right half
        kit.cut(k, [(cx, cy - h / 2), (cx + co * w / 2, cy - h / 2 - rise), (cx + co * w / 2, cy + h / 2 - rise), (cx, cy + h / 2)],
                PRIV2 if V2[0] else PRIV, lw=2.2)
    elif co < -0.02:                                                    # its inside: the page's left half, foreshortened
        c.save(); c.translate(cx, cy); c.scale(-co, 1.0); c.translate(-cx, -cy)
        c.rectangle(cx - w, cy - h, w, 2 * h); c.clip(); page(k, cx, cy, s=s); c.restore()


def cloud_sheet(out):
    surf, c, k = ls.base("THE CLOUD", "Storage with a cold · the situation is ridiculous, it is not · v2")
    t, GREY = ls.t, ls.GREY
    t(c, "SIX FACES · small dot eyes, a flat mouth; the eyes only ever shut; the nose only when the cold shows", 20, 92, 10, bold=True)
    notes = {"asleep": "asleep · the default", "awake": "awake · a file arrived", "full": "full · wider, page stuck",
             "tickle": "ah…  eyes shut, a small mouth", "sneeze": "ACHOO · the body does it", "sniff": "after · neutral at once"}
    for i, f in enumerate(FACES):
        x = 20 + i * 196
        _sky(c, x, 100, 190, 170)
        ls.clip(c, x, 100, 190, 170)
        cloud(k, x + 95, 178, 84 if f != "sneeze" else 74, f, puff={"full": 1.3, "tickle": 1.18, "sneeze": 1.55}.get(f, 1.0),
              page=f in ("full", "tickle"), squash={"sneeze": 0.80, "tickle": 1.12}.get(f, 1.0))
        c.restore()
        t(c, notes[f], x + 5, 264, 8.5, col=INK)
    t(c, "THE SNEEZE · four drawings into the seam (the last bar ends on 3; frame 0 is 4)", 20, 300, 10, bold=True)
    steps = [("1 · full, still", "full", 1.30, 1.0, 0.0), ("2 · ah…  it lifts and narrows", "tickle", 1.18, 1.12, 0.0),
             ("3 · ah…  higher, held; the page's corner lifts", "tickle", 1.10, 1.22, 0.6), ("4 · ACHOO: wider, lower, still a body", "sneeze", 1.55, 0.80, None)]
    for i, (lbl, f, puff, sq, lift) in enumerate(steps):
        x = 20 + i * 222
        _sky(c, x, 308, 216, 190)
        ls.clip(c, x, 308, 216, 190)
        cloud(k, x + 108, 400 - (sq - 1) * 62, 76 if f != "sneeze" else 70, f, puff=puff, squash=sq, page=lift is not None, lift=lift or 0.0)
        c.restore()
        t(c, lbl, x + 5, 492, 8.5, col=INK)
    t(c, "SIZES", 912, 300, 10, bold=True)
    _sky(c, 912, 308, 268, 190)
    cloud(k, 962, 360, 36, "asleep"); cloud(k, 1082, 400, 92, "awake")
    t(c, "in the window", 918, 492, 8.5, col=INK); t(c, "outside, full frame", 1040, 492, 8.5, col=INK)
    t(c, "HOW THE PAGE LEAVES · the blast tears it off the cheek; it is never in the mouth", 20, 528, 10, bold=True)
    ph = [("a · stuck, flat on the cheek", 0.0, None), ("b · ah…: one corner lifts", 0.7, None),
          ("c · ACHOO: torn off, still folded", None, 0.0), ("d · it opens on its fold in the air", None, 0.55)]
    for i, (lbl, lift, op) in enumerate(ph):
        x = 20 + i * 222
        _sky(c, x, 536, 216, 190)
        ls.clip(c, x, 536, 216, 190)
        if lift is not None:
            cloud(k, x + 30, 628, 150, "full" if lift == 0 else "tickle", puff=1.3 if lift == 0 else 1.1, squash=1.0 if lift == 0 else 1.2, page=True, lift=lift)
        elif op < 1:
            cloud(k, x - 20, 640, 120, "sneeze", puff=1.55, squash=0.80)
            opening(k, x + 110, 620, 0.30, op)
        else:
            c.save(); page(k, x + 108, 640, s=0.62, rot=-0.10); c.restore()
        c.restore()
        c.set_source_rgba(1, 1, 1, 0.78); c.rectangle(x + 1, 709, 214, 16); c.fill()
        t(c, lbl, x + 5, 720, 8.5, col=INK)
    t(c, "RULES", 912, 528, 10, bold=True)
    y = 544
    for line in ["It stores the office's files and has a cold. It never looks at the camera and never reacts to people.",
                 "Five uneven puffs, one outline, a flat cool underside. No blush, no smile, no lashes: weather, not a mascot.",
                 "The eyes are dots or shut. The mouth is flat, or open for ah… and ACHOO. The frame after the sneeze: neutral.",
                 "Full is wider, never taller. The sneeze is a squash of the whole body, not a face.",
                 "Sounds, no words: a snore, ah…, ACHOO, sniff. Lettered in the title type, never in a bubble."]:
        y = ls.wrap(c, "· " + line, 912, y, 9.0, 270)
    surf.write_to_png(out)


def laptop_sheet(out):
    surf, c, k = ls.base("LAPTOP", "Saved to Cloud · its screens on the v3 body · it reports the disaster; it does not perform · v2")
    t = ls.t
    t(c, "SEVEN SCREENS · one body, one card grid, one baseline; the tick is the series' stamp: each is technically true", 20, 92, 10, bold=True)
    for i, (lbl, fn) in enumerate(SCREENS):
        x, y = 20 + (i % 4) * 292, 100 + (i // 4) * 232
        ls.box(c, x, y, 286, 226, lbl)
        fn(k, *ls.laptop_body(k, x + 31, y + 14, 224))
    t(c, "RULES", 900, 344, 10, bold=True)
    y = 360
    for line in ["The v3 laptop unchanged: one body drawn with one seed (identical in every frame), the same eyes, a flat mouth.",
                 "One card: the same box, icon circle, type size and baseline on every screen; the app's name and a close mark, as dull company software has them.",
                 "It says what the card says, flat, as the card appears. Nobody answers it.",
                 "The button pressed: 6 units down, its ledge gone, a shadow inside its top edge.",
                 "Pupils to the window for the Cloud (4, 5), to RUSH's hand when he presses. The eye-roll once, in the last bar; the mouth never changes."]:
        y = ls.wrap(c, "· " + line, 900, y, 9.0, 282)
    surf.write_to_png(out)


def doodle_sheet(out):
    surf, c, k = ls.base("PAM / PRIVATE", "Pam's doodle of Don · a canon lock · v1 as it was in S1v3.5 · v2 is the film's (picked 9 Dec)")
    t = ls.t
    for j, (lbl, v) in enumerate((("v1 · the locked drawing, unchanged", False), ("v2 · horns 15 % smaller, uneven pen pressure, BOSS and MAKE IT BOLD! bigger, the pink duller", True))):
        x = 20 + j * 392
        head, _, rest = lbl.partition(", ")
        t(c, head, x, 92, 10, bold=True)
        if rest:
            t(c, rest, x, 104, 8.5, col=ls.GREY)
        ls.box(c, x, 110, 384, 330)
        V2[0] = v
        page(k, x + 192, 276, s=0.80)
        for i, s_ in enumerate((0.26, 0.20, 0.14)):
            page(k, x + 70 + i * 122, 500, s=s_)
    V2[0] = True
    t(c, "at the film's small sizes (0.26, 0.20, 0.14)", 20, 560, 8.5, col=ls.GREY)
    t(c, "THE SHEET · folded once: pink outside, the doodle inside", 812, 92, 10, bold=True)
    for i, (lbl, tt_) in enumerate((("closed: in the pile, in the air, on the cheek", 0.0), ("opening: the air takes the cover", 0.5), ("open: on the lens, on his desk, in his hand", 1.0))):
        y = 110 + i * 152
        ls.box(c, 812, y, 368, 146, lbl)
        ls.clip(c, 812, y, 368, 132)
        if tt_ == 0:
            private_file(k, 900, y + 66, 69, 71, rot=-0.08)
            c.set_source_rgb(*SKY); c.rectangle(990, y + 6, 180, 120); c.fill(); cloud(k, 1070, y + 66, 66, "full", puff=1.3, page=True)
        else:
            opening(k, 996, y + 66, 0.30, tt_ if tt_ == 1.0 else 0.62)
        c.restore()
    t(c, "RULES", 20, 592, 10, bold=True)
    y = 608
    for line in ["Blue ballpoint, wobbly; Permanent Marker for BOSS and MAKE IT BOLD!. Nothing else in the film is drawn this way. No other words or jokes are added to it.",
                 "It is Don: the bald dome with its shine, the grey tufts over the ears, the tie. The horns are hers.",
                 "Closed it is a pink sheet among white ones. It opens twice: on the lens (frame 0) and on Don's desk. Don is not hurt by it. He approves of it."]:
        y = ls.wrap(c, "· " + line, 20, y, 9.4, 1150)
    surf.write_to_png(out)


def main(out):
    os.makedirs(out, exist_ok=True)
    cloud_sheet(os.path.join(out, "uptimez-cloud-v2-sheet.png"))
    laptop_sheet(os.path.join(out, "uptimez-laptop-stc-v2-sheet.png"))
    doodle_sheet(os.path.join(out, "uptimez-doodle-v2-sheet.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
