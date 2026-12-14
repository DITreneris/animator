"""Covers v3 for "The Best Candidate" (published as "Job Interviews in 2026 Be Like..."), 1080x1920.

v2 (thumb_bc.py) was a frame of the film at 76.8 s under a navy band: lesson 284 / rules-covers.md say a film frame
is not a cover (two wall signs and a bubble to read, the title in a band, the top 40 % bare wall). v3 is drawn with
the film's own rigs (bc_anim5 over bc_sb: don_bc, mom_bc, robot_mf) on the canon wall (bc_reskin), the set's signs off
for the cover, the title in Lilita One. Three versions, each one emotion / one conflict / one object:

A  HIRED: HIS MOM.  Mom in front, smug, holding up the robot's verdict (a green stamped card, a tick, no words);
                    Don behind her mortified; the robot far too happy.
B  NO BIAS.         The BIAS MONITOR's green screen as a big tick over the three; Mom sweet in front, Don panicking.
C  DONNIE!          The licked thumb: Mom going for his face, Don frozen ("obey"), a close two-shot.

Usage: python3 thumb_bc_v3.py strip OUTDIR | covers OUTDIR
"""
import math
import os
import sys
import cairo
import kit
from kit import INK
sys.argv = sys.argv[:1] + sys.argv[1:]
import bc_anim5 as V

A, B = V.A, V.B
S = A.S
import don_bc as db
import mom_bc as mb


def _no_signs():
    """The set's wall words off for the cover (the headline is the only words); returns an undo."""
    names = [n for n in ("poster", "notice", "hiring", "monitor") if hasattr(S, n)]
    keep = {n: getattr(S, n) for n in names}
    for n in names:
        setattr(S, n, lambda *a, **kw: None)

    def undo():
        for n, f in keep.items():
            setattr(S, n, f)
    return undo


def stage(cam, draw, signs=False):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf)
    c.scale(2, 2)
    m = c.get_matrix(); m.invert(); B._BASE[0] = m
    B.HEADS.clear()
    for v in B.QA.values():
        v[:] = []
    c.set_source_rgb(*kit.WALL); c.paint()
    k = kit.Ctx(c, 0)
    A.CUR.update(t=80.0, mon="idle", mon_t=0.0, tl=0.5, d=1.0, u=0.5, name="cover", push=0.0, shake=(0, 0))
    undo = (lambda: None) if signs else _no_signs()
    try:
        B.world(k, cam, lambda: draw(k))
    finally:
        undo()
    A.light(k)
    kit.grain(k, 0.05)
    return surf, c


def headline(c, txt, y, size=124, col=(1, 1, 1)):
    c.save(); c.identity_matrix()
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > 960:
        size -= 4; c.set_font_size(size); e = c.text_extents(txt)
    x = 540 - e.x_advance / 2 - e.x_bearing
    c.move_to(x + 8, y + 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.move_to(x, y); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(22); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
    c.restore()


def pair(k, don_face, mom_face, mom_pose="hip", mom_look=(0.9, 0.4), don_look=(-1, 0.3), thrust=0.0, mouth=None):
    S.backdrop(k, 0.0, "clear")
    B.don_up(k, B.DON_X, "stand", don_face, look=don_look, tense=True)
    B.mom_up(k, B.MOM_X, S.FEET, 1.0, mom_pose, mom_face, look=mom_look, bag=False, thrust=thrust, mouth=mouth)


def strip(outdir):
    """The faces at feed size, in the cover's own layout: pick by eye, not by name (rules-covers 1.4)."""
    import numpy as np
    from PIL import Image
    cam = (B.MOM_X + 56, S.FEET - 236, 2.6)
    don_faces = ["mortified", "sheepish", "obey", "panic", "panic_o", "flat", "indignant", "beam"]
    mom_faces = ["proud", "sweet", "stern", "shout", "unimpressed"]
    tiles = []
    for i in range(max(len(don_faces), len(mom_faces))):
        df = don_faces[i % len(don_faces)]; mf = mom_faces[i % len(mom_faces)]
        surf, c = stage(cam, lambda k: pair(k, df, mf))
        p = os.path.join(outdir, "strip_%d.png" % i); surf.write_to_png(p)
        im = Image.open(p).convert("RGB").resize((120, 213), Image.LANCZOS)
        big = Image.open(p).convert("RGB").crop((120, 360, 1080, 1080)).resize((240, 180), Image.LANCZOS)
        tile = Image.new("RGB", (240, 213 + 180 + 30), "white")
        tile.paste(im, (60, 0)); tile.paste(big, (0, 213))
        from PIL import ImageDraw
        ImageDraw.Draw(tile).text((4, 213 + 182), "Don %s / Mom %s" % (df, mf), fill="black")
        tiles.append(tile)
    sheet = Image.new("RGB", (240 * len(tiles), tiles[0].height), "white")
    for i, t in enumerate(tiles):
        sheet.paste(t, (240 * i, 0))
    sheet.save(os.path.join(outdir, "bc_cover_v3_face_strip.png"))
    print("wrote strip")


MO = mb.mo
GREEN, GREEN_D, PAPER = (0.16, 0.62, 0.38), (0.10, 0.42, 0.26), (0.97, 0.95, 0.89)
CARD_HOLD = MO.ik(-1, -44, mb.BT + 112) + MO.ik(1, 44, mb.BT + 112)    # both hands up at the card's lower corners


def tick(c, x, y, r, lw):
    c.new_path(); c.move_to(x - r * 0.55, y + r * 0.02); c.line_to(x - r * 0.12, y + r * 0.45); c.line_to(x + r * 0.62, y - r * 0.5)
    c.set_line_cap(1); c.set_line_join(1)
    c.set_source_rgb(*INK); c.set_line_width(lw + 6); c.stroke_preserve()
    c.set_source_rgb(1, 1, 1); c.set_line_width(lw); c.stroke()


def verdict_card(k, x, y, w, h, rot=-0.08):
    """The robot's verdict as an icon: a paper with a green stamp and a tick (the film's HIRED card, no words)."""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(rot)
    kit.cut(k, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], PAPER, lw=2.6)
    r = min(w, h) * 0.36
    c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgb(*GREEN); c.fill_preserve()
    c.set_source_rgb(*GREEN_D); c.set_line_width(4); c.stroke()
    c.new_path(); c.arc(0, 0, r * 0.82, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.set_line_width(2); c.stroke()
    tick(c, 0, 0, r * 0.9, 7)
    c.restore()


def hands_on_card(k, x, y, w, h, rot=-0.08):
    c = k.c
    c.save(); c.translate(x, y); c.rotate(rot)
    for sx in (-1, 1):
        kit.ellipse(k, sx * (w / 2 - 4), h / 2 - 4, 13, 13, mb.SKIN if hasattr(mb, "SKIN") else MO.SKIN, 5, shadow=False, lw=2.4)
    c.restore()


def monitor_tick(k, x, y, w, h):
    """The BIAS MONITOR in its canon frame, the green screen as a tick (no words)."""
    c = k.c
    kit.cut(k, [(x - w / 2 - 9, y - h / 2 - 9), (x + w / 2 + 9, y - h / 2 - 9), (x + w / 2 + 9, y + h / 2 + 9),
                (x - w / 2 - 9, y + h / 2 + 9)], (0.16, 0.16, 0.19), lw=3)
    kit.cut(k, [(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], GREEN,
            shadow=False, lw=2)
    tick(c, x, y + 2, h * 0.42, 11)


def cover_a():
    mx = B.MOM_X
    cx, cy, cw, ch_ = mx + 2, S.FEET + mb.BT + 64, 104, 82

    def d(k):
        S.backdrop(k, 0.0, "clear")
        B.rm.robot(k, mx - 112, S.FEET_BACK - 6, 1.0, "stand", "approved", look=(1, 0.2), seed=97)
        B.don_up(k, B.DON_X - 4, "stand", "panic_o", look=(-1, 0.5), tense=True)
        B.mom_up(k, mx, S.FEET, 1.0, CARD_HOLD, "sweet", look=(0, 0), bag=False)
        verdict_card(k, cx, cy, cw, ch_)
        hands_on_card(k, cx, cy, cw, ch_)
    surf, c = stage((mx - 10, S.FEET - 260, 1.45), d)
    headline(c, "HIRED: HIS MOM.", 420)
    return surf


def cover_b():
    mx = B.MOM_X

    def d(k):
        S.backdrop(k, 0.0, "clear")
        monitor_tick(k, mx + 50, S.FEET - 405, 150, 84)
        B.don_up(k, B.DON_X - 4, "stand", "sheepish", look=(-1, 0.3), tense=True)   # v3.1: an uneasy corporate smile
        B.mom_up(k, mx, S.FEET, 1.0, "bag", "sweet", look=(0, 0), bag=True)
    surf, c = stage((mx + 50, S.FEET - 292, 1.45 * B1_ZOOM), d)
    headline(c, B1_TITLE, 430, size=150)
    return surf


B1_ZOOM, B1_TITLE = 1.08, "100% UNBIASED."   # v3.1 (Tomas 14 Dec): B, the cast ~8 % bigger, this title


def cover_c():
    mx = B.MOM_X

    def d(k):
        S.backdrop(k, 0.0, "clear")
        B.don_up(k, B.DON_X - 12, "stand", "panic_o", look=(-1, 0.4), tense=True)
        B.mom_up(k, mx + 6, S.FEET, 1.0, "lick", "stern", look=(1.0, 0.4), bag=False)
    surf, c = stage((mx + 60, S.FEET - 270, 1.7), d)
    headline(c, "DONNIE!", 430, size=190)
    return surf


def checks(outdir, old_png):
    """rules-covers 2: full size, 120x213, the profile-grid crop (y 240-1680), old vs new at 120 px."""
    from PIL import Image, ImageDraw
    names = ["A", "B", "C"]
    ims = [Image.open(os.path.join(outdir, "bc_cover_v3_%s.png" % n)).convert("RGB") for n in names]
    old = Image.open(old_png).convert("RGB")
    W_ = 1080 // 3
    sheet = Image.new("RGB", (W_ * 3 + 40, 640 + 30 + 480 + 30 + 240 + 40), "white")
    dr = ImageDraw.Draw(sheet)
    for i, (n, im) in enumerate(zip(names, ims)):
        x = i * (W_ + 20)
        sheet.paste(im.resize((W_, 640), Image.LANCZOS), (x, 0))
        dr.text((x + 4, 644), "%s  full size (shown 1/3)" % n, fill="black")
        g = im.crop((0, 240, 1080, 1680)).resize((W_, 480), Image.LANCZOS)
        sheet.paste(g, (x, 670)); dr.text((x + 4, 1152), "grid crop 1080x1440", fill="black")
    y = 1180
    feed = [old] + ims
    for i, im in enumerate(feed):
        sheet.paste(im.resize((120, 213), Image.LANCZOS), (20 + i * 150, y))
        dr.text((20 + i * 150, y + 216), "v2 (old)" if i == 0 else "v3 " + names[i - 1], fill="black")
    sheet.save(os.path.join(outdir, "bc_cover_v3_checks.png"))
    print("wrote checks")


if __name__ == "__main__":
    A.load_pushes()
    mode, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    if mode == "strip":
        strip(out)
    if mode == "b1":                                       # the pick: B with 100% UNBIASED., one checks sheet vs v2
        cover_b().write_to_png(os.path.join(out, "bc_cover_v3_1.png")); print("wrote v3.1")
        from PIL import Image, ImageDraw
        im = Image.open(os.path.join(out, "bc_cover_v3_1.png")).convert("RGB")
        old = Image.open(sys.argv[3] if len(sys.argv) > 3 else "../the-best-candidate/bc_cover_v2.png").convert("RGB")
        sh = Image.new("RGB", (360 + 20 + 360 + 20 + 300, 690), "white"); dr = ImageDraw.Draw(sh)
        sh.paste(im.resize((360, 640), Image.LANCZOS), (0, 0)); dr.text((4, 650), "full size (shown 1/3)", fill="black")
        g = im.crop((0, 240, 1080, 1680)).resize((360, 480), Image.LANCZOS)
        sh.paste(g, (380, 0)); dr.text((384, 490), "grid crop 1080x1440", fill="black")
        sh.paste(old.resize((120, 213), Image.LANCZOS), (760, 0)); dr.text((760, 216), "v2 (old) 120 px", fill="black")
        sh.paste(im.resize((120, 213), Image.LANCZOS), (900, 0)); dr.text((900, 216), "v3.1 120 px", fill="black")
        sh.save(os.path.join(out, "bc_cover_v3_1_checks.png")); print("wrote checks")
    if mode == "covers":
        for n, f in (("A", cover_a), ("B", cover_b), ("C", cover_c)):
            f().write_to_png(os.path.join(out, "bc_cover_v3_%s.png" % n)); print("wrote", n)
        checks(out, sys.argv[3] if len(sys.argv) > 3 else "../the-best-candidate/bc_cover_v2.png")
