"""Coming to the Meeting, fix process step 2 (1 Jan 2027, Tomas "darom"; process doc claude/coming-to-the-meeting-
tvarkymas-procesas-v1.md): life on every held painting with people (rules-motion §2, §2b, §7; lesson 310).

On the screen frame (after the shot's punch-in), no new drawing, nothing bent past a few px:
  - breath: the chest rises ~3.5 s a cycle (wide shots x1.6), the head rides on it; each person out of step;
  - a nod on the loudest syllable of the person's own line (down fast, short hold, up slower);
  - no head sway cycle, no camera move (Tomas 23-24 Dec, 29 Dec; §7).
The bubble boxes are found on the frame and put back unmoved (a box stays still while its line is spoken).
Reused from animator season-2/episodes/inserts/follow-the-money/ftm_alive_v3.py (nod shape, gaussian fields, remap).
Opt-in: ctm_animatic.LIFE50; v49 and earlier draw as before.
"""
import os
import numpy as np
import cv2

W, H = 540, 960
BREATH, RATE = 3.0, 1 / 3.5          # px at 540, breaths per second
NOD, NOD_T = 5.0, 0.45               # px at 540, seconds
WIDE = 1.6                           # small figures move more (rules-motion §2b)

# shot -> (measured at s into the shot, [(who, head (x, y, sx, sy), chest (x, y, sx, sy), phase, wide)], from s)
# screen px of v49 at that time; the punch-in active then is undone and the one active now is applied
PEOPLE = {
    "0.1": (1.5, [("pam", (70, 440, 35, 35), (70, 540, 40, 55), 0.0, False),
                  ("don", (215, 455, 35, 35), (260, 540, 45, 50), 2.1, False)], 0.55),
    "1.1pre": (0.15, [("sofia", (350, 505, 22, 22), (350, 590, 25, 35), 0.4, True)], 0.0),
    "1.1": (0.15, [("father", (40, 470, 35, 35), (45, 580, 45, 60), 1.3, True),
                   ("guard", (235, 410, 30, 30), (235, 520, 55, 60), 3.0, True)], 0.0),
    "1.3": (0.15, [("guard", (230, 455, 22, 22), (230, 530, 30, 40), 0.6, True),
                   ("guard2", (310, 455, 22, 22), (310, 530, 30, 40), 2.6, True),
                   ("sofia", (440, 525, 40, 40), (430, 660, 45, 60), 1.5, True)], 0.0),
    "1.4b": (0.15, [("father", (200, 430, 40, 40), (205, 560, 50, 70), 0.9, False)], 0.0),
    "1.5b": (0.15, [("sofia", (375, 560, 55, 55), (390, 760, 60, 70), 0.2, False)], 0.0),
    "1.5": (0.15, [("sofia", (190, 550, 60, 60), (200, 760, 70, 80), 1.1, False)], 0.0),
    "1.7": (0.15, [("guard", (120, 455, 30, 30), (120, 560, 45, 60), 0.5, True),
                   ("father", (255, 520, 25, 25), (255, 610, 30, 45), 2.0, True),
                   ("guard2", (385, 455, 30, 30), (385, 560, 45, 60), 3.4, True)], 0.0),
    "3.2b": (0.15, [("don", (125, 555, 30, 30), (160, 630, 40, 45), 0.7, True),
                    ("guard", (430, 500, 35, 35), (430, 620, 55, 70), 2.5, True)], 0.0),
    "2.2b": (0.15, [("client", (335, 400, 70, 70), (340, 600, 100, 100), 0.3, False),
                    ("sofia", (20, 590, 40, 50), (40, 760, 50, 70), 2.2, False)], 0.0),
    "2.3b": (0.15, [("sofia", (80, 380, 70, 70), (100, 600, 80, 90), 0.8, False)], 0.0),
    "2.3c": (0.15, [("sofia", (170, 560, 45, 45), (170, 720, 55, 70), 0.4, False),
                    ("client", (370, 420, 45, 45), (390, 560, 60, 70), 2.3, False)], 0.0),
    "3.6b": (0.15, [("pam", (100, 255, 30, 30), (95, 370, 35, 50), 0.2, True),
                    ("guard", (320, 290, 35, 35), (320, 400, 60, 70), 1.8, True),
                    ("guard2", (385, 180, 30, 30), (390, 300, 50, 60), 3.3, True)], 0.0),
    "2.5": (0.15, [("sofia", (70, 520, 30, 30), (75, 620, 35, 50), 0.6, True),
                   ("client", (390, 420, 35, 35), (400, 540, 45, 60), 2.7, True)], 0.0),
    "K1a": (0.15, [("don", (280, 280, 60, 60), (320, 400, 70, 80), 1.0, False)], 0.0),
}
# a line's speaker in the shot where it is heard (the line key's second part, as ctm_timing names it)
SPEAKER = {"1.1_sofia": "sofia", "1.4b_father": "father", "1.5_sofia": "sofia", "1.7_father_b": "father",
           "3.2_don": "don", "2.2_client": "client", "2.2_sofia": "sofia", "2.3c_client": "client",
           "2.3c_sofia": "sofia", "3.6b_pam": "pam", "2.5_sofia": "sofia", "2.5_client": "client", "K1_don": "don",
           "0.1_don": "don"}
ASLEEP = {"don"}                     # Don talks in his sleep: half a nod, half a stretch
# try 2 (1 Jan): the breath alone moved the stillness 60 -> 55 % and no shot passed M4. Every spoken line now moves the
# speaker's body once (rules-motion §5c; 5d "a shout moves the body: a small squash, a stretch up on the stressed word,
# a settle"): a dip before the stressed syllable, the head and chest rise, hold, settle; the listener settles a beat
# after the line ends (a small nod).
STRETCH = 0.0                        # px at 540, head and chest up
STR_T = (0.12, 0.2, 0.3, 0.4)        # dip, rise, hold, settle (s)
LISTEN = 4.0                         # px, the listener's nod after the line
_g = {}
_peak = {}


def _grid():
    if "xx" not in _g:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        _g.update(xx=xx, yy=yy)
    return _g["xx"], _g["yy"]


def _gauss(cx, cy, sx, sy):
    k = (int(cx), int(cy), int(sx), int(sy))
    if k not in _g:
        xx, yy = _grid()
        _g[k] = np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2) / 2).astype(np.float32)
    return _g[k]


def nod_depth(t, t0):
    u = (t - t0) / NOD_T
    if u <= 0 or u >= 1:
        return 0.0
    return min(1.0, u / 0.3) if u < 0.45 else max(0.0, 1 - (u - 0.45) / 0.55)


def stretch(t, t0):
    """the speaker's body on his stressed syllable t0: -0.25 (dip) .. 1 (up) .. 0"""
    a, r, h, d = STR_T
    u = t - (t0 - a - r)
    if u <= 0 or u >= a + r + h + d:
        return 0.0
    if u < a:
        return -0.25 * np.sin(np.pi * u / a)
    u -= a
    if u < r:
        return 0.5 * (1 - np.cos(np.pi * u / r))
    u -= r
    if u < h:
        return 1.0
    u -= h
    return 0.5 * (1 + np.cos(np.pi * u / d))


def loudest(path):
    """seconds into the take of its loudest 100 ms (the stressed syllable)"""
    if path not in _peak:
        import soundfile as sf
        a, sr = sf.read(path)
        a = a if a.ndim == 1 else a.mean(1)
        w = int(0.1 * sr)
        e = np.array([np.sqrt((a[i:i + w] ** 2).mean()) for i in range(0, max(1, len(a) - w), w // 2)])
        _peak[path] = float(np.argmax(e) * (w // 2) / sr)
    return _peak[path]


def bubbles(im):
    """the bubble boxes on this frame: white boxes with dark text inside, as (x0, y0, x1, y1)"""
    white = (im.min(2) > 228).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(white)
    out = []
    for i in range(1, n):
        x, y, w, h, area = st[i]
        if area < 700 or w < 40 or h < 18:
            continue
        box = im[y:y + h, x:x + w]
        dark = (box.max(2) < 70).mean()
        if area / float(w * h) > 0.55 and 0.03 < dark < 0.45:
            out.append((max(0, x - 5), max(0, y - 5), min(W, x + w + 5), min(H, y + h + 5)))
    return out


def _to_now(p, z0, z1, ax, ay):
    """a point or gaussian measured at zoom z0 about (ax, ay), where it is at zoom z1"""
    x, y, sx, sy = p
    xs, ys = ax + (x - ax) / z0, ay + (y - ay) / z0
    return (ax + (xs - ax) * z1, ay + (ys - ay) * z1, sx * z1 / z0, sy * z1 / z0)


def apply(im, sid, t_in, lines, vox, zoom_at):
    """im: the screen frame (H, W, 3) uint8; t_in: s into the shot; lines: the shot's lines (start in film s are
    made relative by the caller); vox: the voices folder; zoom_at(s) -> (z, ax, ay) of the shot's punch-in"""
    if sid not in PEOPLE:
        return im
    t_meas, people, t_from = PEOPLE[sid]
    if t_in < t_from:
        return im
    z0, ax0, ay0 = zoom_at(t_meas)
    z1, ax1, ay1 = zoom_at(t_in)
    nods, ends = {}, {}
    for l in lines:
        who = SPEAKER.get(l["key"])
        if who:
            pth = os.path.join(vox, "%s_%s.wav" % (l["key"], l["take"]))
            nods.setdefault(who, []).append(l["rel"] + loudest(pth))
            import soundfile as sf
            ends.setdefault(who, []).append(l["rel"] + sf.info(pth).duration)
    dx = np.zeros((H, W), np.float32); dy = np.zeros((H, W), np.float32)
    for who, head, chest, ph, wide in people:
        a = BREATH * (WIDE if wide else 1.0)
        hd = _to_now(head, z0, z1, ax0, ay0); ch = _to_now(chest, z0, z1, ax0, ay0)
        b = 0.5 * (1 - np.cos(2 * np.pi * RATE * t_in + ph))
        dy -= a * b * _gauss(*ch)
        dy -= 0.5 * a * b * _gauss(*hd)
        k = (0.5 if who in ASLEEP else 1.0) * (WIDE if wide else 1.0)
        sv = sum(stretch(t_in, t0) for t0 in nods.get(who, []))
        if sv:                                                   # the body: head and chest together
            body = np.maximum(_gauss(*hd), _gauss(ch[0], (hd[1] + ch[1]) / 2, ch[2], (ch[1] - hd[1]) * 0.9))
            dy -= STRETCH * k * sv * body
        others = [t1 for w2, ts in ends.items() if w2 != who for t1 in ts]
        ln = max([nod_depth(t_in, t1 + 0.1) for t1 in others] or [0.0])
        if ln:                                                   # the listener nods once the line has ended
            dy += LISTEN * (WIDE if wide else 1.0) * ln * _gauss(*hd)
    if not dy.any():
        return im
    xx, yy = _grid()
    out = cv2.remap(im, xx - dx, yy - dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    for x0, y0, x1, y1 in bubbles(im):                  # the box and its text stay put
        out[y0:y1, x0:x1] = im[y0:y1, x0:x1]
    return out
