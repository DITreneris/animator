"""E04 2.1 insert (0.6 s): over the waitress's right shoulder, her phone shows the sign's bagel and 0 RESULTS,
while the bagel kiosk itself stands behind, out of focus. Work frame for Gemini (order 33): hair, ear, shoulder,
apron strap and the phone hand are stand-ins to be repainted; the screen is code (find_screen) and stays.
    python3 e04_insert_waitress_v1.py <out dir>"""
import os, sys, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e04_frames_v1 as F
from e04_frames_v1 import surf, over, sign, find_screen, U, local, path, oval, line

W, H = F.W, F.H
HAIR, HAIR_D, SKIN, TEE, APRON, METAL = "3fb3ad", "23857f", "e8b896", "2b2b2e", "2f7a4c", "4a4a52"
PHONE = (600, 860, -0.06)          # screen centre and tilt: at 540 the phone spans x ~245-355, y ~255-605


def background():
    """The kiosk the phone can't find, behind her, soft: the same plate and sign as 2.1."""
    base = cv2.resize(cv2.imread(F.PLATE), (W, H))
    s, c = surf(); sign(c); base = over(base, s)
    base = cv2.resize(base, None, fx=1.35, fy=1.35)[260:260 + H, 120:120 + W]   # nearer the counter
    base = cv2.GaussianBlur(base, (0, 0), 9)
    return cv2.convertScaleAbs(base, alpha=0.92, beta=0)


def frame():
    base = background()
    s, c = surf()
    # her back and right shoulder (left of frame), black tee, the apron strap over the shoulder
    path(c, [(-40, 1920), (-40, 1180), (90, 1080), (330, 1040), (560, 1090), (690, 1200), (760, 1420), (780, 1920)], TEE, F.INK, 6)
    path(c, [(400, 1052), (470, 1062), (390, 1920), (300, 1920)], APRON, F.INK, 5)
    # neck and the back of her head, short teal hair, her right ear with the hoops (canon: sheet_32a)
    path(c, [(250, 1090), (270, 930), (420, 930), (430, 1080)], SKIN, F.INK, 5)
    oval(c, 440, 810, 40, 62, SKIN, F.INK, 5)
    for k, (ex, ey) in enumerate([(452, 760), (462, 820), (452, 868)]):
        c.arc(ex, ey, 12 - k * 2, 0, 6.29); F.line  # placeholder for the ring path
        c.set_source_rgb(*[v / 255 for v in bytes.fromhex(METAL)]); c.set_line_width(5); c.stroke()
    tufts = [(120, 960), (60, 830), (70, 660), (150, 520), (260, 470), (370, 500), (450, 590), (470, 700),
             (430, 760), (450, 860), (400, 960), (330, 1000), (230, 1010)]
    path(c, tufts, HAIR, F.INK, 6)
    for a, b in [((150, 560), (240, 700)), ((260, 520), (300, 690)), ((360, 560), (350, 700)), ((110, 760), (210, 880))]:
        line(c, [a, b], HAIR_D, 6, .8)
    # forearm up from below the frame to the hand under the phone (stand-in: Gemini repaints the arm and hand)
    cx, cy, ang = PHONE
    path(c, [(700, 1920), (680, 1400), (650, 1220), (720, 1200), (790, 1400), (860, 1920)], SKIN, F.INK, 5)
    with local(c, cx, cy, angle=ang):
        path(c, [(-90, 330), (-100, 290), (110, 280), (120, 340), (60, 380), (-50, 380)], SKIN, F.INK, 4)   # heel of the hand
        U.rr(c, -120, -250, 240, 500, 36); c.set_source_rgb(.10, .11, .14); c.fill_preserve()
        c.set_source_rgb(41 / 255, 28 / 255, 23 / 255); c.set_line_width(5); c.stroke()
        U.full(c, -107, -237, 214, 474, find_screen)
        path(c, [(-132, 300), (-154, 240), (-146, 150), (-126, 136), (-108, 156), (-108, 250)], SKIN, F.INK, 4)  # thumb on our edge, below the word
        for k in range(4):
            path(c, [(118, 60 + k * 52), (146, 64 + k * 52), (152, 92 + k * 52), (126, 102 + k * 52), (114, 90 + k * 52)], SKIN, F.INK, 3.5)
    return over(base, s)


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    im = frame()
    cv2.imwrite(os.path.join(od, "33_insert_waitress_work.png"), im)
    t5 = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); m = F.mock(t5.copy()) if hasattr(F, "mock") else t5
    t2 = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
    col = np.full((960, 270, 3), 255, np.uint8); col[:480] = t2
    cv2.imwrite(os.path.join(od, "33_insert_waitress_check.jpg"), np.hstack([t5, m, col]))
