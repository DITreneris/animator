"""Comfort Zone V9 - step 6: the sound (Tomas 12 Dec, "A": sound now, then check the lightning with the thunder).
Everything on the timing sheet's frames (timing_v9): 120 BPM, a beat = 15 frames, a bar = 60, 9 bars = the 540-frame loop.
  music  - synthesised (no licence): warm zone music (C Am F G, plucks, a soft pad, bass, kick and claps), darker under the rain
           (bars 5-7: A minor, filtered, sparse), warm again on ITS MEDAL, full on the card; never to zero. Tails wrap across the seam.
  voice  - Tomas's two takes (timing_v9.LINES), voiced onset on the line's frame; the music ducks under them.
  rain, crack, thunder - his recordings rec67/68/69 (sound_v9/README.md), plus a synthesised low rumble under the thunder.
  sfx    - synthesised on contact frames: card whoosh/land, the leap, slippers on, cushions, purr, sparks, clinks, roll, chime, flashes.
  python3 sound_v9.py -> sound_v9/mix_v9.wav (48 kHz stereo), cz9_v9.mp4 (the film with sound), lines_v9.json (for qa.py)"""
import os, sys, json, subprocess
import numpy as np, soundfile as sf
from scipy.signal import lfilter, butter, sosfilt, resample_poly
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import timing_v9 as T

SR = 48000; FPS = 30; NF = T.TOTAL; N = NF * SR // FPS; BEAT = 15 / FPS
rng = np.random.default_rng(9)
def tf(f): return f / FPS                                                # frame -> seconds
def Tt(d): return np.arange(int(d * SR)) / SR
def place(buf, t, x, g=1.0):
    """Add x into buf at t seconds; what runs past the end wraps to the start (the loop)."""
    i = int(round(t * SR)) % N; n = len(x)
    while n > 0:
        k = min(n, N - i); buf[i:i + k] += x[:k] * g; x = x[k:]; n -= k; i = 0
def lp(x, fc): s = butter(2, fc, 'low', fs=SR, output='sos'); return sosfilt(s, x)
def hp(x, fc): s = butter(2, fc, 'high', fs=SR, output='sos'); return sosfilt(s, x)
def load(name, a=0., b=None):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a)] + (['-t', str(b - a)] if b else []) + ['-i', os.path.join(HERE, name if '/' in name else os.path.join('sound_v9', name)), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)
def fade(x, a=.01, b=.05):
    n = len(x); e = np.ones(n); ia, ib = int(a * SR), int(b * SR)
    if ia: e[:ia] = np.linspace(0, 1, ia)
    if ib: e[-ib:] = np.linspace(1, 0, ib)
    return x * e
def norm(x): return x / (np.sqrt(np.mean(x ** 2)) + 1e-9)

# ---------------- music ----------------
music = np.zeros(N)
hz = lambda s: 261.63 * 2 ** (s / 12)
def pluck(s, d=.45):  t = Tt(d); f = hz(s); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (5 + 3 * k)) / k for k in (1, 2, 3, 4))
def pad(ss, d):       t = Tt(d); x = sum(np.sin(2 * np.pi * hz(s) * t + .3 * np.sin(2 * np.pi * .7 * t)) + .3 * np.sin(2 * np.pi * hz(s) * 2.003 * t) for s in ss); env = np.minimum(1, t / .25) * np.minimum(1, (d - t) / .3); return lp(x, 1800) * env / len(ss)
def bass(s, d=.45):   t = Tt(d); f = hz(s - 24); return np.tanh(2.2 * np.sin(2 * np.pi * f * t)) * np.exp(-t * 4)
def kick():           t = Tt(.25); return np.sin(2 * np.pi * (120 * np.exp(-t * 20) + 48) * t) * np.exp(-t * 12)
def clap():           t = Tt(.14); n = rng.standard_normal(len(t)); return hp(n, 900) * np.exp(-t * 38) * .6
def hat():            t = Tt(.05); return hp(rng.standard_normal(len(t)), 6000) * np.exp(-t * 90) * .35
def bell(s, d=1.2):   t = Tt(d); f = hz(s); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t) + .25 * np.sin(2 * np.pi * f * 5.4 * t)) * np.exp(-t * 3.2)
CH = {'C': (0, 4, 7), 'Am': (-3, 0, 4), 'F': (-7, -3, 0), 'G': (-5, -1, 2), 'Dm': (-10, -7, -3), 'E': (-8, -4, -1)}
WARM = ['C', 'Am', 'F', 'G']; DARK = ['Am', 'Dm', 'E', 'Am']
# bar -> (mood, level): bars 0-3 warm (the card, the leap, the robot takes his place, cosy); 4-6 darker (rain, lightning, the medal
# rolls to it, it takes it); 7 warm again (ITS MEDAL, the selfie, "...magic."), 8 full (his forced pose and the card)
PLAN = [('warm', .8), ('warm', 1.), ('warm', 1.), ('warm', .9), ('dark', .8), ('dark', .7), ('dark', .75), ('warm', .95), ('full', 1.1)]
for bar, (mood, lv) in enumerate(PLAN):
    t0 = bar * 4 * BEAT; prog = DARK if mood == 'dark' else WARM
    for beat in range(4):
        ch = CH[prog[beat]]; t = t0 + beat * BEAT
        place(music, t, pad([s + 12 for s in ch], BEAT * 1.05), .35 * lv)
        place(music, t, bass(ch[0] + 12 if mood != 'dark' else ch[0], BEAT * .95), .55 * lv)
        if mood == 'dark':
            if beat in (0, 2): place(music, t, kick(), .45 * lv)
            place(music, t + BEAT / 2, lp(pluck(ch[(beat + 1) % 3] + 12, .5), 1500), .22 * lv)
        else:
            place(music, t, kick(), .7 * lv)
            if beat in (1, 3): place(music, t, clap(), .5 * lv)
            for j in range(2): place(music, t + j * BEAT / 2, hat(), .5 * lv)
            for j, s in enumerate((ch[0], ch[2], ch[1] + 12, ch[2])):
                place(music, t + j * BEAT / 4, pluck(s + 12, .3), (.28 if mood == 'warm' else .38) * lv)
    if mood == 'full':
        for s in (12, 16, 19, 24): place(music, t0, bell(s + 12, 2.0), .12)
music = music / np.abs(music).max()

def motivational():
    """(Tomas 12 Dec: 'more motivational, with a beat and bass') MUSIC=B: four on the floor, a pumping eighth-note bass, claps on 2 and 4,
    offbeat hats, bright chord stabs and a rising lead on I-V-vi-IV (C G Am F). Rain bars 4-6: half-time, filtered, the bass held low;
    bar 7: a snare build back up; bar 8: the full drop with the lead on the card. Wraps across the seam like the first bed."""
    m = np.zeros(N); PROG = ['C', 'G', 'Am', 'F']
    def saw(f, t): return sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 9))
    def stab(ss, d=.22): t = Tt(d); x = sum(saw(hz(s) * dt, t) for s in ss for dt in (1., 1.006, .994)); return lp(x, 3200) * np.exp(-t * 9) / len(ss) / 3
    def sub(s, d=.23): t = Tt(d); f = hz(s - 24); return np.tanh(3 * (np.sin(2 * np.pi * f * t) + .3 * saw(f, t))) * np.minimum(1, t / .008) * np.exp(-t * 5)
    def lead(s, d=.2): t = Tt(d); f = hz(s + 12); return lp(saw(f, t) + saw(f * 1.005, t), 4500) * np.exp(-t * 10) * .5
    def snare(): t = Tt(.16); return hp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 26) * .6 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * .5
    def riser(d): t = Tt(d); n_ = hp(rng.standard_normal(len(t)), 2000); return n_ * (t / d) ** 2 * .5
    LEAD = [0, 4, 7, 12, 7, 4, 7, 12]
    for bar in range(9):
        t0 = bar * 4 * BEAT; dark = bar in (4, 5, 6); full = bar in (1, 2, 8); lv = .8 if bar in (0, 3) else (.7 if dark else 1.)
        for beat in range(4):
            ch = CH[PROG[beat]] if not dark else CH[['Am', 'F', 'Am', 'G'][beat]]; t = t0 + beat * BEAT
            if dark:
                if beat in (0, 2): place(m, t, kick(), .8)
                if beat == 2: place(m, t, snare(), .35)
                place(m, t, lp(sub(ch[0] + 12, BEAT * .95), 400), .7); place(m, t, pad([x + 12 for x in ch], BEAT * 1.05), .3)
                if bar == 6: [place(m, t + j * BEAT / 4, snare(), .12 + .05 * (beat * 4 + j) / 4) for j in range(4 if beat > 1 else 2)]   # the build
            else:
                place(m, t, kick(), 1.0 * lv); place(m, t + BEAT / 2, hat(), .7 * lv)
                if beat in (1, 3): place(m, t, clap(), .7 * lv); place(m, t, snare(), .3 * lv)
                for j in range(2): place(m, t + j * BEAT / 2, sub(ch[0] + 12), (.85 if j else .55) * lv)                       # the off-beat louder: it pumps
                place(m, t + BEAT / 2, stab([x + 12 for x in ch]), .55 * lv); place(m, t, stab([x + 12 for x in ch]), .3 * lv)
                if full:
                    for j in range(2): place(m, t + j * BEAT / 2, lead(ch[0] + LEAD[(beat * 2 + j) % 8]), .5)
        if bar in (0, 6): place(m, t0 + 2 * BEAT, riser(2 * BEAT), .5)
    return m / np.abs(m).max()
if os.environ.get('MUSIC') == 'B': music = motivational()

# ---------------- voice ----------------
def atempo(x, k):
    import tempfile; t1 = tempfile.mktemp(suffix='.wav'); t2 = tempfile.mktemp(suffix='.wav'); sf.write(t1, x, SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', t1, '-af', 'atempo=%.3f' % k, t2], check=True); y, _ = sf.read(t2); return y
def motto_variant(v, x, a):
    """rec70 words (s in the file): Leave 1.21-1.50, your 1.50-1.89, comfort 2.00-2.60, zone 2.73-3.45."""
    i = lambda t: int((t - a) * SR)
    if v == 'B':                                                        # 'your' 30 % shorter, the gap after it closed a little
        return np.concatenate([x[:i(1.50)], atempo(x[i(1.50):i(1.89)], 1.45), x[i(1.93):]])
    if v == 'C':                                                        # the other take, rec71 (faster, 'leave your' in one breath)
        return load('tomas_rec71_motto.m4a', .75, 2.9)
    if v == 'D':                                                        # 'your' clearer: presence +6 dB (2-5 kHz), the low end down, a little louder
        w = x[i(1.50):i(1.89)].copy(); pres = hp(lp(w, 5000), 2000); w = hp(w, 180) + 1.0 * pres
        w *= 1.25; fadein = np.minimum(1, np.arange(len(w)) / 240.); w = w * fadein * fadein[::-1]
        return np.concatenate([x[:i(1.50)], w, x[i(1.89):]])
    return x
voice = np.zeros(N); lines = []
for L in T.LINES:
    a, b = L['take']; x = load(L['file'], a, b); hop = SR // FPS
    if L['name'] == 'motto': x = motto_variant(os.environ.get('MOTTO', 'B'), x, a)   # (Tomas 12 Dec: 'your' sounded worst; he took B: 'your' 30 % shorter)
    rms = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)]); on = np.where(rms > rms.max() * .12)[0]
    x = x[max(0, on[0] * hop - int(.02 * SR)):(on[-1] + 1) * hop + int(.25 * SR)]                     # the voiced part, 60 ms of breath before it
    x = hp(x, 90); x = fade(norm(x) * .12 * 10 ** (float(os.environ.get('VOICE_DB', 0)) / 20), .02, .12)   # VOICE_DB: the +-1 dB robustness test
    place(voice, tf(L['start']) - .02, x)
    sf.write(os.path.join(HERE, 'sound_v9', 'line_%s.wav' % L['name']), x.astype(np.float32), SR)   # the mouth (motion_v9) reads this exact clip
    lines.append(dict(name=L['name'], start=round(tf(L['start']) - .02, 2), dur=round(len(x) / SR, 2), text=L['text']))
duck = np.convolve((np.abs(voice) > .005).astype(float), np.ones(int(.4 * SR)) / int(.4 * SR), 'same')
duck = 1 - .7 * np.clip(duck * 3, 0, 1)

# ---------------- weather ----------------
weather = np.zeros(N)
rain = load('tomas_rec67_rain.m4a', 5.0, 12.5)                            # the steady part (the burst at 12.7 s is the crack, below)
rain = norm(hp(rain, 300)) * .035
env = np.zeros(N); fr = np.arange(N) / SR * FPS
env = np.clip((fr - 244) / 12, 0, 1) * np.clip((522 - fr) / 14, 0, 1)    # comes up with the drops (246-256), goes under the card
r = np.tile(rain, N // len(rain) + 2)[:N]; rainbed = r * env              # ducked under his voice in the mix (with it at full level ASR heard 'Imagine')
crack = norm(hp(load('tomas_rec67_rain.m4a', 12.7, 13.9), 200)) * .16
place(weather, tf(269), fade(crack, .002, .3))
thunder = load('tomas_rec69_thunder.m4a', .1, 2.1); thunder = resample_poly(thunder, 2, 1); thunder = lp(norm(thunder), 900) * .14   # half speed: an octave down
place(weather, tf(272), fade(thunder, .05, .6))
tail = load('tomas_rec68_rumble.m4a', 6.3, 10.1); tail = lp(norm(resample_poly(tail, 2, 1)), 500) * .07
place(weather, tf(300), fade(tail[:int(3.2 * SR)], .4, 1.6))           # the tail dies before 'magic' (14.6 s): under it, the rumble made ASR hear 'Imagine'
t = Tt(3.0); low = lp(rng.standard_normal(len(t)), 70) ; low = norm(low) * np.exp(-t * 1.1) * np.minimum(1, t / .08) * .12   # the low end the recordings lack
place(weather, tf(271), low)

# ---------------- sfx ----------------
sfx = np.zeros(N)
def whoosh(d=.45, up=True):
    t = Tt(d); n = rng.standard_normal(len(t)); f = np.linspace(400, 3000, len(t)) if up else np.linspace(3000, 300, len(t)); y = np.zeros_like(n)
    for i in range(0, len(n), 480): y[i:i + 480] = lp(n[i:i + 480], f[i])
    return y * np.sin(np.pi * t / d) ** 2 * .5
def thud(f0=90, d=.18): t = Tt(d); return np.sin(2 * np.pi * (f0 + 60 * np.exp(-t * 40)) * t) * np.exp(-t * 22)
def pop(f0=600, d=.08): t = Tt(d); return np.sin(2 * np.pi * f0 * (1 + 2 * np.exp(-t * 60)) * t) * np.exp(-t * 45)
def soft(d=.12): t = Tt(d); return lp(rng.standard_normal(len(t)), 700) * np.exp(-t * 30)
def clink(f=2400, d=.4): t = Tt(d); return (np.sin(2 * np.pi * f * t) + .6 * np.sin(2 * np.pi * f * 2.4 * t) + .3 * np.sin(2 * np.pi * f * 3.9 * t)) * np.exp(-t * 11)
def spark(d=.12): t = Tt(d); return hp(rng.standard_normal(len(t)), 3000) * (rng.random(len(t)) > .7) * np.exp(-t * 25)
def click(): t = Tt(.05); return hp(rng.standard_normal(len(t)), 4500) * np.exp(-t * 140)          # a thin shutter tick (a fuller click before 'magic' read as 'I-magine')
def purr(d=1.0): t = Tt(d); return lp(rng.standard_normal(len(t)), 220) * (.5 + .5 * np.sin(2 * np.pi * 24 * t)) * np.sin(np.pi * t / d)
def roll(d): t = Tt(d); return (hp(rng.standard_normal(len(t)), 1500) * (.6 + .4 * np.sin(2 * np.pi * np.linspace(18, 4, len(t)) * t))) * np.linspace(1, .2, len(t)) * .25
EV = [(14, whoosh(.5), .7), (108, whoosh(.35), .35), (110, soft(), .6), (124, thud(80), .9), (128, soft(), .5),
      (183, pop(500), .5), (184, pop(420), .5), (206, whoosh(.25), .2), (211, thud(70, .25), .6), (211, soft(.2), .4),
      (231, soft(.25), .35), (245, soft(), .35), (246, purr(1.4), .35),
      (270, spark(), .5), (284, spark(), .45), (284, pop(1400, .05), .3),
      (305, clink(2300), .6), (305, thud(140, .1), .4), (315, clink(2600, .25), .35), (315, roll(.6), 1), (332, clink(2000, .15), .25),
      (362, whoosh(.2, False), .25), (371, thud(110, .12), .55), (390, soft(.08), .3), (404, bell(31, 1.2), .25), (404, bell(36, 1.0), .15),
      (413, clink(2800, .3), .35), (423, whoosh(.2), .25), (433, thud(70, .2), .5), (433, soft(.2), .35), (434, soft(.15), .25), (452, purr(1.0), .15),
      (436, click(), .35), (436, clink(3200, .15), .3), (492, click(), .8), (484, whoosh(.15), .2), (510, whoosh(.5, False), .6), (525, thud(120, .15), .6), (525, soft(.1), .5)]
for f, x, g in EV: place(sfx, tf(f), x, g)

# ---------------- mix ----------------
duck_r = 1 - .8 * (1 - duck) / .7                                    # the rain dips ~8 dB under a line
mix = music * (.2 if os.environ.get('MUSIC') == 'B' else .16) * duck + voice + weather + rainbed * duck_r + sfx * .2
st = np.stack([mix, mix], 1)
st[:, 0] += rainbed * duck_r * .15; st[:, 1] -= rainbed * duck_r * .15                   # the rain a little wider than the rest
sf.write(os.path.join(HERE, 'sound_v9', 'raw_v9.wav'), st.astype(np.float32), SR)

# loudness: measure, set the gain for -14.8 LUFS, then a limiter at -4.4 dBFS, 4x oversampled (AAC overshoot stays under the -1 dBTP gate)
import re
raw = os.path.join(HERE, 'sound_v9', 'raw_v9.wav'); out_wav = os.path.join(HERE, 'sound_v9', 'mix_v9.wav')
def lufs(p):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1])
gain = -14.8 - lufs(raw)
for k in range(3):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'volume=%.2fdB,aresample=192000,alimiter=limit=0.6:attack=1:release=60:level=false,aresample=48000' % gain, '-ar', '48000', out_wav], check=True)
    gain += -14.8 - lufs(out_wav)
film = os.path.join(HERE, 'cz9_v9%s.mp4' % ('_music' + os.environ['MUSIC'] if os.environ.get('MUSIC') else ''))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(HERE, 'cz9_motion.mp4'), '-i', out_wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', film], check=True)
json.dump(lines, open(os.path.join(HERE, 'lines_v9.json'), 'w'), indent=1)
print('mix ok:', film, lines)
