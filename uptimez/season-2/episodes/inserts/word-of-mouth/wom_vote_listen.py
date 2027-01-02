"""Vote for Her: the listening test, sound only (Tomas 30 Dec 16:46): the takes at the film's planned times, a few made sounds, the first line once more at the end for the loop.
python3 wom_vote_listen.py <the fan test's s.wav> <out.mp3>"""
import sys, os, subprocess, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); R = 48000; x = np.zeros(45 * R); r = np.random.default_rng(5); t = [.3]
def at(a, s): i = int(s * R); x[i:i + len(a)] += a
def say(n, gap=.35): a = sf.read(H + "/voices_vote/%s.wav" % n)[0]; at(a, t[0]); print("%5.2f %s" % (t[0], n)); t[0] += len(a) / R + gap
def hit(k, f, g, d=.25): q = np.arange(int(d * R)) / R; return g * np.exp(-q * k) * (np.sin(2 * np.pi * f * q) + .6 * np.convolve(r.standard_normal(len(q)), np.ones(12) / 12, "same"))
def money(): at(hit(22, 85, .5), t[0]); t[0] += .45
def tap(d=.18): at(hit(90, 900, .22, .08), t[0]); t[0] += d
money(); say("dad_star", .45); say("vale_sofia", .9); say("sofia_coffee", .7); say("zoe_selfie", .15); tap(.06); tap(.9); say("vale_vote", 1.4)
say("dad_vote", .35); say("pam_which", .75); say("dad_free", .8); tap(.7); [tap(d) for d in (.22, .16, .2, .14, .6, .9)]                # .75: nobody answers her at once
g = sf.read(sys.argv[1])[0]; g0 = t[0]; at(g, g0)                                                                 # the gag: press at 21, letters out 36-56, the Z's bell at 60 (24 a second)
t[0] = g0 + 26 / 24; say("vale_and"); t[0] = g0 + 66 / 24; say("vale_zoe"); t[0] = max(t[0], g0 + 4.1); say("zoe_coffee", 1.5); say("dad_other", .3); money(); t[0] += .3; end = t[0]; say("dad_star", .6)
sf.write("/tmp/_l.wav", x[:int(t[0] * R)], R); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/_l.wav", "-af", "loudnorm=I=-16:TP=-1.5", "-b:a", "192k", sys.argv[2]], check=True); print("loop at %.1f s" % end)
