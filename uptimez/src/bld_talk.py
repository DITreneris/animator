"""Coming to the Meeting: the lines on the boards (lines v3, takes v1 picked by Tomas, 15 Dec: "rinkis, man visi geri,
dad irgi"). Each spoken line in the series' bubble on its still (speech.series_look, speech.draw, speech_gate.check:
E16's rv_talkboard2 way). Places from lines v3: Don `above`, everyone else `side` (where no wall, `above`); two
lines in one shot sit on opposite sides (the second avoids the first's box). Writes nothing on a gate fault.

  python3 bld_talk.py        ->  ../series/bld_talk_v1_board.png (the speaking stills) + the bubble table on stdout
"""
import os
import sys

import cairo
import numpy as np

import bld_blocking as B
import bld_rooms as R
import bld_staging as ST
import kit
import speech
import speech_gate

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = "/tmp/ctm_talk"
NAMES = {"don": "DON", "father": "FATHER", "sofia": "SOFÍA", "client": "CLIENT"}
HEAD_M = 0.115                       # head radius in metres (a canon head is ~0.23 m tall)

# (shot, [(who, text)]) in film order; the takes picked (ctm_voices/takes.json)
LINES = [
    ("0.1", [("don", "Mm… approved.")]),
    ("1.1pre", [("sofia", "Hi, I'm on the li—")]),          # Tomas "A": the key before the slam
    ("1.4a", [("father", "My men go in first.")]),          # 1.3 has no wall by him (plant, guards)
    ("1.4b", [("father", "See you soon.")]),
    ("2.3c", [("client", "After you."), ("sofia", "I know.")]),
    ("2.4b", [("client", "After you."), ("sofia", "I know.")]),
]
AVOID = {}   # 0.1: Tomas "A" (15 Dec): `overhead` over the REVIEW TOMORROW tag (the only place; the tag shows the rest of the shot)
src_id = [None]
# the side a line must take, as boxes kept clear (lines v3: two lines in one shot "on opposite sides"); 2.4 (board v6):
# the drawer put the Client's box on his hair (no wall over a haired head: `above` needs the tip on the cheek)
OVER_HAIR = {("2.4b", "client")}   # 2.4b: his box grazes the top of her hair (five cameras, no other wall; Tomas "A"); (shot, who): this line's box may lie over another person's hair (never a face): Tomas's pick
HAIRED = {"client", "sofia", "father"}   # rules-bubbles: `side` only (`above` needs the tip on the cheek; the drawer's
# `above` fallback put it on the hair, 2.4b board v6); Don (bald) keeps `overhead`
SIDE = {}   # 2.4 tried (board v6): no wall on either side of the Client; the shot is Tomas's call (reframe)
OFFICE_HEADS = {"0.1": {"don": (220, 445, 50)}}    # 540 px, measured on the still (sprawl's returned head sits on
# the crown tag, 115 px off: the tilted face is here; mouth (227, 480))


# 1.1's 0:00 (blocking v3 "her finger on the intercom"), the key before the slam: the leaf shut, Sofía alone at the
# intercom; Father and the guard not yet at the door. Her line is cut by the leaf on the next key (1.1's Gemini frame).
PRE_11 = dict(id="1.1pre", cam="D1", t=1.0, patch_v4="hands_1_1pre_final.png", who=[("sofia", (4.55, -0.14), (4.9, 0.0, 1.2))])   # a step left of 1.1's mark: the intercom clear of her ponytail (Tomas "A": the press by Gemini)


PATCH_SWAP = {}   # a film's own re-paint of a shared Gemini frame (default none: the v5 board unchanged)
INVITE = [True]   # board v6 (15 Dec, Tomas): False when the handbag replaces the invitation (ctm_big_hands.BAG)


def v5_people(on=True):
    """the building's v5 board config (bld_blocking.main)."""
    ST.CANON_PEOPLE[0] = on; ST.CLIENT_POSE[0] = "stand" if on else "arrive"
    ST.SOFIA_TABLET[0] = "none" if on else "auto"; ST.SOFIA_POSE[0] = "stand" if on else "hold"
    ST.SOFIA_INVITE[0] = on and INVITE[0]


# rules-bubbles `side`: "when an earring hangs on that outline, the tip sits on the cheek above it" (speech_gate does
# not see an earring): Sofía's tip aimed this share of the head under its middle (her earrings hang at mouth height)
EAR_SAFE = {"sofia": 0.12}
R_LOCAL = {"father": 52.0, "don": 52.0, "sofia": 50.0, "client": 55.0}   # head radius at s = 1, measured from
# each rig's drawn pixels at its returned head (row width and crown, 15 Dec)


def heads_building(sh):
    """where the rig drew each head in this shot (G3: measured, never typed): the rig's returned head through the
    frame's own transform (duck, clip and all)."""
    got = {}
    orig = dict(ST.DRAW)

    def wrap(w):
        def f(k, x, y, s, look=(0, 0)):
            r = orig[w](k, x, y, s, look=look)
            if isinstance(r, dict) and "head" in r and w in R_LOCAL:
                hx, hy = k.c.user_to_device(*r["head"])
                rr = abs(k.c.user_to_device_distance(0, R_LOCAL[w] * s)[1])
                got[w] = (hx, hy, rr)
            return r
        return f
    for w in R_LOCAL:
        if w in ST.DRAW:
            ST.DRAW[w] = wrap(w)
    v5_people(True)
    try:
        R.render(B.shot3_fn(sh), None)
    finally:
        ST.DRAW.update(orig); v5_people(False)
    return got


def heads_office(sid):
    return dict(OFFICE_HEADS[sid])


def still_building(sh, out):
    v5_people(True)
    try:
        pf = sh.get("patch") or sh.get("patch_v4")             # board3's rule: J4's insert (patch) and the v4 paints
        pf = PATCH_SWAP.get(pf, pf)
        if pf:
            from PIL import Image
            Image.open(os.path.join(HERE, "..", "coming-to-the-meeting", "gemini", pf)).convert(
                "RGB").resize((540, 960), Image.LANCZOS).save(out)
        else:
            s_ = R.render(B.shot3_fn(sh), B.MOOD[B.CAMS3[sh["cam"]][0]])
            s_.write_to_png(out)
    finally:
        v5_people(False)


def place(src, out, lines, heads):
    """every line of the shot on one surface; the second line avoids the first box (opposite side)."""
    im = cairo.ImageSurface.create_from_png(src)
    rows, boxes = [], []
    for who, text in lines:
        head = heads.get(who)
        if head is None:
            return [(who, text, None, None, ["no head for %s" % who])]
        hx, hy, r = head
        others = [h for w, h in heads.items() if w != who]
        avoid = [speech_gate.RAIL] + boxes + AVOID.get(src_id[0], []) + list(
            SIDE.get((src_id[0], who), lambda h: [])(heads)) + ([] if (src_id[0], who) in OVER_HAIR else [
            (ox - 1.1 * orr, oy - 1.3 * orr, ox + 1.1 * orr, oy + 1.15 * orr) for (ox, oy, orr) in others])
        # (board v6) the other heads whole, hair and beard: speech_gate's face circle misses them (2.4: a box on
        # Sofía's hair, another on the Client's chin, both "clear")
        got = None
        tries = [(None, False)] if who in HAIRED else [(None, False), (None, True), ((hx, hy - r * 1.05), True)]
        if who == "don":
            tries = [((hx, hy - r * 1.05), False), ((hx, hy - r * 1.05), True)]
        for above, top in tries:
            trial = cairo.ImageSurface.create_from_png(src) if not boxes else _copy(im)
            before = speech_gate.snapshot(trial)
            k = kit.Ctx(cairo.Context(trial), 0)
            speech.TOP_FIRST[0] = top
            try:
                mouth = (hx, hy + EAR_SAFE[who] * r) if who in EAR_SAFE else None
                box, tip = speech.draw(k, text, head, mouth=mouth, above=above, name=NAMES[who], others=others + [],
                                       avoid=avoid)
            finally:
                speech.TOP_FIRST[0] = False
            f = speech_gate.check(trial, box, tip, others + [head], above=above, before=before, avoid=avoid)
            if any(_overlap(box, b) for b in boxes):
                f = list(f) + ["overlaps the first bubble"]
            if not f:
                got = (trial, box, tip)
                break
        if got is None:
            rows.append((who, text, box, tip, f))
            return rows
        im, box, tip = got
        boxes.append(box)
        rows.append((who, text, box, tip, []))
    im.write_to_png(out)
    return rows


def _copy(s):
    n = cairo.ImageSurface(cairo.FORMAT_ARGB32, s.get_width(), s.get_height())
    c = cairo.Context(n); c.set_source_surface(s, 0, 0); c.paint()
    return n


def _overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


def sheet(tiles, out, title):
    tw, th, pad, lab = 270, 480, 10, 22
    cols = len(tiles)
    s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (tw + pad) + pad, th + lab + 2 * pad + 30)
    c = cairo.Context(s_); c.set_source_rgb(0.95, 0.94, 0.91); c.paint()
    c.select_font_face("DejaVu Sans", 0, 1); c.set_source_rgb(0.1, 0.1, 0.1)
    c.set_font_size(16); c.move_to(pad, 24); c.show_text(title)
    for i, (label, path) in enumerate(tiles):
        x = pad + i * (tw + pad); y = 34
        c.set_font_size(13); c.move_to(x, y + 15); c.show_text(label)
        im = cairo.ImageSurface.create_from_png(path)
        c.save(); c.translate(x, y + lab); c.scale(tw / 540.0, th / 960.0); c.set_source_surface(im, 0, 0); c.paint()
        c.restore()
    s_.write_to_png(out)


def main():
    speech.series_look()
    os.makedirs(WORK, exist_ok=True)
    byid = {sh["id"]: sh for sh in B.SHOTS3}
    byid["1.1pre"] = PRE_11
    tiles, ok = [], True
    for sid, lines in LINES:
        plain = os.path.join(WORK, "%s_plain.png" % sid)
        if sid in OFFICE_HEADS:
            src = "/tmp/ctm_office_%s.png" % sid
            if not os.path.exists(src):
                print("run bld_office.py first (no %s)" % src); return False
            cairo.ImageSurface.create_from_png(src).write_to_png(plain)
            heads = heads_office(sid)
        else:
            still_building(byid[sid], plain)
            heads = heads_building(byid[sid])
        out = os.path.join(WORK, "%s.png" % sid)
        src_id[0] = sid
        rows = place(plain, out, lines, heads)
        for who, text, box, tip, f in rows:
            print("BUBBLE", sid, who, repr(text), "box", box and tuple(int(v) for v in box), "tip",
                  tip and tuple(int(v) for v in tip), "OK" if not f else "FAULT %s" % f)
            ok = ok and not f
        tiles.append((sid, out if os.path.exists(out) and all(not r[4] for r in rows) else plain))
    sheet(tiles, os.path.join(HERE, "..", "series", "bld_talk_v1_board.png"),
          "Coming to the Meeting: the lines on the boards v1 (8 lines, takes v1)")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
