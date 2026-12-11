"""Cover for "I Will Replace You" v3 (1080x1920; Tomas approved the film 11 Dec, "/cover").
Rules: docs/rules-covers.md (§0 one emotion / conflict / object / 2-4 words, §1 faces a quarter of the width, one
ensemble, contrasting reactions, nothing behind the title, no bands, brand at most once), lessons 45-48, 284.
  emotion   Sofia horrified (the robot is coming for her job); Don clueless, pleased
  conflict  the robot vs Sofia: it points at her
  object    the robot's red screen (the shout is its own line, the title)
  words     I WILL REPLACE YOU! (the film's shout); the old cover's whisper card and the menu board behind the
            title are gone (§0 words, §1.6)
Drawn with the film's v3 module, so every human hand is the canon's (uptimez, through the overlay): Sofia's and Don's
quiet hands as in the film's shots 4/10. Usage: PYTHONPATH=<canon overlay>:. python3 thumb_iwry_v3.py out.png [face]"""
import sys
import cairo
import kit
import anim
import iwry_v3 as v3                              # the film's v3 patches: canon hands for Sofia and Don
import waiter_kit as w
import cafe_kit as ck
import sofia_v4 as sf
import don_v4 as dv
from kit import Ctx, grain, rect

SOF_FACE = sys.argv[2] if len(sys.argv) > 2 else "horrified"
DON_FACE = sys.argv[3] if len(sys.argv) > 3 else "grin"


def main(out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(surf); c.scale(2, 2)
    k = Ctx(c, 0)
    v3.W_T[0] = 9.0                                   # a quiet-hands shot of the film (shot 4) for the canon routing
    v3.FLICK_ARM[0] = None
    c.save(); c.translate(270, 480); c.scale(1.5, 1.5); c.translate(-250, -560)
    ck.room(k)                                        # the cafeteria wall; no menu board behind the title (§1.6)
    c.restore()
    c.set_source_rgba(1, 0.97, 0.9, 0.30); c.paint()

    # Don, back right behind the robot (his face clear of the right-hand button rail): pleased, clueless, eyes on it
    dv.don(k, 460, 900, 1.25, "stand", DON_FACE, look=(-1, 0))
    # Sofia, front left: horrified, eyes on the robot
    sf.sofia(k, 54, 965, 1.6, "stand", SOF_FACE, look=(0.8, 0), folder="none")
    # the robot, centre: locked, pointing at her (its arm in front, the tip short of her), the red screen
    rb = w.robot(k, 354, 910, 1.45, "lock", "stern", look=(-1.6, 0.1), talk=0.9)

    rect(k, -20, 790, 600, 30, ck.TABLE_TOP_COL, 1801, lw=2.6)
    rect(k, -10, 814, 580, 200, ck.TABLE_FRONT, 1802, lw=2.6)
    ck.bolt(k, 262, 790 - 16, 1.2, v3.LYING_ROT, 1803)   # the film's one bolt, on its side, by her hand

    hx, hy = rb["head"]
    ck.shout(k, "I WILL\nREPLACE YOU!", (hx - 14, hy - 66), 270, 245, size=66)
    grain(k, 0.05)
    surf.write_to_png(out)
    return rb


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "iwry_thumbnail_v3.png")
