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
import rush_v3 as rv
import canon_hands
import pt_hands as ph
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
    with canon_hands.people():
        return _rush_sheet(out)


def _rush_sheet(out):
    surf, c, k = base("RUSH", "Sales · The Human Emergency: mistakes speed for competence · v3")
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
    t(c, "DON v4 · PAM mf · RUSH v3 (same scale)", 296, 345, 8.5, col=GREY)
    # expressions
    t(c, "EXPRESSIONS", 640, 92, 10, bold=True)
    for i, (f, lk) in enumerate(EXPRS):
        x, y = 640 + (i % 4) * 136, 100 + (i // 4) * 126
        box(c, x, y, 130, 120, f)
        clip(c, x, y, 130, 106); rv.rush(k, x + 38, y + 330, 1.05, "stand", f, look=lk, seed=610 + i); c.restore()
    # poses for this film
    t(c, "POSES FOR THE LOOP", 290, 380, 10, bold=True)
    poses = [("stand", "neutral", (0, 0), None), ("type · frantic", "frantic", (0.5, 1), "type"),
             ("spray · ew", "ew", (0, 0), "spray"), ("stab NO · sure", "sure", (1, 0.5), "stab"),
             ("panic", "panic", (0, 0), "panic"), ("shock", "shock", (0, 0), "shock")]
    for i, (lbl, f, lk, pose) in enumerate(poses):
        x, y = 290 + i * 150, 388
        box(c, x, y, 144, 200, lbl)
        clip(c, x, y, 144, 186)
        with canon_hands.people(right=ph._HELD if pose == "spray" else ("point_t" if pose == "stab" else "quiet")):
            rv.rush(k, x + (52 if pose == "spray" else 72), y + 180, 0.56, pose or "stand", f, look=lk, seed=620 + i)
            rec = ph.last_hand(1)
        if pose == "spray":                                            # wrap_palm round the bottle (hands canon)
            hx, hy, w, d = ph.to_base(k, rec)
            skin = kit.PEOPLE["RUSH"]["skin"]
            canon_hands.wrap_palm(c, hx, hy, w * 0.8, math.pi / 2, skin, 1, "back")
            ph.bottle(k, hx, hy, w)
            canon_hands.wrap_palm(c, hx, hy, w * 0.8, math.pi / 2, skin, 1, "front")
        c.restore()
    # what changed
    t(c, "WHAT CHANGED (v1 → v3)", 20, 580, 10, bold=True)
    box(c, 20, 588, 250, 176)
    clip(c, 20, 588, 250, 176)
    pt42.branded_person(k, "RUSH", 85, 756, 0.55 / kit.PEOPLE["RUSH"]["h"], pose="stand", face="neutral", seed=71)
    rv.rush(k, 205, 756, 0.55, "stand", "neutral")
    c.restore()
    t(c, "v1", 80, 600, 9, bold=True, col=GREY); t(c, "v3", 200, 600, 9, bold=True, col=GREY)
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
    y = wrap(c, "WHO HE IS — The Human Emergency. He mistakes speed for competence: he acts before he "
                "understands, causes the crisis, then heroically tries to fix it. In Prompt Telephone he wipes VIRAL off with sanitiser, types \"Bald.\" and stabs NO.",
             290, 700, 9.5, 520)
    wrap(c, "COSTUME — Same head, skin, height, white shirt and red tie as v1. v2: collar, charcoal trousers, belt, "
            "black shoes, the Day One badge, a sweat drop on nervous faces. v3 (review 9 Dec): a natural hairline "
            "(not a helmet), the cowlick 30 % bigger and alive (up in a panic, drooping when let down), the tie "
            "always crooked, a 5° lean into the hurry, asymmetric brows, three pens and one uncapped, panic with "
            "tiny pupils.", 290, y + 4, 9.5, 520)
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


# ---------------------------------------------------------------- LAPTOP v3
# v3 (Tomas 9 Dec, outside review of v2): one seed, so the body is identical in every frame; a keyboard deck
# in perspective, hinge, trackpad and a green LED, so it reads as a laptop and not a TV; a thin highlight on
# the lid; the UI clean and geometric (the body stays hand-drawn); one eye system: small white eyes whose size
# never changes, only the pupils move (looks, the freeze, the eye-roll).
LSEED = 3000
LID, DECK, DECK_DARK = (0.18, 0.18, 0.21), (0.62, 0.63, 0.67), (0.45, 0.46, 0.50)
LED = (0.20, 0.85, 0.45)


def laptop_body(k, x, y, w, seed=LSEED):
    """The laptop, always with the same seed. Returns the screen rect."""
    c = k.c
    h = w * 0.62
    d = w * 0.14                                                           # depth of the deck in perspective
    cut_ = kit.cut
    cut_(k, [(x - w * 0.02, y + h), (x + w * 1.02, y + h), (x + w * 1.10, y + h + d), (x - w * 0.10, y + h + d)],
         DECK, seed=LSEED + 10) if False else None
    kit.cut(k, [(x - w * 0.02, y + h), (x + w * 1.02, y + h), (x + w * 1.10, y + h + d), (x - w * 0.10, y + h + d)],
            DECK)
    c.set_source_rgb(*DECK_DARK); c.rectangle(x - w * 0.10, y + h + d, w * 1.20, w * 0.018); c.fill()   # darker edge
    c.set_source_rgba(*DECK_DARK, 0.55)                                                         # key rows
    for r in range(2):
        yy = y + h + d * (0.22 + r * 0.26)
        c.rectangle(x + w * (0.10 - r * 0.02), yy, w * (0.80 + r * 0.04), d * 0.14); c.fill()
    c.set_source_rgb(*DECK_DARK); c.set_line_width(1.2)                                       # trackpad
    c.rectangle(x + w * 0.40, y + h + d * 0.74, w * 0.20, d * 0.20); c.stroke()
    ellipse(k, x + w * 0.94, y + h + d * 0.55, 2.2, 2.2, LED, LSEED + 3, shadow=False, outline=False)  # the LED
    rect(k, x, y, w, h, LID, LSEED + 1)
    c.set_source_rgba(1, 1, 1, 0.22); c.set_line_width(1.6)                                   # thin lid highlight
    c.move_to(x + w * 0.06, y + 3.5); c.line_to(x + w * 0.55, y + 3.5); c.stroke()
    m = w * 0.03
    sx, sy, sw, sh = x + m, y + m, w - 2 * m, h - 2 * m
    c.set_source_rgb(*SCREEN); c.rectangle(sx, sy, sw, sh); c.fill()                         # the screen: clean
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(2)                                      # faint glass sheen
    c.move_to(sx + sw * 0.70, sy + 2); c.line_to(sx + sw * 0.56, sy + sh * 0.45); c.stroke()
    return sx, sy, sw, sh


def face3(k, cx, cy, s, look=(0, 0), roll=None):
    """Small white eyes (same size always), pupils only move; flat mouth. roll 0..1 = the eye-roll."""
    c = k.c
    for dx in (-40, 40):
        ex = cx + dx * s
        c.set_source_rgb(1, 1, 1); c.arc(ex, cy, 13 * s, 0, 2 * math.pi); c.fill_preserve()
        c.set_source_rgb(*INK); c.set_line_width(2.4 * s); c.stroke()
        if roll is not None:
            a = math.pi + roll * math.pi * 0.5                        # from the side, up, held at the top
            px, py = ex + math.cos(a) * 7.5 * s, cy + math.sin(a) * 7.5 * s
        else:
            px, py = ex + look[0] * 6 * s, cy + look[1] * 6 * s
        c.set_source_rgb(*INK); c.arc(px, py, 5.5 * s, 0, 2 * math.pi); c.fill()
    c.set_line_width(4.5 * s); c.set_line_cap(1)
    c.move_to(cx - 26 * s, cy + 34 * s); c.line_to(cx + 26 * s, cy + 34 * s); c.stroke()


def _box(c, x, y, w, h, fill, r=6, lw=2.0, line=INK):
    """A clean UI card (no jitter: the AI is the tidy one)."""
    brand._rrect(c, x, y, w, h, r); c.set_source_rgb(*fill); c.fill_preserve()
    c.set_source_rgb(*line); c.set_line_width(lw); c.stroke()


def _ctext(c, s_, x, y, size, col=INK, bold=True):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); e = c.text_extents(s_)
    c.set_source_rgb(*col); c.move_to(x - e.x_advance / 2, y + size * 0.35); c.show_text(s_)


def ui_chat(k, sx, sy, sw, sh, typed):
    c = k.c
    s = sw / 466
    face3(k, sx + sw / 2, sy + 68 * s, s * 1.2, look=(-0.3, 0.8))
    bx, by, bw, bh = sx + 18 * s, sy + sh - 92 * s, sw - 36 * s, 74 * s
    _box(c, bx, by, bw, bh, (1, 1, 1), r=8 * s)
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(56 * s)
    c.set_source_rgb(*INK); c.move_to(bx + 20 * s, by + 56 * s); c.show_text(typed)


def ui_dialog(k, sx, sy, sw, sh, pressed=False):
    c = k.c
    s = sw / 466
    ui_chat(k, sx, sy, sw, sh, "Bald.")
    dx, dy, dw, dh = sx + 36 * s, sy + 24 * s, sw - 72 * s, 168 * s
    _box(c, dx, dy, dw, dh, (1, 1, 1), r=10 * s, lw=2.5)
    _ctext(c, "Did you mean:", dx + dw / 2, dy + 34 * s, 28 * s, bold=False)
    _ctext(c, "Bold?", dx + dw / 2, dy + 76 * s, 44 * s)
    _box(c, dx + 28 * s, dy + 112 * s, 140 * s, 42 * s, UI_GREEN, r=21 * s, lw=0)
    _ctext(c, "Yes", dx + 98 * s, dy + 133 * s, 24 * s, (1, 1, 1))
    off = 3 * s if pressed else 0
    _box(c, dx + dw - 168 * s, dy + 112 * s + off, 140 * s, 42 * s, UI_RED if pressed else UI_GREY, r=21 * s, lw=0)
    _ctext(c, "NO", dx + dw - 98 * s, dy + 133 * s + off, 24 * s, (1, 1, 1))


def don_photo(k, x0, y0, w, h):
    """DON v4's own drawing, head and shoulders, clipped into the post's photo."""
    c = k.c
    c.set_source_rgb(0.72, 0.85, 0.95); c.rectangle(x0, y0, w, h); c.fill()
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    sc = h / 200 * 1.85
    dv.don(k, x0 + w / 2, y0 + h * 0.52 + 302 * sc, sc, "stand", "smug", seed=3126, badge=False, stain=False)
    c.restore()


def ui_post(k, sx, sy, sw, sh):
    """The simplified post (grill 9 Dec): logo + name, DON's photo, BALD, the reactions."""
    s = sw / 466
    c = k.c
    c.set_source_rgb(1, 1, 1); c.rectangle(sx, sy, sw, sh); c.fill()
    brand.mark(c, sx + 14 * s, sy + 10 * s, 32 * s, zzz=False)
    t(c, "UptimeZ Inc.", sx + 56 * s, sy + 34 * s, 24 * s, bold=True)                 # readable at feed size
    don_photo(k, sx + 14 * s, sy + 50 * s, sw - 28 * s, sh - 140 * s)
    _ctext(c, "BALD", sx + sw / 2, sy + sh - 52 * s, 42 * s)
    for i, col in enumerate([(0.24, 0.45, 0.85), (0.88, 0.25, 0.30), (0.97, 0.72, 0.15)]):
        c.set_source_rgb(*col); c.arc(sx + (28 + i * 20) * s, sy + sh - 18 * s, 11 * s, 0, 2 * math.pi); c.fill()
    t(c, "Don and 2,431 others", sx + 92 * s, sy + sh - 10 * s, 22 * s, col=GREY, bold=True)   # 13 was 6 px at 270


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
    surf, c, k = base("LAPTOP", "The AI · silently disappointed · v3: one body, one eye system, one clean UI kit")
    t(c, "FACE · THREE REACTIONS, PUPILS ONLY", 20, 92, 10, bold=True)
    faces = [("deadpan", dict()), ("looks at RUSH", dict(look=(-0.8, 0.7))), ("looks at DON", dict(look=(-1, -0.2))),
             ("the freeze (0.5 s, nothing moves)", dict()), ("eye-roll 1/3", dict(roll=0.0)),
             ("eye-roll 2/3", dict(roll=0.5)), ("eye-roll 3/3, held", dict(roll=1.0))]
    for i, (lbl, kw) in enumerate(faces):
        x, y = 20 + (i % 4) * 146, 100 + (i // 4) * 166
        box(c, x, y, 140, 160, lbl)
        sx, sy, sw, sh = laptop_body(k, x + 12, y + 18, 116)
        face3(k, sx + sw / 2, sy + sh * 0.42, sw / 230, **kw)
    t(c, "UI KIT · ONE FILM, ONE LOOK (clean: the AI is the tidy one)", 610, 92, 10, bold=True)
    screens = [("1 · chat: \"Bald.\" (the typo in plain sight)", lambda *r: ui_chat(k, *r, "Bald.")),
               ("2 · Did you mean: Bold? [Yes] [NO]", lambda *r: ui_dialog(k, *r)),
               ("3 · NO pressed: red, pushed in", lambda *r: ui_dialog(k, *r, pressed=True)),
               ("4 · the post: logo, DON, BALD, reactions", lambda *r: ui_post(k, *r))]
    for i, (lbl, fn) in enumerate(screens):
        x, y = 610 + (i % 2) * 290, 100 + (i // 2) * 216
        box(c, x, y, 284, 210, lbl)
        fn(*laptop_body(k, x + 30, y + 12, 224))
    t(c, "THE LOOP BEAT · THE PAUSE BEFORE THE ROLL", 20, 452, 10, bold=True)
    beats = [("post up: deadpan", dict()), ("the freeze, 0.5 s", dict()), ("slow eye-roll", dict(roll=0.5)),
             ("held", dict(roll=1.0)), ("DON's printout → frame 0", dict(roll=1.0))]
    for i, (lbl, kw) in enumerate(beats):
        x = 20 + i * 117
        box(c, x, 460, 112, 130, lbl)
        clip(c, x, 460, 112, 130)
        sx, sy, sw, sh = laptop_body(k, x + 16, 474, 80)
        face3(k, sx + sw / 2, sy + sh * 0.42, sw / 230, **kw)
        if i == 4:
            ph.new_order(k, sx, sy, sw, sh, 0.85)
        c.restore()
    t(c, "RULES", 610, 552, 10, bold=True)
    y = 568
    for line in ["An ordinary laptop, not a robot or a mascot. No brand logos. Keyboard deck, hinge, trackpad, a green LED.",
                 "One body: always drawn with the same seed, identical in every frame. Hand-drawn body, clean UI.",
                 "Eyes: two small white eyes, the same size in every reaction; only the pupils move. A flat mouth.",
                 "Emotional economy: the more the humans flail, the less it moves. Three reactions: deadpan, the "
                 "freeze, the eye-roll (once, after the punchline, after a 0.5 s pause).",
                 "UI: rounded white cards, Inter bold; Yes green, NO grey until RUSH presses it (red, pushed in). "
                 "One story word per screen is the biggest thing on it: Bald. · Bold? · BALD.",
                 "\"DON is confidently incompetent. The laptop is silently disappointed.\" Voice: none; a chime, a thud, a pop."]:
        y = wrap(c, "• " + line, 610, y, 9.2, 570) + 2
    t(c, "COLOURS", 20, 628, 10, bold=True)
    for i, (lbl, col) in enumerate([("lid", LID), ("screen", SCREEN), ("deck", DECK), ("LED", LED),
                                    ("Yes", UI_GREEN), ("NO idle", UI_GREY), ("NO pressed", UI_RED)]):
        x = 20 + i * 82
        c.set_source_rgb(*col); c.rectangle(x, 636, 74, 30); c.fill()
        c.set_source_rgb(*INK); c.set_line_width(0.8); c.rectangle(x, 636, 74, 30); c.stroke()
        t(c, lbl, x, 678, 8, bold=True)
        t(c, "#%02X%02X%02X" % tuple(int(v * 255) for v in col), x, 689, 7.5, col=GREY)
    surf.write_to_png(out)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(d, exist_ok=True)
    rush_sheet(os.path.join(d, "uptimez-rush-v3-sheet.png"))
    laptop_sheet(os.path.join(d, "uptimez-laptop-v3-sheet.png"))
