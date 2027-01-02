"""Anatomy gate: elbows bend outward, hands are fists or palms, never blobs.
Exits 1 on any miss. Usage: python3 src/anatomy.py
"""
import math
import sys
from pathlib import Path

import cairo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import film as g
import Mosquito_Timing as T

ALLOWED = {"fist", "open", "point", "grip", "slap"}
KEYS = (46, 120, 199, 227, 292, 302, 418, 425, 435)
INNER_MIN = 35.0
INNER_MAX = 180.0
REACH_MIN = 80.0


def inner_angle(sh, el, hd):
    v1 = (sh[0] - el[0], sh[1] - el[1])
    v2 = (hd[0] - el[0], hd[1] - el[1])
    n1 = math.hypot(*v1)
    n2 = math.hypot(*v2)
    if n1 < 1e-6 or n2 < 1e-6:
        return 0.0
    c = max(-1.0, min(1.0, (v1[0] * v2[0] + v1[1] * v2[1]) / (n1 * n2)))
    return math.degrees(math.acos(c))


def hoody_elbow(f, near):
    xx, yy, _ = g.manpose(f)
    if near:
        sh = (xx + 72, yy + 172)
        q = g.hoodyhand(f)
    else:
        sh = (xx - 76, yy + 158)
        q = g.farhand(f)
    bend = g.outward_bend(sh, q, xx)
    a = math.atan2(q[1] - sh[1], q[0] - sh[0])
    wrist = (q[0] - 19 * math.cos(a), q[1] - 19 * math.sin(a))
    elbow = g.bones(sh, wrist, 107, 105, bend)
    u = math.atan2(wrist[1] - elbow[1], wrist[0] - elbow[0])
    wrist = (q[0] - 14 * math.cos(u), q[1] - 14 * math.sin(u))
    elbow = g.bones(sh, wrist, 108, 109, bend)
    return sh, elbow, q, xx


def outward(sh, el, bodyx):
    return abs(el[0] - bodyx) + 1.0 >= abs(sh[0] - bodyx)


def knuckle_ink(draw):
    """Count dark pixels on a blank fist/grip drawing. A blob has no knuckle cuts."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 160, 160)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(1, 1, 1)
    ctx.paint()
    ctx.translate(80, 80)
    prev = g.C
    g.C = ctx
    g.FRAME = 425
    g.HANDLOG.clear()
    draw()
    g.C = prev
    surf.flush()
    buf = surf.get_data()
    dark = 0
    for i in range(0, len(buf), 4):
        b, gc, r = buf[i], buf[i + 1], buf[i + 2]
        if r + gc + b < 240:
            dark += 1
    return dark


def spin_arms(f):
    return [(*g.spin_arm(f, q), q) for q in (-1, 1)]


def main():
    bad = []
    kinds = set()
    g.RAIL = True
    src = Path(__file__).resolve().parent
    film = (src / "film.py").read_text(encoding="utf-8")
    if "keep_reach" in film:
        bad.append("A8 runtime keep_reach still projects hands")

    for f in range(T.N):
        g.still(f, 270)
        for _, who, kind in g.HANDLOG:
            kinds.add(kind)
            if kind not in ALLOWED:
                bad.append(f"A4 f{f} {who} hand {kind!r}")
        if 36 <= f < 465:
            hoody_n = sum(1 for _, who, _ in g.HANDLOG if who == "hoody")
            ai_n = sum(1 for _, who, _ in g.HANDLOG if who == "ai")
            if hoody_n < 2:
                bad.append(f"A4 f{f} Hoody hands {hoody_n}")
            if ai_n < 1:
                bad.append(f"A4 f{f} MY AI hand missing")
            for near in (True, False):
                sh, el, hd, bodyx = hoody_elbow(f, near)
                if not outward(sh, el, bodyx):
                    bad.append(f"A1 f{f} Hoody {'near' if near else 'far'} elbow inward")
                ang = inner_angle(sh, el, hd)
                if not (INNER_MIN <= ang <= INNER_MAX):
                    bad.append(f"A3 f{f} Hoody {'near' if near else 'far'} inner {ang:.1f}")
                reach = math.hypot(hd[0] - sh[0], hd[1] - sh[1])
                if reach < REACH_MIN:
                    bad.append(f"A3 f{f} Hoody {'near' if near else 'far'} reach {reach:.1f} < {REACH_MIN}")
                if reach > g.HOODY_REACH + 1:
                    bad.append(f"A6 f{f} Hoody arm {reach:.1f} > {g.HOODY_REACH}")
        if f < 438:
            for q in (-1, 1):
                pose = g.aiarm(f, q)
                if pose[1] < 0:
                    bad.append(f"A2 f{f} MY AI q{q} elbow {pose[1]:.1f}")
                s_, e_, h_, _ = g.AI.arm_points(q, pose)
                if abs(e_[0]) + 0.5 < abs(s_[0]):
                    bad.append(f"A1 f{f} MY AI q{q} elbow inward")
                ang = inner_angle(s_, e_, h_)
                if not (INNER_MIN <= ang <= INNER_MAX + 0.5):
                    bad.append(f"A3 f{f} MY AI q{q} inner {ang:.1f}")
                reach = math.hypot(h_[0] - s_[0], h_[1] - s_[1]) * T.S
                if reach > g.AI_REACH + 1:
                    bad.append(f"A6 f{f} MY AI arm {reach:.1f} > {g.AI_REACH:.1f}")
        elif f < 465:
            fists = sum(1 for _, who, kind in g.HANDLOG if who == "ai" and kind == "fist")
            if fists < 2:
                bad.append(f"A4 f{f} MY AI spin fists {fists}")
            for a, b, d, q in spin_arms(f):
                ang = inner_angle(a, b, d)
                if not (INNER_MIN <= ang <= INNER_MAX + 0.5):
                    bad.append(f"A3 f{f} MY AI spin q{q} inner {ang:.1f}")
                if abs(b[0]) + 0.5 < abs(a[0]) and abs(d[0]) > 8:
                    bad.append(f"A1 f{f} MY AI spin q{q} elbow inward")
        for _, who, dist, maxlen, _, _ in g.ARMLOG:
            if dist > maxlen + 1:
                bad.append(f"A6 f{f} {who} drawn arm {dist:.1f} > {maxlen}")

    # A5: knuckle cuts must exist on the drawn fists, not only in source strings.
    ai = (src / "perfect-date" / "characters" / "myai.py").read_text(encoding="utf-8")
    if "def fist(" not in film or "for yy in (-7,1,9)" not in film:
        bad.append("A5 Hoody fist is missing knuckle lines")
    if "def grip(" not in film or "note_hand('hoody','grip')" not in film:
        bad.append("A5 Hoody grip is missing")
    if "for yy in (-6, 1, 8)" not in ai:
        bad.append("A5 MY AI fist is missing knuckle lines")
    if "ell(c, x, y, HAND_R" in ai:
        bad.append("A5 MY AI still draws a disc hand")
    hoody_fist = knuckle_ink(lambda: g.fist(0, 0, 0))
    hoody_grip = knuckle_ink(lambda: g.grip(0, 0, 0, 425))
    if hoody_fist < 80:
        bad.append(f"A5 Hoody fist knuckle ink {hoody_fist}")
    if hoody_grip < 80:
        bad.append(f"A5 Hoody grip knuckle ink {hoody_grip}")

    def draw_ai_fist():
        g.AI.hand(g.C, 0, 0, 0, 1, False)

    ai_fist = knuckle_ink(draw_ai_fist)
    if ai_fist < 40:
        bad.append(f"A5 MY AI fist knuckle ink {ai_fist}")

    out = Path(__file__).resolve().parents[1] / "review" / "anatomy"
    out.mkdir(parents=True, exist_ok=True)
    for f in KEYS:
        g.still(f, 1080).write_to_png(str(out / f"F{f:03}.png"))
        g.still(f, 270).write_to_png(str(out / f"F{f:03}_270.png"))

    print(f"hands logged kinds | {sorted(kinds)}")
    print(f"A5 knuckle ink | Hoody fist {hoody_fist} grip {hoody_grip} MY AI fist {ai_fist}")
    print(f"A7 sheets | {out}")
    if bad:
        for line in bad[:40]:
            print("FAIL", line)
        if len(bad) > 40:
            print(f"FAIL {len(bad) - 40} more")
        print("ANATOMY FAIL")
        sys.exit(1)
    print("ANATOMY PASS")


if __name__ == "__main__":
    main()
