import numpy as np, subprocess, wave, os
R = 48000
N = int(14.5 * R)
out = np.zeros(N)
rng = np.random.default_rng(42)
# Low room bed so no 100 ms window sits in digital silence.
t = np.arange(N) / R
room = rng.normal(0, 1, N)
room = np.convolve(room, np.ones(48) / 48, 'same')
room *= 0.012
out += room

def add(frame, dur, hz, end, vol, kind='hit'):
    i = int(frame * R / 30)
    t = np.arange(min(len(out) - i, int(dur * R))) / R
    u = t / dur
    ph = 2 * np.pi * np.cumsum(hz + (end - hz) * u) / R
    env = np.minimum(1, t / .005) * np.minimum(1, (dur - t) / .018)
    raw = np.sin(ph)
    n = rng.normal(size=len(u))
    if kind == 'hit': raw = (raw + .1 * n) * np.exp(-5 * u)
    if kind == 'chime': raw = (raw + .44 * np.sin(ph * 2.67) + .13 * np.sin(ph * 4.55)) * np.exp(-4 * u)
    if kind == 'hon': raw = np.tanh(2.4 * (raw + np.sin(ph * 1.235) + .34 * np.sin(ph * 3.1))) * np.minimum(1, t / .015)
    if kind == 'cloth': raw = np.convolve(n, np.ones(24) / 5, 'same') * np.sin(np.pi * u) ** 2
    if kind == 'breath': raw = (np.tanh(2 * np.sin(ph + .24 * np.sin(106 * t))) + .35 * np.sin(2 * ph) + np.convolve(n, np.ones(64) / 8, 'same') * .55) * np.sin(np.pi * u) ** 1.4
    if kind == 'servo': raw = (raw + .36 * np.sin(ph * 2)) * np.sin(np.pi * u)
    out[i:i + len(t)] += env * vol * raw

def load_wav(path):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'])
    v = np.frombuffer(raw, dtype='<f4').copy()
    if v.size == 0:
        raise SystemExit('empty VO: ' + path)
    peak = float(np.max(np.abs(v)))
    if peak < 1e-4:
        raise SystemExit('silent VO: ' + path)
    return v / peak

def place(path, start_s, gain=0.69):
    v = load_wav(path)
    i = int(start_s * R)
    n = min(len(v), N - i)
    out[i:i + n] += gain * v[:n]
    return n / R

HERE = os.path.dirname(os.path.abspath(__file__))
SEVEN_START = 0.00
PROMISE_START = 0.70
seven_dur = place(os.path.join(HERE, 'vo', 'seven.wav'), SEVEN_START)
promise_dur = place(os.path.join(HERE, 'vo', 'promise.wav'), PROMISE_START)

# Mouth follows the opening envelope, including the new VO timing.
open_n = 36 * 1600
amps = np.sqrt(np.mean(out[:open_n].reshape(36, -1) ** 2, axis=1))
amps = np.convolve(amps, [.16, .68, .16], 'same')
peak_a = max(float(np.max(amps)), 1e-6)
with open(os.path.join(HERE, 'lips.py'), 'w') as script:
    script.write('mouth_track=' + str([round(float(min(1, a / peak_a * 1.12)), 2) if a > .026 else 0 for a in amps]) + '\n')

for f in [3, 13, 22, 65, 75, 92, 116, 148, 162, 183, 213, 225, 230, 236, 242, 248, 263, 276, 283, 298, 343]:
    add(f, .22, 0, 0, .056, 'cloth')
for f in (44, 45): add(f, .06, 1100, 230, .19)
for f in (56, 62): add(f, .32, 1560, 1550, .19, 'chime')
for f in (71, 76, 80): add(f, .07, 0, 0, .06, 'cloth')
add(94, .58, 180, 479, .055, 'servo')
add(113, .25, 610, 140, .09, 'servo')
add(122, .37, 149, 42, .48)
add(123, .19, 0, 0, .074, 'cloth')
add(126, .2, 88, 42, .25)
for f, h in [(153, 405), (175, 335)]: add(f, .22, h, h * .91, .195, 'hon')
add(181, .33, 830, 95, .09, 'servo')
for f in (197, 208, 218, 226, 233, 239, 245, 264, 276, 286, 342, 360, 399): add(f, .18, 188, 61, .19)
add(264, .35, 234, 44, .48)
add(265, .19, 770, 1120, .094, 'servo')
add(296, .31, 321, 740, .078, 'servo')
add(341, .73, 0, 0, .084, 'cloth')
add(375, .1, 522, 635, .046, 'servo')
add(313, .17, 0, 0, .042, 'cloth')
add(118, .25, 0, 0, .108, 'cloth')
add(217, .23, 0, 0, .083, 'cloth')
for f in (400, 419):
    add(f, .51, 105, 66, .245, 'breath')
    add(f + 1, .28, 455, 282, .108, 'servo')

# Soft peak safety before the linear master. Do not loudnorm here.
peak = float(np.max(np.abs(out)))
if peak > 0.95:
    out *= 0.95 / peak

with wave.open(os.path.join(HERE, 'mix.wav'), 'wb') as w:
    w.setparams((1, 2, R, 0, 'NONE', ''))
    w.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())

print('seven_dur', round(seven_dur, 3), 'promise_dur', round(promise_dur, 3))
