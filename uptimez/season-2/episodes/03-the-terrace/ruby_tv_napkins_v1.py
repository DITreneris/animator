"""Ruby TV, the napkins, from Tomas's Gemini take (napkins_take1.mp4): the blue drink it invented is painted out with the clean table of frame 24, Ruby's irises put back to brown."""
import sys
from ruby_tv_opening_v2 import *
@once
def naps():
    c = cv2.VideoCapture("/home/claude/ag/out/e03/gemini_video/napkins_take1.mp4"); F = []
    while True:
        k, f = c.read()
        if not k: return F
        F.append(f)
def clean(i):
    a = naps()[i].copy(); p = naps()[24]; f = a.astype(int); m = np.zeros(a.shape[:2], np.uint8)
    if i >= 55: m[528:648, 258:322] = 1
    elif i >= 40:
        z = np.zeros_like(m); z[440:660, 250:352] = 1; white = (a.min(2) > 175).astype(np.uint8); white = cv2.morphologyEx(white, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); blue = ((f[..., 0] - f[..., 2] > 75) & (f[..., 0] > 150)).astype(np.uint8) & z
        m = cv2.dilate(blue, np.ones((15, 15), np.uint8)) & z & (1 - cv2.dilate(white, np.ones((5, 5), np.uint8)))
        if i >= 46: q = np.zeros_like(m); q[528:648, 262:320] = 1; m |= q & (1 - cv2.dilate(white, np.ones((7, 7), np.uint8)))
    k = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None]; a = (a * (1 - k) + p * k).astype(np.uint8)
    e = a[325:385, 300:400]; g = e.astype(int); t = (g[..., 1] - g[..., 2] > 12) & (g[..., 0] - g[..., 2] > 8) & (g.max(2) < 215); l = g.max(2)[t][:, None] / 150.; e[t] = np.clip(l * np.array([[45, 82, 128]]), 0, 255); return a
FR = [round(1 + d * 2.55) for d in range(13)] + [34, 36, 38, 45, 47, 48, 50, 52, 53, 55, 56, 58, 60, 61, 62, 64, 66, 68, 70, 72, 74, 74, 74, 74, 74]    # 39-44 left out: the drink falls there; the arms snap down
def fall_(d):
    a = cv2.resize(clean(FR[d]), (W, H), interpolation=cv2.INTER_LANCZOS4); a = cv2.addWeighted(a, 1.45, cv2.GaussianBlur(a, (0, 0), 2.2), -.45, 0); return show(cam(a, 1066, 540, 900))
if __name__ == "__main__":
    o = sys.argv[1]
    with open(o + "/list.txt", "w") as t:
        for d in range(len(FR)): cv2.imwrite(o + "/%03d.png" % d, fall_(d), [cv2.IMWRITE_PNG_COMPRESSION, 1]); t.write("file '%03d.png'\nduration 0.0666666667\n" % d)
        t.write("file '%03d.png'\nduration 0.0666666667\n" % (len(FR) - 1))
    print(len(FR), FR)
