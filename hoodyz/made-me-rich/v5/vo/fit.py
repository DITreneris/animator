"""Stage 7 ear-fix: each H take trimmed tight (voice > peak - 30 dB), sped up without a pitch change (ffmpeg atempo),
lightly compressed, then run through speech recognition; prints the length and what was heard per tempo.
  python3 vo/fit.py      writes vo/fit/<take>_x<tempo>.wav and vo/fit/listen_H1.wav, listen_H2.wav (each candidate
                         in turn, a beep before each), and prints the table."""
import os, sys, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from takes import load, save, recogniser, asr

TAKES = {'H1': ['rec81_t1', 'rec81_t3a', 'rec81_t3b', 'rec81_t4'], 'H2': ['rec82_t1', 'rec82_t2', 'rec82_t3']}
WANT = {'H1': ('make me rich', 1.0), 'H2': ('i said make me rich', 1.3)}
TEMPI = (1.0, 1.25, 1.5, 1.75)


def tight(a, sr, rel=30):
    n = int(sr * .01); fr = a[:len(a) // n * n].reshape(-1, n); db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    on = np.where(db > db.max() - rel)[0]
    return a[max(0, on[0] * n - int(.02 * sr)):(on[-1] + 1) * n + int(.04 * sr)]


def split_two(a, sr):
    """rec81 t3 holds two takes: cut at the quietest 50 ms in its middle third."""
    n = int(sr * .05); m = len(a) // 3; fr = a[m:2 * m][:m // n * n].reshape(-1, n); k = np.argmin((fr ** 2).mean(1))
    cut = m + k * n + n // 2; return a[:cut], a[cut:]


def tempo(a, sr, t, out):
    src = out + '.src.wav'; save(src, a, sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', 'atempo=%g,acompressor=threshold=-18dB:ratio=3:attack=5:release=80' % t, out], check=True)
    os.remove(src); return load(out)[0]


def norm(s): return ''.join(ch for ch in s.lower() if ch.isalpha() or ch == ' ').split()


if __name__ == '__main__':
    rec = recogniser(); os.makedirs(os.path.join(HERE, 'fit'), exist_ok=True)
    src = {}
    for t in ('rec81_t1', 'rec81_t4', 'rec82_t1', 'rec82_t2', 'rec82_t3'): src[t] = load(os.path.join(HERE, 'takes', t + '.wav'))[0]
    a3, sr = load(os.path.join(HERE, 'takes', 'rec81_t3.wav')); src['rec81_t3a'], src['rec81_t3b'] = split_two(a3, sr)
    beep = .2 * np.sin(2 * np.pi * 880 * np.arange(int(sr * .08)) / sr); gap = np.zeros(int(sr * .5))
    for line, takes in TAKES.items():
        words, want = WANT[line]; listen = []
        print('%s  "%s"  fits in %.1f s' % (line, words, want))
        for tk in takes:
            a = tight(src[tk], sr)
            for t in TEMPI:
                out = os.path.join(HERE, 'fit', '%s_%s_x%.2f.wav' % (line, tk, t))
                b = tempo(a, sr, t, out); heard = asr(rec, b, sr); ok = norm(heard) == norm(words)
                print('   %-10s x%.2f  %.2f s  %s  "%s"%s' % (tk, t, len(b) / sr, 'OK  ' if ok else 'MISS', heard, '  <= fits' if ok and len(b) / sr <= want + .05 else ''))
                listen += [beep, gap[:len(gap) // 3], b, gap]
        save(os.path.join(HERE, 'fit', 'listen_%s.wav' % line), np.concatenate(listen), sr)
