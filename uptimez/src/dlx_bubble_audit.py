import sys, cairo, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import kit, hands_lr, canon_hands
canon_hands.setup(edition="2026-12-10")
import speech, speech_gate as G
import dlx_loop as L
rec = {}
cur = {}
paint0 = speech._paint
def paint(k, box, tip, rows, size, font, mono=False):
    cur.update(box=box, tip=tip, rows=len(rows), size=size)
    return paint0(k, box, tip, rows, size, font, mono)
speech._paint = paint
say0 = L.say
state = {}
def say(k, words, who_head, others=(), name=None, aim=None, above=None, avoid=()):
    surf = state["surf"]; surf.flush()
    before = G.snapshot(surf)
    say0(k, words, who_head, others, name, aim, above, avoid)
    surf.flush()
    faces = ([who_head] if who_head else []) + list(others)
    faults = G.check(surf, cur["box"], cur["tip"], faces, before=before, avoid=list(avoid) + [G.RAIL], aim=aim, above=above)
    rec.setdefault(words, []).append((state["f"], cur["box"], cur["tip"], cur["rows"], cur["size"], faults, who_head))
L.say = say
for f in range(L.N):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); state.update(surf=s, f=f)
    L.frame(kit.Ctx(cairo.Context(s), 0), f)
    if f in (10, 234, 280, 334, 365): s.write_to_png('bub_%d.png' % f)
import sound_dlx as SD, numpy as np
voice = {t: (round(t0 * 30), None) for _, t, t0, _ in SD.LINES}
for words, rows in rec.items():
    fs = [r[0] for r in rows]; boxes = [r[1] for r in rows]
    move = max(max(abs(b[i] - boxes[0][i]) for i in range(4)) for b in boxes)
    sizes = sorted(set(r[4] for r in rows)); nrows = sorted(set(r[3] for r in rows))
    fl = collections.Counter(m for r in rows for m in r[5])
    b = boxes[0]
    print("%-20s frames %d-%d  size %s rows %s  box0 (%d,%d,%d,%d)  box moves %.1f px  gate faults: %s" % (words, fs[0], fs[-1], sizes, nrows, *b, move, dict(fl) or "none"))
