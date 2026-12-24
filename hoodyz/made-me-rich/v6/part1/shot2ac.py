"""MMR v6 part 1, shots 2a and 2c (21 Dec; PLAN.md rows 2a, 2c): the laptop's slot insert, v5 T10 shot 2's face and spin.
  2a (1.0 s = 30 frames, new): the claw pushes the $100 in, the reels stop cherry, 7, lemon; the counter $100 -> $0
  2c (1.3 s = 39 frames): v5 T10 shot 2 (45 frames: 7-7-7, $1,000,000, the gold frame) played in 39
  python3 shot2ac.py     key stills -> keys/shot2ac_stills.png"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); V5 = os.path.join(HERE, '..', '..', 'v5')
sys.path.insert(0, V5); sys.path.insert(0, os.path.join(V5, 'stage9'))
import g4, slot_t10 as T10

N2A, N2C = 30, 39
A_STOPS, A_START, A_LOSE = (12, 15, 18), 5, ('cherry', '7', 'lemon')


def _draw2a(c, f):
    """T10.draw2 re-timed (x 2/3) with a losing stop: its reels_at / counter_at swapped for this frame only."""
    lf = f * 45 / 30
    old_r, old_c, old_s = T10.reels_at, T10.counter_at, T10.S2_STOPS
    def reels_at(f_, start, stops, rest):
        sym, spin = [], []
        for i, st in enumerate(A_STOPS):
            if f < A_START: sym.append(rest[i])
            elif f < st: sym.append(rest[i]); spin.append(i)
            else: sym.append(A_LOSE[i])
        return tuple(sym), tuple(spin), f * .55
    def counter_at(f_, t0, t1, v0, v1): return '$100' if f < A_STOPS[-1] + 2 else '$0'   # round 2 (audit: $50 read as a glitch): straight to $0
    T10.reels_at, T10.counter_at, T10.S2_STOPS = reels_at, counter_at, tuple(round(s * 45 / 30) for s in A_STOPS)
    try:
        T10.draw2(c, min(lf, 29.0))                                                       # no gold frame (it starts at F30 of the 45)
    finally: T10.reels_at, T10.counter_at, T10.S2_STOPS = old_r, old_c, old_s


def shot2a(f): return (lambda c: _draw2a(c, f)), (1.0, 540, 960)


def shot2c(f): return T10.shot2(f * 44 / (N2C - 1))


def still():
    from PIL import Image, ImageDraw
    fs = [('2a', f) for f in (0, 6, 12, 15, 18, 22, 29)] + [('2c', f) for f in (0, 14, 22, 30, 38)]
    sh = Image.new('RGB', (len(fs) * 180, 344), 'white'); d = ImageDraw.Draw(sh)
    for i, (s, f) in enumerate(fs):
        fn, z = (shot2a if s == '2a' else shot2c)(f); S, _ = g4.render((2, s, g4.vector(fn), z, 'OUR MONEY', {}, [], False)); S.write_to_png('/tmp/s2.png')
        sh.paste(Image.open('/tmp/s2.png').convert('RGB').resize((180, 320)), (i * 180, 24)); d.text((i * 180 + 4, 6), '%s F%d' % (s, f), fill='black')
    out = os.path.join(HERE, 'keys', 'shot2ac_stills.png'); sh.save(out); return out


if __name__ == '__main__':
    print(still())
