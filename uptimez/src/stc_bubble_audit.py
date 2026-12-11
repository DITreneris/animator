"""Saved to Cloud: every bubble through speech_gate on its own pixels, every frame (DLX's audit on stc_loop).
Usage: python3 stc_bubble_audit.py"""
import cairo
import kit
import speech
import speech_gate as G
import stc_loop as L

rec, cur, state = {}, {}, {}
paint0 = speech._paint


def paint(k, box, tip, rows, size, font, mono=False):
    cur.update(box=box, tip=tip)
    return paint0(k, box, tip, rows, size, font, mono)


speech._paint = paint
say0 = L.say


def say(k, words, head=None, others=(), name=None, above=None, avoid=(), key=None):
    surf = state["surf"]; surf.flush()
    before = G.snapshot(surf)
    out = say0(k, words, head, others, name, above, avoid, key)
    surf.flush()
    faces = ([head] if head else []) + list(others)
    faults = G.check(surf, cur["box"], cur["tip"], faces, before=before, avoid=list(avoid) + [G.RAIL], above=above)
    rec.setdefault(key or words, []).append((state["f"], faults))
    return out


L.say = say
for f in range(L.N):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960); state.update(surf=s, f=f)
    L.frame(kit.Ctx(cairo.Context(s), 0), f)
bad = 0
for words, rows in rec.items():
    fl = [(f, x) for f, x in rows if x]
    bad += len(fl)
    print("%-24s frames %d-%d  %d drawings, faults %d %s" % (words, rows[0][0], rows[-1][0], len(rows), len(fl), fl[:1]))
raise SystemExit(1 if bad else 0)
