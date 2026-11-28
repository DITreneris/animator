"""Sound for the 1.9 s collapse test: soft step, sand trickle, crumb, tik (Tomas), KRRK (cracking rock), a beat of near-silence,
the heavy THUD as FAIL goes, the rumble of the stack, Tomas's "Whoa!". Writes collapse_mix.wav (48 kHz mono)."""
import os, sys, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
SR = 48000; N = int(1.9 * SR); rng = np.random.default_rng(5)
mix = np.zeros(N + SR)
T = lambda d: np.arange(int(d * SR)) / SR
def add(t, x, g=1.0): i = int(t * SR); mix[i:i + len(x)] += x * g
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); p = 0.
    for k in range(len(x)): p = (1 - a) * x[k] + a * p; y[k] = p
    return y
def tom(n, db):
    x, sr = sf.read(f'vo/tomas/{n}.wav'); v = x[np.abs(x) > np.abs(x).max() * .05]; return x * 10 ** (db / 20) / np.sqrt(np.mean(v ** 2))
t = T(.18); add(.36, lp(rng.standard_normal(len(t)), 600) * np.exp(-t * 30) * .5)                      # the step onto stone
t = T(.7); add(.6, lp(rng.standard_normal(len(t)), 5000) * (np.sin(np.pi * t / .7) ** 2) * .05)        # sand trickle
t = T(.04); add(.87, np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 120) * .12)                         # the crumb
add(.95, tom('e_tk', -20))                                                                         # tik (Tomas)
for k in range(5):                                                                                 # KRRK: cracking rock, faster and louder
    t = T(.05); add(1.04 + k * .03, lp(rng.standard_normal(len(t)), 2500) * np.exp(-t * 70) * (.25 + k * .1))
t = T(.6); add(1.22, (np.sin(2 * np.pi * 48 * t) * np.exp(-t * 7) + lp(rng.standard_normal(len(t)), 300) * np.exp(-t * 9) * .8) * .9)   # THUD: FAIL goes
t = T(.8); add(1.3, lp(rng.standard_normal(len(t)), 220) * np.sin(np.pi * t / .8) * .7)              # the stack rumbling down
for k, tt in enumerate((1.38, 1.47, 1.58)):                                                         # stones knocking
    t = T(.15); add(tt, np.sin(2 * np.pi * (90 + 30 * k) * t) * np.exp(-t * 25) * .5)
add(1.36, tom('e_whoa', -17))                                                                       # "Whoa!"
m = mix[:N]; m = m / np.abs(m).max() * .89
f = int(.01 * SR); m[:f] *= np.linspace(0, 1, f); m[-f:] *= np.linspace(1, 0, f)
sf.write('collapse_mix.wav', m, SR); print('ok', len(m) / SR)
