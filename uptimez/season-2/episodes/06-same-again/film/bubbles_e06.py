"""E06 bubbles (31 Dec, his pick A): Don's four lines, place `below` (no wall beside his face: his pointing arm or hand is there at mouth height). The other seven
wait for a measured reframe. One drawer (speech.draw, series look), one gate (speech_gate.check) on every drawing.
Drawn on the 540x960 frame. The box is put on the line's first drawing and held; only the tail follows the mouth."""
import sys, numpy as np, cv2, cairo
sys.path.insert(0, "/home/claude/repo/uptimez/src")
import speech, speech_gate, kit
from kit import Ctx

# line start: (shot, text, end, wall the box may use (x0, y0, x1, y1) at 540, things the box keeps off)
LINES = {
    4.13: (4, "With FIND, they line up!", 5.30, [(0, 396, 225, 438), (318, 415, 392, 490)]),   # 1 Jan: + Flora's fist with the scissors       # his pointing arm
    7.2:  (5, "Your shop on every phone!", 8.43, [(0, 396, 225, 438), (318, 415, 392, 490)]),   # 1 Jan: + Flora's fist with the scissors
    11.3: (7, "Customers everywhere!", 12.40, [(0, 470, 160, 560), (330, 470, 420, 540)]),   # his open palm, her hand with the rose
    14.6: (8, "Sign, and they never stop coming.", 16.27, [(40, 520, 110, 600)]),   # his raised hand
}
PIN = {}; GATE = {}


def _head(img, near):
    """Don's skull at 540: the skin blob round the mouth, its enclosing circle"""
    f = img.astype(np.int16); x, y = map(int, near)
    r0 = f[max(0, y - 120):y + 40, max(0, x - 120):x + 120]
    skin0 = np.array([150, 190, 240])                                   # Don's peach (BGR)
    m = (np.abs(f - skin0).max(2) < 45).astype(np.uint8)
    n, l, st, c = cv2.connectedComponentsWithStats(m)
    best = max(range(1, n), key=lambda j: st[j, 4] if abs(c[j][0] - x) < 90 and abs(c[j][1] - y) < 120 else -1)
    (hx, hy), r = cv2.minEnclosingCircle(cv2.findNonZero((l == best).astype(np.uint8)))
    return hx, hy, r


def _flora_head(k):
    return {4: (500, 360, 70), 5: (500, 360, 70), 7: (505, 360, 70), 8: (390, 515, 34)}[k]
PAM = {8: (445, 555, 36)}                                              # Pam's face in k08


def apply(img, k, t, mouth):
    """img 540x960 BGR; mouth: Don's mouth centre at 540 on this drawing"""
    for t0, (shot, text, t1, avoid) in LINES.items():
        if shot != k or not (t0 <= t < t1 + 1 / 15.0): continue
        hx, hy, r = _head(img, mouth)
        s5 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        arr = np.ndarray((960, 540, 4), np.uint8, s5.get_data()); arr[:] = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA); s5.mark_dirty()
        before = speech_gate.snapshot(s5)                                  # what was white before the bubble (his shirt) is not its tail
        c = cairo.Context(s5); speech.series_look()
        fl = _flora_head(k); oth = [fl] + ([PAM[k]] if k in PAM else [])
        chin = (mouth[0], mouth[1] + 0.45 * (hy + r - mouth[1]))           # the skin under his mouth
        box, tip = speech.draw(Ctx(c, 0), text, (hx, hy, r), mouth=mouth, others=oth, below=True, chin=chin,
                               avoid=avoid + [speech_gate.RAIL], pin=PIN.get(t0))
        if box is None:
            GATE.setdefault(t0, []).append((round(t, 2), "NO PLACE")); return img
        PIN.setdefault(t0, box)
        s5.flush(); out = cv2.cvtColor(np.ndarray((960, 540, 4), np.uint8, s5.get_data()).copy(), cv2.COLOR_BGRA2BGR)
        g = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); ga = np.ndarray((960, 540, 4), np.uint8, g.get_data())
        ga[:] = cv2.cvtColor(out, cv2.COLOR_BGR2BGRA); g.mark_dirty()
        GATE.setdefault(t0, []).append((round(t, 2), [round(v) for v in box], speech_gate.check(g, box, tip, [(hx, hy, r)] + oth, aim=tip, before=before, avoid=avoid)))
        return out
    return img


# ---- in the film (31 Dec, his pick B): five lines get bubbles; Flora's k04 and k05 lines stay without (her face carries them)
def _cu(crop, p):
    x0, y0, cw = crop; s = 540.0 / cw
    return ((p[0] - x0) * s, (p[1] - y0) * s) + ((p[2] * s,) if len(p) > 2 else ())

DONH, FLOH, PAMH = (430, 1090, 95), (715, 1090, 95), (782, 1032, 80)   # heads in the k07 drawing (1080 wide)
FILM = {   # start: (shot, text, end, place, data)
    4.13: (4, "With FIND, they line up!", 5.30, 'below', (281, 412)),
    7.2:  (5, "Your shop on every phone!", 8.43, 'below', (272, 414)),
    11.3: (7, "Customers everywhere!", 12.40, 'side', ((15, 628, 640), DONH, (430, 1125), [FLOH])),
    12.8: (7, "They grow wild.", 13.67, 'side', ((468, 671, 580), FLOH, (715, 1128), [DONH, PAMH])),
    14.6: (8, "Sign, and they never stop coming.", 16.27, 'below', (210, 564)),
    0.7:  (2, "Nobody buys flowers anymore.", 2.27, 'side', ((170, 385, 860), (700, 1100, 100), (700, 1125), [], [(420, 1160, 590, 1380)])),   # her scissors hand

    # 2 Jan (his word: every line gets a bubble). Walking Don: the box is held from the first drawing, only the tail follows.
    2.7:  (3, "Want to be found?", 3.70, 'walk_over', ((0, 0, 1080), (218, 1110, 100), [(694, 1006, 80), (914, 1142, 76)], [])),
    5.84: (4, "They droop.", 6.27, 'side', ((0, 0, 1080), (960, 740, 140), (970, 808), [(534, 672, 110)])),
    9.0:  (5, "They get spots.", 9.67, 'side', ((0, 0, 1080), (960, 740, 140), (970, 808), [(534, 672, 110)])),
    16.7: (9, "Cut the stems, they last longer.", 18.48, 'side', ((80, 640, 720), (557, 1480, 93), (557, 1514), [(348, 1045, 73)], [(605, 1093, 759, 1265)])),
    24.9: (13, "Another satisfied customer.", 26.65, 'walk_over', ((0, 0, 1080), (130, 1070, 110), [(222, 706, 57), (622, 1014, 75), (922, 1158, 70)], [])),
    # 2.7 k03 waits for his pick (box cannot stay still while his walk bobs the tail 5-25 px)
    # 2.7:  (3, "Want to be found?", 3.90, 'track_below', ((28, 243, 900), (245, 1110, 95), [(720, 1090, 95)], [(415, 1120, 510, 1260)])),
    # 24.9 k13 waits for his pick (Don walks between the buyer and Flora: no still box fits)
    # 24.9: (13, "Another satisfied customer.", 26.81, 'track_side', ((7, 487, 800), (96, 1050, 85), [(1205, 615, 45), (681, 1094, 104)], [])),
}

def _find_don(img, guess, R):
    """Don's skull on this drawing (he walks): the largest peach blob near where he was, its circle"""
    f = img.astype(np.int16); m = (np.abs(f - np.array([150, 190, 240])).max(2) < 45).astype(np.uint8)
    n, l, st, c = cv2.connectedComponentsWithStats(m)
    best, bd = None, 1e9
    for j in range(1, n):
        if st[j, 4] < 0.25 * np.pi * R * R: continue
        d = np.hypot(c[j][0] - guess[0], c[j][1] - guess[1])
        if d < bd and d < 2.5 * R: best, bd = j, d
    if best is None: return None
    (hx, hy), r = cv2.minEnclosingCircle(cv2.findNonZero((l == best).astype(np.uint8)))
    return hx, hy, r
LAST = {}

def film(img, k, t):
    """540: measure, draw and gate. 1080 (the master): the same pass runs on the frame scaled to 540 (so the gate and the held
    box are the checked film's), then each speech.draw call is replayed on the 1080 frame through a 2x cairo scale: same box, same tip, sharp."""
    if img.shape[1] == 540: return _film540(img, k, t)
    if img.shape[1] != 1080: return img
    small = cv2.resize(img, (540, 960), interpolation=cv2.INTER_AREA); rec = []; real = speech.draw; del PAINTS[:]
    def spy(ctx, text, head, **kw):
        out = real(ctx, text, head, **kw); rec.append((text, head, kw, out)); return out
    speech.draw = spy
    try: _film540(small, k, t)
    finally: speech.draw = real
    rec = [r for r in rec if r[3][0] is not None]
    if PAINTS and not rec:                                            # a held walking box (walk_over): same box and tip, painted at 2x
        text, box, tip = PAINTS[-1]
        S = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        a = np.ndarray((1920, 1080, 4), np.uint8, S.get_data()); a[:] = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA); S.mark_dirty()
        c = cairo.Context(S); c.scale(2, 2); speech.series_look()
        rows, size, font, _bw, _bh = speech._metrics(Ctx(c, 0), text, False, box[2] - box[0] - 28 + 2)
        speech._paint(Ctx(c, 0), box, tip, rows, size, font)
        MASTER.append((round(t, 2), [round(v) for v in box], 'walk'))
        S.flush(); return cv2.cvtColor(np.ndarray((1920, 1080, 4), np.uint8, S.get_data()).copy(), cv2.COLOR_BGRA2BGR)
    if not rec: return img
    text, head, kw, (box, tip) = rec[-1]
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    a = np.ndarray((1920, 1080, 4), np.uint8, S.get_data()); a[:] = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA); S.mark_dirty()
    c = cairo.Context(S); c.scale(2, 2); speech.series_look()
    kw = dict(kw); kw['pin'] = box
    box2, tip2 = real(Ctx(c, 0), text, head, **kw)
    MASTER.append((round(t, 2), [round(v) for v in box], [round(v) for v in box2], [round(v) for v in tip], [round(v) for v in tip2]))
    S.flush(); return cv2.cvtColor(np.ndarray((1920, 1080, 4), np.uint8, S.get_data()).copy(), cv2.COLOR_BGRA2BGR)
MASTER = []
PAINTS = []


def _film540(img, k, t):
    for t0, (shot, text, t1, place, d) in FILM.items():
        if shot != k or not (t0 <= t < t1 + 1 / 15.0): continue
        if place == 'below':
            import rig as RG                                          # the head nods (rig v1): the mouth goes with it
            a, dx, dy = RG.pose('don', t); S = 540 / 740.0
            if t0 in PIN and len(PIN[t0]) == 4 and not PIN.get(('low', t0)):
                b = PIN[t0]; PIN[t0] = (b[0], b[1] + 6, b[2], b[3] + 6); PIN[('low', t0)] = True   # room for the nod
            return apply(img, k, t, (d[0] + dx * S, d[1] + dy * S))
        if place.startswith('track') or place == 'walk_over':
            crop, h0, oth, av = d
            g = LAST.get(t0) or _cu(crop, h0); fd = _find_don(img, g[:2], g[2] * 0.9 if len(g) > 2 else h0[2] * 540 / crop[2])
            if fd is None:                                            # he has walked out of the frame: the line's last frames go without
                GATE.setdefault(t0, []).append((round(t, 2), [], [])); return img
            LAST[t0] = fd; hx, hy, R = fd; mx, my = hx + 0.12 * R, hy + 0.45 * R
            others = [_cu(crop, o) for o in oth]
            s_ = 540.0 / crop[2]; avoid = [((a[0] - crop[0]) * s_, (a[1] - crop[1]) * s_, (a[2] - crop[0]) * s_, (a[3] - crop[1]) * s_) for a in av]
        else:
            crop, h, m, oth = d[:4]; s_ = 540.0 / crop[2]
            avoid = [((a[0] - crop[0]) * s_, (a[1] - crop[1]) * s_, (a[2] - crop[0]) * s_, (a[3] - crop[1]) * s_) for a in (d[4] if len(d) > 4 else [])]
            hx, hy, R = _cu(crop, h); mx, my = _cu(crop, m); others = [_cu(crop, o) for o in oth]
        s5 = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        arr = np.ndarray((960, 540, 4), np.uint8, s5.get_data()); arr[:] = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA); s5.mark_dirty()
        before = speech_gate.snapshot(s5); c = cairo.Context(s5); speech.series_look()
        kw = dict(below=True, chin=(mx, my + 0.45 * (hy + R - my))) if place == 'track_below' else {}
        if place == 'walk_over':                                      # 2 Jan: a walking, bald Don; the box over his head is held, the tail follows his scalp
            scalp = (hx - 0.38 * R, hy - 0.86 * R)                         # bare scalp beside his curl
            if t0 in PIN and scalp[0] < PIN[t0][0] + 6:                   # he is walking out past the box's edge: the line's last frames go without
                GATE.setdefault(t0, []).append((round(t, 2), [], [])); return img
            if t0 in PIN:
                top = hy - 0.92 * R + 3                                   # his skin at that x, just under the outline
                scalp = (scalp[0], max(top, min(PIN[t0][3] + 15, hy - 0.3 * R)))   # the tip stays 15 px under the box while his bob moves the head
                rows, size, font, _bw, _bh = speech._metrics(Ctx(c, 0), text, False, PIN[t0][2] - PIN[t0][0] - 28 + 2)
                speech._paint(Ctx(c, 0), PIN[t0], scalp, rows, size, font); box, tip = PIN[t0], scalp
                PAINTS.append((text, box, tip))                           # the 1080 master replays this paint at 2x
            else:
                # the box over the path his head takes during the line (measured on the first drawing, centred on it, widest row)
                rows, size, font, bw, bh = speech._metrics(Ctx(c, 0), text, False, speech.MAX_W[0])
                x0 = min(max(hx - bw / 2, speech.SAFE[0] + 4), speech.SAFE[2] - bw - 4)
                y1 = scalp[1] - speech.GAP + 3; box = (x0, y1 - bh, x0 + bw, y1)   # the tip may sink into his scalp when his bob lifts the head
                PIN[t0] = box; return _film540(img, k, t)                 # drawn by the held-box path, like every later drawing
            s5.flush()
            GATE.setdefault(t0, []).append((round(t, 2), [round(v) for v in box], speech_gate.check(s5, box, tip, [(hx, hy, R)] + others, aim=tip, before=before, avoid=avoid)))
            return cv2.cvtColor(np.ndarray((960, 540, 4), np.uint8, s5.get_data()).copy(), cv2.COLOR_BGRA2BGR)
        box, tip = speech.draw(Ctx(c, 0), text, (hx, hy, R), mouth=(mx, my), others=others, avoid=avoid + [speech_gate.RAIL], pin=PIN.get(t0), **kw)
        if box is None:
            GATE.setdefault(t0, []).append((round(t, 2), "NO PLACE")); return img
        if t0 not in PIN and place == 'track_below': box = (box[0], box[1] + 3, box[2], box[3] + 3)   # room for his walk's bob
        if t0 not in PIN and place == 'track_below':
            PIN[t0] = box; return _film540(img, k, t)
        PIN.setdefault(t0, box); s5.flush()
        GATE.setdefault(t0, []).append((round(t, 2), [round(v) for v in box], speech_gate.check(s5, box, tip, [(hx, hy, R)] + others, aim=tip if kw else None, before=before, avoid=avoid)))
        return cv2.cvtColor(np.ndarray((960, 540, 4), np.uint8, s5.get_data()).copy(), cv2.COLOR_BGRA2BGR)
    return img


# ---- gate B0 (2 Jan, his word "visi burbulai turi buti"): every spoken line has a bubble, or his dated word that it goes without.
NO_BUBBLE = {}          # start: "his decision, date" (empty: every line has a bubble)
def coverage(lines):
    """lines: the film's spoken lines [(start, who, text)]. Returns the lines with neither a bubble nor his word; the render stops on any."""
    miss = [(t0, who, text) for t0, who, text in lines if t0 not in FILM and t0 not in NO_BUBBLE]
    wrong = [(t0, text, FILM[t0][1]) for t0, who, text in lines if t0 in FILM and FILM[t0][1] != text]
    return miss, wrong
