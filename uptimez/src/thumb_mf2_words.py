"""Headline-word strip for the "Mandatory Fun" cover v4 (16 Dec): Tomas wants the word MANDATORY changed, so the
candidates are judged ON the real cover and at feed size, not as words in a list (rules-covers 1.4 / lesson 45:
a cover is read at 120 px; lesson 284: a face's -- or a word's -- name is not its reading).

The picture is thumb_mf2's, drawn once; only the two headline lines change, through thumb_mf2.headline, so every
candidate sits in the same title block (same y, same size, same gold-on-navy slam). Writes one PNG per candidate
plus two sheets: the feed strip (120x213 each) and the title band at full size.
Usage: python3 thumb_mf2_words.py OUTDIR
"""
import sys
import os
import cairo
import thumb_mf2 as t2

# (key, line 1, line 2, note)
WORDS = [
    ("a_mandatory", "MANDATORY", "FUN.", "current (v4)"),
    ("b_enforced", "ENFORCED", "FUN.", "word swap"),
    ("c_team", "TEAM", "BUILDING.", "word swap"),
    ("d_yet", "HAVING", "FUN YET?", "question"),
    ("e_police", "FUN", "POLICE.", "idiom + his badge"),
    ("f_orelse", "FUN", "OR ELSE.", "threat"),
]


def base_surface():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf)
    c.save(); c.scale(2, 2)
    t2.picture(c, "panic_o", "quiet")
    c.restore()
    return surf


def one(base, l1, l2, out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf)
    c.set_source_surface(base, 0, 0); c.paint()
    t2.headline(c, l1, 540, 395, 190, sx=0.95)
    t2.headline(c, l2, 540, 557, 190)
    surf.write_to_png(out)


if __name__ == "__main__":
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(outdir, exist_ok=True)
    base = base_surface()
    for key, l1, l2, _n in WORDS:
        one(base, l1, l2, os.path.join(outdir, "mf_word_%s.png" % key))
        print("wrote", key)


def sheets(outdir):
    """The two sheets the pick is made on: the feed strip (120x213) and the title band at full size."""
    from PIL import Image, ImageDraw
    ims = [(k, n, Image.open(os.path.join(outdir, "mf_word_%s.png" % k)).convert("RGB")) for k, _1, _2, n in WORDS]
    # 1. feed strip: the real 120x213, shown at 2.2x so a reviewer can see what a phone shows
    cw, ch, pad, lab = 120, 213, 16, 46
    sh = Image.new("RGB", ((cw + pad) * len(ims) + pad, ch + lab + pad * 2), (240, 240, 242))
    d = ImageDraw.Draw(sh)
    for i, (k, n, im) in enumerate(ims):
        x = pad + i * (cw + pad)
        sh.paste(im.resize((cw, ch), Image.LANCZOS), (x, pad))
        d.text((x, pad + ch + 6), "%s\n%s" % (k.split("_")[0].upper(), n), fill=(20, 20, 20))
    sh = sh.resize((sh.width * 2, sh.height * 2), Image.NEAREST)
    sh.save(os.path.join(outdir, "mf_word_strip_120.png"))
    # 2. the title band at full size (y 250-640), half scale
    bw, bh = 540, 195
    sh2 = Image.new("RGB", (bw + 2 * pad, (bh + lab) * len(ims) + pad), (240, 240, 242))
    d2 = ImageDraw.Draw(sh2)
    for i, (k, n, im) in enumerate(ims):
        y = pad + i * (bh + lab)
        sh2.paste(im.crop((0, 250, 1080, 640)).resize((bw, bh), Image.LANCZOS), (pad, y))
        d2.text((pad, y + bh + 8), "%s  -  %s" % (k.split("_")[0].upper(), n), fill=(20, 20, 20))
    sh2.save(os.path.join(outdir, "mf_word_titles_full.png"))
