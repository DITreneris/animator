"""DADDY'S HOME loop 2 in the office: the spoken lines (plan step 5). Loop 1's drawer (dh_loop1_say: side, overhead, below; the face measured on this
frame's pixels; the box held where the line's first drawing put it) with loop 2's lines, faces and places. Someone off the frame gets a `card`.
  install(); then dh_loop2.frame draws them     insert(surface, sid, tt, n, hi) for 3.3 and 10.1     python3 dh_loop2_say.py OUT -> each line's first drawing and the gate"""
import json
import os
import sys

import cairo
import numpy as np

import dh_loop1_say as S
import dh_loop2 as Q
import dh_cast as dc
import sofia_v4 as sf
import speech
import speech_gate
from kit import Ctx

A2, A3, s6, s7, s8 = Q.A2, Q.A3, Q.A6.sc, Q.A7.sc, Q.A8.sc
one = S.one
two = lambda sc, key, a, b, cut: lambda tt: (a if tt - sc.AT[key] < cut else b) if sc.speaking(key, tt) else None
DONNIE = 1.32                                                # seconds into the take: the name after its comma
LINES = {"2.2": ("don", two(A2.V7, "2.2", "I didn't", "steal anything!", 0.42)), "2.3a": ("don", one(A2.V7, "2.3", "The money...")), "2.3b": ("don", one(A2.V7, "2.3", "...was invested.")),
         "2.4": ("pam", one(A2.V7, "2.4", "Into what?")), "1.2": ("don", two(A2.V7, "1.2", "Brace yourselves.", "Dad is coming.", 0.95)), "1.3": ("sofia", one(A2.V7, "1.3", "Is he coming alone?")),
         "3.1": ("don", one(A3.V7, "3.1", "Make it green.")), "3.2": ("robot", one(A3.V7, "3.2", "Human approval required.")), "3.4": ("pam", one(A3.V7, "3.4", "It's still one.")),
         "3.5": ("don", one(A3.V7, "3.5", "Green is all he sees.")), "4.1": ("mom", two(A3.V7, "4.1", "He once fired a man...", "...for sitting in that chair.", A3.T0["4.1'"] - A3.V7.AT["4.1"])), "4.3": ("mom", one(A3.V7, "4.3", "Different chair.")), "8.2'": ("don", one(s6, "8.2", "Mom! I'm...")), "8.2''": ("don", one(s6, "8.2", "...the CEO!")),
         "8.3": ("mom", two(s6, "8.3", "Then stand like one,", "Donnie.", DONNIE)), "9.3": ("robot", two(s7, "9.3", "Visitor detected.", "Human approval required.", 1.05)), "9.4'": ("father", one(s7, "9.4", "Approved.")),
         "9.5": ("robot", one(s7, "9.5", "Welcome...")), "9.5'": ("robot", one(s7, "9.5", "...majority shareholder.")), "10.2": ("father", one(s8, "10.2", "You said it finds anything.")),
         "10.4a": ("father", one(s8, "10.4a", "Good.")), "10.4a'": ("father", one(s8, "10.4a", "Find. My money."))}
CARD = {"3.3": (one(A3.V7, "3.3", "Approved."), "DON", 170), "10.1": (one(s8, "10.1", "I prefer green in cash."), "FATHER", 170)}
PLACE = {"2.2": ["right"], "2.3a": ["below", "left"], "2.3b": ["below"], "2.4": ["below"], "1.2": ["below", "right"], "1.3": ["left", "below"], "3.1": ["over"], "3.4": ["below"], "3.5": ["right", "below"],
         "4.1": ["below"], "4.3": ["left", "below"], "8.2'": ["below"], "8.2''": ["right", "below"], "8.3": ["below"], "9.4'": ["below"],
         "10.2": ["left", "below"], "10.4a": ["left", "below"], "10.4a'": ["left", "below"]}
EXTRA = {"8.3": [(200, 180, 420, 560)]}                     # the zip and Don's chest: the action stays in sight


def install():
    S._spy(dc, "father", "father"); S.LINES.update(LINES); S.PLACE.update({q: PLACE.get(q, ["left", "right", "below"]) for q in LINES})
    S.R["father"] = 54 * Q.ds.FS; S.MOUTH.update(mom=36, sofia=33, father=28); S.SC.update(mom=Q.ds.MS, sofia=Q.ds.SS, father=Q.ds.FS)
    S.SKIN.update(mom=(240, 194, 163), sofia=tuple(v * 255 for v in sf.SKIN), father=tuple(v * 255 for v in dc.SKIN_F)); Q.BUB[0] = draw


TABLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "daddys-home", "loop2_bubbles.json")
# he falls or leans through these: the box stands where every drawing of the line can reach it. (place, anchor x, top, widest row): left = its right edge, below = its middle
HAND = {("9.4'", "Approved."): ("below", 101, 252, 300), ("2.2", "I didn't"): ("right", 341, 180, 300), ("2.2", "steal anything!"): ("right", 353, 181, 130), ("2.3b", "...was invested."): ("below", 325, 340, 300), ("3.2", "Human approval required."): ("over", 366, 566, 300)}
OFF = {("2.2", "I didn't"): [40.0, 33.0], ("2.2", "steal anything!"): [40.0, 33.0],
       ("3.2", "Human approval required."): [0.0, -51.5]}      # from its antenna: at its side the words lay under the app's caption
RISE = {("10.2", "You said it finds anything."): -10, ("10.4a", "Good."): -13, ("10.4a'", "Find. My money."): -6, ("3.4", "It's still one."): -3, ("4.3", "Different chair."): -6,
        ("9.5'", "...majority shareholder."): 19}            # it hops under it: the box a little higher
FACE = ('3.4', '3.5', '4.3', '10.2', '10.4a', "10.4a'")
_FIX = {}
LOG = []
FINDING = [False]
GROW = [1.0]                                                 # the camera moves in under a line (4.1, dh_cut2): the chin is farther from the head's middle


def heads(sid, hi):
    if sid == "3.1":                                         # from behind: his bare scalp at the frame's foot
        S.HEADS["don"] = ((112 * hi, 655 * hi), 2.1 * hi)
    if sid == "3.2":
        S.HEADS.pop("don", None)


def draw(k, sid, tt, n, name, hi):
    """the box stands still while its line is up; only the tail follows the face (rules-bubbles). Where: TABLE, made by `fix`"""
    if sid not in LINES or LINES[sid][1](tt) is None:
        return None
    heads(sid, hi); S.O_NAME[0] = name; who, fn = LINES[sid]; text = fn(tt)
    if FINDING[0]:
        return S.draw(k, sid, tt, n, None, EXTRA.get(sid, ()))
    if not _FIX:
        _FIX.update(json.load(open(TABLE)))
    q = dict(_FIX["%s|%s" % (sid, text)]); q["off"] = [v * GROW[0] for v in q["off"]]; box = q["box"]; (px, py), _z = S.HEADS[who]; tip = (px / hi + q["off"][0], py / hi + q["off"][1])
    b = Q.AC.AT.get(who)
    if b is not None and FINDING[0] is False:                # the head is tilted: the tip goes with the chin
        u = b.to(np.float64(b.nx + q["off"][0] * hi), np.float64(b.y - b.h + q["off"][1] * hi)); tip = (float(u[0]) / hi, float(u[1]) / hi)
    mono = who == "robot"
    surf = k.c.get_target(); before = speech_gate.snapshot(surf) if hi == 1 else None; k.c.save(); k.c.identity_matrix(); k.c.scale(hi, hi)
    try:
        t = text.upper() if mono else text; rows, size, font, _w, _h = speech._metrics(k, t, mono, q["row"]); speech._paint(k, box, tip, rows, size, font, mono)
        gap = max(box[0] - tip[0], tip[0] - box[2], box[1] - tip[1], tip[1] - box[3])       # the tail's length on the side it leaves the box; 4.1: the box stands while the camera comes in
        bad = [] if (3 if sid == "4.1" else 5) <= gap <= (40 if sid == "4.1" else 34) else ["tail %d" % gap]
        r = speech_gate.SAFE
        if box[0] < r[0] - 1 or box[1] < r[1] or box[2] > r[2] + 1 or box[3] > 720 or box[3] > r[3]:
            bad.append("box out of the safe area %s" % [round(v) for v in box])
        if sid in FACE:                                     # the bodies act (dh_act2): the box off the face in every drawing. skin inside the box, on the picture without it
            px = np.asarray(before)[int(box[1]):int(box[3]), int(box[0]):int(box[2]), :3].astype(int) if before is not None else np.zeros((1, 1, 3), int); skin = np.array(S.SKIN[who])[::-1]; q = int((np.abs(px - skin).max(2) < 14).sum())
            if q > 110:
                bad.append("face under the box %d px" % q)
            LOG.append((sid, text, n, round(gap), q))
        S.CHECKS.append((sid, n, text, bad)); return box, tip, bad
    finally:
        k.c.restore()


def fix():
    """one place for each line: every drawing asked, the commonest box taken, the tail's tip held to the head by the median"""
    import kit
    FINDING[0] = True; log = {}; d0 = S.draw

    def spy(k, sid, tt, n, cam, extra=()):
        r = d0(k, sid, tt, n, cam, extra); who, fn = LINES[sid]; (px, py), _ = S.HEADS[who]; hi = k.c.get_target().get_width() / 540.0
        if r:
            log.setdefault((sid, fn(tt)), []).append((r[0], (r[1][0] - px / hi, r[1][1] - py / hi)))
        return r
    S.draw = spy
    for sid in LINES:
        if sid != "4.1":                                     # its camera moves: dh_cut2.boxes
            for i in spoken(sid):
                Q.frame(sid, i, 1)
    S.draw = d0; FINDING[0] = False; out = {}; k = Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)), 0); speech.series_look()
    for (sid, text), v in log.items():
        mono = LINES[sid][0] == "robot"; size = lambda b: (round(b[2] - b[0]), round(b[3] - b[1]))
        top = max(set(size(b) for b, _ in v), key=[size(b) for b, _ in v].count); w = [(b, o) for b, o in v if size(b) == top]; box = [float(np.median([b[j] for b, _ in w])) for j in range(4)]; off = [float(np.median([o[j] for _, o in w])) for j in (0, 1)]
        place = PIN_PLACE(sid, text); row = box[2] - box[0] - 26
        if (sid, text) in HAND:
            place, ax, y0, mw = HAND[(sid, text)]; rows, sz, font, bw, bh = speech._metrics(k, text.upper() if mono else text, mono, mw); off = OFF.get((sid, text), off); x0 = ax - bw if place == "left" else ax - bw / 2; box = [x0, y0, x0 + bw, y0 + bh]; row = mw
        up = RISE.get((sid, text), 0); box[1] -= up; box[3] -= up
        out["%s|%s" % (sid, text)] = dict(box=[round(q, 1) for q in box], off=[round(q, 1) for q in off], row=round(row, 1), place=place, moved=len(set(tuple(round(q) for q in b) for b, _ in v)))
    out.update({q: v for q, v in json.load(open(TABLE)).items() if q.startswith("4.1|")}); json.dump(out, open(TABLE, "w"), indent=1); return out


def PIN_PLACE(sid, text):
    return S.PIN[(sid, text)][1]


def insert(s, sid, tt, n, hi):
    """`card`: the speaker is off the frame: no tail, his name, on empty ground"""
    fn, name, y = CARD[sid]; text = fn(tt)
    if text is None:
        return s
    c = cairo.Context(s); c.scale(hi, hi); k = Ctx(c, 0); speech.series_look(); speech.draw(k, text, None, name=name); return s


def spoken(sid):
    """the drawings of the shot in which its words are up"""
    t0 = round(Q.T0(sid) * 12) / 12; return [i for i in range(60) if LINES[sid][1](t0 + i / 12.0) is not None and t0 + i / 12.0 < END(sid) - 1e-6]


def END(sid):
    m = Q.mod(sid); T = m.T0 if hasattr(m, "T0") else m.sc.T0; v = [q for q in T.values() if q > T[sid] + 1e-6]; return min(v) if v else T[sid] + 1.5


if __name__ == "__main__":
    import cv2
    import dh_insert2 as N
    if sys.argv[1] == "fix":
        install(); [print(q, v) for q, v in fix().items()]; raise SystemExit
    out = sys.argv[1]; only = sys.argv[2:]; install(); os.makedirs(out, exist_ok=True); T = []
    for sid in only or LINES:
        idx = spoken(sid); seen = {}
        for i in idx:
            seen.setdefault(LINES[sid][1](round(Q.T0(sid) * 12) / 12 + i / 12.0), i)
        for text, i in seen.items():
            p = Q.O2.arr(Q.frame(sid, i, 2)[0]); T.append((sid, i, p))
        if "all" in os.environ.get("GATE", ""):
            for i in idx:
                Q.frame(sid, i, 1)
    if not only:
        for sid in CARD:
            i = next(i for i in range(12) if CARD[sid][0](Q.T0(sid) + (i + 2) / 12.0)) + 2; T.append((sid, i, Q.O2.arr(insert(N.frame(sid, i, 2), sid, Q.T0(sid) + i / 12.0, 0, 2))))
    H = []
    for sid, i, p in T:
        q = cv2.resize(p, (300, 533), interpolation=cv2.INTER_AREA); cv2.rectangle(q, (0, 507), (80, 533), (255, 255, 255), -1); cv2.putText(q, "%s %d" % (sid, i), (3, 527), 0, 0.5, (0, 0, 0), 1); H.append(q)
    while len(H) % 7:
        H.append(np.full((533, 300, 3), 240, np.uint8))
    cv2.imwrite(out + "/say.png", np.vstack([np.hstack(H[r:r + 7]) for r in range(0, len(H), 7)])); bad = [(a, b, c, d) for a, b, c, d in S.CHECKS if d]
    print(len(S.CHECKS), "checked,", len(bad), "with a fault"); done = set()
    for a, b, c, d in bad:
        if (a, c) not in done:
            done.add((a, c)); print("  ", a, c, d)
