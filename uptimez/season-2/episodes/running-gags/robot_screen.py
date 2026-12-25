"""Reusable: the robot's close-up with anything on his screen (Tomas 25 Dec: "redo the robot close-up with RECORDING
in Gemini and use it in the future for reusables").
Art: gemini-orders/robot-cu/r1_blank_take1.jpg (blank screen) and r2_face_take1.jpg (his usual face), the same frame
as the FtM hall close-up (outside the screen they match it to JPEG noise, mean 3/255). The words and the dot are
drawn here, in the series font, so one painting serves every episode:
    frame = robot_screen.frame("RECORDING", dot=True)      # REC with the red dot
    frame = robot_screen.frame("0 RESULTS", colour=CYAN)  # FIND's answer
    frame = robot_screen.face()                           # his smile
A word fits the screen's width (shrunk to fit); the dot blinks when the caller passes dot on/off."""
import os, sys
import numpy as np, cv2, cairo
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "src"))
ART = os.path.join(HERE, "..", "..", "gemini-orders", "robot-cu")
RED, CYAN = (0.93, 0.13, 0.15), (0.70, 0.96, 1.0)
W, H = 1080, 1920
_C = {}


def _load(name):
    if name not in _C:
        _C[name] = cv2.resize(cv2.imread(os.path.join(ART, name)), (W, H), interpolation=cv2.INTER_AREA)
    return _C[name]


def screen_box():
    """the dark navy screen measured on the blank painting: (cx, cy, half width, half height) at 1080."""
    if "box" not in _C:
        im = _load("r1_blank_take1.jpg").astype(np.int16)
        navy = (im[..., 0] > 50) & (im[..., 2] < 60) & (im[..., 0] - im[..., 2] > 25)
        n, lab, st, cen = cv2.connectedComponentsWithStats(navy.astype(np.uint8))
        k = 1 + int(np.argmax(st[1:, 4]))
        x, y, w, h, _ = st[k]
        _C["box"] = (x + w / 2, y + h / 2, w / 2, h / 2)
    return _C["box"]


def face():
    return _load("r2_face_take1.jpg").copy()


def frame(text, dot=False, colour=RED, size=170):
    import kit
    img = _load("r1_blank_take1.jpg").copy()
    cx, cy, hw, hh = screen_box()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.select_font_face(kit.FONT, 0, 0)
    c.set_font_size(size)
    e = c.text_extents(text)
    if e.width > 1.82 * hw:                              # fit the screen's width (inside the rim)
        size *= 1.82 * hw / e.width; c.set_font_size(size); e = c.text_extents(text)
    ty = cy - (0.12 * hh if dot else 0)
    c.move_to(cx - e.width / 2 - e.x_bearing, ty - e.height / 2 - e.y_bearing)
    c.set_source_rgb(*colour); c.show_text(text)
    if dot:
        c.arc(cx, cy + 0.42 * hh, 0.16 * hh, 0, 6.2832); c.fill()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).astype(np.float32)
    al = a[..., 3:4] / 255.0
    return np.clip(img * (1 - al) + a[..., :3], 0, 255).astype(np.uint8)
