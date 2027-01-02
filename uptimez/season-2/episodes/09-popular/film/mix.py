"""The whole film joined, with sound: python3 mix.py -> E09_Popular_540.mp4. Voices dry, the season's theme (it stops dead at "Which one?", is silent in the morning), every effect made here and caused by the picture."""
import where as WH
import sys; sys.path.insert(0, WH.E); sys.argv = ["x"]
import film as F, client3 as CL, numpy as np, soundfile as sf, subprocess, json, cv2; from scipy.signal import butter, sosfilt, resample_poly
E, SR = WH.E, 48000; R = np.random.default_rng(7); z = lambda s: np.zeros(int(s * SR)); T = lambda s: np.arange(int(s * SR)) / SR
bp = lambda a, lo, hi: sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), a); noise = lambda s: R.standard_normal(int(s * SR)); pk = lambda a, v: a / max(np.abs(a).max(), 1e-9) * v
import os; FULL = bool(os.environ.get("E09_FULL")); OUT = "E09_Popular.mp4" if FULL else "E09_Popular_540.mp4"
path = lambda n: E + "m/%s.mp4" % n if FULL else E + (F.DONE[n] + ".mp4" if n in F.DONE else "f/%s.mp4" % n); fr = lambda p: int(cv2.VideoCapture(p).get(7))
AT, t = {}, 0
for n, _ in F.SH: AT[n] = t / 24; t += fr(path(n))
N = t; LEN = N / 24; x = np.zeros(int(LEN * SR) + SR); fx = x.copy(); print("length %.2f s, %d pictures" % (LEN, N))
def put(b, a, sh, dt, g=1.): i = int((AT[sh] + dt) * SR); b[i:i + len(a)] += a[:len(b) - i] * g
for n, (sh, dt) in F.VO.items(): a, s = sf.read(E + "voices/%s.wav" % n); a = resample_poly(a, SR // s, 1) if s != SR else a; put(x, a / np.sqrt((a ** 2).mean()) * .115, sh, dt)
# ---- effects
shutter = lambda: np.r_[bp(noise(.03), 1800, 7000) * np.exp(-T(.03) * 160), z(.045), bp(noise(.05), 1200, 5000) * np.exp(-T(.05) * 90) * .8]
def spring(f0=190, s=.5, d=7): u = T(s); return np.sin(2 * np.pi * np.cumsum(f0 * (1 + .9 * np.exp(-u * 5)) * (1 + .10 * np.sin(2 * np.pi * 21 * u))) / SR) * np.exp(-u * d)
def thud(f=75, s=.28): u = T(s); return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.2 * np.exp(-u * 60))) / SR) * np.exp(-u * 18) + .25 * bp(noise(s), 200, 1500) * np.exp(-u * 70)
def pop(): u = T(.12); return np.sin(2 * np.pi * np.cumsum(330 + 900 * np.exp(-u * 45)) / SR) * np.exp(-u * 38)
def swish(s=.3, lo=900, hi=5200): u = T(s); return bp(noise(s), lo, hi) * np.sin(np.pi * u / s) ** 2
def crackle(s): u = T(s); a = bp(noise(s), 120, 900) * .22 * (1 + .4 * np.sin(2 * np.pi * 3.1 * u)); [a.__setitem__(slice(i, i + 360), a[i:i + 360] + (bp(noise(.02), 900, 6500)[:360] * np.exp(-np.arange(360) / 60.) * R.uniform(.4, 1.5))[:len(a[i:i + 360])]) for i in R.integers(0, max(len(a) - 400, 1), int(s * 26))]; return a
button = lambda: np.r_[bp(noise(.012), 1500, 6000), z(.05), bp(noise(.010), 2200, 7000) * .6]
tvon = lambda: np.r_[pk(thud(110, .1), .8), np.zeros(0)] + 0; whine = lambda: np.sin(2 * np.pi * np.cumsum(np.linspace(900, 5200, int(.22 * SR))) / SR) * np.exp(-T(.22) * 14)
flint = lambda: np.r_[bp(noise(.05), 2500, 9000) * np.linspace(.3, 1, int(.05 * SR)), z(.06), bp(noise(.25), 200, 1200) * np.exp(-T(.25) * 9)]
fast = lambda s: np.sin(2 * np.pi * np.cumsum(1500 + 700 * np.sin(2 * np.pi * 13 * T(s)) + 350 * np.sign(np.sin(2 * np.pi * 31 * T(s)))) / SR) * .35 + bp(noise(s), 1500, 5000) * .3
q = lambda a, v: pk(a, v); ez = np.linspace
put(fx, q(shutter(), .30), "1a", .20); put(fx, q(swish(.13), .06), "1a", .70); put(fx, q(spring(230, .3, 13), .09), "1c", .78); put(fx, q(tvon(), .25), "2a", 0); put(fx, q(whine(), .07), "2a", .02); put(fx, q(shutter(), .22), "2a", 1.78); put(fx, q(swish(.13), .05), "2c", .30); put(fx, q(swish(.16), .12), "3a", .22)
put(fx, q(swish(.32, 500, 3800), .26), "3b", .22); put(fx, q(swish(.28, 500, 3800), .22), "3b", .84)
# the night (2 Jan 11:16)
tick = lambda f=2600: bp(noise(.02), f * .7, f * 1.5) * np.exp(-T(.02) * 260)
def slats(s, up=False): u = T(s); a = np.zeros(len(u)); [a.__setitem__(slice(i, i + 700), a[i:i + 700] + (bp(noise(.02), 900, 5200)[:700] * np.exp(-np.arange(700) / 130.))[:len(a[i:i + 700])]) for i in (np.cumsum(np.linspace(.020, .009, 200)[::-1 if up else 1]) * SR).astype(int) if i < len(u) - 10]; return a
def yelp(s=.24): u = T(s); f = 880 + 620 * np.sin(np.pi * np.clip(u / s, 0, 1) ** .6); p = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3 * p)) * np.sin(np.pi * u / s) ** .5
bip = lambda: np.sin(2 * np.pi * 1760 * T(.07)) * np.sin(np.pi * T(.07) / .07) ** .4; riser = lambda s: np.sin(2 * np.pi * np.cumsum(np.linspace(48, 130, int(s * SR))) / SR) * np.linspace(.1, 1, int(s * SR)) ** 1.5
[put(fx, q(tick(2400 + 300 * (i % 2)), .17), "n1", float(d)) for i, d in enumerate(np.r_[.20, .28, .36, .43, .49, .55, .60, .65, .70, .74, .78, .82, .86, .90, .94, .98])]
put(fx, q(slats(.34), .20), "n1", .22); put(fx, q(slats(.12, True), .20), "n1", .58); put(fx, q(slats(.18), .22), "n1", .76); put(fx, q(np.r_[bp(noise(.03), 600, 5000) * np.exp(-T(.03) * 120), z(.02)], .42), "n1", .93); put(fx, q(bip(), .15), "n1", 1.21); put(fx, q(button(), .24), "n1", 1.27)
put(fx, q(thud(85, .1), .16), "n2", .04); put(fx, q(thud(85, .1), .16), "n2", .18); put(fx, q(thud(260, .08), .42), "n2", .30); put(fx, q(button(), .30), "n2", .54)
put(fx, q(swish(.16, 400, 2200), .07), "4a", .14); put(fx, q(spring(95, .30, 9), .22), "4a", .37); put(fx, q(riser(.50), .40), "n4", .04); put(fx, q(yelp(), .24), "4b", .36); put(fx, q(swish(.22, 300, 2400), .16), "4b", .42); put(fx, q(thud(58, .36), .62), "4b", .66)
vol = lambda a: bp(a, 500, 3000); c1 = crackle(CL.R0); put(fx, q(vol(c1 * np.linspace(.3, 1, len(c1))), .16), "5a", 0); put(fx, q(swish(.16, 500, 2400), .12), "5a", .54); put(fx, q(thud(110, .12), .16), "5a", .92); put(fx, q(button(), .24), "5a", CL.P); put(fx, q(fast(CL.R1 - CL.R0), .15), "5a", CL.R0)
c2 = crackle(3.5 - CL.R1); u = np.linspace(0, 1, len(c2)); k = np.clip((T(3.5 - CL.R1)[:len(c2)] + CL.R1 - CL.C0) / (CL.C1 - CL.C0), 0, 1); put(fx, q(vol(c2) * (1 - k) * .55 + c2 * k, .34), "5a", CL.R1); put(fx, q(swish(.8, 120, 900), .22), "5a", CL.C0)
c3 = crackle(1.25) * np.r_[np.ones(int(.8 * SR)), np.linspace(1, 0, int(1.25 * SR) - int(.8 * SR))]; put(fx, q(c3, .34), "5b", 0); put(fx, q(pop(), .22), "5b", .22); put(fx, q(swish(.3, 300, 2600), .30), "5b", 1.66)
i0 = next(i for i in range(20) if True); put(fx, q(thud(70, .3), .55), "9a", .20); put(fx, q(swish(.1, 1500, 6000), .12), "9a", .18); put(fx, q(thud(95, .25), .42), "9b", .25)
put(fx, q(spring(170, .42, 6) * np.linspace(.4, 1, int(.42 * SR)), .10), "10b", .68); put(fx, q(pop(), .46), "10b", 1.07)
put(fx, q(thud(150, .1), .20), "10d", .34); put(fx, q(spring(235, .4, 9), .22), "10d", .52)
# ---- music
TH = (WH.REPO + "uptimez/season-2/music-bank/teaser/uptimez-s2-teaser-theme.mp3"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", TH, "-ac", "1", "-ar", "48000", E + "m/th.wav"], check=True); th, _ = sf.read(E + "m/th.wav"); m = np.zeros(len(x))
def theme(a, b, t0, fi=.01, fo=.01): i, j = int(t0 * SR), int((t0 + b - a) * SR); s = th[int(a * SR):int(a * SR) + j - i].copy(); k = int(fi * SR); s[:k] *= np.linspace(0, 1, k); k = int(fo * SR); s[-k:] *= np.linspace(1, 0, k); m[i:i + len(s)] += s
stop = AT["3a"] + .76; theme(0, min(stop, 16), 0, .004, .03); stop > 16 and theme(8, 8 + stop - 16, 16); a = AT["5a"]; b = AT["5b"] + 1.1; theme(8, 8 + b - a, a, .15, .7); a = AT["9a"] + .20; theme(16 - (LEN - a), 16, a, .006, .006)
env = np.convolve((np.abs(x) > .03).astype(float), np.ones(int(.14 * SR)) / int(.14 * SR), "same").clip(0, 1); m *= 10 ** (-(3 + 9 * env) / 20) * .10 / np.sqrt((m[m != 0] ** 2).mean())
r = bp(noise(LEN + 1), 90, 900)[:len(x)]; r = r / np.sqrt((r ** 2).mean()) * 10 ** (-50 / 20)
o = (x + fx * .9 + m + r)[:int(LEN * SR)]; sf.write(E + "voices/mix.wav", np.clip(o, -1, 1), SR); print("voice over music %.1f dB" % (20 * np.log10(np.sqrt((x[env > .5] ** 2).mean()) / np.sqrt((m[env > .5] ** 2).mean() + 1e-9))))
open(E + "m/list.txt", "w").write("".join("file '%s'\n" % path(n) for n, _ in F.SH)); subprocess.run("ffmpeg -v error -y -f concat -safe 0 -i %sm/list.txt -i %svoices/mix.wav -map 0:v -map 1:a -vf scale=out_color_matrix=bt709:out_range=tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 15 -pix_fmt yuv420p -r 24 -af volume=7.5dB,alimiter=limit=0.8:attack=2:release=60:level=false -c:a aac -b:a 192k -ar 48000 -movflags +faststart %s%s" % (E, E, E, OUT), shell=True, check=True)
json.dump(dict(at=AT, n=N, vo={k: round(AT[s] + d, 3) for k, (s, d) in F.VO.items()}), open(E + "cuts.json", "w"), indent=1); print("pictures in the file", fr(E + OUT))
