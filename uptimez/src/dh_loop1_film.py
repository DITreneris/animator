"""DADDY'S HOME loop 1 in the office: every drawing of the cut, in order (plan steps 5-6). The film's own timing (dh_two_loops_film
LOOP1 and its trims); the booth and the other inserts are the film's, with Father's bubble and his painted hands.
  python3 dh_loop1_film.py OUT PART PARTS [HI]    -> OUT/<n>.png and OUT/list_<part>.json (n, scene, shot, faults)"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import dh_loop1 as L
import dh_two_loops_film as F2
import cairo
import kit
import dh_anim_v8 as E
from kit import Ctx

MODS = {1: L.A1, 4: L.A4, 5: L.A5, 6: L.A6, 8: L.A8}
SKIP = {(6, "8.2'''"): 0}


def cut():
    """[(scene, shot, drawing in the scene, drawing in the shot)] for the 12-a-second drawings the 30 fps cut uses, and the frame list"""
    out, frames = [], []
    for seg in F2.LOOP1:
        if len(seg) == 2:
            base = len(out); out += [("sit", "SIT", i, i) for i in range(seg[1])]
            frames += [base + min(seg[1] - 1, int(j * 12 / 30.0 + 1e-6)) for j in range(int(round(seg[1] * 30 / 12.0)))]; continue
        n, a, b = seg; T0 = MODS[n].T0 if hasattr(MODS[n], "T0") else MODS[n].sc.T0; total = L.M._setup(n)[1] if TOTAL.get(n) is None else TOTAL[n]; TOTAL[n] = total
        sids = [max((v, k) for k, v in T0.items() if v <= i / 12.0 + 1e-6)[1] for i in range(int(round(total * 12)))]
        i0, i1 = sids.index(a), len(sids) - sids[::-1].index(b); base = len(out) - i0; out += [(n, sids[i], i, i - sids.index(sids[i])) for i in range(i0, i1)]
        frames += [base + int(j * 12 / 30.0 + 1e-6) for j in range(-(-i0 * 30 // 12), -(-i1 * 30 // 12)) if not any(p <= j < q for p, q in F2.CUTS.get(n, ()))]
    return out, frames


TOTAL = {}


def insert(n, sid, i, hi):
    """a shot out of the room: the film's own drawing"""
    E.NOBUB[0] = True; L.GH.SHOT[0] = sid; L.MF.FACE[0] = L.MF.SHOTS.get(sid); L.MH.use(sid); tt = i / 12.0
    r = getattr(MODS[n], "frame8", getattr(MODS[n], "frame", None))(tt, i, hi); s = r[0] if isinstance(r, tuple) else r
    if n == 1:
        c = cairo.Context(s); c.scale(hi, hi); L.SAY.father(Ctx(c, 0), sid, tt)
    return s


if __name__ == "__main__":
    out, part, parts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); hi = int(sys.argv[4]) if len(sys.argv) > 4 else 1; os.makedirs(out, exist_ok=True)
    D, frames = cut(); log = []
    if part == 0:
        json.dump(dict(drawings=D, frames=frames), open(out + "/cut.json", "w"))
    cuts = [0] + [k for k in range(1, len(D)) if D[k][:2] != D[k - 1][:2]] + [len(D)]; shots = list(zip(cuts, cuts[1:]))
    for j, (a, b) in enumerate(shots):                      # whole shots, in order: a line's box and a hand's gesture carry over inside one
        if j % parts != part:
            continue
        for k in range(a, b):
            n, sid, i, q = D[k]; m = len(L.SAY.CHECKS)
            s = L.frame(sid, q, hi)[0] if sid in L.SETUP else insert(n, sid, i, hi)
            s.write_to_png("%s/%04d.png" % (out, k)); log.append((k, n, sid, [c[3] for c in L.SAY.CHECKS[m:]]))
        print(part, D[a][:2], b - a, [c for c in log[-(b - a):] if c[3] and c[3][0]][:2], flush=True)
    json.dump(log, open("%s/list_%d.json" % (out, part), "w"))
