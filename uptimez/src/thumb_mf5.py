"""Cover v6 (final) for "Mandatory Fun", 1080x1920, 16 Dec. Headline C (TEAM BUILDING.), framing B's intent -- the
cuffs up and the chain ACROSS, not hanging down the table -- drawn with the film's own approved staging instead of a
new pose.

Why this staging: the s11 yank v6 (Tomas, 11 Dec) is the shot whose camera comment already says "the chain across
the empty wall" (`mf_yank.CAM6`). Reusing it is the repo rule (search the film for the solved shot before inventing
one), and it is the only staging where both cuffs sit in clear wall. Framing B drawn as its own pose cannot work and
the numbers say why: Don sits at world x 690 and Pam at 840, so the clear air between their heads is about 50 units
while the chain is 100 -- his cuffed hand lands behind his own head below x 735 and in Pam's hair above 790, and her
wrist lands on her own cheek (her face spans 790-890), which the hands canon refuses (a hand at the cheek reads as a
phone call).

The cover: `mf_yank.frame_v6` at t = 0.80, the first taut beat (`taut1`), camera (700, 500, 1.38) so Don's cap and
Pam are both whole; Sofía (who walks out of this shot) and the wall sign are switched off for the cover only
(rules-covers 1.6: nothing behind the title); hands are the shot's own canon rows, nothing redrawn. Title in Lilita
One, TEAM over BUILDING.
Usage: python3 thumb_mf5.py out.png
"""
import sys
import cairo
import kit
import thumb_mf2 as t2
import mf_sb as sb
import mf_set as ms
import mf_yank as yk
import sofia_mf as sm
import robot_mf as rm

CAM = (650, 470, 1.12)
T = 0.80
L1, L2 = "TEAM", "BUILDING."


def picture(c):
    k = kit.Ctx(c, 0)
    sb.CUFF_CANON[0] = True
    yk.YANK_V6[0] = True
    cam0, sof0, sign0, rob0 = yk.CAM6, sm.sofia, ms.pt42.wall_sign, rm.robot
    sm.sofia = lambda *a, **kw: None                   # she walks out of this shot; not on the cover
    ms.pt42.wall_sign = lambda *a, **kw: None          # rules-covers 1.6, cover only
    rm.robot = lambda *a, **kw: {"screen": (0, 0)}     # Tomas, 11 Dec: this cover has no robot
    yk.CAM6 = CAM
    try:
        yk.RAW_T = T
        yk.frame(k, T, T)
    finally:
        yk.CAM6, sm.sofia, ms.pt42.wall_sign, rm.robot = cam0, sof0, sign0, rob0


def render(out, title=True):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf)
    c.save(); c.scale(2, 2)
    picture(c)
    c.restore()
    if title:
        t2.headline(c, L1, 540, 395, 190)
        t2.headline(c, L2, 540, 557, 190)
    surf.write_to_png(out)


def checks(new_png, old_png, out):
    """rules-covers 2: full size, the 1080x1440 profile grid, and the feed tile beside the old cover."""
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
    d.text((x, pad + lab + 220), "v6  TEAM BUILDING.", fill=(20, 20, 20))
    d.text((x + 130, pad + lab + 220), "v4  MANDATORY FUN.", fill=(20, 20, 20))
    sh.save(out)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    render(a[0] if a else "mf_cover_v6.png")
