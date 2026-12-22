"""v11 stills (21 Dec): one film frame of an act, drawn as the act's own frames() draws it.
python3 rv_v11_still.py ACT SID T OUT [python setup code]"""
import importlib, sys
import rv_film4_act1 as F
import rv_film4_life as L


def setup(act):
    M = importlib.import_module("rv_film4_act%d" % act)
    calls = {}
    keep = F.frames
    F.frames = lambda out: calls.setdefault("go", True) and (0, [], [])
    k7 = getattr(M, "frames", None)
    if act == 7:
        M.frames = F.frames
    try:
        M.main("none")
    finally:
        F.frames = keep
        if act == 7:
            M.frames = k7
    return M


def frame(act, sid, t):
    M = setup(act)
    sh = [x for x in F.SHOTS if x[0] == sid]
    sid, dur, lines = sh[0]
    t0 = 0.0
    for s_, d_, l_ in F.SHOTS:
        if s_ == sid:
            break
        t0 += d_
    rend = F.render
    L.choose_sign(sid, lambda: rend(sid, dur, dur, lines, t0 + dur)[1])
    return rend(sid, t, dur, lines, t0 + t)


if __name__ == "__main__":
    a, sid, t, out = int(sys.argv[1]), sys.argv[2], float(sys.argv[3]), sys.argv[4]
    if len(sys.argv) > 5:
        exec(sys.argv[5])
    im, f = frame(a, sid, t)
    im.save(out); print(out, f)
