"""The Double Agent 15a part 2, v16 (30 Dec, Tomas's /grill-me on two audits of v15, all A):
  3.4  the line stops Don: ONE step, his shoe hits an unseen wall that stands on his own tape (it lights up yellow for a blink),
       "boing", he is thrown back; Mom walks in after it. The later pokes over the line are gone.
  4.1  the small cup: he has it, looks at it, at Pam, at it again; Pam stands and looks back.
  3.3  the Client's white sleeve is cloth (hem, folds, the door's shade on it): flat white, it read as an empty bubble.
  5.2  one nervous twitch of one eye in "I'm fine.", well before the seam.
  and the pauses where nothing happens go (CUTS), the pour 5 dB down.
Opt-in: ON[0] (da_split._closer, 15a2 only); everything else draws and sounds as before."""
import math

ON = [False]
HIT, STEP, ADD34 = 0.30, 0.90, 0.30                          # 3.4: the hit; the new opening's length; what it adds to the shot
TOE = 34                                                     # from his sole's middle to the tip of his shoe, at size 1
MOM_IN = 0.34                                                # Mom's old walk starts this much later
OPEN34 = (0, 1.0, -.17, .03)                                 # the opening's framing: room behind him to be thrown into
LEN41 = 1.90
REF33, SPAN33 = (0, 1.2, -.06, .10), ("3.3", 15, 45)         # room at her left for the coffee that flies; the bubble gone before she does
CUTS = {"15a2": [("2.4", 151, 158), ("3.1", 39, 47), ("s3 3.3r-3.3r", 13, 17)]}   # frames of the shot
GAIN = {"s3 3.2-3.2": -9.0, "3.2b": -9.0}                    # dB before the loudness pass, which gives about half of it back
DON = {"3.4": [(0, 92, None, 1), (8, 60, 37, 0), (14, 99, None, 0), (29, 52, (72, 73, 74), 0), (73, 53, None, 0)],
       "4.1": [(0, 96, None, 0), (28, 119, None, 0), (38, 69, None, 0), (47, 94, None, 0)],
       "5.2": [(0, 95, None, 0), (17, 101, None, 0), (45, 116, 72, 0), (52, 116, (116, 49, 47), 0), (74, 1161, 116, 0), (76, 116, None, 0),
               (78, 1161, 116, 0), (80, 116, (116, 49, 47), 0)]}
_K = {}


def tables(on):
    """the framing, the faces and the bubble's frames of the shots that changed length"""
    import da_faces15 as F5
    import da_frame15 as FR
    if not _K:
        _K.update(ref33=FR.REF["3.3"], span33=FR.SPAN["L11"], ref=FR.REF["3.4"], span=FR.SPAN["L12"], don={k: F5.DON[k] for k in DON})
    a = int(round(ADD34 * 30)) if on else 0
    __import__("da_snatch15").ON[0] = on
    RK = __import__("da_rake15"); RK.ON[0] = on; FR.REF["0.1t"] = RK.REF; F5.DON["0.1t"] = RK.DON
    FR.REF["3.3"] = [REF33] if on else _K["ref33"]
    FR.SPAN["L11"] = SPAN33 if on else _K["span33"]
    FR.REF["3.4"] = [(r[0] + (a if r[0] else 0),) + tuple(r[1:]) for r in _K["ref"]]
    if on:
        FR.REF["3.4"][0] = OPEN34
    FR.SPAN["L12"] = (_K["span"][0], _K["span"][1] + a, _K["span"][2] + a - (2 if on else 0))      # gone before his head moves under it
    for d, q, v in ((FR.PIN, "L12", (296, 228, 522, 307)), (FR.MOVED, ("L12", "aim"), (279, 268))):   # under his wet eye, at the cheek by the mouth
        d.pop(q, None)
        if on:
            d[q] = v
    F5.DON.update(DON if on else _K["don"])
    ON[0] = on


# ---- 3.4 ----------------------------------------------------------------------------------------------------------------------
KEYS = (  # T, knee, lean, his place
    (0.00, 0.00, -0.02, -16), (0.10, 0.10, -0.06, -20), (0.20, 0.85, 0.06, -4), (0.27, 0.95, 0.10, 0), (0.33, 0.90, 0.02, -2),
    (0.40, 0.55, -0.15, -14), (0.47, 0.20, -0.19, -22), (0.54, 0.00, -0.10, -22), (0.60, 0.00, 0.05, -20), (0.67, 0.00, 0.08, -18),
    (0.74, 0.00, 0.00, -18), (0.90, 0.00, 0.02, -16))


def _place():
    """how far back from 3.4's mark he steps from, so that his toe ends AT the wall"""
    if "at" not in _K:
        import da_anim_s3 as S3
        import da_layouts as L
        import da_split as D
        x, f = S3.MARKS["don_peek"]; x += D.DON34; s = S3.SC["don"]
        toe = L.sole_of(x, f, s, .95)[0] + TOE * s
        _K["at"] = L.tape_x(f) - 5 - toe
        print("3.4: toe %.0f, tape %.0f, moved %.0f" % (toe, L.tape_x(f), _K["at"]))
    return _K["at"]


def step(T):
    """(knee, lean, dx) of Don at the shot's time T, None after the opening"""
    if not ON[0] or T >= STEP:
        return None
    for a, b in zip(KEYS, KEYS[1:]):
        if a[0] <= T <= b[0]:
            u = (T - a[0]) / (b[0] - a[0])
            r = [p + (q - p) * u for p, q in zip(a[1:], b[1:])]
            break
    else:
        r = list(KEYS[-1][1:])
    return r[0], r[1], r[2] + _place()


def wall(k, T, x, f, s):
    """the wall on his tape: a sheet of the tape's yellow, there only as he hits it; the hit's marks at his toe"""
    import da_layouts as L
    import kit
    u = (T - HIT + .04) / .42
    if not 0 <= u < 1:
        return
    c = k.c; y0, y1, h = f - 34, f + 230, 330 * s / 0.6
    a = (1 - u) ** 1.3; q = 1 + .05 * math.sin(u * 22) * (1 - u)
    P = [(L.tape_x(y0), y0), (L.tape_x(y1), y1), (L.tape_x(y1), y1 - h * 1.25 * q), (L.tape_x(y0), y0 - h * q)]
    c.save(); c.new_path()
    for p in P:
        c.line_to(*p)
    c.close_path(); c.set_source_rgba(1.0, .80, .12, .42 * a); c.fill_preserve()
    c.set_source_rgba(.95, .70, .05, .9 * a); c.set_line_width(3); c.set_line_join(1); c.stroke()
    ty = f - 34 * s / .6; tx = L.tape_x(f) - 4                 # rings run over the sheet from where his shoe met it
    for i in range(3):
        r = (18 + 34 * i) * (0.5 + 1.3 * u)
        c.save(); c.translate(tx + 6, ty); c.scale(.42, 1); c.new_path(); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1, 1, 1, .9 * a); c.set_line_width(3.2 - .6 * i); c.stroke()
    if u < .55:
        c.set_source_rgb(*kit.INK); c.set_line_width(3.0); c.set_line_cap(1)
        for d in (150, 178, 206, 234):
            v = math.radians(d); r0, r1 = 15 + 16 * u, 30 + 26 * u
            c.new_path(); c.move_to(tx + math.cos(v) * r0, ty + math.sin(v) * r0); c.line_to(tx + math.cos(v) * r1, ty + math.sin(v) * r1); c.stroke()
        c.set_line_cap(0)
    c.restore()


def boing(sr=48000):
    """a spring: a tone whose pitch wobbles ever faster as it dies, on a soft thud"""
    import numpy as np
    t = np.arange(int(.62 * sr)) / sr
    f = 210 + 120 * np.exp(-t * 5) + 70 * np.exp(-t * 3.2) * np.sin(2 * np.pi * (9 * t + 7 * t * t))
    p = 2 * np.pi * np.cumsum(f) / sr
    y = (np.sin(p) + .45 * np.sin(2 * p) + .22 * np.sin(3 * p)) * np.exp(-t * 5.2) * np.minimum(1, t / .004)
    return y + .8 * np.sin(2 * np.pi * 95 * t) * np.exp(-t * 38)


# ---- 4.1 ----------------------------------------------------------------------------------------------------------------------
REP41 = (("        back = ease(seg(td, 1.2, 1.6)) ", "        back = 0.0 "),
         ('        face = "neutral" if td < 1.07 else "doubt"', '        face = "neutral"'),
         ("        look = (-1, 0.3) if td < 1.13 else (1, -0.1) ", "        look = (-1, 0.3) "))


def sound41(film, sr=48000):
    """4.1's sound from the film (steps, the saucer, the room), its quiet tail run back for the frames added"""
    import numpy as np
    import da_split as D
    _, a, b, _ = D.src("s4", "da_anim_s4", "4.1"); x = film[a * sr // 30:b * sr // 30]; n = int(round(LEN41 * 30)) * sr // 30
    return np.concatenate([x, x[::-1][:n - len(x)]])


# ---- 3.3 ----------------------------------------------------------------------------------------------------------------------
def sleeve(k, x, y, h, edge):
    """his T-shirt's sleeve from its hem at x into the dark of the door (edge: the door's crack)"""
    import cairo
    import kit
    c = k.c; e = x + 300
    pts = [(x, y - h - 2.5), (x + 9, y - h - 3.5), (x + 40, y - h - 1), (e, y - h - 7), (e, y + h + 7), (x + 40, y + h + 2), (x + 9, y + h + 4.5), (x + 1.5, y + h + 3)]
    kit.cut(k, pts, (.96, .96, .95), shadow=False, lw=2.2)
    c.save(); c.new_path()
    for p in pts:
        c.line_to(*p)
    c.close_path(); c.clip()
    c.set_source_rgba(.45, .48, .56, .26); c.rectangle(x, y + h * .42, 400, h * 2); c.fill()          # its underside
    g = cairo.LinearGradient(edge - 4, 0, edge + 34, 0); g.add_color_stop_rgba(0, .12, .09, .10, 0); g.add_color_stop_rgba(1, .12, .09, .10, .62)
    c.set_source(g); c.paint()
    c.restore()
    c.set_source_rgba(*kit.INK, .75); c.set_line_width(1.1); c.set_line_cap(1)                       # the hem's seam, two folds
    c.new_path(); c.move_to(x + 6.5, y - h - 2); c.curve_to(x + 5, y - 4, x + 5, y + 4, x + 7, y + h + 3); c.stroke()
    c.set_line_width(1.4)
    for a, b, d, q in ((14, -h + 1, 34, -h + 9), (12, h - 2, 38, h - 11)):
        c.new_path(); c.move_to(x + a, y + b); c.curve_to(x + a + 8, y + b, x + d - 8, y + q, x + d, y + q); c.stroke()
    c.set_line_cap(0)


# ---- the pauses ---------------------------------------------------------------------------------------------------------------
def trim(ep, tmp, n, m, marks, sr=48000):
    """the frames of CUTS out of the pictures and the sound (8 ms across each join): n, m, marks after it"""
    import os
    import numpy as np
    if ep not in CUTS or not ON[0]:
        return n, m, marks
    out = []
    for lab, a, b in CUTS[ep]:
        g = [f for f, q in marks if q == lab][0]; out.append((g + a, g + b + 1))
    drop = {f for a, b in out for f in range(a, b)}
    keep = [f for f in range(n) if f not in drop]
    for i, f in enumerate(keep):
        if i != f:
            os.replace(os.path.join(tmp, "%05d.png" % f), os.path.join(tmp, "%05d.png" % i))
    for f in range(len(keep), n):
        q = os.path.join(tmp, "%05d.png" % f)
        if os.path.exists(q):
            os.remove(q)
    w = int(.008 * sr); u = np.linspace(0, 1, w)
    for a, b in sorted(out, reverse=True):
        i, j = a * sr // 30, b * sr // 30
        tail = m[j:].copy()
        if i >= w:
            tail[:w] = tail[:w] * u + m[i:i + w] * (1 - u)
        m = np.concatenate([m[:i], tail])
    return len(keep), m, [(f - len([d for d in drop if d < f]), q) for f, q in marks]


def twitch_face():
    """1161: 116 (FAKE CONFIDENCE) with one eye squeezed, its brow pressed down.  build: python3 da_beat15.py face"""
    import json
    import os
    import cv2
    import numpy as np
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-double-agent", "faces", "don")
    im = cv2.imread(os.path.join(d, "116.png"), -1); ink = im[im[..., 3] > 250]; ink = ink[ink[:, :3].sum(1) < 140].mean(0).astype(int).tolist()
    n, lab, st, _ = cv2.connectedComponentsWithStats((im[..., 3] > 30).astype(np.uint8))
    at = {tuple(st[i][:2]): i for i in range(1, n)}; brow, eye = lab == at[(264, 142)], lab == at[(254, 205)]
    out = im.copy(); out[cv2.dilate((brow | eye).astype(np.uint8), np.ones((3, 3))) > 0] = 0
    k = 4; X = np.zeros((im.shape[0] * k, im.shape[1] * k, 4), np.uint8); P = lambda *p: (np.array(p) * k).astype(np.int32)
    q = lambda a, b, c_, m=24: np.array([(1 - u) ** 2 * np.array(a) + 2 * u * (1 - u) * np.array(b) + u * u * np.array(c_) for u in np.linspace(0, 1, m)])
    up, lo = q((256, 262), (312, 240), (370, 266)), q((256, 262), (318, 304), (370, 266))
    cv2.fillPoly(X, [P(*up, *lo[::-1])], (255, 255, 255, 255), cv2.LINE_AA)
    M = np.zeros(X.shape[:2], np.uint8); cv2.fillPoly(M, [P(*up, *lo[::-1])], 255); D = np.zeros_like(M)
    cv2.circle(D, tuple(P(336, 266)), 15 * k, 255, -1); X[(M > 0) & (D > 0)] = ink
    for c_, w in ((up, 10), (lo, 8), (q((262, 232), (312, 214), (366, 206)), 11), (q((262, 300), (300, 312), (340, 308)), 5)):
        cv2.polylines(X, [P(*c_)], False, ink, w * k, cv2.LINE_AA)
    X = X.astype(np.float32); X[..., :3] *= X[..., 3:] / 255; X = cv2.resize(X, im.shape[1::-1], interpolation=cv2.INTER_AREA)
    m = X[..., 3] > 0; o = out[m].astype(np.float32); a = X[..., 3:][m] / 255
    out[m] = np.concatenate([np.where(o[:, 3:] > 0, o[:, :3], X[..., :3][m] / np.maximum(a, .01)) * (1 - 0 * a), np.maximum(o[:, 3:], 255 * a)], 1).round().clip(0, 255)
    cv2.imwrite(os.path.join(d, "1161.png"), out)
    f = os.path.join(d, "faces.json"); J = json.load(open(f)); J["1161"] = dict(J["116"], name="FAKE CONFIDENCE, one eye twitching")
    json.dump(J, open(f, "w"), indent=1)


if __name__ == "__main__":
    twitch_face()
