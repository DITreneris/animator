"""Mr. Vale's TV wall, Tomas's Gemini paint of 28 Dec (over the layout of v2): the wall with the clock, the set and the console of the prop sheet. The screen is a window: the shot puts the picture in.
plate(kind) -> 1080 x 1920 with a green screen; wall(pic, state, kind). kind: clock, deco (the other wall). state: on, mute, off."""
import os, sys, cairo, cv2, numpy as np
from functools import lru_cache
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import vale_tv_wall_v2 as V2
G = os.path.dirname(os.path.abspath(__file__)) + "/../gemini/"; W, H = 1080, 1920
def green(a): a = a.astype(int); return ((a[..., 1] > 150) & (a[..., 2] < 110) & (a[..., 0] < 110)).astype(np.uint8)
@lru_cache(None)
def plate(kind="clock"):
    im = cv2.resize(cv2.imread(G + "tv_wall_%s.jpg" % kind), (W, H), interpolation=cv2.INTER_AREA); t = cv2.imread(G + "tv_set.jpg"); k = 1080 / t.shape[1]; t = cv2.resize(t, (1080, int(round(t.shape[0] * k))), interpolation=cv2.INTER_AREA)
    o = np.zeros_like(im); o[90:90 + t.shape[0]] = t; m = np.zeros((H, W), np.uint8); cv2.rectangle(m, (77, 884), (W - 79, 984), 1, -1); b = np.zeros((H, W), np.uint8); cv2.rectangle(b, (60, 858), (W - 62, 884), 1, -1)        # the console: drawers and speaker of the sheet, its top stays (the things stand on it)
    m = cv2.GaussianBlur(np.float32(m), (0, 0), .7)[..., None]; return (im * (1 - m) + o * m).clip(0, 255).astype(np.uint8)
@lru_cache(None)
def window(kind="clock"): x, y, w, h = cv2.boundingRect(cv2.morphologyEx(green(plate(kind)), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))); return x - 2, y - 2, w + 4, h + 4
def wall(pic, state="on", kind="clock"):
    im = plate(kind).copy(); x, y, w, h = window(kind); keep = V2.SCR; V2.SCR = (x, y, w, h); s, c = V2.sheet(W, H); V2.screen(c, pic, state); V2.SCR = keep; a = V2.arr(s)[..., :3]; im[y:y + h, x:x + w] = a[y:y + h, x:x + w]; cv2.rectangle(im, (x - 1, y - 1), (x + w, y + h), (15, 20, 33), 4, cv2.LINE_AA); return im
