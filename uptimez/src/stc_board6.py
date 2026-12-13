"""Saved to Cloud board v6 (10 Dec, "darom" on the review): Don is pleased, not surprised (don_v4's chin-up,
"flattered"); he goes down behind his desk and comes up wearing the doodle's horns (no hand drawn: the desk hides
it); a sheet's corner at the Cloud's nose before the sneeze. Everything else is board v5.
Usage: python3 stc_board6.py OUT_270.png OUT_540.png"""
import contextlib
import sys
import kit
import stc_board4 as B4
import stc_board5 as B5
import stc_loop as L
import stc_set as S
import stc_canon as sc
import canon_hands
import hands_lr

ST = L.ST
PAGE_ON_DESK = (160, 618, -0.16, 0.29)


from stc_horns import horns


@contextlib.contextmanager
def don_as(chin=0, with_horns=False):
    orig = L.dv.don

    def don(k, x, feet, s=1.0, *a, **kw):
        if chin:
            kw["chin"] = chin
        o = orig(k, x, feet, s, *a, **kw)
        if with_horns:
            horns(k, o["head"], s, with_horns if isinstance(with_horns, str) else "D")
        return o
    L.dv.don = don
    try:
        yield
    finally:
        L.dv.don = orig


def likes_it(k):
    with don_as(chin=1):
        B4.push(ST[4] + 8, 14, 470, 1.2)(k)


def office(k, drop, with_horns, line=None):
    got = {}

    def don(kk):
        hands_lr.figure()
        with canon_hands.people(), don_as(chin=1 if with_horns else 0, with_horns=with_horns):
            got["o"] = L.dv.don(kk, L.X5, L.F5 + drop, L.S5, "stand", "neutral", look=(0.0, 0.1))

    def pam(kk):
        hands_lr.figure()
        with canon_hands.people():
            L.pm.pam(kk, 236, 585, 0.80, "stand", "stare", look=(0.8, 0.4))
    S.don_office(k, page=PAGE_ON_DESK, actor=don, far=pam)
    if line:
        x, y = got["o"]["head"]
        r = 50 * L.S5
        L.say(k, line, (x, y, r), others=[(236, 372, 34)], above=(x, y - 2.25 * r), avoid=[(196, 330, 272, 420)], key="b6" + line)


def question(k, v=True):
    orig = L.say

    def say(k_, words, head=None, others=(), name=None, above=None, avoid=(), key=None):   # the box clear of his horns
        x, y, r = head
        return orig(k_, words, head, others, name, (x, y - 2.3 * r), avoid, key="b6q")
    L.say = say
    try:
        with don_as(with_horns=v):
            L.frame(k, 330)
    finally:
        L.say = orig


def full(f):
    def d(k):
        L.frame(k, f)
        c = k.c                                            # one sheet between its puffs, a corner at its nose
        c.save(); c.translate(262, 352); c.rotate(0.78)
        L.papers(k, [(0, 0, 0)], 0.62, alpha=1.0); c.restore()
    return d


P = list(B5.B4.PANELS)
B4.PANELS = P[:7] + [
    ("0:07", "he likes it", "", likes_it),
    ("0:08", "down behind his desk", "", lambda k: office(k, 215, False)),
    ("0:09", "up, with the horns", "DON: Nice. Shared.", lambda k: office(k, 0, True, "Nice. Shared.")),
    ("0:10", "the question", "DON: Everything backed up?", question),
] + P[9:13] + [
    ("0:16", "the Cloud is full: a corner at its nose", "LAPTOP: Storage: full.", full(ST[7] + 8)),
    ("0:17", "the warning", "RUSH: Don't sneeze.", full(ST[7] + 50)),
    P[15],
]

if __name__ == "__main__":
    B4.sheet(sys.argv[1], 270, cols=5)
    B4.sheet(sys.argv[2], 540, cols=5)
    B4.stills("/tmp/stc/b6_")
