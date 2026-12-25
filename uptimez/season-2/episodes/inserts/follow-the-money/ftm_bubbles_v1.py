"""Follow the Money v2 (25 Dec, Tomas: "we have no bubbles ... maybe zoom in when dad talking").
- push(img, region, u): the camera moves from the full frame toward `region` (x, y, w, h at 1080, the frame's
  aspect) with an ease; the office stills are 2576 px tall, so 1.35x stays sharp.
- Bubbles by docs/rules-bubbles.md: one drawer (speech.draw after speech.series_look()), one check
  (speech_gate.check on the pixels). Places (named before drawing, measured on the stills in 540 space):
    Father "Meet him." / "Be polite." (office, pushed in): `below` - beside his face there are ~55 px of wall on
      the left and the Client on the right (no box in the gap, lesson 253); his chest under the chin is clear;
    Mom "RECORD!" (hall): `side` drawn as the shout (speech.draw shout=True), the fridge side;
    the Client "He was polite." / "Very polite." and Father "Good." (club): as measured in their own rows below.
  The box is measured on the line's first drawing and held (pin); only the tail follows; on from the first
  syllable, gone one drawing after the last word."""
import os, sys
import numpy as np, cv2, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "src"))
import speech, speech_gate as G
from kit import Ctx

speech.series_look()
W, H = 1080, 1920


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def region_at(region, u):
    x, y, w, h = region
    e = ease(u)
    return (x * e, y * e, W + (w - W) * e, H + (h - H) * e)


def push(img, region, u):
    x, y, w, h = region_at(region, u)
    M = np.float32([[W / w, 0, -x * W / w], [0, H / h, -y * H / h]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def to_out(p, region, u=1.0):
    """a point at 1080 on the still -> 540 space in the pushed frame."""
    x, y, w, h = region_at(region, u)
    return ((p[0] - x) * W / w / 2, (p[1] - y) * H / h / 2)


def scale_at(region, u=1.0):
    return W / region_at(region, u)[2]


class Line:
    """one spoken line's bubble: text, place, and where the speaker's face is on the still (1080 px)."""

    def __init__(self, text, head, mouth, place, avoid=(), others=(), chin=None, shout=False):
        self.text, self.head, self.mouth, self.place = text, head, mouth, place
        self.avoid, self.others, self.chin, self.shout = list(avoid), list(others), chin, shout
        self.pin = None
        self.faults = None

    def draw(self, img, region=None, u=1.0):
        """img: the final frame (1080). Returns the frame with the bubble; first call measures and pins the box."""
        R = region or (0, 0, W, H)
        sc = scale_at(R, u)
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); surf.set_device_scale(2, 2)
        k = Ctx(cairo.Context(surf), 0)
        hx, hy = to_out(self.head[:2], R, u)
        head = (hx, hy, self.head[2] * sc / 2)
        mouth = to_out(self.mouth, R, u)
        others = [(*to_out(o[:2], R, u), o[2] * sc / 2) for o in self.others]
        avoid = [(*to_out(a[:2], R, u), *to_out(a[2:], R, u)) for a in self.avoid] + [G.RAIL]
        chin = to_out(self.chin, R, u) if self.chin else None
        before = G.snapshot(surf) if self.pin is None else None
        if self.place == "below":
            box, tip = speech.draw(k, self.text, head, mouth=mouth, others=others, avoid=avoid, pin=self.pin,
                                   below=True, chin=chin)
        else:
            box, tip = speech.draw(k, self.text, head, mouth=mouth, others=others, avoid=avoid, pin=self.pin,
                                   shout=self.shout)
        if box is None:
            self.faults = ["NO PLACE (%s): reframe" % self.place]
            return img
        if self.pin is None:
            self.pin = box
            self.faults = G.check(surf, box, tip, others + [head], before=before,
                                  avoid=[a for a in avoid if a is not G.RAIL])
            self.box, self.tip = box, tip
        a = np.ndarray((H, W, 4), np.uint8, surf.get_data()).astype(np.float32)
        al = a[..., 3:4] / 255.0
        return np.clip(img * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)
