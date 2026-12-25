"""Ruby on the phone with her lipstick: one Runway take, reusable (Tomas, 24 Dec 19:32). 720x1280, 24 fps, drawn on twos, her mouth shut all the time.
    import ruby_phone as RP; RP.frame(i) -> the take's picture i (0-120); RP.clip("paint", t) -> the picture at t seconds, loops where it can; RP.wide(i) -> on the whole studio, 1080x1920"""
import os, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); FPS, _F = 24, []
#        first, last, how it goes on when it is over
PARTS = {"paint": (0, 19, "pingpong"), "blink": (20, 35, "stop"), "listen": (36, 57, "loop"), "slip": (68, 77, "stop"), "shock": (78, 103, "hold"), "shock_blink": (100, 114, "hold"), "whole": (0, 120, "stop")}
KEY = (36, 0, 810)                                                 # where the take sits on the 1080x1920 library picture: x, y, width


def frame(i):
    if not _F:
        c = cv2.VideoCapture(os.path.join(H, "ruby_phone_lipstick.webm"))
        while 1:
            ok, f = c.read()
            if not ok: break
            _F.append(f)
    return _F[max(0, min(len(_F) - 1, int(i)))]


def index(part, t):
    a, b, m = PARTS[part]; n = b - a + 1; k = int(t * FPS + 1e-6)
    if m == "loop": return a + k % n
    if m == "pingpong": k %= 2 * n - 2; return a + (k if k < n else 2 * n - 2 - k)
    return a + min(k, n - 1)


clip = lambda part, t: frame(index(part, t))


def wide(i, room):
    """room: the 1080x1920 picture the take's start frame was cut from; the take goes back into its place, the right edge soft."""
    x, y, w = KEY; h = w * 16 // 9; z = cv2.resize(frame(i), (w, h), interpolation=cv2.INTER_CUBIC); a = np.ones((h, w, 1), np.float32); a[:, -24:] *= np.linspace(1, 0, 24, dtype=np.float32)[None, :, None]; a[-24:] *= np.linspace(1, 0, 24, dtype=np.float32)[:, None, None]; a[:, :8] *= np.linspace(0, 1, 8, dtype=np.float32)[None, :, None]; o = room.copy(); o[y:y + h, x:x + w] = (o[y:y + h, x:x + w] * (1 - a) + z * a).astype(np.uint8); return o
