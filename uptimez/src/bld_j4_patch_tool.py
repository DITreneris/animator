"""J4's insert (2.3b): Tomas's Gemini paint (result 2) cut onto our own work frame (15 Dec, "pridėk apyrankę, judam 2").

  1 Gemini's picture (941 x 1672) scaled to the work frame (1080 x 1920)
  2 her pearl bracelet added on the pressing wrist (the front rig wears it on that arm: one prop, the same everywhere)
  3 a difference mask against the work frame (Sofía, her arm and both hands as ONE piece: the 5.4 lesson, no gap at
    the button), holes filled, small specks dropped, feathered
  -> ../coming-to-the-meeting/gemini/j4_patch_v2.png (RGBA, 1080 x 1920), j4_final_v2.png (the frame)
"""
import math
import os

import cairo
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "coming-to-the-meeting", "gemini")
THRESH = 40
WRIST = (636.0, 955.0)            # in Gemini's own pixels (941 wide): the wrist below the hand
ARM_DIR = (0.36, -0.93)           # the forearm's direction, elbow to hand
PEARL_R, N_PEARLS = 8.6, 4


def bracelet(c, sc):
    """six pearls across the wrist, a slight arc toward us, inked like the rig's own."""
    wx, wy = WRIST[0] * sc, WRIST[1] * sc
    px, py = ARM_DIR[1] * -1, ARM_DIR[0]          # perpendicular to the forearm
    px, py = 0.93, 0.36
    r = PEARL_R * sc
    span = (N_PEARLS - 1) * r * 1.7
    for i in range(N_PEARLS):
        t = -span / 2 + i * r * 1.7
        bulge = (1 - (2 * t / span) ** 2) * r * 0.6
        x = wx + px * t - ARM_DIR[0] * bulge
        y = wy + py * t - ARM_DIR[1] * bulge
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
        c.set_source_rgb(0.96, 0.95, 0.90); c.fill_preserve()
        c.set_source_rgb(0.16, 0.11, 0.09); c.set_line_width(2.2); c.stroke()
        c.new_path(); c.arc(x - r * 0.3, y - r * 0.3, r * 0.28, 0, 2 * math.pi)
        c.set_source_rgb(1, 1, 1); c.fill()


NAIL = (701.5, 832.5)             # the pressing index's nail, Gemini's pixels (the back of her hand is toward us)
NAIL_DIR = (0.62, -0.78)          # along the finger, knuckle to tip


def nail(c, sc):
    """her red polish on the pressing index (the front rig paints her nails red: one look, everywhere)."""
    x, y = NAIL[0] * sc, NAIL[1] * sc
    c.save(); c.translate(x, y); c.rotate(math.atan2(NAIL_DIR[1], NAIL_DIR[0]))
    c.new_path(); c.save(); c.scale(5.6 * sc, 3.7 * sc); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(0.84, 0.07, 0.10); c.fill_preserve()
    c.set_source_rgb(0.16, 0.11, 0.09); c.set_line_width(1.6); c.stroke()
    c.new_path(); c.save(); c.translate(1.2 * sc, -1.2 * sc); c.scale(1.8 * sc, 0.9 * sc); c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore(); c.set_source_rgba(1, 1, 1, 0.75); c.fill()
    c.restore()


def main():
    work = np.asarray(Image.open(os.path.join(G, "j4_work_clean.png")).convert("RGB")).astype(np.int16)
    H, W = work.shape[:2]
    gem = Image.open(os.path.join(G, "j4_gemini_result_v2.png")).convert("RGB")
    sc = W / gem.size[0]
    gem = gem.resize((W, H), Image.LANCZOS)
    # the bracelet, drawn on Gemini's picture so it is cut with her arm
    arr = np.asarray(gem.convert("RGBA")).copy()
    bgra = arr[..., [2, 1, 0, 3]].copy()
    surf = cairo.ImageSurface.create_for_data(memoryview(bgra), cairo.FORMAT_ARGB32, W, H)
    bracelet(cairo.Context(surf), sc)
    nail(cairo.Context(surf), sc)
    surf.flush()
    out = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0, 3]].copy()
    g = out[..., :3].astype(np.int16)
    # the difference mask
    d = np.abs(g - work).max(axis=2)
    m = d > THRESH
    m = ndimage.binary_opening(m, iterations=2)
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s > 3000])
    keep = ndimage.binary_fill_holes(ndimage.binary_closing(keep, iterations=6))
    keep = ndimage.binary_dilation(keep, iterations=3)
    alpha = Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6))
    patch = np.dstack([out[..., :3], np.asarray(alpha)])
    Image.fromarray(patch, "RGBA").save(os.path.join(G, "j4_patch_v2.png"))
    base = Image.open(os.path.join(G, "j4_work_clean.png")).convert("RGBA")
    base.alpha_composite(Image.fromarray(patch, "RGBA"))
    base.convert("RGB").save(os.path.join(G, "j4_final_v2.png"))
    print("components kept:", int((sizes > 3000).sum()), "mask %:", round(keep.mean() * 100, 1))


if __name__ == "__main__":
    main()
