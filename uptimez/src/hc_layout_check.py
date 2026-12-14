"""Happy Compliance v12, stage 2: the layout check for the set sheet (plan stage 2; the set auditor's findings 13-22).

For every setup it draws each element alone (each person's rig, the tree, the door bauble, the bunting, the logo, the
DON · CEO plate), reads its pixels, and fails:
  EDGE   an element the setup must hold is cut by the frame (18 px margin left and right, the top bar at y 96);
  IN     an element the setup must NOT hold is partly in the frame (whole or out);
  RAIL   a face (the top 30 % of a person) or the tree in the button rail (x > 470, y 380-860);
  LOW    a face below y 720;
  COVER  a face (the top 30 % of a person) overlapping another person in the frame, in front or behind;
  SAME   two people on one floor line (feet within 12 world) overlapping on screen (set_gate rule 2).
Exit 1 on any fault. `--plant` moves Sofía under the rail in S6 and must exit 1.
"""
import sys
import cairo
import numpy as np
import kit
import hc_room as HR
import hc_stage2 as S
import bp_set as bs

M = 18


def alpha(setup, fn):
    name, size, (cx, cy), *_ = setup
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.save(); HR.view(c, cx, cy, S.ZOOM[size]); fn(k); c.restore(); s.flush()
    return np.frombuffer(s.get_data(), np.uint8).reshape(960, 540, 4)[:, :, 3] > 40


def person(mark):
    who = mark.split("_")[0]
    x, f = S.MARKS[mark]
    return lambda k: S.RIG[who](k, x, f, S.height(who, f) / S.H1[who])


def elements():
    els = {m: person(m) for m in S.MARKS}
    els["TREE"] = lambda k: HR.tree2(k)
    els["BAUBLE"] = lambda k: HR.door_bauble2(k)
    els["BUNTING"] = lambda k: HR.bunting2(k)
    els["LOGO"] = lambda k: bs._logo(k)
    return els


def check(verbose=True):
    S._measure()
    els = elements()
    faults = []
    for st in S.SETUPS:
        name = st[0]
        holds = set(st[4]) | set(S.PROPS_IN.get(name, ()))
        masks = {e: alpha(st, fn) for e, fn in els.items()}
        for e, a in masks.items():
            if not a.any():
                if e in holds:
                    faults.append(f"{name} EDGE {e}: not in the frame at all")
                continue
            ys, xs = np.where(a)
            whole = xs.min() >= M and xs.max() <= 539 - M and ys.min() >= 96
            if e == "TREE" and name in S.TREE_DRESSING:
                continue
            if e in holds and not whole:
                faults.append(f"{name} EDGE {e}: x {xs.min()}-{xs.max()}, top y {ys.min()}")
            if e not in holds:
                if e in S.PRESENT.get(name, ()) or e in ("TREE", "LOGO", "BUNTING", "BAUBLE"):
                    faults.append(f"{name} IN {e}: partly in frame, x {xs.min()}-{xs.max()}")
            if e in holds and e.split("_")[0] in ("PAM", "SOFIA", "DON", "ROBOT"):
                top, bot = ys.min(), ys.max()
                head = a.copy(); head[int(top + 0.30 * (bot - top)):] = False
                hy, hx = np.where(head)
                if (head[380:861, 471:]).any():
                    faults.append(f"{name} RAIL {e}: face pixels in the rail ({int(head[380:861, 471:].sum())})")
                if hy.max() > 720:
                    faults.append(f"{name} LOW {e}: face down to y {hy.max()}")
            if e == "TREE" and e in holds and (a[380:861, 471:]).any():
                faults.append(f"{name} RAIL TREE: {int(a[380:861, 471:].sum())} px")
        for p_ in st[4]:                                        # COVER: a face under another person
            a = masks[p_]; ys, xs = np.where(a)
            if not len(ys):
                continue
            head = a.copy(); head[int(ys.min() + 0.30 * (ys.max() - ys.min())):] = False
            for q in st[4]:
                if q != p_:
                    o = int((head & masks[q]).sum())
                    if o > 0:
                        faults.append(f"{name} COVER {p_}'s face and {q}: {o} px")
        people = [m for m in st[4]]
        for i in range(len(people)):
            for j in range(i + 1, len(people)):
                fa, fb = S.MARKS[people[i]][1], S.MARKS[people[j]][1]
                o = int((masks[people[i]] & masks[people[j]]).sum())
                if abs(fa - fb) < 12 and o > 0:
                    faults.append(f"{name} SAME {people[i]}/{people[j]}: {o} px on one floor line")
    if verbose:
        print("\n".join(faults) if faults else "layout check: all clear")
    return faults


if __name__ == "__main__":
    if "--plant" in sys.argv:
        S.MARKS["SOFIA"] = (S.MARKS["SOFIA"][0] + 120, S.MARKS["SOFIA"][1])
        f = check(verbose=False)
        print("plant (Sofía moved 120 right):", "caught" if f else "MISSED")
        sys.exit(0 if f else 1)
    sys.exit(1 if check() else 0)
