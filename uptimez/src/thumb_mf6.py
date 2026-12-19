"""Three covers for "Mandatory Fun", 16 Dec, after v6 was rejected: a frame of the film with a headline on it is not
a cover (rules-covers 0, lesson 284), and the v6 yank frame was exactly that -- small faces, a dead chair in the
middle, an empty bottom third. rules-covers 3.4: when the concept fails, three different covers, each one emotion /
one conflict / one object, and Tomas picks.

All three are drawn with the film's own seated rigs through a cover camera (not a shot camera), the set's wall sign
off behind the title (1.6), hands on their canon rows (Don `fist` pulling, Pam `quiet`, each inside `cuffed_wrist`),
the chain `hands_cuff.chain` (100 units) never longer than its span, both cuffs clear of the table's top face so
nothing is eaten by the repaint band (lesson 298).

A  BOTH -- the pair tight, the cuffs in the gap between them just under their chins, the chain diagonal and nearly
   taut. Emotion: his panic against her bliss. Conflict: chained to her. Object: the chain.
B  HIM  -- Don alone, close: his cuffed fist up beside his face, the chain running out of the frame to the right,
   still taut. Emotion: panic. Conflict: something off-frame holds him. Object: the cuff on his wrist.
C  HER  -- Pam close and content, Don's cuffed fist and the chain coming in from the left edge. Emotion: her calm.
   Conflict: she is the anchor. Object: the chain across her.

Usage: python3 thumb_mf6.py OUTDIR
"""
import sys
import os
import math
import cairo
import kit
import thumb_mf2 as t2
import mf_sb as sb
import mf_set as ms
import don_mf as dm

DON_X, PAM_X = ms.POS["don"], ms.POS["pam"]
DON_SEAT, PAM_SEAT = sb.SEAT - 20, sb.SEAT
DON_HEAD, PAM_HEAD = (690, 482), (840, 532)     # measured on the seated pose; r ~ 50


def don_at(wx, wy):
    return dm.ik(1, wx - DON_X, wy - DON_SEAT)


def pam_at(wx, wy):
    return t2.low_elbow(-1, wx - PAM_X, wy - PAM_SEAT)


# key, camera, Don's cuffed wrist, Pam's cuffed wrist, faces
COVERS = [
    ("a_both", (765, 520, 2.16), (718, 540), (805, 590), ("panic_o", "quiet")),
    ("b_him", (706, 496, 2.90), (750, 500), (805, 600), ("panic_o", "quiet")),
    ("c_her", (862, 548, 2.70), (730, 545), (800, 592), ("panic_o", "quiet")),
]


def render(out, cam, don_w, pam_w, faces, title=True):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf)
    c.save(); c.scale(2, 2)
    k = kit.Ctx(c, 0)
    sign0 = ms.pt42.wall_sign
    ms.pt42.wall_sign = lambda *a, **kw: None
    try:
        sb.PANEL_DUR["s12"] = 1.0
        sb.S12_OVR.clear()
        sb.S12_OVR.update(look=t2.DON_LOOK, don_hand="fist", pam_cuff=pam_at(*pam_w))
        sb.cuffed_pair(k, 0.0, cam, "s12", don_face=faces[0], pam_face=faces[1], don_cuff=don_at(*don_w))
    finally:
        ms.pt42.wall_sign = sign0
        sb.S12_OVR.clear()
    c.restore()
    if title:
        t2.headline(c, "TEAM", 540, 395, 190)
        t2.headline(c, "BUILDING.", 540, 557, 190)
    surf.write_to_png(out)


if __name__ == "__main__":
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(outdir, exist_ok=True)
    for key, cam, dw, pw, faces in COVERS:
        render(os.path.join(outdir, "mf_cover_%s.png" % key), cam, dw, pw, faces)
        print("%-7s span %5.1f  cuffs %d / %d above the table" %
              (key, math.hypot(dw[0] - pw[0], dw[1] - pw[1]), ms.TABLE_TOP - dw[1], ms.TABLE_TOP - pw[1]))


FINAL = "a_both"        # Tomas, 16 Dec: "A"


def final(out):
    """The picked cover (A), rebuilt byte for byte from the entry above."""
    key, cam, dw, pw, faces = next(c for c in COVERS if c[0] == FINAL)
    render(out, cam, dw, pw, faces)


def checks(new_png, old_png, out):
    """rules-covers 2: full size, the 1080x1440 profile grid, the feed tile beside the old cover."""
    from PIL import Image, ImageDraw
    new, old = Image.open(new_png).convert("RGB"), Image.open(old_png).convert("RGB")
    pad, lab = 24, 40
    full = new.resize((324, 576), Image.LANCZOS)
    grid = new.crop((0, 240, 1080, 1680)).resize((324, 432), Image.LANCZOS)
    sh = Image.new("RGB", (324 * 2 + pad * 4 + 120 * 2, 576 + lab * 2 + pad * 2), (240, 240, 242))
    d = ImageDraw.Draw(sh)
    x = pad
    for im, cap in ((full, "full 1080x1920"), (grid, "profile grid (y 240-1680)")):
        sh.paste(im, (x, pad + lab)); d.text((x, pad + lab - 18), cap, fill=(20, 20, 20)); x += im.width + pad
    d.text((x, pad + lab - 18), "feed 120x213: new / old (v4)", fill=(20, 20, 20))
    sh.paste(new.resize((120, 213), Image.LANCZOS), (x, pad + lab))
    sh.paste(old.resize((120, 213), Image.LANCZOS), (x + 130, pad + lab))
    d.text((x, pad + lab + 220), "v7  TEAM BUILDING.", fill=(20, 20, 20))
    d.text((x + 130, pad + lab + 220), "v4  MANDATORY FUN.", fill=(20, 20, 20))
    sh.save(out)
