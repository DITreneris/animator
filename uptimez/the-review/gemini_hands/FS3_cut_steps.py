"""FS3 (5.3) cut, as approved 20 Dec (Tomas "tinka"): rerun from uptimez/src with  python3 ../the-review/gemini_hands/FS3_cut_steps.py
1. rv_gemini_work.cut(grow=150, thr=20, hull=True): Gemini redrew the forearm, so each hand's whole piece is taken;
2. the film's invoice stays the film's: inside its box only Gemini's skin (the thumb) and its outline are kept;
3. Gemini left the palm's lower-left edge (below the paper) without an outline: inked here, 3 px, on the wall side only."""
import sys
sys.path.insert(0, ".")
import numpy as np
from PIL import Image
from scipy import ndimage
import rv_board4  # noqa: F401  (the board's opt-ins)
import rv_gemini_work as W

W.cut("FS3", grow=150, thr=20, hull=True)
O = "../the-review/gemini_hands/"
c = np.asarray(Image.open(O + "FS3_cut.png")).copy()
g = c[..., :3].astype(int)
box = np.zeros(g.shape[:2], bool); box[466:798, 5:257] = True          # the film's invoice (frame without hands)
skin = (g[..., 0] > 200) & (g[..., 1] > 150) & (g[..., 1] < 220) & (g[..., 2] > 110) & (g[..., 2] < 195) & (g[..., 0] - g[..., 2] > 40)
skin = ndimage.binary_opening(skin, iterations=2)
ink = g.max(2) < 110
hand = np.zeros_like(skin); hand[790:900, 100:330] = True
rim = ndimage.binary_dilation(skin & hand, iterations=3) & ~skin & ~ink & hand
rim[:797] = False
c[rim, :3] = (42, 24, 22); c[rim, 3] = 255
g = c[..., :3].astype(int); ink = g.max(2) < 110
keep = ndimage.binary_dilation(skin, iterations=8) & (skin | ink)
a = c[..., 3].astype(float); a[box & ~keep] = 0; a[rim] = 255
c[..., 3] = ndimage.gaussian_filter(a, 0.6).clip(0, 255).astype(np.uint8)
Image.fromarray(c, "RGBA").save(O + "FS3_cut.png")
