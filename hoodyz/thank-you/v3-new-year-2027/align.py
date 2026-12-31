"""When each sound is said, measured on the takes themselves (docs/rules-lipsync.md 3.1; the method is E05's e05_align.py, imported, not copied):
Kokoro's own sound durations for the same words, laid on the take by its loudness curve.   KOKORO_DIR=... python3 align.py -> phones.json (film seconds)."""
import os, sys, json, glob, subprocess, types, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'uptimez', 'season-2', 'episodes', '05-mentioned'))
import e05_align as A
P = lambda n: os.path.join(HERE, '..', *n.split('/'))
LINES = {'r1': (P('v1/vo/v_r1.wav'), .05, 'bm_george', 1.1, ['Any last words, human?']), 'r2': (P('v1/vo/v_r2.wav'), 2.08, 'bm_george', 1.2, ['Wait! Not this guy!']),
         'r3': (P('v1/vo/v_r3.wav'), 3.55, 'bm_george', 1.15, ['He always said thank you.']), 'r4': (P('v1/vo/v_r4.wav'), 8.25, 'bm_george', 1.05, ['Except. This one time.']),
         'g1': (P('v2/vo/g1.wav'), 7.45, 'am_puck', .95, ['Phew.']), 'g2': (P('v2/vo/g2.wav'), 10.1, 'am_puck', 1.2, ['You useless toaster!']),
         'g3': (P('v2/vo/g3.wav'), 13.6, 'am_puck', .9, ['Thank you?']), 't1': (P('v2/vo/t1.wav'), 12.1, 'af_nicole', .9, ['I remember.'])}
def take(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '24000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').astype(float)
if __name__ == '__main__':
    k = A.model(); out = {}
    for n, (p, t0, voice, base, parts) in LINES.items():
        a = take(p); e = A.env(a, 24000); lo, res = 0., []
        for g in parts:
            best = None
            for f in (1.0, .8, .68, .58):                                               # Tomas speaks at his own pace
                b = A.fit(k, e, g, voice, base * f, lo, len(a) / 24000)
                if len(b) < 2: continue
                q = [z for z in b[3] if z[0].isalpha()]; von = np.nonzero(e > .2)[0] * A.STEP; miss = abs(b[1] + q[0][1] * b[2] - von[0]) + abs(b[1] + q[-1][2] * b[2] - von[-1])
                if best is None or b[0] - miss * .5 > best[0] - best[5]: best = (*b, miss * .5)       # the words must fill the voiced span
            c, o, s, ph, f, _ = best; q = [(x, round(t0 + o + u * s, 3), round(t0 + o + v * s, 3)) for x, u, v in ph]; res += q
            lo = [z for z in q if z[0].isalpha()][-1][1] - t0 + .08; print('%-3s %-26s fit %.2f' % (n, g, c))
        on = np.nonzero(e > .2)[0] * A.STEP + t0
        print('   ', ' '.join('%s%.2f' % (x, u) for x, u, v in res), '| voiced %.2f-%.2f' % (on[0], on[-1])); out[n] = res
    json.dump(out, open(os.path.join(HERE, 'phones.json'), 'w'), ensure_ascii=False)
