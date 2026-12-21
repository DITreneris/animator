"""v7 sound (opt-in, HOODYZ_V7=1): Tomas's own recordings in place of the synthesised effects and voices.

Every swapped sound is first rendered the v6 way into a scratch buffer, so its peak and pan are measured
(and the noise generator advances exactly as in v6); then one slice of his recording is laid at the same
frame with that peak and pan. Without HOODYZ_V7 none of this runs and v6 rebuilds unchanged.

vo7/rec100..rec110 follow the recording list in list order:
100 pencil scribble, 101 pencil tap, 102 paper peel, 103 paper rustle, 104 latch, 105 drawer runner,
106 pencil into the wooden case, 107 slider, 108 lamp switch, 109 wings, 110 pencil bundle.
Voices: h_line_take2 (his line, dry), h_mm, h_oh, h_sigh (reactions), ai_journaling (MY AI, locked voice)."""
import os, numpy as np, soundfile as sf

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vo7')
FS = 48000
REC = {'scribble': 100, 'tap': 101, 'peel': 102, 'rustle': 103, 'latch': 104, 'runner': 105,
       'wood': 106, 'slide': 107, 'switch': 108, 'wing': 109, 'bundle': 110}
LEN = {'scribble': .35, 'tap': .22, 'peel': .40, 'rustle': .32, 'latch': .25, 'runner': .45,
       'wood': .55, 'slide': .40, 'switch': .18, 'wing': .22, 'bundle': .85}


def load(name):
    a, sr = sf.read(os.path.join(HERE, name))
    if a.ndim > 1: a = a.mean(1)
    assert sr == FS, name
    return a


def onsets(a, min_gap=.12):
    """Times where the level jumps; the slices start there."""
    w = int(.01 * FS); m = len(a) // w * w
    db = 20 * np.log10(np.sqrt((a[:m].reshape(-1, w) ** 2).mean(1)) + 1e-9)
    top = db.max(); out = []; last = -1e9
    for i in range(3, len(db)):
        if db[i] > top - 30 and db[i] - db[i - 3:i].min() > 9 and (i - last) * .01 >= min_gap:
            out.append(i * .01); last = i
    if not out: out = [float(np.argmax(db)) * .01]
    return out


class Bank:
    def __init__(self):
        self.src = {k: load(f'rec{n}.wav') for k, n in REC.items()}
        self.on = {k: onsets(a) for k, a in self.src.items()}
        self.next = {k: 0 for k in REC}

    def slice(self, kind, dur=None):
        a = self.src[kind]; ons = self.on[kind]
        t = ons[self.next[kind] % len(ons)]; self.next[kind] += 1
        n = int((dur or LEN[kind]) * FS); s = max(0, int((t - .005) * FS))
        x = a[s:s + n].copy()
        if len(x) < 16: return np.zeros(16)
        fo = int(len(x) * .3); x[-fo:] *= np.linspace(1, 0, fo) ** 2
        x[:48] *= np.linspace(0, 1, 48)
        return x


def install(g):
    bank = Bank()

    def measure(fn):
        saved = g['y']; g['y'] = np.zeros_like(saved)
        fn(); seg = g['y']; g['y'] = saved
        L, R = (seg[:, 0] ** 2).sum(), (seg[:, 1] ** 2).sum()
        pan = 0. if L + R == 0 else float(np.clip((R - L) / (L + R) / .46, -1, 1))
        return float(np.abs(seg).max()), pan

    def lay(kind, at, fn, dur=None):
        peak, pan = measure(fn)
        if peak <= 0: return
        x = bank.slice(kind, dur); x = x / (np.abs(x).max() + 1e-9) * peak
        g['add'](at, x, pan)

    o_ball, o_pencil, o_paper, o_wing = g['ball'], g['pencil'], g['paper'], g['wing']
    g['ball'] = lambda at, p=.1, v=1.: lay('tap', at, lambda: o_ball(at, p, v))
    g['pencil'] = lambda at, end, level, p: lay('scribble', at, lambda: o_pencil(at, end, level, p), max(.12, (end - at) / 30))
    g['paper'] = lambda at, level, d, pan: lay('rustle', at, lambda: o_paper(at, level, d, pan))
    g['wing'] = lambda onset, volume, p, d=.15: lay('wing', onset, lambda: o_wing(onset, volume, p, d))
    # A block of v6 calls replaced by one slice: block(kind, at, fn).
    g['block'] = lambda kind, at, fn, dur=None: lay(kind, at, fn, dur)
    # The latch: his click, at the level v6's latch had, used for both locks.
    g['v7_latch'] = lambda peak: (lambda x: x / (np.abs(x).max() + 1e-9) * peak)(bank.slice('latch'))

    def voice(name, at, rms_ref, pan):
        # A gentle compressor narrows a real take's ~13 dB crest so it sits at v6's dialogue level
        # without hitting the mix's tanh guard (which garbled it); no echo on Hoody's dry takes.
        import subprocess, tempfile
        tmp = tempfile.mktemp(suffix='.wav')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(HERE, name), '-af',
                        'acompressor=threshold=-24dB:ratio=3:attack=4:release=90', '-ar', '48000', '-ac', '1', tmp], check=True)
        x, _ = sf.read(tmp); os.remove(tmp)
        x = x / (np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)) + 1e-9) * rms_ref * .75
        x = .9 * np.tanh(x / .9)
        g['add'](at, x, pan)
    g['v7_voice'] = voice
