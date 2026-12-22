"""One Star v32 4.3w: Tomas's 16 over-the-shoulder frames K43w_01..16 (22 Dec 13:24, "man gerai sitie, bet reikia
nutrinti tuos pirstus"): the fingers that stick out past the strip's right edge are wiped to the wall beside them.

  python3 os32_k43w_fingers.py  ->  gemini32/keys43w/tomas/K43w_NN_clean.png (+ K43w_clean_sheet.png)"""
import os
import numpy as np
from PIL import Image

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "customer-success", "gemini32", "keys43w", "tomas")
EDGE = 11          # the strip's own dark outline right of its blue
BELOW = 48         # rows under the strip's foot where the lowest finger runs out


def clean(n):
    im = np.array(Image.open(os.path.join(D, "K43w_%02d.png" % n)).convert("RGB"))
    a = im.astype(int)
    blue = (a[..., 2] > 170) & (a[..., 0] < 90) & (a[..., 1] > 70) & (a[..., 1] < 140)
    blue[:, 1000:] = False
    ys = np.nonzero(blue.any(1))[0]
    top, bot = ys.min(), ys.max()
    xr = np.array([np.nonzero(blue[y])[0].max() for y in ys])
    ok = xr > np.median(xr) - 25                      # rows where the blue reaches the strip's right edge
    k, b = np.polyfit(ys[ok], xr[ok], 1)              # that edge as a line (the strip is slightly tilted)
    door = 1008
    skin = (a[..., 0] > 200) & (a[..., 1] > 140) & (a[..., 1] < 205) & (a[..., 2] > 100) & (a[..., 2] < 170)
    dark = a.sum(-1) < 200
    for y in range(top, bot + 1):                     # beside the strip: everything right of its outline
        x0 = int(round(k * y + b))
        sk = np.nonzero(skin[y, x0 - 2:x0 + EDGE])[0]  # finger bits touching the outline
        for dx in sk:
            im[y, x0 - 2 + dx] = im[y, door - 12]
        im[y, x0 + EDGE:door - 4] = im[y, door - 12]
    # under its foot the lowest finger ran out of the palm: wipe right of the palm's own edge and close that edge
    yb = min(bot + BELOW + 6, im.shape[0] - 1)
    xe = int(round(k * bot + b)) + EDGE
    ds = np.nonzero(dark[yb, :xe])[0]
    xp = ds.max() if len(ds) else xe
    for y in range(bot - 6, min(bot + BELOW + 6, im.shape[0])):
        if y <= bot + 2:                               # the strip's foot: the finger's top line ran on past it
            im[y, xe:door - 4] = im[y, door - 12]
        else:
            im[y, xp + 4:door - 4] = im[y, door - 12]
            im[y, xp - 3:xp + 4] = (37, 24, 18)        # the palm's outline carried up to the strip's foot
    return Image.fromarray(im)


if __name__ == "__main__":
    out = []
    for n in range(1, 17):
        c = clean(n); c.save(os.path.join(D, "K43w_%02d_clean.png" % n)); out.append(c)
    sh = Image.new("RGB", (8 * 270, 2 * 480))
    for i, c in enumerate(out):
        sh.paste(c.resize((270, 480)), ((i % 8) * 270, (i // 8) * 480))
    sh.save(os.path.join(D, "K43w_clean_sheet.png"))
