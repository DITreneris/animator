"""One Star v32 stage 5 checks on the board (plan stage 5 'Checks'), each validated on a planted fault first:
  set     set_gate's DEPTH / FLOOR / CUT rules on the board's cast, from the marks they are drawn at (os32_set.MARKS),
          the walks the episode lists (SET_WALKS) allowed across a cut
  dead    G3 dead zones on every face as the rig drew it (os32_stop3.HEADS, 540 space): the bottom (y > 720) and the
          button rail (x > 470 between y 380 and 860)
  python3 os32_check5.py      -> prints the faults; exit 1 on any"""
import sys
import set_gate as SG
import os32_set as O

BOTTOM, RAIL_X, RAIL_Y = 720, 470, (380, 860)


def _who(mark):
    return mark.split("_")[0]


def _log(cast):
    return [("person", _who(m[0]), O.MARKS[m[0]][0], O.MARKS[m[0]][1], O.MARKS[m[0]][2]) for m in cast]


def set_faults(rows):
    SG.F = O.F
    out, seq = [], []
    for name, _, src, _ in rows:
        if src[0] != "cam":
            seq.append((name, []))
            continue
        log = _log(src[2])
        out += ["%s: %s" % (name, f) for f in SG.faults(name, log)]
        seq.append((name, log))
    walks = set()
    names = [r[0] for r in rows]
    for i in range(1, len(seq)):                         # a listed walk (mark a -> mark b) may happen across this cut
        a, b = seq[i - 1], seq[i]
        for sid, (m0, m1) in O.SET_WALKS.items():
            who = _who(m0)
            pa = [e for e in a[1] if e[1] == who]; pb = [e for e in b[1] if e[1] == who]
            if pa and pb and {(pa[0][2], pa[0][3]), (pb[0][2], pb[0][3])} == {O.MARKS[m0][:2], O.MARKS[m1][:2]}:
                walks.add((a[0], b[0], who))
    out += SG.cut_faults(seq, walks)
    return out


def dead_faults(name, heads):
    out = []
    for h in heads:
        x, y, r = h["x"], h["y"], h["r"]
        if x - r > 540 or x + r < 0 or y - r > 960 or y + r < 0:
            continue                                     # drawn off the frame (the door shot's Sofía): not seen
        if y + r * 0.5 > BOTTOM:
            out.append("%s: DEAD %s's face in the bottom zone (y %d + r %d)" % (name, h["who"], y, r))
        if x + r * 0.6 > RAIL_X and RAIL_Y[0] < y < RAIL_Y[1]:
            out.append("%s: DEAD %s's face in the button rail (x %d + r %d)" % (name, h["who"], x, r))
    return out


def selftest():
    import set_gate as SG
    SG.F = O.F
    bad = [("person", "client", 320, 520, 0.52), ("person", "pam", 330, 522, 0.54)]
    assert any(f.startswith("DEPTH") for f in SG.faults("x", bad)), "plant DEPTH did not fail"
    rows = [("a", 1, ("cam", "W", [("client", None)]), ""), ("b", 1, ("cam", "W", [("client_stop", None)]), "")]
    assert set_faults(rows), "plant CUT did not fail"
    assert dead_faults("x", [dict(who="p", x=440, y=500, r=60)]), "plant rail did not fail"
    assert dead_faults("x", [dict(who="p", x=200, y=700, r=60)]), "plant bottom did not fail"
    assert not dead_faults("x", [dict(who="p", x=200, y=450, r=60)])
    assert not dead_faults("x", [dict(who="p", x=1331, y=470, r=98)])
    return True


def run():
    import os32_cams as OC; OC._measure(); OC.hands_setup()
    import os32_gemini_batch2 as B; B.install()
    import os32_board5 as BD, os32_stop3 as S
    out = set_faults(BD.ROWS)
    for row in BD.ROWS:
        if row[2][0] in ("cam", "step") or (row[2][0] == "file" and len(row[2]) > 2):
            BD.frame(row)
            out += dead_faults(row[0], list(S.HEADS))
    return out


if __name__ == "__main__":
    print("selftest", selftest())
    f = run()
    print("\n".join(f) or "board: no set or dead-zone fault")
    sys.exit(1 if f else 0)
