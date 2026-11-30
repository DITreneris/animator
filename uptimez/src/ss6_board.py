"""Secret Santa v6: the board of the new first second and last frame (30 Nov; stills, no film).

Tomas, 30 Nov, after the cold test of v5 (2 of 2: the cold open "noise", the loop unclear, nobody reads the lipstick):
open on the payoff, with a kiss to the camera. His picks: the first physical joke still lands by 0:01; no glasses on
her face (they hang on the chain, as in the film from 0:13 on); two quick stamps. Out: Sofia soft in the background,
the small flying head, the lipstick tube as the first thing to recognise.

  0.00  A  Pam, close, lips painted, eyes lowered: she leans to the lens
  0.18  B  the kiss: her lips fill the frame
  0.30  C  the tag on the gift: TO: DON (heart) / FROM: PAM and the print of that kiss
  0.70  D  THUNK: the robot's stamp bars DON (heart)
  0.88  E  THUNK: and the kiss
  1.00  F  her face over the barred tag; then the film as before ("Sofia... do you think I could pull off nude?")
  last frame = A (no tag in it, so nothing has to un-bar itself): she is about to kiss again

Every drawing is the film's own rig (pam_ss, ss_sb.tag2, robot_ss.stamp_prop); nothing in those files is edited.
  python3 ss6_board.py [out.png]
"""
import math
import sys

import cairo

import kit
import pam_ss as ps
import robot_ss as rs
import ss_sb as sb
import ss_set as S
from kit import Ctx

U = sb.U
PINK = (1.0, 0.94, 0.95)
import ss6_props as p6

CAM_S, CAM_FEET = 1.32, 76                    # frames A, F and the last frame: one camera
LENS = (49, 112)                              # where her lips are at the kiss, and where the print is after the cut


def _face(k, s, feet, face, look, kiss=0.0):
    """Pam close, no glasses on her face (on the chain). kiss: None = her own mouth; else lips6 with that press."""
    out = ps.pam(k, 49, feet - ps.HY * s, s, "stand", face, look=look, glasses="chain")
    if kiss is not None:
        c = k.c
        hx, hy = out["head"]
        mx, my = hx, hy + 28.5 * s
        c.set_source_rgb(*ps.SKIN); c.rectangle(mx - 15 * s, my - 8 * s, 30 * s, 21 * s); c.fill()
        p6.lips6(c, mx, my, s, press=kiss)
    return out


def _held(k, back, bars=()):
    """The tag in her hand at the bottom of the frame, her thumb over its edge. back=True: its blank other side."""
    p6.tag6(k, 54, 158, 1.2, rot=0.03, bars=bars, state="kissed", back=back)
    c = k.c
    for col, lw in ((kit.INK, 11.5), (ps.SKIN, 8.5)):                                   # her thumb over its near edge
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1)
        c.new_path(); c.move_to(4, 176); c.line_to(15, 160); c.stroke()
    c.set_line_cap(0)


def fa(k):                                             # A: about to kiss the tag she holds (we see its back)
    c = k.c
    c.set_source_rgb(*PINK); c.rectangle(0, 0, 98, 174.3); c.fill()
    _face(k, CAM_S, CAM_FEET, "rest", (0, 0), kiss=0.0)
    _held(k, True)


def fb(k):                                             # B: the kiss to the camera: the camera is the tag
    c = k.c
    c.set_source_rgb(*PINK); c.rectangle(0, 0, 98, 174.3); c.fill()
    s = 2.5
    _face(k, s, 40, "rest", (0, 0), kiss=1.0)


def fc1(k):                                            # C1: the match cut: the print where her lips were
    c = k.c
    p6.gift(c, 150)
    sc = 2.5 * 0.42 / p6.KISS_K
    p6.tag6(k, LENS[0] - p6.KISS_AT[0] * sc, LENS[1] - p6.KISS_AT[1] * sc, sc, rot=0.0, state="kissed")


TAG = (46, 88, 1.22)


def _tag(k, bars, stamp=None, lift=0, weight=0):
    c = k.c
    p6.gift(c)
    c.set_source_rgba(0, 0, 0, 0.16); c.rectangle(4, 110, 82, 4); c.fill()
    p6.tag6(k, *TAG, state="kissed", bars=bars)
    if stamp:
        bx, by = p6.bar_point(*TAG, stamp)
        p6.stamp_arm(k, bx, by, lift, 0.66, weight=weight)


def fc2(k):
    _tag(k, (), "to", lift=34)


def fd(k):
    _tag(k, ("to",), "to", 0, 2)


def fe(k):
    _tag(k, ("to", "kiss"), "kiss", 0, 3)


def ff(k):                                             # F: her face, the camera of A; the tag turned to us, barred
    c = k.c
    c.set_source_rgb(*PINK); c.rectangle(0, 0, 98, 174.3); c.fill()
    _face(k, CAM_S, CAM_FEET, "incredulous", (0.1, 1.0), kiss=None)
    _held(k, False, ("to", "kiss"))


FRAMES = [("0,00 A kortelė rankoje (nugarėlė)", fa), ("0,16 B bučinys į kamerą", fb),
          ("0,30 C1 atspaudas, kur buvo lūpos", fc1), ("0,44 C2 visa kortelė", fc2),
          ("0,70 D THUNK ant DON (roboto ranka)", fd), ("0,88 E THUNK ant bučinio", fe),
          ("1,00 F jos veidas, ta pati kamera", ff), ("pabaiga = A (nauja kortelė)", fa)]


def still(fn, w=540):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, w * 16 // 9)
    c = cairo.Context(surf)
    c.scale(w / 98.0, w / 98.0)
    c.rectangle(0, 0, 98, 174.3); c.clip()
    fn(Ctx(c, 0))
    return surf


def board(out):
    from PIL import Image, ImageDraw, ImageFont
    import io
    tw, th = 300, 533
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    tw, th = 262, 466
    W = Image.new("RGB", ((tw + 8) * len(FRAMES) + 8, th + 300), (236, 230, 218))
    d = ImageDraw.Draw(W)
    for i, (cap, fn) in enumerate(FRAMES):
        buf = io.BytesIO(); still(fn).write_to_png(buf)
        im = Image.open(io.BytesIO(buf.getvalue())).convert("RGB")
        W.paste(im.resize((tw, th)), (8 + i * (tw + 8), 8))
        d.text((10 + i * (tw + 8), th + 12), cap, fill=(30, 20, 15), font=font)
        W.paste(im.resize((135, 240)), (8 + i * (tw + 8), th + 44))               # feed size
    d.text((10, th + 286), "apačioje: tie patys kadrai telefono srauto dydžiu (135 px)", fill=(90, 80, 70), font=font)
    W.save(out)
    return out


if __name__ == "__main__":
    print(board(sys.argv[1] if len(sys.argv) > 1 else "/tmp/ss6_board_v1.png"))
