"""The take (Runway d2186aef, 97 frames, 24 fps, 720x1280) made clean: the cable tore loose in frames 60-75. Three drawings of that stretch are
kept with the loose cable painted out (60, 62, 67), the rest goes. The mouth and the room come from the 1080 key, only Otto from the take.
    TAKE=otto_mouth_take1.mp4 python3 client_mend.py [out.mp4]   -> client_toss.webm, mouth_client.png"""
import os, sys, subprocess, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); cap = cv2.VideoCapture(os.environ.get("TAKE", "/tmp/otto_mouth_take1.mp4")); F = []
while True:
    ok, f = cap.read()
    if not ok: break
    F.append(f)
assert len(F) == 97; X, Y = 320, 560                                             # the crop the points below are read in


def line(pts, w):
    m = np.zeros(F[0].shape[:2], np.uint8); cv2.polylines(m, [np.int32([(x + X, y + Y) for x, y in pts])], False, 255, w, cv2.LINE_AA); return m


def poly(pts):
    m = np.zeros(F[0].shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(x + X, y + Y) for x, y in pts])], 255); return m


def mix(a, b, m): m = (cv2.GaussianBlur(m, (3, 3), 0) / 255.)[..., None]; return (a * (1 - m) + b * m).astype(np.uint8)


f60 = mix(F[60], F[59], line([(104, 348), (124, 378), (165, 415), (210, 445), (245, 475), (262, 500)], 44))
f62 = mix(F[62], F[59], cv2.bitwise_and(line([(101, 350), (115, 375), (150, 412), (210, 445), (245, 475), (262, 500)], 44), poly([(60, 349), (300, 349), (300, 520), (60, 520)])))
a, b = (102 + X, 350 + Y), (109 + X, 377 + Y); cv2.line(f62, a, b, (24, 24, 32), 7, cv2.LINE_AA); cv2.circle(f62, b, 5, (24, 24, 32), -1, cv2.LINE_AA); cv2.line(f62, a, b, (188, 184, 182), 2, cv2.LINE_AA); cv2.circle(f62, b, 2, (188, 184, 182), -1, cv2.LINE_AA)
hoop = line([(80, 262), (80, 225), (88, 180), (107, 135), (137, 95), (175, 65), (220, 48), (270, 45), (320, 58), (360, 80), (385, 105), (404, 135)], 42); tail = line([(100, 322), (112, 345), (135, 378), (165, 403), (200, 416)], 44)
tool = poly([(54, 268), (88, 266), (92, 284), (112, 278), (250, 215), (250, 262), (102, 300), (99, 322), (90, 330), (100, 360), (92, 364), (78, 325), (62, 315)])
hoop = cv2.bitwise_and(hoop, cv2.bitwise_not(tool)); tail = cv2.bitwise_and(tail, cv2.bitwise_not(tool)); rows = np.arange(1280)[:, None] - Y; cols = np.arange(720)[None] - X
donor = np.where((rows > 195)[..., None], F[59], F[76]); donor = np.where(((cols > 290) & (rows < 104))[..., None], F[60], donor); donor = np.where(((cols > 340) & (rows >= 104))[..., None], F[48], donor)
f67 = mix(mix(F[67], donor, hoop), F[59], tail)
ink = (26, 24, 36)
for pts, w in (([(54, 275), (57, 269), (90, 266), (96, 271), (98, 284)], 4), ([(98, 276), (143, 261)], 3)): cv2.polylines(f67, [np.int32([(x + X, y + Y) for x, y in pts])], False, ink, w, cv2.LINE_AA)      # the edges the cable hid
P = {i: F[i] for i in range(97)}; P.update({60: f60, 62: f62, 67: f67})
# drawing, how many film frames (30 fps)
CUT = [(0, 8), (20, 4), (38, 4), (43, 2), (45, 4), (47, 2), (48, 9), (52, 3), (54, 2), (56, 3), (58, 2), (59, 2), (60, 2), (62, 2), (67, 3), (80, 6), (84, 8), (90, 14)]
key = cv2.imread(os.path.join(H, "client_first.png")); base = cv2.GaussianBlur(F[0], (3, 3), 0); mv = np.zeros((1280, 720), np.uint8)
for i, _ in CUT: mv |= (cv2.absdiff(cv2.GaussianBlur(P[i], (3, 3), 0), base).max(2) > 22).astype(np.uint8)
mv = cv2.morphologyEx(mv, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); mv = cv2.dilate(mv, cv2.getStructuringElement(2, (25, 25))); mv = cv2.morphologyEx(mv, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))


def mouth(key):
    """The rim, the teeth, the gum and the tongue of the key as one still layer: anybody can stand behind it."""
    d = key.max(2) > 95; n, l, s, _ = cv2.connectedComponentsWithStats(d.astype(np.uint8), connectivity=4); hsv = cv2.cvtColor(key, cv2.COLOR_BGR2HSV); m = np.zeros(d.shape, np.uint8)
    for i in range(1, n):
        x, y, w, h, area = s[i]
        if area < 25: continue
        hue = np.median(hsv[..., 0][l == i]); sat = np.median(hsv[..., 1][l == i]); red = (hue < 9 or hue > 168) and sat > 80
        if y > 1535 or y + h < 250 or (red and (x == 0 or x + w == 1080)): m[l == i] = 255
    m[((hsv[..., 0] < 9) | (hsv[..., 0] > 168)) & (hsv[..., 1] > 85) & d & (np.arange(1920)[:, None] > 1535)] = 255
    cv2.fillPoly(m, [np.int32([(605, 1552), (613, 1548), (655, 1548), (662, 1552), (660, 1580), (650, 1606), (636, 1613), (621, 1606), (609, 1585)])], 255)      # the tooth beside the gap
    near = cv2.dilate(m, cv2.getStructuringElement(2, (13, 13))); m[(near > 0) & ~d] = 255; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    cv2.fillPoly(m, [np.int32([(668, 1500), (668, 1566), (700, 1590), (735, 1601), (775, 1604), (775, 1500)])], 0)                       # lines of the tunic over the gap
    n, l, s, _ = cv2.connectedComponentsWithStats((m == 0).astype(np.uint8)); m[(l > 0) & (l != 1 + np.argmax(s[1:, 4]))] = 255; return m


last = cv2.imread(os.path.join(H, "client_last.png")); M = mouth(last); cv2.imwrite(os.path.join(H, "mouth_client.png"), np.dstack([last, cv2.GaussianBlur(M, (3, 3), 0)]))
al = cv2.resize(cv2.GaussianBlur(mv * 255, (0, 0), 3), (1080, 1920)); al = np.minimum(al, 255 - M)[..., None].astype(np.float32) / 255
big = {i: (key * (1 - al) + cv2.resize(P[i], (1080, 1920), interpolation=cv2.INTER_LANCZOS4) * al).astype(np.uint8) for i, _ in CUT}
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/otto_mouth_client.mp4"; raw = b"".join(big[i][..., ::-1].tobytes() * n for i, n in CUT)
    inp = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-"]; col = ["-vf", "scale=out_color_matrix=bt709", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    subprocess.run(inp + col + ["-c:v", "libx264", "-crf", "15", "-movflags", "+faststart", out], input=raw, check=True)
    subprocess.run(inp + col + ["-c:v", "libvpx-vp9", "-crf", "20", "-b:v", "0", "-cpu-used", "4", "-row-mt", "1", os.path.join(H, "client_toss.webm")], input=raw, check=True)
    print(sum(n for _, n in CUT), "frames")
    t = [cv2.resize(big[i][800:1660, 260:1080], (410, 430), interpolation=cv2.INTER_AREA) for i in (48, 56, 58, 59, 60, 62, 67, 80)]; cv2.imwrite("/tmp/st.png", np.vstack([np.hstack(t[:4]), np.hstack(t[4:])]))
    g = np.full((1920, 1080, 3), (60, 200, 60), np.uint8); m = M[..., None] / 255.; cv2.imwrite("/tmp/mo.png", cv2.resize(np.hstack([(key * m + g * (1 - m)).astype(np.uint8), big[67], big[90]]), (1620, 960), interpolation=cv2.INTER_AREA))
