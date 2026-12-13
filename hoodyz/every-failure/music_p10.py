"""Every Failure music p10 (29 Nov): a parody "motivational" bed, synthesised (no licence): 106 BPM (a beat = 17 frames, 20 beats = the
340-frame loop). Plucks + bass + claps build through the montage, a fanfare on the hero pose, a hard stop for the push-in (the joke's
silence), a sneaky pizzicato while he grabs BROKE, a snare roll into the jump, nothing over the freeze, a tumbling run on the collapse,
two sad notes for the new FAIL, and a pickup into frame 0. Writes music_p10.wav (mono 48 kHz, NF frames; tails wrap across the loop)."""
import os, numpy as np, soundfile as sf
from scipy.signal import lfilter
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
NF = 340; SR = 48000; N = NF * SR // 30; BEAT = 17 / 30
rng = np.random.default_rng(7); m = np.zeros(N)
T = lambda d: np.arange(int(d * SR)) / SR
def add(t, x, g=1.0):
    i = int(t * SR) % N; n = len(x); end = min(N, i + n); m[i:end] += x[:end - i] * g
    if i + n > N: m[:i + n - N] += x[end - i:] * g
def lp(x, fc): a = np.exp(-2 * np.pi * fc / SR); return lfilter([1 - a], [1, -a], x)
hz = lambda s: 261.63 * 2 ** (s / 12)                      # semitones from middle C
def pluck(s, d=.5, g=1.):  t = T(d); f = hz(s); return sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (5 + 3 * k)) / k for k in (1, 2, 3, 4)) * g
def pizz(s, g=1.):         t = T(.18); f = hz(s); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 28) * g
def bass(s, d=.4):         t = T(d); f = hz(s - 24); return np.tanh(2 * np.sin(2 * np.pi * f * t)) * np.exp(-t * 6) * .8
def brass(s, d, g=1.):     t = T(d); f = hz(s); env = np.minimum(1, t / .04) * np.exp(-np.maximum(0, t - d + .25) * 14); return lp(sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 7)), 2200) * env * g
def kick():                t = T(.22); return np.sin(2 * np.pi * (110 * np.exp(-t * 18) + 45) * t) * np.exp(-t * 14)
def clap():                t = T(.12); return (rng.standard_normal(len(t)) - lp(rng.standard_normal(len(t)), 900)) * np.exp(-t * 45) * .5
def snare(g=1.):           t = T(.09); return (rng.standard_normal(len(t)) * np.exp(-t * 50) * .5 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 40) * .4) * g
def cym():                 t = T(.9); return (rng.standard_normal(len(t)) - lp(rng.standard_normal(len(t)), 4000)) * np.exp(-t * 5) * .5
b = lambda k: k * BEAT
CH = {'C': (0, 4, 7), 'G': (-5, 2, 7), 'Am': (-3, 0, 4), 'F': (-7, 0, 5)}
# beats 0-3: the hook - only a bass note and two shy plucks (his line carries it)
add(b(0), bass(0), .7); add(b(2), pluck(7, .4), .35); add(b(3), pluck(12, .4), .35)
# beats 4-7 (frames 68-136 are beats 4-8): the montage builds: C G, eighth-note plucks, kick on each beat, claps from beat 3
for k, ch in ((2, 'C'), (3, 'C'), (4, 'G'), (5, 'G')):
    add(b(k), kick(), .8); add(b(k), bass(CH[ch][0] + 12), .8)
    for j in range(2): add(b(k + j / 2), pluck(CH[ch][j % 3] + 12, .35), .5 + .08 * k)
    if k >= 3: add(b(k + .5), clap(), .5)
# beats 5.2-8: the hero pose (frame 88): fanfare F -> G -> C, held
for s in CH['F']: add(b(5.2), brass(s + 12, BEAT * 1.0), .22)
for s in CH['G']: add(b(6.2), brass(s + 12, BEAT * 1.0), .24)
for s in (0, 4, 7, 12): add(b(7.2), brass(s + 12, BEAT * 1.6), .26)
for k in (6, 7, 8): add(b(k), kick(), .8); add(b(k + .5), clap(), .55)
# beats 8-10.5: the robot trots through his fanfare: bouncy plucks; the medal (frame 167): a bright C6 chord
for k in (8, 9): 
    add(b(k), bass(0 if k == 8 else -5 + 12), .8)
    for j in range(4): add(b(k + j / 4), pluck((0, 7, 12, 16)[j] + 12, .2), .5)
add(b(9.8), pluck(24, .5), .7); add(b(9.8), pluck(28, .5), .6); add(b(9.8), pluck(31, .5), .6)
# frame 180 on: a hard stop (nothing until 204)
# beats 12-13 (frames 204-222): sneaky pizzicato while he grabs BROKE; 222-230: a snare roll into the jump, cymbal on the landing
for j, s in enumerate((0, 1, 3, 4, 6, 7)): add(204 / 30 + j * .1, pizz(s - 12, .9), .6)
for j in range(8): add(222 / 30 + j * (8 / 30) / 8, snare(.4 + .08 * j), 1)
add(230 / 30, cym(), .5); add(230 / 30, kick(), 1)
# the freeze 234-248: nothing. The collapse 248-270: a tumbling chromatic run down
for j in range(12): add(248 / 30 + j * .055, pluck(19 - j * 2, .15), .5)
# 272-298: two sad notes (wah, waah) while FAIL comes back; 298: he has it again
t = T(.5); add(276 / 30, brass(3, .5, .2) * (1 - .3 * np.sin(2 * np.pi * 5 * t)), 1); t = T(.7); add(287 / 30, brass(2, .7, .2) * (1 - .3 * np.sin(2 * np.pi * 5 * t)), 1)
# 315-340: the pickup back into the loop: G7 arpeggio rising, landing on the bass C of frame 0
for j, s in enumerate((-5, -1, 2, 5, 7, 11)): add(318 / 30 + j * (20 / 30) / 6, pluck(s + 12, .3), .35 + .05 * j)
m = m / np.abs(m).max() * .9
sf.write('music_p10.wav', m, SR); print('music ok', len(m) / SR)
