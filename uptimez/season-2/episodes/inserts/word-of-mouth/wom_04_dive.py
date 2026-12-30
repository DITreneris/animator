"""The Official Photo, the loop: the camera goes into Ruby's window until she fills the picture and comes out of her window in frame 0's picture. Her window is redrawn sharp at every step."""
import cv2, numpy as np
import wom_04_mouths as MT
import wom_04_open as O
RUB = "wom_zoe/ruby_clip/%03d.jpg"; A, B = ((84, 372, 250, 315), (85, 130, 520)), ((80, 400, 290, 470), (40, 25, 620)); FILL = (160, 130, 368)      # window on the picture, its corner and width in the clip; what fills the phone
def view(scene, n, win, u):
    """u 0: the scene as it is; u 1: only Ruby (clip frame n)."""
    (x, y, w, h), (cx, cy, cw) = win; s = w / cw; k1 = 1080. / FILL[2] / s; k = k1 ** u; q = (k - 1) / (k1 - 1); X = x + (FILL[0] - cx) * s; Y = y + (FILL[1] - cy) * s; ox, oy = X * q * 1., Y * q * 1.; ox, oy = X * k1 * q / k, Y * k1 * q / k       # the film's point at the top left
    M = np.float32([[k, 0, -ox * k], [0, k, -oy * k]]); o = cv2.warpAffine(scene, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); z = k * s; R = np.float32([[z, 0, (x - cx * s - ox) * k], [0, z, (y - cy * s - oy) * k]]); i = MT.ruby(n if n >= 1000 else MT.hush(n)); g = cv2.warpAffine(i, R, (1080, 1920), flags=cv2.INTER_CUBIC if z > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    a, b, c, d = [int(round(v)) for v in ((x - ox) * k, (y - oy) * k, (x + w - ox) * k, (y + h - oy) * k)]; m = np.zeros((1920, 1080), np.uint8); cv2.rectangle(m, (a, b), (c, d), 1, -1); o = np.where(m[..., None] > 0, g, o); t = max(1, int(5 * k)); cv2.rectangle(o, (a, b), (c, d), (240, 244, 250), 2 * t); return o
