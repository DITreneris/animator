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

CAM_S, CAM_FEET = 1.18, 58                    # one camera for the whole first second (but the kiss) and the last frame
HELD = (50, 146, 1.22, 0.03)                  # the tag in her hand: x, y, scale, rot. It never leaves this place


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


def _thumb(k, x, y):
    c = k.c
    for col, lw in ((kit.INK, 11.5), (ps.SKIN, 8.5)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.set_line_cap(1)
        c.new_path(); c.move_to(x - 9, y + 20); c.line_to(x, y); c.stroke()
    c.set_line_cap(0)


def _held(k, state="signed", bars=(), dy=0.0, back=False):
    x, y, sc, rot = HELD
    p6.tag6(k, x, y + dy, sc, rot=rot, bars=bars, state=state, back=back)
    _thumb(k, x - 36 * sc, y + dy + 10 * sc)


def _bg(c):
    c.set_source_rgb(*PINK); c.rectangle(0, 0, 98, 174.3); c.fill()


def fa(k):                                             # A: the signed tag to us, her lips ready
    _bg(k.c)
    _face(k, CAM_S, CAM_FEET, "rest", (0, 0), kiss=0.0)
    _held(k, "signed")


def fb1(k):                                            # B1: she turns it to herself and lifts it to her lips
    _bg(k.c)
    _face(k, 1.5, 44, "proud", (0, 0), kiss=0.6)                    # a step closer: the move toward the lens begins
    x, y, sc, rot = HELD
    p6.tag6(k, x, 128, sc * 1.12, rot=-0.02, back=True)
    _thumb(k, x - 36 * sc * 1.12, 128 + 10 * sc)


def fb2(k):                                            # B2: the kiss to the camera: the camera is the tag
    _bg(k.c)
    _face(k, 2.5, 40, "rest", (0, 0), kiss=1.0)


def fc(k):                                             # C: lowered, turned back to us: her print is on it
    _bg(k.c)
    _face(k, CAM_S, CAM_FEET, "proud", (0, 0), kiss=None)
    _held(k, "kissed")


def _stamped(k, bars, key, face):
    _bg(k.c)
    _face(k, CAM_S, CAM_FEET, face, (0.1, 1.0), kiss=None)
    _held(k, "kissed", bars)
    x, y, sc, rot = HELD
    bx, by = p6.bar_point(x, y, sc, key, rot)
    p6.robot_edge(k, (126, 132))
    p6.stamp_arm(k, bx, by, 0, 0.52, shoulder=(92, 122), weight=2 if key == "to" else 3)


def fd(k):
    _stamped(k, ("to",), "to", "hurt")


def fe(k):
    _stamped(k, ("to", "kiss"), "kiss", "hurt")


def ff(k):                                             # F: the same camera; she looks at what is left
    _bg(k.c)
    _face(k, CAM_S, CAM_FEET, "incredulous", (0.1, 1.0), kiss=None)
    _held(k, "kissed", ("to", "kiss"))


FRAMES = [("0,00 A pasirašyta kortelė į mus", fa), ("0,12 B1 pasuka į save, kelia prie lūpų", fb1),
          ("0,22 B2 bučinys į kamerą", fb2), ("0,36 C nuleidžia: atspaudas", fc),
          ("0,70 D THUNK ant DON", fd), ("0,88 E THUNK ant bučinio", fe),
          ("1,00 F žiūri, kas liko", ff), ("pabaiga = A (nauja kortelė)", fa)]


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
