"""Canon sheets for the Prompt Telephone loop (Tomas, 9 Dec): RUSH v2 and LAPTOP v2, 2400x1560 like the
don-v4 / pam-mf-v2 sheets (drawn at 1200x780, written x2).
Usage: python3 pt_canon_sheets.py outdir"""
import math
import os
import sys
import cairo
import kit
import brand
import pt42
import pt4
import don_v4 as dv
import pam_mf as pm
import rush_v2 as rv
from kit import INK, rect, ellipse

W, H, SC = 1200, 780, 2
PAPER = (0.97, 0.96, 0.93)
TEAL = (0.30, 0.66, 0.66)
GREY = (0.42, 0.45, 0.52)
UI_GREEN = (0.25, 0.70, 0.35)
UI_RED = (0.75, 0.10, 0.10)
UI_GREY = (0.55, 0.55, 0.58)
SCREEN = (0.95, 0.97, 1.0)


def base(title, sub):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W * SC, H * SC)
    c = cairo.Context(surf); c.scale(SC, SC)
    c.set_source_rgb(*PAPER); c.paint()
    brand.mark(c, 20, 16, 40)
    t(c, title, 72, 46, 30, bold=True)
    t(c, sub, 72 + len(title) * 19 + 18, 44, 12, col=GREY)
    t(c, "UPTIMEZ INC. · CHARACTER MODEL SHEET", W - 300, 34, 9, bold=True, col=GREY)
    return surf, c, kit.Ctx(c, 0)


def t(c, s, x, y, size, bold=False, col=INK):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.set_source_rgb(*col); c.move_to(x, y); c.show_text(s)


def wrap(c, s, x, y, size, width, col=INK, lh=1.4):
    c.select_font_face("Inter"); c.set_font_size(size); c.set_source_rgb(*col)
    line = ""
    for w in s.split():
        if c.text_extents(line + " " + w).x_advance > width and line:
            c.move_to(x, y); c.show_text(line); y += size * lh; line = w
        else:
            line = (line + " " + w).strip()
    c.move_to(x, y); c.show_text(line)
    return y + size * lh


def box(c, x, y, w, h, label=None, fill=(1, 1, 1)):
    c.set_source_rgb(*fill); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgb(0.80, 0.78, 0.74); c.set_line_width(1); c.rectangle(x, y, w, h); c.stroke()
    if label:
        t(c, label, x + 5, y + h - 6, 8.5, col=GREY)


def clip(c, x, y, w, h):
    c.save(); c.rectangle(x, y, w, h); c.clip()


# ---------------------------------------------------------------- RUSH v2
EXPRS = [("neutral", (0, 0)), ("panic", (0, 0)), ("frantic", (0.5, 1)), ("ew", (0, 0)),
         ("sure", (1, 0.5)), ("shock", (0, 0)), ("smug", (0, 0)), ("confused", (0, 0))]


def rush_sheet(out):
    surf, c, k = base("RUSH", "Sales · panics first, thinks never · v2: the canon pass for the Prompt Telephone loop")
    # front, on his teal wall
    box(c, 20, 76, 250, 470, fill=TEAL)
    clip(c, 20, 76, 250, 470); rv.rush(k, 145, 520, 1.38, "stand", "neutral", seed=601); c.restore()
    t(c, "FRONT · NEUTRAL", 28, 540, 8.5, bold=True, col=(1, 1, 1))
    # height line-up
    t(c, "HEIGHT LINE-UP", 290, 92, 10, bold=True)
    box(c, 290, 100, 330, 250)
    clip(c, 290, 100, 330, 250)
    dv.don(k, 370, 336, 0.62, "stand", "neutral"); pm.pam(k, 460, 336, 0.62, "stand", "neutral")
    rv.rush(k, 550, 336, 0.62, "stand", "neutral")
    c.restore()
    t(c, "DON v4 · PAM mf · RUSH v2 (same scale)", 296, 345, 8.5, col=GREY)
    # expressions
    t(c, "EXPRESSIONS", 640, 92, 10, bold=True)
    for i, (f, lk) in enumerate(EXPRS):
        x, y = 640 + (i % 4) * 136, 100 + (i // 4) * 126
        box(c, x, y, 130, 120, f)
        clip(c, x, y, 130, 106); rv.rush(k, x + 65, y + 330, 1.05, "stand", f, look=lk, seed=610 + i); c.restore()
    # poses for this film
    t(c, "POSES FOR THE LOOP", 290, 380, 10, bold=True)
    poses = [("stand", "neutral", (0, 0), None), ("type · frantic", "frantic", (0.5, 1), "type"),
             ("spray · ew", "ew", (0, 0), "spray"), ("stab NO · sure", "sure", (1, 0.5), "stab"),
             ("panic", "panic", (0, 0), "panic"), ("shock", "shock", (0, 0), "shock")]
    for i, (lbl, f, lk, pose) in enumerate(poses):
        x, y = 290 + i * 150, 388
        box(c, x, y, 144, 200, lbl)
        clip(c, x, y, 144, 186)
        p = rv.rush(k, x + (52 if pose == "spray" else 72), y + 180, 0.56, pose or "stand", f, look=lk, seed=620 + i)
        if pose == "spray":
            rv.sanitiser(k, p["hands"][1], 0.56, 640)
        c.restore()
    # what changed
    t(c, "WHAT CHANGED (v1 → v2)", 20, 580, 10, bold=True)
    box(c, 20, 588, 250, 176)
    clip(c, 20, 588, 250, 176)
    pt42.branded_person(k, "RUSH", 85, 756, 0.55 / kit.PEOPLE["RUSH"]["h"], pose="stand", face="neutral", seed=71)
    rv.rush(k, 205, 756, 0.55, "stand", "neutral")
    c.restore()
    t(c, "v1", 80, 600, 9, bold=True, col=GREY); t(c, "v2", 200, 600, 9, bold=True, col=GREY)
    # colours
    t(c, "COLOURS", 290, 612, 10, bold=True)
    sw = [("skin", kit.PEOPLE["RUSH"]["skin"]), ("hair", kit.PEOPLE["RUSH"]["hair"]), ("shirt", rv.SHIRT),
          ("tie", kit.PEOPLE["RUSH"]["tie"]), ("trousers", rv.TROUSER), ("shoes", rv.SHOE), ("sweat", rv.SWEAT),
          ("wall", TEAL)]
    for i, (lbl, col) in enumerate(sw):
        x = 290 + i * 66
        c.set_source_rgb(*col); c.rectangle(x, 620, 58, 30); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(0.8); c.rectangle(x, 620, 58, 30); c.stroke()
        t(c, lbl, x, 662, 8, bold=True)
        t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 673, 7.5, col=GREY)
    # who / costume / rules
    y = wrap(c, "WHO HE IS — Sales. Panics first, thinks never: types before he reads and rejects every "
                "correction. In Prompt Telephone he wipes VIRAL off with sanitiser, types \"Bald.\" and stabs NO.",
             290, 700, 9.5, 520)
    wrap(c, "COSTUME — Same head, skin, hair, height, white shirt and red tie as v1. New: collar over the knot, "
            "charcoal trousers, belt, black shoes, a pocket with two pens, the Day One badge, one cowlick that "
            "stands up. Sweat drop at the temple on every nervous face.", 290, y + 4, 9.5, 520)
    wrap(c, "RULES — Faces never covered; reactions face the camera. Shorter than DON, about PAM's height. "
            "New faces: ew (the sanitiser), sure (the NO), frantic (typing). Voice: fast, high, breathless "
            "(Kokoro, dry).", 830, 612, 9.5, 350)
    # phone-size check
    t(c, "PHONE-SIZE CHECK (270 px tile)", 830, 712, 9, bold=True)
    tile = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 300)
    tc = cairo.Context(tile); tc.set_source_rgb(*PAPER); tc.paint(); tk = kit.Ctx(tc, 0)
    rv.rush(tk, 120, 290, 0.9, "stab", "sure", look=(1, 0.5)); rv.rush(tk, 400, 290, 0.9, "stand", "ew")
    small = cairo.ImageSurface(cairo.FORMAT_ARGB32, 270, 150)
    sc_ = cairo.Context(small); sc_.scale(0.5, 0.5); sc_.set_source_surface(tile, 0, 0); sc_.paint()
    c.save(); c.translate(1040, 700); c.scale(0.5, 0.5); c.set_source_surface(small, 0, 0); c.paint(); c.restore()
    surf.write_to_png(out)


# ---------------------------------------------------------------- LAPTOP v2
def laptop_body(k, x, y, w, seed=3000):
    """The deadpan laptop: lid, screen, base. Returns the screen rect."""
    h = w * 0.64
    rect(k, x - w * 0.04, y + h, w * 1.08, w * 0.05, (0.55, 0.56, 0.6), seed)
    rect(k, x, y, w, h, (0.18, 0.18, 0.21), seed + 1)
    m = w * 0.025
    sx, sy, sw, sh = x + m, y + m, w - 2 * m, h - 2 * m
    rect(k, sx, sy, sw, sh, SCREEN, seed + 2, shadow=False, lw=1.5)
    return sx, sy, sw, sh


def ui_chat(k, sx, sy, sw, sh, typed):
    s = sw / 466
    pt4.laptop_face(k, sx + sw / 2, sy + 70 * s, look=(0, 0.6), scale=s)
    bx, by, bw, bh = sx + 16 * s, sy + sh - 96 * s, sw - 32 * s, 80 * s
    rect(k, bx, by, bw, bh, (1, 1, 1), 3100, shadow=False, lw=2)
    k.c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); k.c.set_font_size(60 * s)
    k.c.move_to(bx + 18 * s, by + 60 * s); k.c.set_source_rgb(*INK); k.c.show_text(typed)


def ui_dialog(k, sx, sy, sw, sh, pressed=False):
    s = sw / 466
    ui_chat(k, sx, sy, sw, sh, "Bald.")
    dx, dy, dw, dh = sx + 30 * s, sy + 26 * s, sw - 60 * s, 176 * s
    rect(k, dx, dy, dw, dh, (1, 1, 1), 3110, lw=2.5)
    kit.text(k, "Did you mean:", dx + dw / 2, dy + 38 * s, 32 * s, INK)
    kit.text(k, "Bold?", dx + dw / 2, dy + 82 * s, 46 * s, INK)
    rect(k, dx + 30 * s, dy + 114 * s, 140 * s, 48 * s, UI_GREEN, 3111, lw=2)
    kit.text(k, "Yes", dx + 100 * s, dy + 138 * s, 28 * s, (1, 1, 1))
    off = 4 * s if pressed else 0
    rect(k, dx + dw - 170 * s, dy + 114 * s + off, 140 * s, 48 * s, UI_RED if pressed else UI_GREY, 3112, lw=2)
    kit.text(k, "NO", dx + dw - 100 * s, dy + 138 * s + off, 28 * s, (1, 1, 1))


def don_photo(k, x0, y0, w, h):
    """DON v4's own drawing, head and shoulders, clipped into the post's photo (pt4.don_portrait drew the old DON)."""
    c = k.c
    rect(k, x0, y0, w, h, (0.72, 0.85, 0.95), 3125, shadow=False, lw=1.5)
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    sc = h / 200 * 1.85
    dv.don(k, x0 + w / 2, y0 + h * 0.52 + 302 * sc, sc, "stand", "smug", seed=3126, badge=False, stain=False)
    c.restore()


def ui_post(k, sx, sy, sw, sh):
    """The simplified post (grill 9 Dec): logo + name, DON's photo, BALD, the reactions. No caption, no action bar."""
    s = sw / 466
    c = k.c
    rect(k, sx, sy, sw, sh, (1, 1, 1), 3120, shadow=False, lw=1.5)
    brand.mark(c, sx + 12 * s, sy + 10 * s, 34 * s, zzz=False)
    t(c, "UptimeZ Inc.", sx + 54 * s, sy + 34 * s, 20 * s, bold=True)
    don_photo(k, sx + 14 * s, sy + 52 * s, sw - 28 * s, sh - 128 * s)
    kit.text(k, "BALD", sx + sw / 2, sy + sh - 48 * s, 44 * s, INK)
    for i, col in enumerate([(0.24, 0.45, 0.85), (0.88, 0.25, 0.30), (0.97, 0.72, 0.15)]):
        ellipse(k, sx + (22 + i * 16) * s, sy + sh - 16 * s, 8 * s, 8 * s, col, 3130 + i, shadow=False, lw=1.2)
    t(c, "Don and 2,431 others", sx + 74 * s, sy + sh - 11 * s, 14 * s, col=GREY)


def new_order(k, sx, sy, sw, sh, u):
    """The loop beat: DON's hand slides a new crumpled printout over the screen (u 0..1)."""
    c = k.c
    px = sx + sw * (1.15 - 0.75 * u)
    c.save(); c.translate(px, sy + sh * 0.55); c.rotate(-0.12)
    rect(k, -sw * 0.32, -sh * 0.42, sw * 0.64, sh * 0.84, (1, 1, 1), 3140, lw=2)
    c.set_source_rgb(0.7, 0.72, 0.76); c.set_line_width(2)
    for i in range(6):
        c.move_to(-sw * 0.24, -sh * 0.28 + i * sh * 0.1); c.line_to(sw * (0.2 - 0.04 * (i % 2)), -sh * 0.28 + i * sh * 0.1)
        c.stroke()
    ellipse(k, sw * 0.30, sh * 0.10, 16, 18, kit.PEOPLE["DON"]["skin"], 3141, shadow=False, lw=2)   # his hand
    rect(k, sw * 0.33, sh * 0.02, 90, 30, (0.97, 0.97, 0.95), 3142, lw=2)                         # shirt cuff
    c.restore()


def laptop_sheet(out):
    surf, c, k = base("LAPTOP", "The AI · deadpan · v2: the face, the eye-roll and one UI kit for the Prompt Telephone loop")
    t(c, "FACE", 20, 92, 10, bold=True)
    faces = [("deadpan", dict(look=(0, 0))), ("looks at RUSH (down-left)", dict(look=(-0.8, 0.7))),
             ("looks at DON (left)", dict(look=(-1, -0.2))), ("eye-roll 1/3", dict(roll=0.3)),
             ("eye-roll 2/3", dict(roll=0.6)), ("eye-roll 3/3 (held)", dict(roll=0.9))]
    for i, (lbl, kw) in enumerate(faces):
        x, y = 20 + (i % 3) * 194, 100 + (i // 3) * 158
        box(c, x, y, 188, 152, lbl)
        sx, sy, sw, sh = laptop_body(k, x + 24, y + 16, 140, 3000 + i * 5)
        pt4.laptop_face(k, sx + sw / 2, sy + sh * 0.45, scale=sw / 330, **kw)
    t(c, "UI KIT · ONE FILM, ONE LOOK", 610, 92, 10, bold=True)
    screens = [("1 · chat: \"Bald.\" (the typo in plain sight)", lambda *r: ui_chat(k, *r, "Bald.")),
               ("2 · Did you mean: Bold? [Yes] [NO]", lambda *r: ui_dialog(k, *r)),
               ("3 · NO pressed: red, pushed in", lambda *r: ui_dialog(k, *r, pressed=True)),
               ("4 · the post: logo, DON, BALD, reactions", lambda *r: ui_post(k, *r))]
    for i, (lbl, fn) in enumerate(screens):
        x, y = 610 + (i % 2) * 290, 100 + (i // 2) * 210
        box(c, x, y, 284, 204, lbl)
        r = laptop_body(k, x + 22, y + 14, 240, 3050 + i * 5)
        fn(*r)
    t(c, "THE LOOP BEAT", 20, 438, 10, bold=True)
    for i, u in enumerate((0.0, 0.5, 1.0)):
        x = 20 + i * 194
        box(c, x, 446, 188, 152, ["eye-roll held", "DON's printout slides in", "covers the screen → frame 0"][i])
        clip(c, x, 446, 188, 152)
        sx, sy, sw, sh = laptop_body(k, x + 24, 462, 140, 3080 + i * 5)
        pt4.laptop_face(k, sx + sw / 2, sy + sh * 0.45, scale=sw / 330, roll=0.9)
        if u > 0:
            new_order(k, sx, sy, sw, sh, u)
        c.restore()
    t(c, "RULES", 610, 540, 10, bold=True)
    y = 556
    for line in ["An ordinary laptop, not a robot or a mascot. No brand logos on it.",
                 "Face: two dots and a flat line. It never smiles. Its one expression is the eye-roll, once, "
                 "after the punchline, then DON's new printout covers it.",
                 "The only competent one: it offers the right answer (Bold?) and gets overruled.",
                 "UI kit: white cards, rounded corners, Inter bold; Yes green, NO grey until pressed (red, "
                 "pushed in). One story word per screen is the biggest thing on it: Bald. · Bold? · BALD.",
                 "The post is simplified (grill 9 Dec): logo + UptimeZ Inc., DON's own drawing as the photo, "
                 "BALD, the reactions. No caption, no action bar.",
                 "Voice: none. It speaks through the screen: a polite chime, a thud on NO, a pop on the post."]:
        y = wrap(c, "• " + line, 610, y, 9.5, 570) + 3
    t(c, "COLOURS", 20, 628, 10, bold=True)
    for i, (lbl, col) in enumerate([("lid", (0.18, 0.18, 0.21)), ("screen", SCREEN), ("base", (0.55, 0.56, 0.6)),
                                    ("Yes", UI_GREEN), ("NO idle", UI_GREY), ("NO pressed", UI_RED)]):
        x = 20 + i * 90
        c.set_source_rgb(*col); c.rectangle(x, 636, 80, 30); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(0.8); c.rectangle(x, 636, 80, 30); c.stroke()
        t(c, lbl, x, 678, 8, bold=True)
        t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 689, 7.5, col=GREY)
    surf.write_to_png(out)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(d, exist_ok=True)
    rush_sheet(os.path.join(d, "uptimez-rush-v2-sheet.png"))
    laptop_sheet(os.path.join(d, "uptimez-laptop-v2-sheet.png"))
