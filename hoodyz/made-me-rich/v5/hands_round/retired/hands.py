"""My AI Made Me Rich v5 - the canon's hands for this film (H0 of the hands round, 13 Dec; Tomas pick 1A).

The film drew every human hand with comfort-zone/cast_cz2.mitt, the series' old mitten: a second hand system
(rules page, "Read this"). This module routes those hands to the uptimez canon, in this film only:

  import hands as HN; HN.wire(CV)     # after cast/stage_v9 are loaded, before anything is drawn

- canon_hands.setup() at the current edition (a new film), loaded beside the Hoodyz kit: both repos have a module
  called `kit`, so the canon is imported with its own kit and ours is put back (nothing of ours is shadowed: the
  load refuses if a canon module would take the name of one of ours);
- CV.mitt is replaced, for this process, by the canon row of the same job: mitt -> quiet, fist -> fist,
  point -> point, palm/fan -> palm. cast_cz2.py itself is not edited and Comfort Zone (shipped) is not touched;
- the named rows this film needs: wrap_palm (the cup), pinch (the shades), clutch, through HN.wrap_palm, HN.pinch;
- a log of every hand drawn (HN.LOG) for the picture gate (H6): which function, where, how wide.

  python3 hands.py   self-test: an old mitt planted after wire() must be caught, then the canon must pass."""
import os, sys, math

UPZ = '/home/claude/uptimez/src'
HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = {'mitt': 'quiet', 'fist': 'fist', 'point': 'point', 'palm': 'palm', 'fan': 'palm'}
LOG = []                                    # (function, row, x, y, w) per hand drawn since clear()
_OURS = {os.path.splitext(f)[0] for d in (HERE, os.path.join(HERE, '..', '..', 'comfort-zone'),
         os.path.join(HERE, '..', '..', 'perfect-date')) if os.path.isdir(d) for f in os.listdir(d) if f.endswith('.py')}


def _load():
    before = set(sys.modules)
    ours_kit = sys.modules.pop('kit', None)
    sys.path.insert(0, UPZ)
    try:
        import canon_hands as ch
        ch.setup()
        import hands_ps as hp
    finally:
        sys.path.remove(UPZ)
        sys.modules.pop('kit', None)
        if ours_kit is not None:
            sys.modules['kit'] = ours_kit
    new = {n for n in set(sys.modules) - before if '.' not in n}
    clash = sorted(n for n in new & _OURS if n != 'kit' and getattr(sys.modules[n], '__file__', '') and
                   os.path.dirname(os.path.abspath(sys.modules[n].__file__)) == UPZ)
    if clash:
        raise RuntimeError('hands.py: canon modules would shadow ours: %s' % clash)
    return ch, hp


CH, HP = _load()


class _K:
    def __init__(s_, c): s_.c = c


def clear():
    del LOG[:]


def _arm(d, ts):
    """mitt's ts is the thumb's side across d (+1: d turned +90 deg). The canon puts the thumb on side
    arm * sign(sin a) (hands_lr); pick the arm that keeps the thumb where the rig asked for it."""
    s = 1 if math.atan2(d[1], d[0]) >= 0 else -1
    return ts * s


def hand(c, row, wr, d, w, skin, ts=1):
    """One canon hand at the wrist wr, the forearm arriving along d, w its width in px."""
    HP.draw(_K(c), row, wr[0], wr[1], w, skin, d, _arm(d, ts))
    LOG.append(('hands_ps.' + row, row, wr[0], wr[1], w))


def mitt(c, shape, wr, d, w, skin, ts=1, lw=6):
    """Drop-in for cast_cz2.mitt: the same call, the canon's row for that job."""
    hand(c, ROWS[shape], wr, d, w * WK[0], skin, ts)


WK = [0.92]                                  # mitt's width -> the canon hand's width (set on the hand sheet, H0)


def wrap_palm(c, x, y, w, ang, skin, arm=1, part='all', handle=None):
    r = CH.wrap_palm(c, x, y, w, ang, skin, arm, part, handle)
    LOG.append(('canon_hands.wrap_palm', part, x, y, w)); return r


def pinch(c, x, y, w, skin, d, arm, pose='grip'):
    r = CH.pinch(_K(c), x, y, w, skin, d, arm, pose)
    LOG.append(('canon_hands.pinch', pose, x, y, w)); return r


def clutch(c, x, y, w, skin, arm):
    r = CH.clutch(_K(c), x, y, w, skin, arm)
    LOG.append(('canon_hands.clutch', 'clutch', x, y, w)); return r


_OLD = []


def wire(CV):
    """Route the rig's hands to the canon for this process. Idempotent."""
    if getattr(CV.mitt, '__module__', '') == __name__:
        return
    _OLD.append(CV.mitt)
    old = CV.mitt

    def planted(c, shape, wr, d, w, skin, ts=1, lw=6):        # the old mitten, flagged (only the self-test calls it)
        LOG.append(('cast_cz2.mitt', shape, wr[0], wr[1], w)); return old(c, shape, wr, d, w, skin, ts, lw)
    CV._old_mitt = planted
    CV.mitt = mitt


def faults():
    """Every hand in LOG drawn by something other than a canon function."""
    return [e for e in LOG if not (e[0].startswith('hands_ps.') or e[0].startswith('canon_hands.'))]


if __name__ == '__main__':
    import cairo
    sys.path.insert(0, HERE); import cast; CV = cast.CV
    wire(CV)
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, 200, 200); c = cairo.Context(S)
    clear(); CV._old_mitt(c, 'fist', (100, 100), (0, 1), 40, (1, .8, .7), 1)
    assert faults(), 'self-test: the planted old mitt was not caught'
    clear(); CV.mitt(c, 'fist', (100, 100), (0, 1), 40, (1, .8, .7), 1)
    assert not faults(), faults()
    print('hands.py self-test OK: planted mitt caught, canon passes; edition', CH._SET[0][5])
