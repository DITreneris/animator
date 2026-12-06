"""Perfect Trip mix: per-place ambience, MY AI's telescoping clicks, the shutter and the stamp thunk on every photo,
Hoody's shuffle back, the camel's rope, a flourish on Rome, the voices from render.VO. Writes mix.wav (mono 48 kHz, exactly NF frames)."""
import os, sys, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import render as R
SR = 48000; N = R.NF * SR // 30
T0 = [a / 30 for fn, a, b in R.SHOTS]
I = {fn.__name__: i for i, (fn, a, b) in enumerate(R.SHOTS)}            # shots by name, so a new shot can't shift the cues
AT = lambda name: T0[I[name]]
rng = np.random.default_rng(7)
vo = np.zeros(N); fx = np.zeros(N); amb = np.zeros(N)
T = lambda d: np.arange(int(d * SR)) / SR
def add(buf, t, x, g=1.0):
    i = int(t * SR); x = x[:max(0, N - i)]; buf[i:i + len(x)] += x * g
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); p = 0.
    for i in range(len(x)): p = (1 - a) * x[i] + a * p; y[i] = p
    return y
def load(p): x, sr = sf.read(p); assert sr == SR; return x / np.abs(x).max()
midi = lambda n: 440 * 2 ** ((n - 69) / 12)

# ---- ambience per place: birds (Pisa, Paris), desert wind (Giza), a city square (Rome)
place_of = ['park', 'pisa', 'pisa', 'pisa', 'pisa', 'paris', 'paris', 'giza', 'giza', 'rome', 'rome', 'park', 'park']
noise = lp(rng.standard_normal(N), 600)
for i, (fn, a, b) in enumerate(R.SHOTS):
    t0, t1 = a / 30, b / 30; seg = slice(int(t0 * SR), int(t1 * SR)); pl = place_of[i]
    amb[seg] += noise[seg] * (.05 if pl == 'giza' else .02)
    if pl in ('pisa', 'paris', 'park'):
        t = t0 + .2
        while t < t1 - .2:
            d = rng.uniform(.06, .12); tt = T(d); f0 = rng.uniform(3200, 4600)
            add(amb, t, np.sin(2 * np.pi * (f0 * tt + rng.uniform(-9000, 9000) * tt ** 2)) * np.sin(np.pi * tt / d), .03); t += rng.uniform(.4, 1.2)
    if pl == 'rome':
        amb[seg] += lp(rng.standard_normal(seg.stop - seg.start), 900) * .03                # murmur

# ---- MY AI's arm telescoping out: a click per section (Pisa shot 1 from frame 16, Paris shot 3 from frame 36)
def clicks(t, n=3, gap=.16):
    for k in range(n):
        tt = T(.05); add(fx, t + k * gap, np.sin(2 * np.pi * (2400 - 300 * k) * tt) * np.exp(-tt * 90) + rng.standard_normal(len(tt)) * np.exp(-tt * 120) * .4, .25)
clicks(AT('s_pisa') + 18 / 30); clicks(AT('s_paris') + 50 / 30, gap=.12)

# ---- every photo: the shutter (click + whirr), then the stamp's thunk
def shutter(t):
    tt = T(.04); add(fx, t, rng.standard_normal(len(tt)) * np.exp(-tt * 140), .45)
    tt = T(.12); add(fx, t + .05, np.sin(2 * np.pi * 900 * tt) * np.exp(-tt * 40) * .5 + lp(rng.standard_normal(len(tt)), 2000) * .4, .25)
def thunk(t):
    tt = T(.18); add(fx, t, np.sin(2 * np.pi * 110 * tt) * np.exp(-tt * 30) + lp(rng.standard_normal(len(tt)), 400) * np.exp(-tt * 40), .5)
for nm in ('s_pisa_photo', 's_paris_photo', 's_giza_photo', 's_rome'):
    shutter(AT(nm)); thunk(AT(nm) + 6 / 30)

# ---- Hoody shuffling back (Paris), the rope creaking (Giza)
for k in range(8): tt = T(.06); add(fx, AT('s_paris') + (14 + k * 5) / 30, lp(rng.standard_normal(len(tt)), 700) * np.exp(-tt * 50), .25)
tt = T(.5); add(fx, AT('s_giza') + (round(R.WHOA_AT * 30) + 1) / 30, np.sin(2 * np.pi * (150 * tt + 30 * np.sin(2 * np.pi * 5 * tt))) * np.sin(np.pi * tt / .5) * (1 + .4 * np.sign(np.sin(2 * np.pi * 33 * tt))), .12)

# ---- Rome: a short flourish as the label switches; the reveal is near silence
for k, n in enumerate([72, 76, 79, 84]):
    tt = T(.9); add(fx, AT('s_rome') + 14 / 30 + k * .06, np.exp(-tt * 3) * np.sin(2 * np.pi * midi(n) * tt), .12)

# ---- MY AI pops up from behind the bench (a springy boing); her phone turns (a soft swish)
tt = T(.3); add(fx, AT('s_invite') + 76 / 30, np.sin(2 * np.pi * (300 * tt + 500 * tt ** 2)) * np.exp(-tt * 9), .18)
tt = T(.2); add(fx, AT('s_after') + 62 / 30, lp(rng.standard_normal(len(tt)), 3000) * np.sin(np.pi * tt / .2), .12)

DUCK = float(os.environ.get('DUCK', '.85'))
BRK = float(os.environ.get('BRK', '1'))                                   # 1 = no break (a silent break left MORE! alone and ASR heard 'Why?')
MUSIC = os.environ.get('MUSIC', 'drive')                                # v4 (Tomas: "no dynamics, slow, dull - change the music"): 'drive'; 'piano' = v1-v3
if MUSIC == 'piano':
    # ---- the memory: a gentle piano with warm strings, 80 bpm, from the title card to the Rome photo; it swells on Rome, then fades
    mus = np.zeros(N)
    beat = 60 / 80; m0 = AT('s_title'); rome = AT('s_rome'); m1 = AT('s_after') + .8
    def piano(fr, d, v=1.0):
        t = T(d); e = np.exp(-t * 2.4) * np.minimum(1, t * 300)
        return v * e * (np.sin(2 * np.pi * fr * t) + .4 * np.sin(4 * np.pi * fr * t) * np.exp(-t * 4) + .15 * np.sin(6 * np.pi * fr * t) * np.exp(-t * 7))
    def strings(fr, d):
        t = T(d); e = np.minimum(1, t / .6) * np.minimum(1, (d - t) / .5)
        x = sum(np.sin(2 * np.pi * fr * (1 + det) * k * t + k) / k for det in (-.0023, .0023) for k in range(1, 7))
        return lp(e * x, 1400) * .5
    CHORDS = [(48, 52, 55), (45, 48, 52), (41, 45, 48), (43, 47, 50)]          # C, Am, F, G - an original line on top
    MEL = [67, 72, 76, 74, 72, 69, 67, None, 65, 69, 72, 71, 67, None, 74, None]   # two bars of melody, eighth notes, repeating
    t, k = m0, 0
    while t < m1:
        bar = int((t - m0) / (4 * beat)); ch = CHORDS[bar % 4]
        if (k % 8) == 0:
            for n in ch: add(mus, t, strings(midi(n + 12), 4 * beat + .4), .09)
            add(mus, t, piano(midi(ch[0] - 12), 2.5), .22)                   # the bass note
        arp = [ch[0], ch[1], ch[2], ch[1] + 12][k % 4]
        add(mus, t, piano(midi(arp + 12), 1.4), .10)                          # the arpeggio, quiet
        n = MEL[k % len(MEL)]
        if n and (k // len(MEL)) % 2 == 1: add(mus, t, piano(midi(n), 1.6), .16)   # the tune comes in on the second pass
        t += beat / 2; k += 1
    gain = np.interp(np.arange(N) / SR, [0, m0, m0 + 1.2, rome, rome + 1.6, m1 - .6, m1, N / SR], [0, 0, 1, 1, 1.9, 1.2, 0, 0])
    mus *= gain * .55                                                    # about 5 dB down: a bed under the scene, not over it (Tomas: 'a bit loud')
else:
    # ---- a driving loop: 14 bars at 123.5 bpm fill the film exactly, drawn circularly so the loop point has no seam; a bar starts on the
    # title card (4.0 s), where the drop lands. Bench (open and end): filtered groove, no kick. The trip: four-on-the-floor, claps, offbeat
    # bass pumping against the kick, chord stabs, a hook; a riser into the drop; a whoosh on every swipe, a hit on every gag.
    mus = np.zeros(N); TT = N / SR
    beat = TT / 56; bar = 4 * beat; off = AT('s_title') % bar
    def addc(buf, t, x, g=1.0):
        i = int(round((t % TT) * SR)); n = len(x); k = min(n, N - i); buf[i:i + k] += x[:k] * g
        if n > k: buf[:n - k] += x[k:] * g
    drop0, drop1 = AT('s_title'), AT('s_after')
    trip = lambda t: drop0 - 1e-6 <= (t % TT) < drop1 - 1e-6
    def saw(fr, d, bright=8):
        t = T(d); return sum(np.sin(2 * np.pi * fr * k * t) / k for k in range(1, bright))
    kick = (lambda t: np.sin(2 * np.pi * (45 * t + 75 / 18 * (1 - np.exp(-18 * t)))) * np.exp(-t * 9))(T(.32))
    kick[:int(.004 * SR)] += rng.standard_normal(int(.004 * SR)) * .5           # v4 (Tomas: "more rhythm and bass"): a click so the kick cuts through
    kick = np.tanh(kick * 1.8) / np.tanh(1.8)
    ohat = rng.standard_normal(int(.18 * SR)); ohat = (ohat - lp(ohat, 7000)) * np.exp(-T(.18) * 16)
    shk = rng.standard_normal(int(.03 * SR)); shk = (shk - lp(shk, 5000)) * np.exp(-T(.03) * 120)
    clap = lp(rng.standard_normal(int(.16 * SR)), 3500) * np.exp(-T(.16) * 28); clap = clap - lp(clap, 900)
    hat = rng.standard_normal(int(.05 * SR)); hat = (hat - lp(hat, 6000)) * np.exp(-T(.05) * 90)
    CH = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]          # Am F C G
    HOOK = [76, 74, 72, 74, 76, 79, 76, 74]
    bass_b = np.zeros(N); stabs = np.zeros(N); top = np.zeros(N); drums = np.zeros(N)
    for n16 in range(56 * 4):                                              # v4: a sixteenth shaker everywhere, accented on the beat
        t = off + n16 * beat / 4; addc(drums, t, shk, (.10 if n16 % 2 else .16) * (1 if trip(t) else .7))
    for n in range(56 * 2):                                                # eighth notes, around the circle
        t = off + n * beat / 2; bi = n // 2; br = bi // 4; ch = CH[br % 4]; on_trip = trip(t)
        if n % 2 == 0: addc(drums, t, kick, 1.0 if on_trip else .55)      # v4: the kick runs on the bench too (softer), four on the floor everywhere
        if n % 8 in (2, 6): addc(drums, t, clap, .6 if on_trip else .3)
        if n % 2 == 1: addc(drums, t, ohat if on_trip else hat, .2 if on_trip else .16)
        e = np.exp(-T(beat / 2) * 5)                                       # v4: a rolling eighth bass, octave jump on the offbeat, plus a sine sub
        pb = ch[0] - 24 + (12 if n % 2 == 1 else 0); tt = T(beat / 2)
        bx = lp(saw(midi(pb), beat / 2, 6), 1100 if on_trip else 600) * .8 + np.sin(2 * np.pi * midi(ch[0] - 24) * tt) * .9
        addc(bass_b, t, np.tanh(bx * e * 1.5), .55 if on_trip else .42)
        if on_trip and n % 8 in (3, 6):                                    # chord stabs on the syncopation
            d = .22; e = np.exp(-T(d) * 14)
            addc(stabs, t, sum(lp(saw(midi(p + 12), d, 6), 2600) for p in ch) * e, .09)
        if on_trip and br % 2 == 1:                                        # the hook, every other bar
            p = HOOK[n % 8]; d = beat / 2 * .9; tt = T(d)
            addc(top, t, np.sin(2 * np.pi * midi(p) * tt) * np.exp(-tt * 7) * (1 + .3 * np.sin(2 * np.pi * 5.5 * tt)), .12)
    pump = np.ones(N)                                                      # sidechain: everything but the drums ducks after each trip kick
    for n in range(56):
        t = off + n * beat
        if trip(t):
            i = int(round((t % TT) * SR)); w = int(beat * SR); env = 1 - .65 * np.exp(-np.arange(w) / (.07 * SR))
            k = min(w, N - i); pump[i:i + k] *= env[:k]
    mus = drums + (bass_b + stabs + top) * pump
    rz = T(1.1); addc(mus, drop0 - 1.1, lp(rng.standard_normal(len(rz)), 5000) * (rz / 1.1) ** 2 * .35)   # the riser into the drop
    def whoosh(t):
        tt = T(.3); x = rng.standard_normal(len(tt)); x = (lp(x, 4000) - lp(x, 600)) * np.sin(np.pi * tt / .3) ** 2; addc(fx, t - .3, x, .35)   # ends on the cut (on top it masked MORE!)
    for nm in ('s_paris', 's_rome_act'): whoosh(AT(nm))                 # (Giza: the band stops on the cut instead)
    def hit(t, g=.5):
        tt = T(.35); addc(fx, t, (np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 10) + lp(rng.standard_normal(len(tt)), 1500) * np.exp(-tt * 25) * .5), g)
    for t in R.PUNCH_TIMES()[:2] + R.PUNCH_TIMES()[3:]: hit(t)   # (no hit on the yank: it is the band's slam back in, and a hit there masked MORE!)
    g0, g1 = AT('s_giza') - .02, AT('s_giza') + (round(R.WHOA_AT * 30) - 1) / 30   # a break: the band stops for "MORE!",
    brk = np.ones(N); i0, i1 = int(g0 * SR), int(g1 * SR); f_ = int(.03 * SR)         # then slams back on the camel's yank
    brk[i0:i1] = BRK; brk[i0 - f_:i0] = np.linspace(1, BRK, f_); brk[i1:i1 + f_] = np.linspace(BRK, 1, f_)
    mus *= .45 * brk
# ---- voices
for f, shot, off, g in R.VO: add(vo, T0[shot] + round(off * 30) / 30, load(f'vo/{f}.wav'), g)

w = int(.03 * SR); e = np.clip(np.convolve(np.abs(vo), np.ones(w) / w, 'same') * 10, 0, 1)
s = np.zeros(N); p = 0.; rl = np.exp(-1 / (.2 * SR))
for i in range(N): p = e[i] if e[i] > p else p * rl; s[i] = p
out = vo + amb * (1 - .8 * s) + fx + mus * (1 - (DUCK if MUSIC != 'piano' else .75) * s)
out = out / np.abs(out).max() * .9
fd = int(.02 * SR); ramp = np.linspace(0, 1, fd); out[:fd] *= ramp; out[-fd:] *= ramp[::-1]   # v3 loop: both ends fade through zero, so the wrap never clicks; the last voice ends .47 s before the end, the first starts at .07 s
sf.write('mix.wav', out, SR, subtype='PCM_16'); print('mix ok', round(len(out) / SR, 2), 's')
