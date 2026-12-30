"""Follow the Money: cover A v2, VERY POLITE., after Tomas's pasted review (27 Dec):
  - the hands and the bag come nearer to the camera together (x1.5 about the grip; the review asked +70-90 %, which
    puts the bag's far half outside the frame and its near edge over the poster's face: +50 % is the most that keeps
    the bag whole between the poster's edge and the frame's edge); the sleeves grow with them, so the arm thickens
    toward us as a nearer arm does, and the poster stays in front of Cain's sleeve
  - the title higher, on the dark wall above the hands, its top just under the app line (y 240)
  - the grinning poster face and the split trousers under the poster stay as they were
  python3 cover_ftm_v2.py [out dir]"""
import os
import sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "covers")
sys.argv = sys.argv[:1]
import cover_ftm_v1 as V1                        # its title, checks sheet and the bag clip

W, H = V1.W, V1.H
BC = V1.BC
POSTER_X = 550                                    # the poster's right frame edge at 1080: nothing left of it changes
ZOOM, ANCHOR = 1.45, (700, 1035)                  # about the grip


def plate_1080():
    """the bare wall: FTM_Handshake's last drawing (both hands gone), colour-matched to FTM_Bag as the clip does."""
    bag = BC._read(BC.SRC("FTM_Bag.mp4")); hs = BC._read(BC.SRC("FTM_Handshake.mp4"))
    off = bag[0][BC.WALL].reshape(-1, 3).mean(0) - hs[0][BC.WALL].reshape(-1, 3).mean(0)
    p = np.clip(hs[-1].astype(np.float32) + off, 0, 255).astype(np.uint8)
    return cv2.cvtColor(cv2.resize(p, (W, H), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR)


def cover_a2():
    fr = BC.frames()
    img = fr[int(BC.GRAB_T * 30) + 3].copy()
    plate = plate_1080()
    m = (cv2.absdiff(img, plate).max(2) > 22).astype(np.uint8)
    m[:, :POSTER_X] = 0; m[:850] = 0; m[1500:] = 0           # only the hands, the sleeves and the bag
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    M = np.float32([[ZOOM, 0, ANCHOR[0] * (1 - ZOOM)], [0, ZOOM, ANCHOR[1] * (1 - ZOOM)]])
    big = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    bm = cv2.warpAffine(m * 255, M, (W, H), flags=cv2.INTER_LINEAR)
    bm[:, :POSTER_X] = 0                                       # the poster stays in front
    out = img.copy()
    out[m > 0] = plate[m > 0]                                  # the small hands go
    a = cv2.GaussianBlur(bm, (3, 3), 0)[..., None].astype(np.float32) / 255
    out = (big * a + out * (1 - a)).astype(np.uint8)
    return title_right(title_right(out, "VERY", 140, 375), "POLITE.", 140, 515)


def title_right(img, text, size, y, x0=POSTER_X + 20, x1=W - 30):
    """the season's title, centred in the wall right of the poster (nothing behind it but the dark wall)."""
    import cairo
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    V1.font(c, size, "Lilita One", 0); e = c.text_extents(text)
    x = x0 + (x1 - x0 - e.x_advance) / 2
    c.move_to(x, y); c.text_path(text)
    c.set_source_rgb(*V1.INK); c.set_line_width(22); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*V1.GOLD); c.fill()
    return V1.over(img, V1.bgra(s))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    V1.HC.OUT = OUT
    a2 = cover_a2()
    cv2.imwrite(os.path.join(OUT, "cover_ftm_A_v2.png"), a2)
    s2 = V1.HC.checks("ftm_A_v2", a2)
    s1 = cv2.resize(cv2.imread(os.path.join(OUT, "cover_ftm_A_v1.png")), (120, 213), interpolation=cv2.INTER_AREA)
    row = np.hstack([np.pad(cv2.resize(s, (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 30), (10, 10), (0, 0)),
                            constant_values=255) for s in (s1, s2)])
    for i, t in enumerate(("A v1", "A v2")):
        cv2.putText(row, t, (20 + i * 260, 460), 0, 0.7, (0, 0, 0), 2)
    cv2.imwrite(os.path.join(OUT, "cover_ftm_A_v1_v2_feed.png"), row)
    print("cover in", OUT)
