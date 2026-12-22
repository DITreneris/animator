"""Season 2: the CEO office from inside, sketch v2 (Tomas 20 Dec: "we already made the office with the window in The
Double Agent, keep its style"). Built on The Double Agent's S8 office (src/da_s8.py, the inside view looking out through
the glass, 540x960 frame units at 2x): its office wall (da_set.IN_WALL), the glass with jambs, sill and blinds
(da_s8.glass), Don's brown executive chair (da_s8.chair "D"), the desk with drawers (da_s8.desk) and the seated clip
(da_s8.seated). Season 2 adds the split's TV (split_s2_v1.tv, D's rules: 74 % wide, centred, top 13 %, bottom ~37 %),
hung from the ceiling in front of the glass, the hall behind it.
  V1  blinds up: the hall seen through the glass around and under the TV
  V2  blinds down: the TV in front of the closed slats
Cast (season-1 looks; S2 looks are S0.5): the Client in the CEO chair, Father at the desk's left, Sofia at its right.
Review v1 (20 Dec) kept: a clear band of wall between the TV and the chair's top; no figure touching another.
  python3 office_s2_v2.py <ruby still png> <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
STILL, OUT = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], STILL, OUT]
import rv_poses                                            # first: its rv_hands.setup() runs da_arms.setup() (Approved's order)
import split_s2_v1 as SP                                   # the TV, CE.setup()
import da_s8 as S8
import da_set as ds
import ps_set as pss
import kit
from kit import Ctx, rect
import cairo, cv2, numpy as np

W, H = 540, 960
TV_OUT = (70, 125, 400)                                    # outer frame x, top, width in frame units (74 % wide, 13 %)


def far_plane(k):
    """the hall through the glass, quiet: its wall, skirting, floor and the counter's back (no tape, no throne, no Don)."""
    c = k.c
    x, y, w, h = S8.G
    c.set_source_rgb(*kit.WALL); c.rectangle(x, y, w, S8.HZ - y); c.fill()
    rect(k, x - 4, S8.HZ - 10, w + 8, 12, S8.SKIRT, 5601, shadow=False, lw=1.6)
    c.set_source_rgb(*kit.FLOOR); c.rectangle(x, S8.HZ + 2, w, y + h - S8.HZ); c.fill()
    S8.counter_back(k)
    c.set_source_rgba(0.66, 0.71, 0.75, 0.30); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgba(1, 1, 1, 0.08); c.rectangle(x, y, w, h); c.fill()


def closed_blinds(k):
    keep = (pss.GX0, pss.GY0, pss.GW, pss.GH, pss.CORD_L, pss.CORD_R)
    x, y, w, h = S8.G
    pss.GX0, pss.GY0, pss.GW, pss.GH, pss.CORD_L, pss.CORD_R = x, y, w, h, x + 10, x + w - 8
    try:
        pss.blinds(k, "down", 1.0, seed=5530, cords=True)
    finally:
        pss.GX0, pss.GY0, pss.GW, pss.GH, pss.CORD_L, pss.CORD_R = keep


CORD_ALPHA = 0.70                                          # review v2 (20 Dec): the blind cords 30 % softer, this shot only
MARKS = {"father": (102, 748), "client": (278, 748), "sofia": (434, 760)}   # v2b: the three and the chair 10 units left
CHAIR = (278, 400, 0.96)                                   # (20 px at 1080): Sofia clear of the Shorts rail


def soft_cords():
    keep = pss._cord

    def cord(c, *a, **kw):
        c.push_group(); keep(c, *a, **kw); c.pop_group_to_source(); c.paint_with_alpha(CORD_ALPHA)
    pss._cord = cord
    return keep


def render(variant, cast=True):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 2)
    c = cairo.Context(s); k = Ctx(c, 0); c.scale(2, 2)
    S8.office_wall(k)
    x, y, w, h = S8.G
    c.save(); c.rectangle(x, y, w, h); c.clip(); far_plane(k); c.restore()
    if variant == "V1":
        keep = soft_cords()
        try:
            S8.glass(k, "tidy8")
        finally:
            pss._cord = keep
    else:
        S8.glass(k, "none"); closed_blinds(k)
    tx, ty, tw = TV_OUT
    pic_w = tw - 14
    SP.tv(k, tx + 7, ty + 7, pic_w, SP.ruby_16x9(), hang=True)
    S8.chair(k, *CHAIR, "D")                               # the CEO chair: its top 44 below the TV (review v1: a gap)
    heads = {}
    if not cast:
        S8.desk(k)
        return np.ndarray((H * 2, W * 2, 4), np.uint8, s.get_data())[..., :3].copy()
    heads["client"] = S8.seated(k, lambda: SP.client(k, MARKS["client"][0], MARKS["client"][1], 0.76, look=(0, -1)))
    heads["father"] = S8.seated(k, lambda: __import__("dh_cast").father(k, MARKS["father"][0], MARKS["father"][1], 0.84, face="hard", look=(0.4, -1)))
    heads["sofia"] = S8.seated(k, lambda: SP.sofia(k, MARKS["sofia"][0], MARKS["sofia"][1], 0.74, look=(-0.4, -1)))   # clear of the rail (x < 470)
    S8.desk(k)
    return np.ndarray((H * 2, W * 2, 4), np.uint8, s.get_data())[..., :3].copy()


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    tiles = []
    for v in ("V1", "V2"):
        img = render(v)
        cv2.imwrite(os.path.join(OUT, f"office_s2_v2_{v}.png"), img)
        tiles.append(cv2.resize(SP.checks(img), (540, 960)))
    cv2.imwrite(os.path.join(OUT, "office_s2_v2_checks.png"), np.hstack(tiles))
    print("wrote", OUT)
