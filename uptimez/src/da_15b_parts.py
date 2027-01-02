"""The Double Agent 15b in two parts (31 Dec): the cut, the sound and the bubbles over the drawn shots.
SHOTS: (label, first frame of the shot used, frames, sound). Sound: ("v21", first frame) = v21's own track under that shot; or a list of cues
(at, word, gain) and a dict of takes {take: at} for da_split._new_audio."""
import os

PARTS = {
    "15b1": [
        ("01", 0, 189, [(0.0, "casters squeak", .5), (.27, "thwack", .9), (.36, "clatter", .45), (.68, "thud", .5), (1.62, "thud", .16), (1.82, "thud", .16), (2.02, "thud", .16), (2.22, "thud", .16),
                        (2.52, "casters", .16), (4.6, "casters", .35), (5.1, "skid", .3), (5.45, "clack", .9), (5.55, "border beep", .35)], {"b1": 1.50, "b2": 2.62, "b3": 3.72}),
        ("54", 8, 134, [(.30, "swishes", .5), (2.8, "shoe squeaks", .2)], {"d1": .7 - 8 / 30, "d2": 2.55 - 8 / 30}),
        ("61", 0, 42, "v21"),
        ("62", 0, 57, [(.05, "paper slide", .5)], {"s6:6.2": .30}),
        ("63", 0, 18, [(0, "paper", .5)], {}),
        ("64", 0, 67, [(.40, "swishes", .3)], {"b4": .55}),
        ("64i", 0, 18, [(.16, "tag flick", .6), (.3, "thk", .5)], {}),
        ("64m", 0, 14, [(.1, "creak", .35)], {}),
        ("65", 8, 22, "v21"),                                        # (6.6 and 6.6b, the two flashbacks, are out: 31 Dec)
        ("67", 0, 30, [(.13, "tik", .25), (.2, "long peel", .5), (.55, "tag flick", .4), (.8, "thk", .5)], {}),
        ("68", 0, 40, [(.33, "vest snap", .9), (.33, "thk", .8), (.8, "vest snap", .9), (.8, "thk", .8), (1.2, "swishes", .3)], {}), ("68b", 0, 20, [(.0, "paper slide", .4)], {}),
        ("mask", 0, 45, [(.2, "casters squeak", .4), (.62, "tik", .3), (.95, "swishes", .5), (1.35, "tug's squeak", .25)], {}),
    ],
    "15b2": [
        ("72", 33, 51, [(.0, "thwack", .62), (1.35, "quiet steps", .45)], {"s7:7.2": .63}),
        ("73", 2, 141, [(2.40, "paper slide", .5), (2.78, "cup clink", .5), (3.05, "skid", .2)], {"s7:7.3a": .23, "s7:7.3b": 3.23}),
        ("74", 0, 177, [(.53, "casters", .3), (.87, "tik", .7), (1.0, "skid", .25), (1.13, "clack", .9), (1.65, "thud", .9), (1.7, "clatter", .3), (3.55, "thud", .2), (3.8, "thud", .2), (4.05, "thud", .2), (4.3, "thud", .2),
                        (5.2, "casters", .35)], {"run:r3a": 1.75, "c3": 3.30, "c4": 4.45}),
        ("81", 26, 28, [(.0, "squeaks of the tug", .35)], {}),
        ("81h", 9, 81, [], {"pam81": .3}),
        ("star", 0, 24, [(.05, "tik", .4), (.2, "swishes", .55), (.5, "swishes", .5)], {}),
    ],
}
# a shot's drawings by their numbers in the shot as drawn, two frames each (31 Dec): 6.7 without its idle start and second shake; 6.8 straight
# to the two punches, each held long enough to be seen
SRC = {"67": [4, 10, 12, 16, 18, 20, 24, 24, 28, 30, 34, 38, 40, 42, 48], "68": [14, 18, 18, 20, 22, 24, 24, 24, 26, 26, 28, 30, 32, 32, 32, 34, 34, 36, 38, 41]}
SID = {"61": "6.1", "65": "6.5", "66": "6.6", "68": "6.8"}
# shot, from, to (seconds in the shot as drawn), words, robot?, head, tail's tip, box (right, bottom, widest) or a pin with the mouth, the other faces, what moves the tip
LINES = [
    ("01", 1.50, 2.52, "I'm not fine.", 0, (443, 408, 140), (364, 296), dict(over=(368, 273, 200)), [], "don01"),
    ("01", 2.62, 3.62, "File a complaint.", 1, (239, 360, 100), (239, 233), dict(over=(420, 219, 290)), [], None),
    ("01", 3.72, 4.57, "With who?", 0, (220, 379, 130), (168, 268), dict(over=(192, 245, 200)), [], "don01"),
    ("54", .70, 2.45, "Pam is my double agent.", 0, (300, 325, 115), (246, 224), dict(over=(286, 208, 235)), [], None),
    ("54", 2.55, 4.70, "Double means two, sweetheart.", 0, (265, 370, 110), (322, 208), dict(over=(480, 194, 260)), [], "mom54"),
    ("62", .30, 1.40, "I took notes.", 0, (402, 369, 100), (398, 234), dict(over=(505, 220, 230)), [], None),
    ("64", .55, 2.23, "Good. Keep spying on me.", 0, (208, 375, 140), (276, 250), dict(over=(490, 235, 260)), [], "don64"),
    ("72", 1.73, 2.75, "Approved.", 0, (325, 335, 110), (244, 262), dict(over=(256, 247, 220)), [], None),
    ("73", .30, 1.33, "Don't lose it.", 0, (119, 457, 78), (121, 367), dict(over=(236, 352, 230)), [], None),
    ("73", 3.27, 4.75, "Let him play.", 0, (325, 470, 95), None, dict(pin=(14, 400, 200, 480), mouth=(325, 522)), [], None),
    ("74", 1.75, 3.20, "One clip. Four cents.", 1, (312, 380, 100), (340, 272), dict(over=(515, 257, 225)), [], None),
    ("74", 3.30, 4.42, "I will kill you!", 0, (246, 440, 78), None, dict(side=(-80, 46, 135)), [], "don74"),
    ("74", 4.47, 5.18, "Threat logged.", 1, (335, 386, 100), (370, 272), dict(over=(515, 257, 190)), [], "rob74"),
    ("81h", .60, 3.05, "Some take sides. Others take notes.", 0, (159, 335, 90), (163, 246), dict(over=(320, 231, 300)), [], None),
]


def sound(part, D):
    import numpy as np
    import soundfile as sf
    import da_anim_s6 as S6
    import da_anim_s7 as S7
    a21 = np.fromfile(D._v21_audio(), dtype=np.float32).astype(np.float64); sr = 48000; out = []
    src = {s[1]: s[2] for s in D.EPISODES["15b"] if s[0] == "re"}
    for row in PARTS[part]:
        lab, f0, n = row[:3]
        if row[3] == "v21":
            a = src[SID[lab]][1] + f0; out.append(a21[a * sr // 30:(a + n) * sr // 30].copy()); continue
        at = {k: v for k, v in row[4].items() if k[:2] not in ("s6", "s7")}
        m = D._new_audio(n / 30.0, row[3], at)
        for k, v in row[4].items():
            if k[:2] in ("s6", "s7"):
                name = k[3:]; q = (S6 if k[:2] == "s6" else S7).TAKES[name]; letter = q[-2]
                w, _ = sf.read(os.path.join(D.TAKES, "%s_%s.wav" % (name, letter))); w = w if w.ndim == 1 else w.mean(1)
                w = 0.6 * w / (np.abs(w).max() + 1e-9); i = int(v * sr); m[i:i + len(w)] += w[:max(0, len(m) - i)]
        out.append(m)
    f = 240                                                   # 5 ms over each cut: no click
    for m in out:
        m[:f] *= np.linspace(0, 1, f); m[-f:] *= np.linspace(1, 0, f)
    return np.concatenate(out)


def _poses(mv, t, h0):
    """where the acted lean has carried the head (da_acts15b.acts54, page64), frame pixels"""
    import math
    from da_motion import ease, seg
    td = int(t * 15 + 1e-6) / 15.0; e = lambda a, b: ease(seg(td, a, b))
    if mv == "mom54":
        a = -.075 * e(2.5, 2.7) + .125 * e(3.3, 3.5) - .11 * e(4.0, 4.2); up = 3.1 * (5 * e(2.5, 2.7) - 9 * e(3.3, 3.5) + 6 * e(4.0, 4.2)); F = (277, 1092)
    else:
        a = -.05 * e(.4, .55) + .13 * e(1.05, 1.25) - .10 * e(1.7, 1.9); up = -3 * 7 * math.sin(math.pi * seg(td, .4, .67)); F = (215, 1175)
    x, y = h0[0] - F[0], h0[1] - 100 - F[1]; return x * math.cos(a) - y * math.sin(a) - x, x * math.sin(a) + y * math.cos(a) - y + up


def _with(pin, dx, dy, still):
    """the box beside a head that hops along with its chair goes with it, inside the safe area"""
    if still:
        return pin
    dx = max(dx, 20 - pin[0]); return pin[0] + dx, pin[1] + dy, pin[2] + dx, pin[3] + dy


def bubbles(part, frame, T15):
    """draws them on the frames in place; the gate's faults come back"""
    faults, n = [], 0
    import cairo
    import kit
    import speech
    import speech_gate as sg
    for row in PARTS[part]:
        lab, f0, ln = row[:3]
        for (s, a, b, text, mono, head, above, kw, others, mv) in LINES:
            if s != lab:
                continue
            for j in range(max(0, int(round(a * 30)) - f0), min(ln, int(round(b * 30)) - f0)):
                t = (j + f0) / 30.0; dx = dy = 0.0
                if mv == "don01":
                    dx, dy = [1.52 * v for v in T15.head01(t)]
                elif mv in ("mom54", "don64"):
                    dx, dy = _poses(mv, t, h0=head)
                elif mv:
                    d_, r_ = T15.head74(t); dx, dy = [1.9 * v for v in d_] if mv == "don74" else (0.0, 0.0)
                sh = lambda p: p and (p[0] + dx, p[1] + dy) + tuple(p[2:])
                h, ab, mo = sh(head), sh(above), sh(kw.get("mouth")); p = frame(n + j)
                su = cairo.ImageSurface.create_from_png(p); c = cairo.Context(su); k = kit.Ctx(c, 0); before = sg.snapshot(su); tx = text.upper() if mono else text
                speech.ROBOT[0] = bool(mono)
                try:
                    if "side" in kw:                          # beside a head that hops: one wrapping all through, the box goes with the head
                        ox, oy, W = kw["side"]; rows, size, font, bw, bh = speech._metrics(k, tx, bool(mono), W); tip = (h[0] + ox, h[1] + oy)
                        box = (tip[0] - 16 - bw, tip[1] - bh / 2, tip[0] - 16, tip[1] + bh / 2); speech._paint(k, box, tip, rows, size, font, bool(mono))
                    elif "over" in kw:
                        R, B_, W = kw["over"]; R, B_ = (min(520, R + dx), B_ + dy) if mv in ("mom54", "don64") else (R, B_); rows, size, font, bw, bh = speech._metrics(k, tx, bool(mono), W); box, tip = (R - bw, B_ - bh, R, B_), ab
                        speech._paint(k, box, tip, rows, size, font, bool(mono))
                    else:
                        box, tip = speech.draw(k, tx if mono else text, h, mouth=mo, above=None, mono=bool(mono), others=others, avoid=[sg.RAIL], pin=_with(kw["pin"], dx, dy, kw.get("still")))
                finally:
                    speech.ROBOT[0] = False
                su.write_to_png(p)
                for f in sg.check(su, box, tip, list(others) + [h], above=ab, before=before, avoid=[sg.RAIL], fill=speech.TINT if mono else None):
                    faults.append("%s %.2f %s: %s" % (lab, t, text, f))
            print("  %-4s %5.2f  %-36s box %s" % (lab, (n * 1.0) / 30 + max(0, a - f0 / 30.0), text, [round(v) for v in box]))
        n += ln
    return faults
