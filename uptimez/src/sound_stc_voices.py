"""Saved to Cloud: the seven lines alone, placed by stc_timing, for listening (no effects, no room).
Usage: python3 sound_stc_voices.py OUT.wav"""
import sys
import numpy as np
import soundfile as sf
import sound_pt_loop as S
import stc_timing as T

L = int(round(T.N * T.F * S.SR))


def main(out):
    buf = np.zeros(L)
    for who, line, t0, fit in T.LINES:
        a = S.say(who, line, fit)
        i = int(t0 * S.SR)
        buf[i:i + len(a)] += a[:L - i]
    buf = buf / max(1e-6, np.abs(buf).max()) * 0.7
    sf.write(out, buf.astype(np.float32), S.SR)


if __name__ == "__main__":
    main(sys.argv[1])
