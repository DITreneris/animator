"""MMR v6 part 2, shots 10 and 11 (21 Dec): v5 T10 shot 10 (1.5 s, the coin into the casino slot, $1,000,000) as it is,
and v5 T7 shot 11 (2.5 s, the swing at the casino, the $100 slips away) with Hoody's Gemini steps hands (H4, in place)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9')); sys.path.insert(0, os.path.join(HERE, '..', 'gemini_hands'))
import g2, g4

N10, N11 = 45, 36                                                                      # round 2: 11 cut on F35 (before the bill falls out): the bill now flies once, in 13


def render10(f, label='ITS MONEY'):
    import slot_t10 as T10
    fn, z = T10.shot10(f); return g4.render((10, 'F%d' % f, g4.vector(fn), z, label, {}, [], False))


def render11(f, label='ITS MONEY'):
    import swing_t7 as T7, h4
    M, z = T7.shot11(f); g2.STEPS_HANDS[0] = h4.draw_in_pair()
    try: return g4.render((11, 'F%d' % f, M, z, label, {}, [], False))
    finally: g2.STEPS_HANDS[0] = None
