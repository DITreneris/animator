"""MMR v6 stage 11 draft (21 Dec, Tomas: "paruošk garsus ir efektus, ką gali panaudoti iš mano ankstesnių?").

What is reused:
  voices  Tomas's own takes from v5 (vo/final, ASR-checked there): h_makemerich, h_isaid, h_effort, h_oh_gasp, h_sigh,
          h_oh_hope; MY AI's locked voice: ai_trust, ai_reinvest, ai_yousaid. Never spliced, only placed.
  effects v4's synthesised cue kit (v4/sounds.py: pluck, clink, cup, noise, tone, the phase-continuous engine), copied
          here as functions and re-timed to v6's frames. No licensed audio.
  music   a light loop on v4's pluck (C-Am-F-G), exactly 7 bars at 120 (part 1) / 8 bars at 128 (part 2), ducked
          under the voices, out for the takes (part 1's shut-and-stare, the silence before part 2's jackpot).
Each part is a loop: anything that runs past its last frame wraps onto its start (the seam carries "MAKE ME RICH!").

  python3 sound.py p1|p2     -> /tmp/mmr6/mmr6_<part>_sound.wav, the 540 preview muxed with it (-15 LUFS, -1.5 dBTP),
                                and the cue table (frame, time, cue)"""
import os, sys, json, subprocess
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__)); VO = os.path.join(HERE, '..', 'v5', 'vo', 'final'); OUT = '/tmp/mmr6'
SR = 48000; SPF = SR // 30
FRAMES = {'p1': 420, 'p2': 450}
MUSIC_ON = True


class Mix:
    def __init__(self, n):
        self.n = n * SPF; self.buf = np.zeros((self.n, 2)); self.rng = np.random.default_rng(413); self.cues = []
        self.mus = np.zeros((self.n, 2)); self.vox = np.zeros(self.n)

    def place(self, f, x, p=0.0):
        k = int(round(f * SPF)); a = (p + 1) * np.pi / 4; idx = (k + np.arange(len(x))) % self.n   # wraps round the loop
        np.add.at(self.buf[:, 0], idx, x * np.cos(a)); np.add.at(self.buf[:, 1], idx, x * np.sin(a))

    def cue(self, f, what): self.cues.append((f, what))

    # v4's kit (v4/sounds.py), unchanged in sound
    def tone(self, f, h, d, v, j=0, p=0, attack=.004):
        t = np.arange(round(SR * d)) / SR
        self.place(f, v * np.sin(2 * np.pi * t * (h + .5 * j * t)) * np.exp(-5 * t / d) * np.minimum(1, t / attack), p)

    def noise(self, f, band, d, v, p=0, a=.01):
        t = np.arange(round(SR * d)) / SR
        x = sosfilt(butter(2, band, btype='bandpass', fs=SR, output='sos'), self.rng.standard_normal(len(t)))
        self.place(f, x / np.std(x) * v * np.exp(-4 * t / d) * np.minimum(1, t / a), p)

    def pluck(self, f, h, v=.16, p=0):
        for r, amp, d in [(1, 1, .75), (2, .4, .42), (3.003, .24, .31), (4.1, .07, .2)]: self.tone(f, h * r, d, amp * v, -6 * r, p)
        self.noise(f, [550, 2400], .06, .12 * v, p, a=.001)

    def clink(self, f, rev=False, p=0):
        for i, h in enumerate(([1230, 2000] if rev else [2000, 1230])):
            self.tone(f + 3 * i, h, .42, .12, 0, p); self.tone(f + 3 * i, h * 1.63, .24, .043, 0, p); self.noise(f + 3 * i, [700, 3900], .039, .061, p, a=.001)

    def cup(self, f, p=0):
        for k, h in [(0, 490), (1.6, 771), (2.2, 1180)]: self.tone(f + k, h, .25, .115, -260, p)
        self.noise(f, [410, 1500], .12, .1, p, a=.002)

    def engine(self, f0, keys_f, keys_hz, keys_e, pan):
        """v4's phase-continuous engine: frequency and level keyed on frames (relative to f0)."""
        n = int((keys_f[-1] - keys_f[0]) * SPF); fr = np.arange(n) / SPF + keys_f[0]
        hz = np.interp(fr, keys_f, keys_hz); ph = 2 * np.pi * np.cumsum(hz + np.sin(.71 * fr)) / SR
        x = np.sin(ph) + .61 * np.sin(ph * 2) + .32 * np.sin(ph * 3) + .12 * np.sin(ph * 4)
        self.place(f0 + keys_f[0], x * np.interp(fr, keys_f, keys_e), pan)

    # v6's own small cues, built from the kit
    def reels(self, f0, stops, p=0):
        for f in range(f0, max(stops), 2): self.noise(f, [1500, 4200], .05, .035, p, a=.002)   # the spin: a fast ratchet
        for s in stops: self.tone(s, 180, .12, .2, -300, p); self.noise(s, [300, 1200], .05, .08, p, a=.001)   # each stop: a dull clunk

    def win(self, f):
        for i, h in enumerate([523, 659, 784, 1046]): self.pluck(f + 2 * i, h, .14, .2 * (-1) ** i)   # the 777 motif (v4's win arpeggio)
        for i, h in enumerate([659, 784, 1046, 1318]): self.tone(f + 9 + i * 1.5, h, .53, .077, 0, .28 - .19 * i)

    def coins(self, f, n=8, p=0):
        """Round 2: a short coin shower for a jackpot (pitched clinks, scattered over ~0.5 s)."""
        r = np.random.default_rng(int(f))
        for i in range(n):
            ff = f + i * 1.8 + r.uniform(0, 1); h = r.uniform(2400, 3600)
            self.tone(ff, h, .18, .05, 0, p + r.uniform(-.4, .4)); self.tone(ff, h * 1.5, .1, .02, 0, p); self.noise(ff, [2500, 7000], .03, .03, p, a=.001)

    def zip(self, f, p=0):
        """Round 2: a quick mechanical zip (MY AI off with the laptop): a rising filtered buzz."""
        self.tone(f, 220, .22, .07, 2600, p); self.noise(f, [1800, 6000], .2, .05, p, a=.002)

    def lose(self, f):
        for i, h in enumerate([392, 330, 262]): self.tone(f + 4 * i, h, .35, .13, -60, 0)  # a falling three-note "wah"

    def whoosh(self, f, frames, v=.08, rise=True):
        n = int(frames * SPF); t = np.linspace(0, 1, n)
        x = sosfilt(butter(2, [300, 2800], btype='bandpass', fs=SR, output='sos'), self.rng.standard_normal(n))
        self.place(f, x / np.std(x) * v * (t ** 2 if rise else (1 - t) ** 2))

    def voice(self, f, name, gain=1.0):
        a, sr = sf.read(os.path.join(VO, name + '.wav'), dtype='float32'); assert sr == SR
        if a.ndim > 1: a = a.mean(1)
        self.place(f, a * gain); self.cue(f, 'VOICE ' + name)
        idx = (int(round(f * SPF)) + np.arange(len(a))) % self.n; np.add.at(self.vox, idx, np.abs(a))   # for the music's duck


MUSIC = {'p1': dict(bpm=120, bars=7, drops=[(204, 226), (80, 90), (330, 366)]),   # round 2: out on his recognition to the cut            # 14.0 s = 7 bars of 4/4 at 120: the loop closes on a bar line
         'p2': dict(bpm=128, bars=8, drops=[(158, 168), (424, 442)])}   # round 2: the cuts moved; a drop on the empty cup                          # 15.0 s = 8 bars at 128; the silence before the jackpot
PROG = [(130.8, (261.6, 329.6, 392.0)), (110.0, (220.0, 261.6, 329.6)), (87.3, (174.6, 220.0, 261.6)), (98.0, (196.0, 246.9, 293.7))]   # C, Am, F, G


def music(m, bpm, bars, drops, seed=7):
    """A light loop on v4's pluck: bass on 1 and 3, a chord stab on each off-beat, a soft hat on the 8ths; exactly
    `bars` bars long so it closes on itself (tails wrap round). Drops: frame spans with no music (the takes)."""
    keep = m.buf; m.buf = m.mus
    try:
        beat = 30 * 60 / bpm
        for b in range(bars):
            root, ch = PROG[b % 4]
            for q in range(4):
                f = (b * 4 + q) * beat
                if q in (0, 2): m.pluck(f, root, .11, -.1)
                m.pluck(f + beat / 2, ch[q % 3] * 2, .045, .25 * (-1) ** q)
                for e in (0, .5): m.noise(f + e * beat, [6000, 11000], .03, .012 if e else .018, .15, a=.001)
            if b == bars - 1:
                for i, h in enumerate(ch): m.pluck((b * 4 + 3.5) * beat + i * .7, h * 2, .05, .1)   # a pickup into the top of the loop
    finally: m.buf = keep
    g = np.ones(m.n)
    for a, b in drops:
        a_, b_ = int(a * SPF), int(b * SPF); r = int(.08 * SR); g[a_:b_] = 0
        g[max(0, a_ - r):a_] = np.minimum(g[max(0, a_ - r):a_], np.linspace(1, 0, min(r, a_)))
        g[b_:b_ + r] = np.minimum(g[b_:b_ + r], np.linspace(0, 1, len(g[b_:b_ + r])))
    env = np.convolve(m.vox, np.ones(int(.12 * SR)) / int(.12 * SR), mode='same'); duck = 1 - .6 * np.clip(env / (env.max() * .25 + 1e-9), 0, 1)   # -8 dB under the voices
    m.buf += m.mus * (g * duck)[:, None] * .55


def part1(m):
    # 1 (F0-59): the tug; "MAKE ME RICH!" on frame 0 (the seam), "Trust me." F40
    m.voice(0, 'h_makemerich'); m.voice(40, 'ai_trust', .9)
    m.noise(24, [900, 3800], .18, .05); m.cue(24, 'the bill out of the pig (paper)')
    # 2a (F60-89): the bill in, the spin, cherry-7-lemon, $100 -> $0
    m.noise(62, [700, 2600], .12, .05); m.cue(62, 'bill in the slot'); m.reels(65, (72, 75, 78)); m.cue(65, 'reels spin, stops 72/75/78')
    m.lose(80); m.cue(80, 'lose: falling three notes')
    # 2b (F90-134): he shakes the pig; the last $100 rises into the pincer
    for k in (4, 8, 12, 15, 19, 23): m.cup(90 + k, .1 * (-1) ** k)
    m.cue(94, 'pig rattles x6 (v4 cup)'); m.voice(96, 'h_effort', .9)
    m.noise(118, [900, 3800], .2, .05); m.clink(121); m.cue(118, 'the bill slides out; snatch clink')
    # 2c (F135-173): the second bill, 7-7-7, $1,000,000
    m.noise(137, [700, 2600], .12, .05); m.reels(141, (149, 152, 156)); m.win(157); m.coins(158, 9, .2); m.cue(141, 'reels; stops 149/152/156; 777 motif 157; coin shower 158 (round 2)')
    for f in range(156, 166, 2): m.tone(f, 140, .07, .06); m.noise(f, [950, 3400], .064, .04, a=.002)
    m.cue(156, 'counter ticks up')
    # 3 (F174-233): T6 notes: ding on the dollar eyes, CLACK on the shut (F30), click on the pickup, two-note out
    m.tone(176, 2314, .33, .07, 0, .15); m.tone(176, 1510, .39, .045); m.cue(176, 'cash-register ding (dollar eyes)')
    m.tone(204, 220, .13, .2, -310); m.noise(204, [790, 5600], .165, .17, a=.001); m.cue(204, 'CLACK: the lid shut (OUR -> ITS)')
    m.noise(211, [1200, 5200], .05, .05, a=.001); m.cue(211, 'click: the laptop picked up')
    m.zip(219, .3); m.pluck(224, 523, .12, .2); m.pluck(228, 784, .12, .3); m.cue(219, 'zip: MY AI off with the laptop (round 2)'); m.cue(224, 'two-note: out the door')
    # 4 (F234-263): "oh" (gasp)
    m.voice(237, 'h_oh_gasp')
    # 5 (F264-305): the cup put down on his knee; round 2: the coin flicked (F290) into the cup (F299)
    m.cup(288, -.1); m.cue(288, 'cup on the knee')
    m.noise(291, [2500, 6000], .05, .04, .5, a=.001); m.clink(299, False, .1); m.cue(299, 'the coin into the cup (round 2)')
    # 6 (F306-365): the car arrives (v4 engine), the stop
    m.engine(306, [4, 16, 30, 39, 60], [70, 125, 60, 46, 46], [0, .09, .1, .04, .03], -.2); m.cue(310, 'engine in')
    m.tone(337, 647, .3, .09, -1280, .14); m.tone(338, 980, .25, .05, -1500, .14); m.noise(337, [110, 560], .3, .12, .15); m.cue(337, 'brake squeal at the stop (round 2: louder)')
    m.tone(330, 98, .9, .14, -20); m.tone(330, 147, .7, .06, -30); m.cue(330, 'recognition: music out, a low thud (round 2)')
    # 7 (F366-419): the phone; the push into the photo lands on frame 0
    m.engine(366, [0, 54], [46, 46], [.02, .0], -.2)
    m.noise(372, [1500, 4000], .04, .03, a=.001); m.cue(372, 'phone tap')
    m.whoosh(392, 28, .09); m.cue(392, 'whoosh into the photo, onto frame 0')


def part2(m):
    """Round 2 cut: R 0-23, 6 24-43, 8 44-100 (v5 F18 on), 9 101-133, 10 134-178, 11 179-214, 13 215-309 (Eva 0-13,
    v5 from 14), 14 310-449."""
    # R (F0-23): "MAKE ME RICH!" (1.06 s: runs 0.26 s into shot 6)
    m.voice(0, 'h_makemerich')
    # 6 (F24-43): the car arrives, stops
    m.engine(24, [0, 6, 16, 20], [90, 125, 55, 46], [0, .1, .09, .05], -.2); m.cue(26, 'engine in')
    m.tone(40, 647, .3, .08, -1280, .14); m.noise(40, [110, 560], .3, .1, .15); m.cue(40, 'brake squeal')
    m.engine(44, [0, 57], [46, 46], [.03, .03], .2)
    # 8 (F44-100): "Reinvesting." (v5 local 35 - 18), the coin out of the cup
    m.voice(61, 'ai_reinvest', .9); m.clink(68, True, .2); m.cue(68, 'coin out of the cup')
    # 9 (F101-133): the car pulls away
    m.engine(101, [0, 10, 20, 32], [46, 90, 178, 178], [.03, .12, .07, 0], .45); m.zip(101, .4); m.cue(101, 'engine away + zip')
    # 10 (F134-178): the coin into the slot, the spin, silence on $0, $1,000,000
    m.clink(143); m.reels(146, (154, 158, 162)); m.cue(143, 'coin in, reels, stops 154/158/162; silence 163-166')
    m.win(167); m.noise(167, [790, 5600], .2, .15, a=.001); m.coins(168, 10, .1)
    for f in range(170, 179, 2): m.tone(f, 1200 + 40 * (f - 170), .2, .05, 0, .4 * (-1) ** f)
    m.cue(167, 'JACKPOT: 777 motif + bulbs + coin shower')
    # 11 (F179-214): the swing, the celebration; the sigh on his face
    for f in (184, 196, 208): m.noise(f, [200, 900], .1, .05, .1)
    m.cue(184, 'cheers (soft thumps)'); m.voice(197, 'h_sigh')
    # 13 (F215-309): Eva walks in and sits (F215-228); the glint, the bill out and into the cup, "oh" on the grin
    for f in (217, 221, 225): m.noise(f, [300, 1400], .06, .05, -.5, a=.002)
    m.noise(227, [150, 700], .12, .08, -.5, a=.003); m.cue(217, 'Eva: steps, she sits (round 2)')
    m.noise(229, [1200, 3600], .5, .03, .3, .1); m.cue(229, 'the bill flutters out of the casino')
    m.tone(244, 2637, .3, .05, 0, -.3); m.tone(246, 3520, .25, .035, 0, -.3); m.cue(244, 'glint ting')
    m.noise(243, [1200, 3600], .3, .025, .2, .1); m.noise(255, [600, 2200], .06, .06, a=.001); m.cue(255, 'paper into the cup (ITS -> OUR)')
    m.voice(259, 'h_oh_hope')
    # 14 (F310-449): "I said make ME rich!" F6, the point F62, "You said 'make ME rich'." F66, the lift F100-114,
    # the empty cup held F116-132 (music out), the dissolve F133-139
    m.voice(316, 'h_isaid'); m.noise(372, [1500, 4500], .04, .04, .2, .001); m.cue(372, 'tap on its chest (the point)')
    m.voice(376, 'ai_yousaid', .9)
    m.noise(412, [800, 3200], .35, .05, .2, .05); m.cue(412, 'the bill pulled out of the cup')
    m.cup(426, -.1); m.cue(426, 'the empty cup, alone (round 2)')
    m.whoosh(438, 10, .06); m.cue(438, 'small whoosh into the seam')


def build(part):
    m = Mix(FRAMES[part]); (part1 if part == 'p1' else part2)(m)
    if MUSIC_ON: music(m, **MUSIC[part]); m.cue(0, 'MUSIC %(bpm)d BPM x %(bars)d bars (drops %(drops)s)' % MUSIC[part])
    os.makedirs(OUT, exist_ok=True); wav = os.path.join(OUT, 'mmr6_%s_sound.wav' % part)
    b = m.buf / max(1e-9, np.abs(m.buf).max()) * .9; sf.write(wav, b.astype(np.float32), SR)
    src = os.path.join(OUT, 'mmr6_%s_540.mp4' % part); dst = os.path.join(OUT, 'mmr6_%s_540_sound.mp4' % part)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-shortest', dst], check=True)
    for f, w in sorted(m.cues): print('F%3d  %5.2f s  %s' % (f, f / 30, w))
    print(dst)


if __name__ == '__main__':
    build(sys.argv[1])
