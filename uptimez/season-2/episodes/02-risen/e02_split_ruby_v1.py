"""E02 Risen: Ruby's first line with her one pause, "Don, ... was it a miracle? What do you—" (Tomas 23 Dec: no pause after "was it"), cut from the take of e02_voices.py 1a_ruby
at its own word gaps (run once after it)."""
import os
import numpy as np, soundfile as sf
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voices", "1a_ruby.wav"); a, r = sf.read(P)
if len(a) / r < 2.2:
    out = []
    for p, q, gap in ((0, .365, .48), (.395, .77, .02), (.83, 1.385, .02), (1.385, 1.91, 0)):
        x = a[int(p * r):int(q * r)].copy(); n, m = int(.008 * r), int(.045 * r); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m) ** 1.5; out += [x, np.zeros(int(gap * r))]
    b = np.concatenate(out); sf.write(P, b, r); print("1a_ruby", round(len(b) / r, 2))
