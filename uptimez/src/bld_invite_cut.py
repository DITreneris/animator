"""Sofía's invitation as one cut-out (15 Dec, Tomas: "B"): her right hand holding the envelope, the pearl bracelet at
the wrist, from Tomas's 1.5 Gemini paint. Laid at her rig's right wrist in the other shots (bld_staging.SOFIA_INVITE).

  -> ../coming-to-the-meeting/gemini/invite_cut.png (RGBA) and invite_cut.json (the wrist, the forearm, the hand width)
"""
import json
import os

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "coming-to-the-meeting", "gemini")
BOX = (226, 1582, 402, 1728)          # in the 1.5 frame (1080 x 1920): from just above the bracelet to below the hand
WRIST = (257.0, 1601.0)               # the bracelet's centre
FOREARM = (-0.17, 0.98)               # elbow to wrist, screen
HAND_W = 52.0                         # the palm's width, px


def main():
    im = np.asarray(Image.open(os.path.join(G, "hands_1_5_final.png")).convert("RGB")).astype(np.int16)
    x0, y0, x1, y1 = BOX
    a = im[y0:y1, x0:x1]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    skin = (r > 150) & (r - b > 40)
    cream = (r > 200) & (g > 190) & (b > 150)
    white = (r > 215) & (g > 215) & (b > 210)
    red = (r > 150) & (g < 80) & (b < 80)
    fill = skin | cream | white | red
    fill = ndimage.binary_fill_holes(ndimage.binary_closing(fill, iterations=2))
    luma = 0.3 * r + 0.59 * g + 0.11 * b
    ink = (luma < 62) & ndimage.binary_dilation(fill, iterations=7)
    m = fill | ink
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=2))
    lab, n = ndimage.label(m)
    if n > 1:
        sizes = ndimage.sum(m, lab, range(1, n + 1))
        m = lab == (1 + int(np.argmax(sizes)))
    alpha = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)))
    Image.fromarray(np.dstack([a.astype(np.uint8), alpha]), "RGBA").save(os.path.join(G, "invite_cut.png"))
    json.dump(dict(wrist=[WRIST[0] - x0, WRIST[1] - y0], forearm=FOREARM, hand_w=HAND_W),
              open(os.path.join(G, "invite_cut.json"), "w"), indent=1)
    Image.fromarray(np.dstack([a.astype(np.uint8), alpha]), "RGBA").resize(((x1 - x0) * 3, (y1 - y0) * 3)).save("/tmp/cut.png")


if __name__ == "__main__":
    main()
