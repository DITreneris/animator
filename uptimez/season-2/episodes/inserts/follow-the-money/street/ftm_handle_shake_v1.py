"""Follow the Money v2, the bribe as a handshake: the hidden hand and the Client's hand pump the bag's handle like a
handshake (Tomas 24 Dec, the record gag: this is the 5,000th). Code on the approved grip still (FTM-07 take 1): a
vertical displacement field, full on the two hands, the handle and the bag, fading along the forearms to nothing at the
poster's edge (Cain's arm comes from behind it) and toward the frame's right edge (the Client's shoulder), so the
poster and the wall above stay put. Then the cut to the approved release still (take 3)."""
import os, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, "..", f)
W, H, FPS = 1080, 1920, 30
POSTER_X = 548              # the poster's right frame edge at 1080 (measured on the still); nothing left of it moves
AMP = 12.0                  # px at 1080 (6 px on a 540 phone frame)
PUMPS, PUMP_T = 3, 0.3      # three pumps, 0.3 s each


def weight():
    """1 on the hands, handle and bag; fades along the arms and into the wall."""
    w = np.zeros((H, W), np.float32)
    cv2.rectangle(w, (610, 960), (1000, 1270), 1.0, -1)       # hands, handle, bag
    w = cv2.GaussianBlur(w, (0, 0), 45)
    x = np.arange(W, dtype=np.float32)
    ramp = np.clip((x - POSTER_X) / 70.0, 0, 1)                # nothing moves at the poster's edge
    w *= ramp[None, :]
    return w / w.max()


def frames(grip, release, hold_after=0.4):
    wgt = weight()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = int(round(PUMPS * PUMP_T * FPS))
    out = []
    for i in range(n):
        t = i / FPS
        env = min(1.0, (n - i) / 4.0)                          # the last pump settles
        dy = AMP * np.sin(2 * np.pi * t / PUMP_T) * env
        out.append(cv2.remap(grip, xx, (yy - np.float32(dy) * wgt).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
    out += [release] * int(round(hold_after * FPS))
    return out


if __name__ == "__main__":
    g = cv2.resize(cv2.imread(P("work/03_handle_v2_grip.png")), (W, H), interpolation=cv2.INTER_AREA)
    r = cv2.resize(cv2.imread(P("work/03_handle_v2_picked.png")), (W, H), interpolation=cv2.INTER_AREA)
    fr = frames(g, r)
    up = fr[2]; dn = fr[6]                                     # near the top and the bottom of a pump
    crop = lambda f: f[820:1420, 440:1080]
    cv2.imwrite("/home/claude/review/handle_shake_check.png", np.hstack([crop(g), crop(up), crop(dn)]))
    print(len(fr), "frames")
