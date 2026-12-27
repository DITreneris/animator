"""Toothgate: three takes each of the two last lines, for Tomas's ear (27 Dec). KOKORO_DIR=/tmp/kkm python3 wom_02_takes.py -> voices02/takes/*.wav, /tmp/*.mp3"""
import os, sys, subprocess, numpy as np, soundfile as sf, scipy.signal as sg
sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices02", "takes"); os.makedirs(D, exist_ok=True); UZ = os.path.abspath(os.path.join(H, "..", "..", "..", "..")); sys.path[:0] = [H, os.path.join(UZ, "season-2", "episodes", "01-breaking"), os.path.join(UZ, "src")]
import e01_voices as V; from wom_guest_voices_v2 import act; from kokoro_onnx import Kokoro
S = V.sob; v_, sp, se, _ = S.CANDS[S.CLIENT]; K = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kkm/voices-v1.0.bin"); SR = 48000
up = lambda a, sr: sg.resample_poly(np.asarray(a, np.float32), SR, sr).astype(np.float32)
gap = lambda s: np.zeros(int(s * SR), np.float32)
def trim(a): q = np.nonzero(np.abs(a) > .006)[0]; a = a[max(0, q[0] - 400):q[-1] + 1800].copy(); a[-400:] *= np.linspace(1, 0, 400); return a
def level(a, r): return a / np.sqrt((a ** 2).mean()) * r
def client(t, k, m, q): a = S.bc.norm(S.warm(S.so.pitch(S.so.dry(t, v_, sp * k), se))); return trim(up(act(np.r_[np.asarray(a, np.float32), np.zeros(V.SR // 10, np.float32)], V.SR, m, q), V.SR))
def benny(t, k, m, q): a, sr = K.create(t, voice="im_nicola", speed=k, lang="en-us"); return trim(up(act(np.r_[a, np.zeros(sr // 10, np.float32)].astype(np.float32), sr, m, q), sr))
def shout(a, d):
    """a raised voice: more of the 1-4 kHz strain, driven, evened out."""
    h = sg.sosfilt(sg.butter(2, (1100, 4200), "band", fs=SR, output="sos"), a); x = level(a + 1.1 * d * h, .16); e = np.sqrt(sg.sosfiltfilt(sg.butter(1, 12, fs=SR, output="sos"), x ** 2).clip(1e-6)); x = x * (.12 / (e + .03)) ** (.45 * d); return np.tanh(x * (1.4 + 2.2 * d)) / (1.4 + d)
def tremble(a, d): t = np.arange(len(a)) / SR; w = np.interp(t + d * .0016 * np.sin(2 * np.pi * 6.2 * t), t, a).astype(np.float32); return w * (1 - .22 * d * (.5 + .5 * np.sin(2 * np.pi * 6.2 * t)))
T = {"client_A": np.r_[level(client("I'm coming back!", .95, 1.3, 0), .10), gap(.32), level(shout(client("For my tooth!", .92, 1.7, 5), .8), .16)],
     "client_B": np.r_[level(client("I'm coming back!", .85, 1.15, -1), .085), gap(.45), level(shout(client("For my tooth!", 1.05, 2.0, 7), 1.), .17)],
     "client_C": np.r_[level(shout(client("I'm coming back!", 1.0, 1.6, 3), .6), .13), gap(.28), level(np.r_[shout(client("For my", .95, 1.5, 4), .9), gap(.10), shout(client("tooth!", .92, 1.5, 4), .7)], .17)],
     "benny_A": np.r_[level(tremble(benny("My first...", .80, 1.25, 1), 1.), .075), gap(.22), level(shout(benny("Repeat customer!", .92, 1.9, 4), .5), .15)],
     "benny_B": np.r_[level(tremble(benny("My... first...", .72, 1.5, 3), 1.4), .07), gap(.35), level(shout(benny("Repeat customer!", .82, 2.1, 6), .7), .16)],
     "benny_C": level(shout(benny("My first repeat customer!", .98, 2.1, 5), .5), .145)}
for who, f in (("client", "Toothgate_balsas_Klientas"), ("benny", "Toothgate_balsas_Benny")):
    o = []
    for i, x in enumerate("ABC"):
        a = T["%s_%s" % (who, x)].astype(np.float32); a = a / max(1, np.abs(a).max() / .92); sf.write("%s/%s_%s.wav" % (D, who, x), a, SR); t = np.arange(int(.09 * SR)) / SR; b = (.12 * np.sin(2 * np.pi * 900 * t) * np.minimum(1, (.09 - t) * 80)).astype(np.float32); o += [np.r_[b, gap(.09)]] * (i + 1) + [gap(.45), a, gap(1.1)]; print(who, x, round(len(a) / SR, 2))
    sf.write("/tmp/_t.wav", np.concatenate(o), SR); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/_t.wav", "-b:a", "192k", "/tmp/%s.mp3" % f])
