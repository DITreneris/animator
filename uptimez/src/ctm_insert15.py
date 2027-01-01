"""1.5 split into the wide shot and a close-up of her finger on the lobby call button (1 Jan, Tomas "A").

The hand is Tomas's Payday paint (payday/art/nagai/ranka_v3.jpg, Sofia's red nails), cut from its paper background
the way payday/src/pov_board.hand3 cuts it, and moved as a whole (never bent). The plate and the button are our lobby's
(the colours sampled from 1.5's frame), drawn large. 1.5 keeps its 45 frames: the first WIDE of the approved press clip
(ctm_motion_1_5_press_v2), then the close-up: impatient taps, the button giving way a little each time.

    python3 ctm_insert15.py            -> animatic/ctm_motion_1_5_insert.mp4 and stills/ctm_1.5_insert_keys.png
"""
import os
import shutil
import subprocess

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "coming-to-the-meeting", "animatic")
HAND = os.path.join(ROOT, "payday", "art", "nagai", "ranka_v3.jpg")
FPS, W, H, S = 30, 540, 960, 2                      # drawn at 2x, then scaled down

WALL, PLATE, INK = (155, 136, 130), (92, 88, 96), (34, 30, 38)
BTN, BTN_RIM, BTN_DN = (100, 205, 236), (52, 128, 170), (70, 170, 210)
BX, BY, BR = 300, 430, 74                           # the button's centre and radius in the 540 frame
WIDE = 18                                           # frames of the wide shot before the cut (0.6 s)
# the close-up (27 frames): fingertip offset from the press point, per frame, and whether the button is in
TAPS = [(0, (40, 34)), (2, (8, 7)), (3, (0, 0)), (8, (10, 8)), (10, (18, 15)), (16, (14, 12)), (19, (6, 5)),
        (21, (0, 0)), (26, (0, 0))]                  # presses on 1.5's button sounds (0.70 and 1.30 s: insert frames 3 and 21)


def cut_hand():
    """ranka_v3 on its paper: paper flood-filled from the corners, the ink rim kept, as pov_board.hand3 does"""
    im = cv2.imread(HAND)
    f = im.astype(np.float32)
    bg = np.float32([234, 227, 214])
    d = np.abs(cv2.GaussianBlur(f, (0, 0), .8) - bg).max(-1)
    paper = (d < 26).astype(np.uint8)
    mm = np.zeros((im.shape[0] + 2, im.shape[1] + 2), np.uint8)
    cv2.floodFill(paper, mm, (5, 5), 2)
    cv2.floodFill(paper, mm, (im.shape[1] - 5, im.shape[0] - 5), 2)
    ext = paper == 2
    a = (~ext).astype(np.float32)
    a = cv2.GaussianBlur(a, (0, 0), 1.0)
    ys, xs = np.nonzero(a > .5)
    i = np.argmin(ys - 0.4 * xs)                    # the fingertip: highest, leaning right (the finger points up-right)
    return im, a, (int(xs[i]), int(ys[i]))


def plate(pressed):
    c = np.zeros((H * S, W * S, 3), np.uint8); c[:] = WALL
    g = np.linspace(0, 1, W * S)[None, :, None]     # a soft shade toward the left, like the lobby's light
    c = (c * (0.9 + 0.1 * g)).astype(np.uint8)
    x0, y0, x1, y1 = (BX - 120) * S, (BY - 150) * S, (BX + 120) * S, (BY + 330) * S
    cv2.rectangle(c, (x0 + 10, y0 + 14), (x1 + 10, y1 + 14), (120, 104, 100), -1, cv2.LINE_AA)   # its shadow
    cv2.rectangle(c, (x0, y0), (x1, y1), PLATE, -1, cv2.LINE_AA)
    cv2.rectangle(c, (x0, y0), (x1, y1), INK, 8, cv2.LINE_AA)
    r = (BR - (6 if pressed else 0)) * S
    if not pressed:
        glow = np.zeros_like(c, np.float32)
        cv2.circle(glow, (BX * S, BY * S), int(BR * 1.9 * S), (60, 170, 235), -1, cv2.LINE_AA)
        glow = cv2.GaussianBlur(glow, (0, 0), 40)
        c = np.clip(c + glow * 0.35, 0, 255).astype(np.uint8)
    cv2.circle(c, (BX * S, BY * S), (BR + 10) * S, BTN_RIM, -1, cv2.LINE_AA)
    cv2.circle(c, (BX * S, BY * S), (BR + 10) * S, INK, 7, cv2.LINE_AA)
    cv2.circle(c, (BX * S, BY * S), r, BTN_DN if pressed else BTN, -1, cv2.LINE_AA)
    cv2.circle(c, (BX * S, BY * S), r, INK, 6, cv2.LINE_AA)
    if not pressed:                                 # the highlight of a lit dome
        cv2.ellipse(c, ((BX - 24) * S, (BY - 26) * S), (22 * S, 12 * S), -35, 0, 360, (190, 240, 252), -1, cv2.LINE_AA)
    # the little up-arrow under it, as on the wide shot's plate
    ax, ay = BX * S, (BY + 190) * S
    pts = np.array([[ax, ay - 34 * S], [ax - 26 * S, ay + 6 * S], [ax + 26 * S, ay + 6 * S]], np.int32)
    cv2.fillPoly(c, [pts], (70, 66, 74), cv2.LINE_AA)
    return c


def frame(hand, a, tip, off, pressed, z):
    c = plate(pressed).astype(np.float32)
    # the press point: the fingertip on the button's lower left, under the dome's edge
    px, py = (BX - 18 + off[0]) * S, (BY + 22 + off[1]) * S
    M = np.float32([[z, 0, px - z * tip[0]], [0, z, py - z * tip[1]]])
    hf = cv2.warpAffine(hand, M, (W * S, H * S), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    af = cv2.warpAffine(a, M, (W * S, H * S), flags=cv2.INTER_AREA)[..., None]
    # a soft shadow of the hand on the plate, down and right
    Ms = M.copy(); Ms[0, 2] += 16 * S; Ms[1, 2] += 20 * S
    sh = cv2.GaussianBlur(cv2.warpAffine(a, Ms, (W * S, H * S)), (0, 0), 10)[..., None] * 0.28
    c = c * (1 - sh)
    c = hf * af + c * (1 - af)
    return cv2.resize(c.clip(0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_AREA)


def build(name="ctm_motion_1_5_insert"):
    hand, a, tip = cut_hand()
    z = 0.265 * S                                   # wrist and jewelled cuff inside the frame: whose hand it is
    src = cv2.VideoCapture(os.path.join(OUT, "ctm_motion_1_5_press_v2.mp4"))
    wide = []
    while len(wide) < WIDE:
        ok, im = src.read()
        if not ok:
            break
        wide.append(cv2.resize(im, (W, H)))
    fdir = "/tmp/" + name; shutil.rmtree(fdir, ignore_errors=True); os.makedirs(fdir)
    n = 0
    for im in wide:
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % n), im); n += 1
    keys = []
    for f in range(27):                             # the offset held between its keys (pose to pose, no sliding)
        k = [t for t in TAPS if t[0] <= f][-1]
        off = k[1]; pressed = off == (0, 0)
        im = frame(hand, a, tip, off, pressed, z)
        cv2.imwrite(os.path.join(fdir, "f%04d.png" % n), im); n += 1
        if f in (0, 3, 4, 9, 12, 17, 19):
            keys.append(cv2.resize(im, (216, 384)))
    out = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%04d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", out], check=True)
    sheet = np.hstack([cv2.resize(wide[0], (216, 384))] + keys)
    cv2.imwrite(os.path.join(ROOT, "coming-to-the-meeting", "stills", "ctm_1.5_insert_keys.png"), sheet)
    print("wrote", out, n, "frames; fingertip in the paint", tip)


if __name__ == "__main__":
    build()
