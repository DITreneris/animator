"""E16 board v4: patches pasted on a FINISHED still (after the night grade), per shot, opt-in (15 Dec: Sofía's Gemini
hands in 2.5 and 6.8). A patch is an RGBA PNG at 1080 x 1920 (the Gemini work frame's size), scaled to the still."""
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
PATCHES = {"2.5": "rv_patch_2.5.png", "6.8": "rv_patch_6.8.png"}
ON = [True]


def apply(sid, im):
    f = PATCHES.get(sid)
    if not ON[0] or f is None:
        return im
    p = Image.open(os.path.join(HERE, f)).convert("RGBA").resize(im.size, Image.LANCZOS)
    base = im.convert("RGBA"); base.alpha_composite(p)
    return base.convert(im.mode)
