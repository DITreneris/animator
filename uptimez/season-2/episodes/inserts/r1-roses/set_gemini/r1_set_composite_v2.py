"""Flora's shop from the picked Gemini paints, v2 (Tomas 22 Dec: "lower the flowers a little so they show under the TV").
Paint 1 (flora_shop_clean_gemini_picked.jpg) is the base of BOTH states, so K1 and K2-K4 match:
  1. the shelf with its buckets and flowers moves down DY px (in the clean shop too, for continuity);
  2. the R1 state adds the camera on its tripod and the TV on its arm from paint 4 (flora_shop_r1_gemini_B.jpg).
  python3 r1_set_composite_v2.py  ->  flora_shop_clean_v2.png, flora_shop_r1_v2.png"""
import cv2, numpy as np
A = cv2.imread("flora_shop_clean_gemini_picked.jpg")
B = cv2.imread("flora_shop_r1_gemini_B.jpg")
H, W = A.shape[:2]
DY = 160
SX0, SY0, SX1, SY1 = 595, 585, W, 975                      # the shelf, its buckets, flowers and shadow
WALL_X0, WALL_X1 = 505, 585                                # a clean strip of wall between the window and the shelf


def wall_fill(img, y0, y1, x0, x1):
    patch = img[y0:y1, WALL_X0:WALL_X1].copy()
    x = x0
    while x < x1:
        w = min(patch.shape[1], x1 - x); img[y0:y1, x:x + w] = patch[:, :w]; x += w


def lowered(img):
    out = img.copy()
    reg = img[SY0:SY1, SX0:SX1]
    wall = np.median(img[SY0:SY1, WALL_X0:WALL_X1].reshape(-1, 3), axis=0)
    m = (np.abs(reg.astype(int) - wall).sum(2) > 22).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    m = cv2.GaussianBlur(m, (3, 3), 0)[..., None] / 255.0
    wall_fill(out, SY0, SY1 + DY, SX0, SX1)                  # empty wall where the shelf was and goes
    dst = out[SY0 + DY:SY1 + DY, SX0:SX1]
    out[SY0 + DY:SY1 + DY, SX0:SX1] = (reg * m + dst * (1 - m)).astype(np.uint8)
    return out


def paste_dark_object(dst, src, x0, y0, x1, y1, vmax=110, red=False, min_area=150):
    """paste the dark object (TV frame and screen, or the camera and tripod) of src into dst by its own outline."""
    hsv = cv2.cvtColor(src[y0:y1, x0:x1], cv2.COLOR_BGR2HSV)
    m = (hsv[..., 2] < vmax)
    if red:
        m |= (hsv[..., 1] > 120) & ((hsv[..., 0] < 10) | (hsv[..., 0] > 170))
    m = cv2.morphologyEx(m.astype(np.uint8) * 255, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    f = np.zeros_like(m); cv2.drawContours(f, [c for c in cs if cv2.contourArea(c) > min_area], -1, 255, -1)
    green = (hsv[..., 0] > 30) & (hsv[..., 0] < 95) & (hsv[..., 1] > 40)      # paint 4's stems under its TV: not the TV
    f[cv2.dilate(green.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0] = 0
    f = cv2.GaussianBlur(f, (5, 5), 0)[..., None] / 255.0
    dst[y0:y1, x0:x1] = (src[y0:y1, x0:x1] * f + dst[y0:y1, x0:x1] * (1 - f)).astype(np.uint8)


clean = lowered(A)
r1 = clean.copy()
paste_dark_object(r1, B, 640, 170, 1345, 712, vmax=90)                 # the TV, its frame filled with its screen
paste_dark_object(r1, B, 90, 680, 370, 1430, vmax=120, red=True)       # the camera, its lamp, the tripod
cv2.imwrite("flora_shop_clean_v2.png", clean)
cv2.imwrite("flora_shop_r1_v2.png", r1)
cv2.imwrite("prev_v2.png", cv2.resize(np.hstack([clean, r1]), None, fx=0.3, fy=0.3))
print("ok")
