"""Follow the Money, grill 25 Dec (Tomas: "A, A, A"): the last still shots made alive, all in code, opt-in FTM_ALIVE=1.

1. "Good." at the lamp: Father raises the glass ~25 px on the word (a toast), holds, settles a little; the camera
   pushes in ~6 % over the shot; a glass clink on the top of the raise (synthesised).
2. The club TV hits 5,000: a 0.4 s cut-in to Father's close-up with the glass (club/closeups/
   cu_father_glass_hand_open.jpg: half-shut eyes, the glass up, the cat with the cream), slowly pushing in.
3. The office lines: both breathe (~1.5 %, out of step); on "Visit him." the Client nods once; on "Be polite."
   his eyes drop to the bag.
All are displacement fields on the painted stills (no new drawing); 0 at rest, so a frame at rest is the old frame.
"""
import cv2
import numpy as np

W, H = 1080, 1920
_g = {}


def _grid():
    if "xx" not in _g:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        _g.update(xx=xx, yy=yy)
    return _g["xx"], _g["yy"]


def _gauss(cx, cy, sx, sy):
    key = (cx, cy, sx, sy)
    if key not in _g:
        xx, yy = _grid()
        _g[key] = np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2) / 2).astype(np.float32)
    return _g[key]


def _warp(img, dx, dy):
    xx, yy = _grid()
    return cv2.remap(img, xx - dx, yy - dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


# --- 1. the glass ------------------------------------------------------------------------------------------------
GLASS = (405, 820, 55, 120)            # the bowl and the hand under it (1080), tall and narrow: the Client's cheek
RAISE, RAISE_T = 46.0, 0.24            # px up; time of the raise


def glass_lift(t, t_line):
    """px up at time t; the raise starts with the word, overshoots a hair, settles to 80 %."""
    u = (t - t_line) / RAISE_T
    if u <= 0:
        return 0.0
    if u <= 1:
        return RAISE * ease(u)
    k = min((u - 1) * RAISE_T / 0.5, 1.0)
    return RAISE * (1.0 - 0.2 * ease(k))


def glass(img, t, t_line):
    up = glass_lift(t, t_line)
    if up < 0.05:
        return img
    g = _gauss(*GLASS)
    return _warp(img, 0 * g, -up * g)


def good_region(base, t, dur, push=0.06):
    """the lamp shot's crop, closing in by `push` over the shot (centred on the region's middle)."""
    x, y, w, h = base
    k = 1 - push * ease(t / dur)
    nw, nh = w * k, h * k
    return (x + (w - nw) / 2, y + (h - nh) * 0.35, nw, nh)


def clink(sr=48000):
    t = np.arange(int(0.6 * sr)) / sr
    a = sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, g, d in
            ((2620, 0.5, 9), (3930, 0.32, 12), (5480, 0.18, 16), (7110, 0.08, 22)))
    a[:int(0.002 * sr)] *= np.linspace(0, 1, int(0.002 * sr))
    return a * 0.6


# --- 2. Father's look at 5,000 ---------------------------------------------------------------------------------------
CU = "club/closeups/cu_father_glass_hand_open.jpg"
CU_AT, CU_LEN = 0.70, 0.80             # 5,000 seen 0.7 s, then his look until the zoom out (covers the club TV's freeze)


# --- 3. the office ---------------------------------------------------------------------------------------------------
OFFICE = {   # per shot: chest of each (x, y, sx, sy), breathing phase; the Client's head (nod), eyes and where they look
    "take5": dict(chests=[((230, 1190, 170, 190), 0.0), ((585, 1160, 190, 200), 1.9)],
                  head=(560, 900, 85, 75), nod=True),
    "polite": dict(chests=[((210, 1260, 170, 190), 0.0), ((520, 1160, 190, 200), 1.9)],
                   head=(510, 915, 80, 70), eyes=[(497, 922), (543, 922)], look=(-4.5, 5.0)),
}
BREATH, BREATH_RATE = 6.0, 0.33        # px at the chest's peak, breaths per second
NOD, NOD_T = 15.0, 0.45


def office(img, shot, t, t_line):
    c = OFFICE.get(shot)
    if not c:
        return img
    dy = np.zeros((H, W), np.float32); dx = np.zeros((H, W), np.float32)
    for g, ph in c["chests"]:
        dy -= BREATH * 0.5 * (1 - np.cos(2 * np.pi * BREATH_RATE * t + ph)) * _gauss(*g)   # rises, never sinks
    if c.get("nod"):
        u = (t - t_line - 0.15) / NOD_T
        if 0 < u < 1:
            dy += NOD * np.sin(np.pi * u) * _gauss(*c["head"])
    if c.get("eyes"):
        k = ease((t - t_line - 0.2) / 0.15)
        for ex, ey in c["eyes"]:
            g = _gauss(ex, ey, 9, 8)
            dx += c["look"][0] * k * g; dy += c["look"][1] * k * g
    return _warp(img, dx, dy)
