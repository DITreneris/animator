"""THE ONBOARDING: everyone stays as much in the frame as the approved film had them (7 Dec, after v21's upright kneel
moved Pam half out of 8.5 and 9.1 and no gate saw it).

For every drawing, each person's drawn extent is recorded: every kit cut, ellipse and rect drawn while that person's
rig is drawing, in device pixels. Its share inside the frame is compared with the same shot and drawing of the
reference film (the pinned v19 by default). A person who shows less than the reference by more than LOSS of their
width or height is a fault.

  python3 qa_ob_frame.py            the live film against v19; exit 1 on any fault
  python3 qa_ob_frame.py --plant    v19 against itself with Pam moved 120 px right in 9.1: must fail
"""
import importlib
import os
import sys

LOSS = 0.04
W, H = 540, 960
PEOPLE = {"client": ("client",), "don": ("don",), "pam": ("pam", "pam_floor"), "sofia": ("sofia",)}


def recorder(A):
    import kit
    box = {}
    cur = [None]

    def note(k, pts):
        if cur[0] is None:
            return
        c = k.c
        for x, y in pts:
            dx, dy = c.user_to_device(x, y)
            b = box.setdefault(cur[0], [1e9, 1e9, -1e9, -1e9])
            b[0], b[1], b[2], b[3] = min(b[0], dx), min(b[1], dy), max(b[2], dx), max(b[3], dy)

    o_cut, o_ell, o_rect = kit.cut, kit.ellipse, kit.rect

    def cut(k, pts, *a, **kw):
        note(k, pts)
        return o_cut(k, pts, *a, **kw)

    def ellipse(k, x, y, rx, ry, *a, **kw):
        note(k, [(x - rx, y - ry), (x + rx, y + ry)])
        return o_ell(k, x, y, rx, ry, *a, **kw)

    def rect(k, x, y, w, h, *a, **kw):
        note(k, [(x, y), (x + w, y + h)])
        return o_rect(k, x, y, w, h, *a, **kw)
    for m in list(sys.modules.values()):
        for name, f, o in (("cut", cut, o_cut), ("ellipse", ellipse, o_ell), ("rect", rect, o_rect)):
            if getattr(m, name, None) is o:
                setattr(m, name, f)
    for who, names in PEOPLE.items():
        for n in names:
            f = getattr(A, n, None)
            if f is None:
                continue

            def g(*a, _f=f, _who=who, **kw):
                outer = cur[0] is None
                if outer:
                    cur[0] = _who
                try:
                    return _f(*a, **kw)
                finally:
                    if outer:
                        cur[0] = None
            setattr(A, n, g)
    return box


def shares(A, every=1, move=None):
    box = recorder(A)
    out = {}
    for s in A.T["shots"]:
        for n in range(s["n0"], s["n0"] + s["nd"], every):
            box.clear()
            A.still(n / 12.0 + 1e-4, W)
            for who, (x0, y0, x1, y1) in box.items():
                if move and move[0] == s["shot"] and move[1] == who:
                    x0, x1 = x0 + move[2], x1 + move[2]
                w, h = max(1.0, x1 - x0), max(1.0, y1 - y0)
                fx = (min(x1, W) - max(x0, 0)) / w
                fy = (min(y1, H) - max(y0, 0)) / h
                out[(s["shot"], n, who)] = (max(0.0, fx), max(0.0, fy))
    return out


def compare(new, ref):
    faults = []
    for key, (fx, fy) in sorted(new.items()):
        if key not in ref:
            continue
        rx, ry = ref[key]
        if fx < rx - LOSS or fy < ry - LOSS:
            faults.append((key, (round(fx, 2), round(fy, 2)), (round(rx, 2), round(ry, 2))))
    return faults


def _run(mod, move=None, every=1):
    import subprocess, json
    code = ("import sys, json; sys.path.insert(0, %r); import qa_ob_frame as Q, importlib; A = importlib.import_module(%r); "
            "r = Q.shares(A, %d, %r); print(json.dumps([[list(k), list(v)] for k, v in r.items()]))") % (
        os.path.dirname(os.path.abspath(__file__)), mod, every, move)
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]
    return {tuple(k): tuple(v) for k, v in json.loads(out)}


if __name__ == "__main__":
    ref = _run("ob_anim_v19")                                  # each film in its own process (one copy of each module)
    if "--plant" in sys.argv:
        f = compare(_run("ob_anim_v19", ("9.1", "pam", 120)), ref)
        print("plant: %d faults" % len(f))
        sys.exit(1 if f else 0)
    f = compare(_run("ob_anim"), ref)
    for (shot, n, who), now, was in f:
        print("%6.2f s  %-5s %-6s in the frame %s (w, h), v19 %s" % (n / 12.0, shot, who, now, was))
    print("in frame: %d faults" % len(f))
    sys.exit(1 if f else 0)
