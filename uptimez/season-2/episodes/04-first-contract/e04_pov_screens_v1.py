"""E04 opening, Zoe's POV (Tomas 23 Dec: "she photographs the BAGELS kiosk, uploads it, gets nothing, and walks past
while the old man waves at her; Don sees it and wants to sell"). Two frames on the picked POV take (order 37):
  1.1 (frame 0) her phone in CAMERA mode: the live view of the kiosk, Benny waving in it, the shutter button
  1.2 after the snap: FIND with HER PHOTO of the kiosk as the query card, then 0 RESULTS
The phone screen is code on the take's measured screen corners (TL, TR, BL).
    python3 e04_pov_screens_v1.py <out dir>"""
import os, sys, cv2, numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e04_frames_v1 as F
from e04_frames_v1 import surf, over, U

TAKE = os.path.join(HERE, "set", "set_gemini", "pov", "37_take1.jpg")       # 1449 x 2576
CORNERS = np.float32([(249, 1312), (518, 1265), (380, 1885)])              # the screen's TL, TR, BL on the take
VIEW = (150, 250, 1100, 2085)                                               # what the camera sees: sign + Benny


_KEEP = []          # the buffers behind the cairo surfaces


def surface_from(img):
    """BGR image -> cairo ImageSurface (keeps a reference to the buffer)."""
    a = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)
    a = np.ascontiguousarray(a)
    s = cairo.ImageSurface.create_for_data(memoryview(a), cairo.FORMAT_ARGB32, a.shape[1], a.shape[0], a.strides[0])
    _KEEP.append(a)
    return s


def draw_img(c, s, x, y, w, h):
    c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x, y)
    c.scale(w / s.get_width(), h / s.get_height()); c.set_source_surface(s, 0, 0); c.paint(); c.restore()


def camera_screen(c, H, live):
    U._base(c, H, col=(0.05, 0.05, 0.06))
    draw_img(c, live, 0, 0, 100, H)
    U.status(c, dark=True)
    U.txt(c, "FIND", 50, 23, 7.2, (1, 1, 1), True, 0.5)                    # FIND's photo search, the same app
    c.set_source_rgba(1, 1, 1, .9); c.arc(50, H - 22, 11, 0, 6.2832); c.fill()   # the shutter
    c.set_source_rgba(0, 0, 0, .35); c.set_line_width(1.4); c.arc(50, H - 22, 8.5, 0, 6.2832); c.stroke()


def result_screen(c, H, thumb):
    U._base(c, H); U.status(c)
    U.txt(c, "FIND", 50, 23, 7.2, U.TXT, True, 0.5)
    c.set_source_rgb(*U.LINE); c.rectangle(0, 28, 100, 0.5); c.fill()
    U.card(c, 8, 35, 84, 62, 8)
    c.save(); U.rr(c, 12, 39, 76, 54, 5); c.clip(); draw_img(c, thumb, 12, 39, 76, 54); c.restore()   # her photo
    U.txt(c, "0", 50, 145, 42, U.RED, True, 0.5)
    U.txt(c, "RESULTS", 50, 167, 15, U.TXT, True, 0.5)


def on_phone(base, fn, *a):
    tl, tr, bl = CORNERS
    w = float(np.hypot(*(tr - tl))); h = float(np.hypot(*(bl - tl)))
    s, c = surf(base.shape[1], base.shape[0])
    c.save()
    c.transform(cairo.Matrix((tr[0] - tl[0]) / w, (tr[1] - tl[1]) / w, (bl[0] - tl[0]) / h, (bl[1] - tl[1]) / h, tl[0], tl[1]))
    U.rr(c, 0, 0, w, h, 18); c.clip()
    U.full(c, 0, 0, w, h, fn, *a)
    c.restore()
    return over(base, s)


def clean_view(take):
    """What the camera sees has no phone in it: the take with its hand and phone (x < 720, y > 1230) replaced by the
    kiosk plate under the same camera (the work frame was the plate x1.25 cropped at (60, 120), then Gemini x1.3417)."""
    plate = cv2.resize(cv2.imread(F.PLATE), (1080, 1920))
    s = 1.25 * take.shape[1] / 1080.0
    M = np.float32([[s, 0, -60 * take.shape[1] / 1080.0], [0, s, -120 * take.shape[1] / 1080.0]])
    warped = cv2.warpAffine(plate, M, (take.shape[1], take.shape[0]), flags=cv2.INTER_CUBIC)
    out = take.copy()
    m = np.zeros(take.shape[:2], np.float32); m[1230:, :720] = 1
    m = cv2.GaussianBlur(m, (0, 0), 6)[..., None]
    return (warped * m + out * (1 - m)).astype(np.uint8)


def frames():
    take = cv2.imread(TAKE)
    clean = clean_view(take)
    x0, y0, x1, y1 = VIEW
    live = surface_from(clean[y0:y1, x0:x1])
    thumb = surface_from(cv2.resize(clean[420:1500, 80:1440], (680, 540), interpolation=cv2.INTER_AREA))
    return on_phone(take, camera_screen, live), on_phone(take, result_screen, thumb)


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    a, b = frames()
    cv2.imwrite(os.path.join(od, "pov_1_1_camera.png"), a); cv2.imwrite(os.path.join(od, "pov_1_2_result.png"), b)
    t = [cv2.resize(x, (540, 960), interpolation=cv2.INTER_AREA) for x in (a, b)]
    t2 = [cv2.resize(x, (270, 480), interpolation=cv2.INTER_AREA) for x in (a, b)]
    col = np.full((960, 270, 3), 255, np.uint8); col[:480] = t2[0]; col[480:] = t2[1]
    cv2.imwrite(os.path.join(od, "pov_check.jpg"), np.hstack([t[0], t[1], col]))
