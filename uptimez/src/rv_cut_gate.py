"""Approved. (E16): the cut gate (21 Dec, camera audit v1). At every cut, each person's head in the room and on the
screen in the film's own drawing (each act's beats + the camera map) of A's last frame and B's first. Fails on:
  WORLD-MOVE   someone changes place by > 15 units across a cut not listed in MOVES (an ellipsis, with its reason);
  SCREEN-JUMP  the two shots are near the same size (0.8-1.25x) and someone shifts > 20 px;
  ORDER-FLIP   two people swap sides on screen.
Validated on rough cut v1 (before the camera map): it flagged the eight cuts of the audit.

  python3 rv_cut_gate.py   -> the table; exit 1 on a fault
"""
import sys

import rv_roughcut as R
import rv_board4_act1 as A1
import rv_cams

MOVES = {   # (A, B): why a person may be elsewhere after this cut
    ("1.1c", "1.1b1"): "the fall (one motion across the cut)",
    ("1.1b1", "1.1b2"): "the fall lands",
    ("1.4b", "1.7h"): "Father crosses to the crown's tag (an ellipsis, 1.7x closer)",
    ("1.7h", "1.7a"): "his hop for the tag, then the pull (two keys of one action)",
    ("1.7b", "2.1"): "he goes back to his chair (an ellipsis, 1.5x wider)",
    ("5.1", "5.2"): "the robot has rolled over to Father (an ellipsis, 1.5x wider)",
    ("5.9", "5.10"): "Don steps to the throne behind the cutaway on Father",
    ("5.10", "6.1"): "the act break: Father has stood up (1.4x wider)",
    ("6.9", "6.10a"): "Father crosses to the tag (an ellipsis, 1.6x closer)",
    ("6.10a", "6.10b"): "he leaves (an ellipsis, 2x wider)",
    ("6.8", "6.7b"): "Don's step back to DON_6R behind the cutaway on Sofía",
    ("7.1a", "7.1b"): "he lies down across the throne (an ellipsis)",
}


def vis(p):
    return -20 <= p[0] <= 560 and 0 <= p[1] <= 960


def state(a, m, sid, t, dur):
    sp, _ = getattr(m, 'beats_w6', m.beats)(sid, t, dur)
    if sp is None:
        sp = A1.SHOTS[sid]()
    sp = rv_cams.apply(sid, sp)
    if "cam" not in sp:
        return None, {}, {}
    cam = sp["cam"]
    h = R.heads_at(a, m, sid, t, dur)
    h = {w: v for w, v in h.items() if w != "pam" or sp.get("pam_look")}
    world = {w: ((v[0] - 270) / cam[2] + cam[0], (v[1] - 480) / cam[2] + cam[1]) for w, v in h.items()}
    return cam, {w: v[:2] for w, v in h.items()}, world


def main():
    R.TL, acts = R.timeline(check=False)
    mods = {a: m for a, d, m, f0, n in acts}
    order = sorted(R.TL.items(), key=lambda kv: kv[1][1])
    faults = []
    prev = None
    for sid, (a, t0, dur, _) in order:
        m = mods[a]
        st_in = state(a, m, sid, 0.0, dur)
        st_out = state(a, m, sid, max(0.0, dur - 1 / 30), dur)
        if prev:
            pa, (ca, sa, wa) = prev
            cb, sb, wb = st_in
            if ca and cb:
                zr = cb[2] / ca[2]
                for w in [w for w in wa if w in wb and vis(sa[w]) and vis(sb[w])]:
                    dw = ((wa[w][0] - wb[w][0]) ** 2 + (wa[w][1] - wb[w][1]) ** 2) ** 0.5
                    ds = ((sa[w][0] - sb[w][0]) ** 2 + (sa[w][1] - sb[w][1]) ** 2) ** 0.5
                    if dw > 15 and (pa, sid) not in MOVES:
                        faults.append("%s -> %s WORLD-MOVE %s %.0f units" % (pa, sid, w, dw))
                    if 0.8 < zr < 1.25 and ds > 20 and (pa, sid) not in MOVES:
                        faults.append("%s -> %s SCREEN-JUMP %s %.0f px (x%.2f)" % (pa, sid, w, ds, zr))
                com = [w for w in wa if w in wb and vis(sa[w]) and vis(sb[w])]
                for i, w1 in enumerate(com):
                    for w2 in com[i + 1:]:
                        if (sa[w1][0] - sa[w2][0]) * (sb[w1][0] - sb[w2][0]) < 0:
                            faults.append("%s -> %s ORDER-FLIP %s/%s" % (pa, sid, w1, w2))
                print("%-7s -> %-7s x%.2f" % (pa, sid, zr), flush=True)
        prev = (sid, st_out)
    for f in faults:
        print("FAIL", f)
    print("cut gate:", "%d faults" % len(faults))
    return not faults


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
