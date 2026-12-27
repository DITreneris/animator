"""Follow the Money, 27 Dec (Tomas: 11 rounds and the people still stand like photos): every held painted shot with
people gets the rig's idle life, in code, on the painting itself (no new drawing):
  - breathing: each chest rises and falls (~6 px at 1080, out of step between people);
  - a head that is never dead still: a slow sway of the head about the neck (2-3 px), its own phase per person;
  - a nod on a spoken line (rig_nod's shape: down fast, short hold, up slower), at given times.
All are displacement fields on the 1080x1920 still before the crop/push, so bubbles drawn after it stay put.
FTM_ALIVE3=0 draws as before.
"""
import os
import numpy as np, cv2

ON = os.environ.get("FTM_ALIVE3", "1") == "1"
W, H = 1080, 1920
_g = {}


def _grid():
    if "xx" not in _g:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        _g.update(xx=xx, yy=yy)
    return _g["xx"], _g["yy"]


def _gauss(cx, cy, sx, sy):
    k = (cx, cy, sx, sy)
    if k not in _g:
        xx, yy = _grid()
        _g[k] = np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2) / 2).astype(np.float32)
    return _g[k]


BREATH, RATE = 6.0, 0.33       # px, breaths per second
SWAY, SWAY_RATE = 2.5, 0.45    # px, head sways per second
NOD, NOD_T = 12.0, 0.45        # px, seconds


def nod_depth(t, t0):
    u = (t - t0) / NOD_T
    if u <= 0 or u >= 1:
        return 0.0
    return min(1.0, u / 0.3) if u < 0.45 else max(0.0, 1 - (u - 0.45) / 0.55)


# per set of shots: people as (head (x, y, sx, sy), chest (x, y, sx, sy), phase); measured on the 1080 stills
PEOPLE = {
    "office": [((200, 1000, 70, 70), (215, 1185, 150, 150), 0.0),     # Father (left)
               ((525, 930, 75, 75), (565, 1165, 170, 170), 1.9)],     # the Client
    "club_a": [((214, 1111, 85, 85), (235, 1340, 170, 160), 0.7),     # the Client
               ((499, 1100, 85, 85), (515, 1330, 170, 160), 2.4),     # Father
               ((820, 1120, 80, 80), (830, 1330, 150, 150), 4.0)],    # the bodyguard
    "club_d": [((203, 1111, 85, 85), (225, 1340, 170, 160), 0.7),
               ((488, 1100, 85, 85), (505, 1330, 170, 160), 2.4),
               ((800, 1120, 80, 80), (810, 1330, 150, 150), 4.0)],
    "mom": [((480, 1210, 75, 75), (480, 1440, 160, 150), 0.3)],
    "hall0": [((472, 1180, 75, 75), (460, 1420, 150, 140), 0.3),       # Mom shouting RECORD!
              ((800, 1272, 60, 60), (800, 1450, 90, 110), 2.0)],      # the robot behind her
    "robot": [((470, 830, 260, 230), (480, 1500, 300, 250), 1.0)],    # the robot's screen close-up
    "good": [((192, 1080, 85, 85), (200, 1310, 170, 160), 0.7),       # the Client, Father, the bodyguard at "Good."
             ((512, 1070, 85, 85), (520, 1320, 170, 160), 2.4),
             ((832, 1080, 80, 80), (832, 1300, 150, 150), 4.0)],
    "suzan": [((540, 930, 220, 200), (540, 1560, 320, 200), 0.5)],
}


# 27 Dec (Tomas: "the Client still does not blink or breathe"): the wide shots move more (people are small there),
# and everyone blinks: the whites of the eyes are found in the upper half of each head and painted shut for 3
# frames with the skin just under them and a dark lid line. Blinks every ~2.6-3.4 s, out of step.
AMP = {"office": 2.6, "hall0": 1.4, "mom": 1.4, "good": 1.3}
BLINK_EVERY, BLINK_LEN = 2.9, 0.1


def _blink_on(t, k):
    period = BLINK_EVERY + 0.35 * ((k * 7) % 3 - 1)
    return ((t + 0.9 * k + 0.5) % period) < BLINK_LEN


def blink(img, head):
    """the eyes in the upper half of a head (x, y, sx, sy) shut: sclera (near white) and pupils filled with skin."""
    x, y, sx, sy = head
    x0, y0, x1, y1 = max(0, int(x - 1.15 * sx)), max(0, int(y - 0.45 * sy)), min(W, int(x + 1.15 * sx)), min(H, int(y + 0.4 * sy))
    roi = img[y0:y1, x0:x1]
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    white = ((roi.min(2) > 185) & (hsv[..., 1] < 45)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(white)
    out = img.copy(); reg = out[y0:y1, x0:x1]; eyes = []
    for i in range(1, n):
        bx, by, bw, bh, area = st[i]
        if not (15 <= area <= 0.02 * sx * sy * 4 and 0.5 < bw / max(1, bh) < 4.5):
            continue
        # an eye's white holds (or touches) a dark pupil and sits inside a dark outline: hair streaks do not
        bb = roi[max(0, by - 2):by + bh + 2, max(0, bx - 2):bx + bw + 2]
        if (bb.max(2) < 70).sum() < 0.12 * area:
            continue
        band = roi[min(roi.shape[0] - 1, by + bh + 2):min(roi.shape[0], by + bh + 10), bx:bx + bw].reshape(-1, 3)
        hb = hsv[min(roi.shape[0] - 1, by + bh + 2):min(roi.shape[0], by + bh + 10), bx:bx + bw].reshape(-1, 3)
        skin = band[(hb[:, 1] > 40) & (hb[:, 2] > 120)]
        if len(skin) < 5:
            continue
        eyes.append((bx, by, bw, bh, tuple(int(c) for c in np.median(skin, 0))))
    if len(eyes) != 2:                       # one eye found would read as a wink: no blink then
        return img
    for bx, by, bw, bh, col in eyes:
        cx, cy = bx + bw // 2, by + bh // 2
        cv2.ellipse(reg, (cx, cy), (bw // 2 + 2, bh // 2 + 2), 0, 0, 360, col, -1, cv2.LINE_AA)
        cv2.ellipse(reg, (cx, cy - 1), (bw // 2 + 2, max(2, bh // 4)), 0, 10, 170, (30, 25, 30), max(2, bh // 7), cv2.LINE_AA)
    return out


def alive(img, key, t, nods=(), nod_who=0):
    """img: a 1080x1920 BGR still; t: seconds (any clock that runs through the shot); nods: times of nods for
    person nod_who."""
    if not ON or key not in PEOPLE:
        return img
    dx = np.zeros((H, W), np.float32); dy = np.zeros((H, W), np.float32)
    amp = AMP.get(key, 1.0)
    for k, (head, chest, ph) in enumerate(PEOPLE[key]):
        if _blink_on(t, k + len(key)):
            img = blink(img, head)
        b = 0.5 * (1 - np.cos(2 * np.pi * RATE * t + ph))
        dy -= amp * BREATH * b * _gauss(*chest)
        dy -= 0.5 * amp * BREATH * b * _gauss(*head)               # the head rides on the breath
        dx += amp * SWAY * np.sin(2 * np.pi * SWAY_RATE * t + ph * 1.7) * _gauss(*head)
        if k == nod_who:
            d = max([nod_depth(t, t0) for t0 in nods] or [0.0])
            if d:
                dy += NOD * d * _gauss(*head)
    xx, yy = _grid()
    return cv2.remap(img, xx - dx, yy - dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def pump(img, centre, amp, u):
    """one handshake pump: the hands region moves down and back up (u 0..1 over the shot), the arms follow softly."""
    if not ON:
        return img
    x, y, sx, sy = centre
    d = float(amp * np.sin(np.pi * min(1.0, max(0.0, u)) * 2) * (1 if u < 0.5 else 0.6))
    xx, yy = _grid()
    my = (yy - np.float32(d) * _gauss(x, y, sx, sy)).astype(np.float32)
    return cv2.remap(img, xx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
