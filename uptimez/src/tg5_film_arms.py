"""Raises for Everyone v5: the arms and thumbs over the whole film, every engine step (12 fps). hands_lr.check_arms
per frame (the canon's ELBOW / FOLD / TUCK) and tg5_thumbs (no thumb down on a raised or level forearm). The on-body
exceptions are tg_canon.EXCEPT's, matched by inner angle; anything else is listed by panel.
  python3 tg5_film_arms.py"""
import collections
import sys

import cairo

import engine_v
import kit
import tg_anim5 as M
import hands_lr
import tg_canon
import tg5_thumbs as TH


EXEMPT = []          # (arms index from, to, why): figures outside the arm rule, recorded by wrapping their drawers


def _mark(mod, name, why, cond=lambda a, kw: True):
    o = getattr(mod, name)

    def f(*a, **kw):
        i0 = len(hands_lr.ARMS)
        try:
            return o(*a, **kw)
        finally:
            if cond(a, kw):
                EXEMPT.append((i0, len(hands_lr.ARMS), why))
    setattr(mod, name, f)


def main():
    import robot_tg as rt
    import tg_sb as sb
    import don_tg as dt
    import tg_anim as ta
    _mark(ta, "_robot0", "the robot: steel rig, outside M1 (Don, Pam, Sofia)")   # tg_anim draws it through its
    _mark(rt, "robot", "the robot: steel rig, outside M1 (Don, Pam, Sofia)")     # import-time copy
    _mark(dt, "don", "Don collapsed (slump tilts the whole rig; his arms hang limp in its frame)",
          lambda a, kw: (kw.get("slump") or 0) > 0)
    TH.install()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, kit.W, kit.H)
    n = int(round(M.DURATION * 30))
    allowed = {round(tg_canon._inner(p[2 * sd + 1])) for (nm, sd), _w in tg_canon.EXCEPT.items()
               for p in [getattr(__import__("pam_tg" if nm in ("POSE_READ", "POSE_PRIMP", "POSE_PUSH") else "don_tg"), nm)]}
    bad = collections.Counter(); ex = {}
    seen = set()
    for f in range(0, n, 1):
        t = int(f / 30 * 12) / 12.0
        if t in seen:
            continue
        seen.add(t)
        name = next((fn.__name__ for t0, t1, fn in M.PANELS if t0 <= f / 30 < t1), "end")
        hands_lr.reset_log(); hands_lr.frame(cut=True); a0 = len(hands_lr.ARMS)
        EXEMPT.clear()
        TH.PLACE[0] = "%s %.2f" % (name, t)
        engine_v.render(M, f, s)
        keep = [a for i, a in enumerate(hands_lr.ARMS) if i >= a0 and not any(e0 <= i < e1 for e0, e1, _w in EXEMPT)]
        for fr, what in hands_lr.check_arms(keep):
            import re
            m = re.match(r"FOLD: elbow inner angle (\d+)", what)
            if m and int(m.group(1)) in allowed:
                continue
            bad[(name, what.split(" (")[0])] += 1; ex.setdefault((name, what.split(" (")[0]), t)
    th = TH.faults()
    print("steps:", len(seen), " arm faults:", sum(bad.values()), " thumb faults:", len(th))
    for k_, v in bad.items():
        print("  ARM %-8s %-50s x%d  first %.2f" % (k_[0], k_[1], v, ex[k_]))
    for p in sorted({f[0].split()[0] for f in th}):
        fs = [f for f in th if f[0].startswith(p + " ")]
        print("  THUMB %-8s x%d  e.g. %s" % (p, len(fs), fs[0]))
    return 1 if bad or th else 0


if __name__ == "__main__":
    sys.exit(main())
