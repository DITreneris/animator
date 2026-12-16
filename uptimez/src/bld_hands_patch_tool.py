"""Gemini's hand paints cut onto our own work frames (the J4 method, for any shot; 15 Dec).

  patch(sid, gemini, exclude=[(x0, y0, x1, y1), ...])  boxes in work-frame px (1080 x 1920) never taken from Gemini
  -> ../coming-to-the-meeting/gemini/hands_<sid>_patch.png (RGBA) and hands_<sid>_final.png
"""
import os

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "coming-to-the-meeting", "gemini")


def patch(sid, gemini, exclude=(), thresh=40, min_px=2500, grow=3, close=0, regions=(), post=None):
    work_im = Image.open(os.path.join(G, f"hands_{sid}_work.png")).convert("RGB")
    W, H = work_im.size
    work = np.asarray(work_im).astype(np.int16)
    gem = np.asarray(Image.open(os.path.join(G, gemini)).convert("RGB").resize((W, H), Image.LANCZOS))
    if regions:
        # Gemini's repaint drifts the tones a little: match its background to ours (per channel, on the pixels that
        # are background in both), or the region shows as a lighter box
        d0 = np.abs(gem.astype(np.int16) - work).max(axis=2)
        bg = d0 < 30
        g = gem.astype(np.float32)
        for ch in range(3):
            gs, ws = g[..., ch][bg], work[..., ch][bg].astype(np.float32)
            a_ = ws.std() / max(1e-3, gs.std()); b_ = ws.mean() - a_ * gs.mean()
            g[..., ch] = np.clip(a_ * g[..., ch] + b_, 0, 255)
        gem = g.astype(np.uint8)
    if post is not None:
        gem = post(gem.copy())
    d = np.abs(gem.astype(np.int16) - work).max(axis=2)
    m = ndimage.binary_opening(d > thresh, iterations=2)
    for x0, y0, x1, y1 in exclude:
        m[y0:y1, x0:x1] = False
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s > min_px])
    keep = ndimage.binary_fill_holes(ndimage.binary_closing(keep, iterations=6))
    if close:
        # a repaint in the rig's own colours (a black sleeve on a black suit) leaves the difference in pieces:
        # grow the pieces into one region, fill it, shrink back (the whole arm and person come from Gemini)
        keep = ndimage.binary_dilation(keep, iterations=close)
        keep = ndimage.binary_fill_holes(keep)
        keep = ndimage.binary_erosion(keep, iterations=int(close * 0.6))
    for x0, y0, x1, y1 in regions:
        # where Gemini repainted a person in the rig's own colours, the mask is taken whole: no mix of the two
        keep[y0:y1, x0:x1] = True
    for x0, y0, x1, y1 in exclude:
        keep[y0:y1, x0:x1] = False
    keep = ndimage.binary_dilation(keep, iterations=grow)
    alpha = np.asarray(Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14.0 if regions
                                                                                                  else 1.6)))
    rgba = np.dstack([gem, alpha])
    Image.fromarray(rgba, "RGBA").save(os.path.join(G, f"hands_{sid}_patch.png"))
    base = work_im.convert("RGBA")
    base.alpha_composite(Image.fromarray(rgba, "RGBA"))
    base.convert("RGB").save(os.path.join(G, f"hands_{sid}_final.png"))
    Image.fromarray(alpha).resize((270, 480)).save(os.path.join(G, f"hands_{sid}_mask.png"))
    return round(keep.mean() * 100, 1), int((sizes > min_px).sum())


def fix_1_1_bracelet(gem):
    """15 Dec (the continuity check): Gemini put her bracelet on the pressing wrist; she wears it on her right wrist
    (the invitation hand). The pearls on the pressing wrist are covered by her own forearm (cloned from just below),
    and four pearls go round the invitation hand's wrist, behind the glass (tinted like her)."""
    import cairo
    h, w = gem.shape[:2]
    # the old pearls on the pressing wrist: found by colour (pearl white) in a small box, filled from what is round
    # them (cv2.inpaint: the forearm's skin and ink, the wall, the panel's edge), not painted over by hand
    import cv2
    box = gem[1076:1110, 872:916].astype(np.int16)
    pearl = (box.min(axis=2) > 175)
    pearl = ndimage.binary_dilation(pearl, iterations=6)    # the pearls' own ink rings with them
    mask = np.zeros(gem.shape[:2], np.uint8); mask[1076:1110, 872:916][pearl] = 255
    gem = cv2.inpaint(gem[..., ::-1].copy(), mask, 7, cv2.INPAINT_NS)[..., ::-1].copy()
    bgra = np.dstack([gem[..., ::-1], np.full((h, w), 255, np.uint8)]).copy()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    np.ndarray((h, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :w] = bgra
    surf.mark_dirty()
    c = cairo.Context(surf)
    for i in range(4):
        x, y = 699 + i * 7.6, 1238 + (1.5 if i in (1, 2) else 0)
        c.new_path(); c.arc(x, y, 4.3, 0, 6.2832)
        c.set_source_rgba(0.80, 0.83, 0.86, 0.95); c.fill_preserve()
        c.set_source_rgba(0.16, 0.13, 0.15, 0.8); c.set_line_width(1.4); c.stroke()
    surf.flush()
    out = np.ndarray((h, surf.get_stride() // 4, 4), np.uint8, surf.get_data())[:, :w, [2, 1, 0]].copy()
    return out


if __name__ == "__main__":
    # 1.1: the guard and Sofía behind the glass are repainted in their own colours: the region round both is Gemini's
    print("1_1", patch("1_1", "hands_1_1_gemini_v1.png", close=40, regions=[(330, 640, 1000, 1440)],
                       post=fix_1_1_bracelet))
    # 1.5: the click marks Gemini drew up and right of the call button stay out
    print("1_5", patch("1_5", "hands_1_5_gemini_v1.png", exclude=[(800, 1040, 900, 1150)], close=40,
                       regions=[(220, 840, 800, 1920)]))
