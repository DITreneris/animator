"""E16 native 1080 master (21 Dec, Tomas "proceed"): each act drawn again with rv_scale.S = 2, into its own folder,
never over the 540 frames. The drift sign is still chosen at 540 (the gates' build), so both builds move the same.
python3 rv_master.py ACT [scale] [out]"""
import contextlib, importlib, os, sys
import rv_scale

DIRS = {1: "/tmp/rv_act1", 2: "/tmp/rv_act2", 3: "/tmp/rv_act3", 4: "/tmp/rv_act4", 5: "/tmp/rv_act5",
        6: "/tmp/rv_act6_v7", 7: "/tmp/rv_act7_v3"}


@contextlib.contextmanager
def at_540():
    keep = rv_scale.S[0]; rv_scale.S[0] = 1
    try:
        yield
    finally:
        rv_scale.S[0] = keep


def run(act, scale=2, out=None):
    out = out or "/tmp/rv_m%d_act%d" % (scale, act)
    assert os.path.abspath(out) not in DIRS.values()
    M = importlib.import_module("rv_film4_act%d" % act)
    import rv_film4_act1 as F
    keep_choose = F.L.choose_sign

    def choose(sid, fn):
        return keep_choose(sid, lambda: _at540(fn))
    F.L.choose_sign = choose
    for mod in {M, F}:
        if hasattr(mod, "frames"):
            orig = mod.frames
            mod.frames = (lambda o: (lambda _d: o(out)))(orig)
    rv_scale.S[0] = scale
    M.main("none")
    return out


def _at540(fn):
    with at_540():
        return fn()


if __name__ == "__main__":
    a = int(sys.argv[1]); sc = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    print(run(a, sc, sys.argv[3] if len(sys.argv) > 3 else None))
