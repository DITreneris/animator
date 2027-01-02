"""Vote for Her: the robot's line sung clean (Tomas, 30 Dec 18:05: "luzineja labai robot balsas, svaresni"). wom_vote_robot.py glued ten syllables said apart, jumped between notes and shook them at 70 Hz: all three crackle.
Here the whole line is said in one breath, its syllables are found by DTW against the ten apart, one WORLD synthesis bends time and pitch smoothly, and the robot is only a smaller body and a soft doubling.
KOKORO_DIR=/tmp/kkm python3 wom_vote_robot_clean.py <out folder>"""
import os, sys, numpy as np, soundfile as sf, scipy.signal as sg, scipy.fft as sfft, pyworld as pw
import wom_vote_robot as W
SR = W.SR; N = W.N
def feat(a, hop=120):
    f, t, z = sg.stft(a, SR, nperseg=600, noverlap=600 - hop, nfft=1024); p = np.abs(z) ** 2; b = np.linspace(0, 2595 * np.log10(1 + 11000 / 700), 34); e = 700 * (10 ** (b / 2595) - 1); m = np.array([p[(f >= e[i]) & (f <= e[i + 2])].sum(0) for i in range(32)]); c = sfft.dct(np.log(m + 1e-7), axis=0, norm="ortho")[1:13]; return ((c - c.mean(1, keepdims=True)) / (c.std(1, keepdims=True) + 1e-6)).T
def dtw(A, B):
    d = np.sqrt(((A[:, None] - B[None]) ** 2).sum(2)); n, m = d.shape; D = np.full((n + 1, m + 1), 1e9); D[0, 0] = 0
    for i in range(n):
        for j in range(m): D[i + 1, j + 1] = d[i, j] + min(D[i, j], D[i, j + 1] + .4, D[i + 1, j] + .4)
    i, j, P = n, m, []
    while i > 0 and j > 0: P.append((i - 1, j - 1)); q = np.argmin((D[i - 1, j - 1], D[i - 1, j], D[i, j - 1])); i, j = i - (q != 2), j - (q != 1)
    return np.array(P[::-1])
def smooth(x, n): w = np.hanning(n + 2)[1:-1]; return np.convolve(np.pad(x, n // 2, "edge"), w / w.sum(), "valid")[:len(x)]
def line(k, voice="am_puck", octave=-1, tempo=1.12, semis=2, double=.0, vib=.0, speed=.75):
    up = 2 ** (semis / 12.); a = W.tight(k.create("juː ɑːɹ ɐ bˈʌɡ ɪn mˈaɪ soʊbɹˈaɪəti", voice=voice, speed=speed, lang="en-us", is_phonemes=True)[0]).astype(np.float64)
    q = W.parts(k, voice); pc = [q[j] if j in q else W.tight(k.create(p[0], voice=voice, speed=.95, lang="en-us", is_phonemes=True)[0]).astype(np.float64) for j, p in enumerate(N)]; edge = np.cumsum([0] + [len(p) for p in pc]) / 120.
    P = dtw(feat(np.concatenate(pc)), feat(a)); E = np.interp(edge, P[:, 0], P[:, 1]) * 120 / SR; E[0] = 0; E[-1] = len(a) / SR
    T = np.array([n[1] for n in N] + [N[-1][2]]); T = (T - T[0]) / tempo * up                               # the song's own times
    f, t = pw.harvest(a, SR, f0_floor=60, f0_ceil=500); f = pw.stonemask(a, f, t, SR); s = np.log(pw.cheaptrick(a, f, t, SR) + 1e-16); ap = pw.d4c(a, f, t, SR); v = f > 0
    sy = np.arange(len(f)) / 200.; ss = (sy > E[6] - .05) & (sy < E[6] + .16) & ~v; v = ~ss; first = np.nonzero(f > 0)[0]; v[:first[0]] = False; v[first[-1] + 1:] = False      # the voice breaks only on the s of "sobriety"; every other gap was the tracker's, and crackled
    good = np.nonzero(f > 0)[0]; ap = np.array([np.interp(np.arange(len(f)), good, ap[good, b]) for b in range(ap.shape[1])]).T * v[:, None] + (1 - v[:, None]); n = int(T[-1] * 200); x = np.arange(n) / 200.; src = np.interp(x, T, smooth(E, 1) if 0 else E); src = smooth(src, 9); i = src * 200; i0 = np.clip(np.floor(i).astype(int), 0, len(f) - 2); w = np.clip(i - i0, 0, 1)[:, None]
    S = np.exp(s[i0] * (1 - w) + s[i0 + 1] * w); A = np.clip(ap[i0] * (1 - w) + ap[i0 + 1] * w, 0, 1); V = v[np.clip(np.round(i).astype(int), 0, len(v) - 1)]
    m = np.zeros(n)
    for j, (_, b, e, no) in enumerate(N):
        z = (x >= T[j]) & (x < T[j + 1]); u = (x[z] - T[j]) / (T[j + 1] - T[j]); m[z] = np.array(no)[np.minimum(len(no) - 1, (u * len(no)).astype(int))]
    m = smooth(m, 13) + 12 * octave; hold = np.clip((x - (T[-2] + .12)) / .25, 0, 1); m = m + vib * hold * np.sin(2 * np.pi * 5.2 * x)
    g = 440 * 2 ** ((m - 69) / 12.); r = np.sqrt(S.mean(1)); lv = smooth(np.log(r + 1e-9), 41); fl = np.median(np.log(r[V] + 1e-9)); S = S * np.exp(2 * .5 * np.clip(fl - lv, -1.2, 1.2))[:, None]      # the loudness evened out slowly, not per syllable
    A[V] = A[V] * .6; y = pw.synthesize(np.where(V, g / up, 0.), np.ascontiguousarray(S), np.ascontiguousarray(A), SR); y = np.interp(np.arange(0, len(y) - 1, up), np.arange(len(y)), y) if semis else y
    return y, g, V, T
def fin(y, double):
    if double: t = np.arange(len(y)); d = .011 * SR + .0012 * SR * np.sin(2 * np.pi * .9 * t / SR); y = y + double * np.interp(t - d, t, y, left=0)
    y = sg.sosfilt(sg.butter(2, 130, "high", fs=SR, output="sos"), y); r = 200; y[:r] *= np.linspace(0, 1, r); y[-1200:] *= np.linspace(1, 0, 1200); return sg.resample_poly(y / np.sqrt((y ** 2).mean()) * .1, 2, 1)
def rough(y, sr=48000):                                                                                   # harmonics to noise in dB, voice breaks, jitter and shimmer in %
    import parselmouth as pm; from parselmouth.praat import call; s = pm.Sound(y, sr); h = call(s, "To Harmonicity (cc)", .01, 75, .1, 1.); p = call(s, "To PointProcess (periodic, cc)", 75, 600); return "hnr %.1f dB  jitter %.2f %%  shimmer %.1f %%" % (call(h, "Get mean", 0, 0), 100 * call(p, "Get jitter (local)", 0, 0, .0001, .02, 1.3), 100 * call([s, p], "Get shimmer (local)", 0, 0, .0001, .02, 1.3, 1.6))
if __name__ == "__main__":
    from kokoro_onnx import Kokoro; O = sys.argv[1]; import wom_vote_voices as M
    d = os.environ.get("KOKORO_DIR", "/tmp/kkm"); k = Kokoro(d + "/kokoro-v1.0.onnx", d + "/voices-v1.0.bin"); h = M.ear(); os.makedirs(O, exist_ok=True)
    for n, a, b in (("1_robot_low", dict(octave=-1), 0.), ("2_robot_high", dict(octave=0), 0.), ("3_robot_doubled", dict(octave=-1), .3)):
        y, g, V, T = line(k, voice="am_echo", **a); y = fin(y, b); sf.write("%s/%s.wav" % (O, n), y, 48000); print(n, "%.2f s" % (len(y) / 48000), rough(y), [h(y, p) for p in (.1, .4)])
    q, sr = sf.read(os.path.join(os.path.dirname(os.path.abspath(__file__)), "voices_vote", "robot_hum.wav")); print("now in the film", rough(q, sr))
