"""Vote for Her: the robot has just voted for Zoe and hums Sofia's song (Tomas, 30 Dec 17:28). The line as she sings it, "You are a bug in my sobriety" (her clip 8.41-11.6 s), the notes read off the clip (F minor), his series voice B (src/sound_iwry.py ROBOTS).
Each syllable is said apart, put on its note and its length with WORLD, then his ring and comb. I cannot hear it: Tomas picks.   KOKORO_DIR=/tmp/kkm python3 wom_vote_robot.py <out folder>"""
import os, sys, numpy as np, soundfile as sf, scipy.signal as sg, pyworld as pw
SR = 24000
#      phonemes, start and end in her song, notes (midi) one after another
N = [("jˈuː", 8.41, 8.69, (65,)), ("ˈɑːɹ", 8.69, 8.95, (67,)), ("ɐ", 8.95, 9.10, (67,)), ("bˈʌɡ", 9.10, 9.72, (67, 70, 60)), ("ˈɪn", 9.76, 9.95, (60,)), ("mˈaɪ", 9.95, 10.20, (61,)), ("sˈoʊ", 10.20, 10.40, (65,)), ("bɹˈaɪ", 10.40, 10.78, (68, 65)), ("ɪ", 10.78, 10.92, (60,)), ("tˈiː", 10.92, 11.60, (65, 60))]
def tight(a): e = np.convolve(np.abs(a), np.ones(120) / 120, "same"); q = np.nonzero(e > e.max() * .06)[0]; return a[max(0, q[0] - 60):q[-1] + 60]
def parts(k, voice):
    """the last word is said whole and cut at the closures of b and t, so that it stays one word"""
    a = tight(k.create("soʊbɹˈaɪəti", voice=voice, speed=.8, lang="en-us", is_phonemes=True)[0]).astype(np.float64); e = np.convolve(np.abs(a), np.ones(480) / 480, "same"); n = len(a); dip = lambda x, y: int(x * n) + int(np.argmin(e[int(x * n):int(y * n)])); b, t = dip(.18, .42), dip(.55, .85); return {6: a[:b], 7: a[b:t - int(.07 * SR)], 8: a[t - int(.07 * SR):t], 9: a[t:]}
def sung(a, d, notes, up):
    a = np.ascontiguousarray(a); f, t = pw.harvest(a, SR); s = pw.cheaptrick(a, f, t, SR); ap = pw.d4c(a, f, t, SR); n = max(4, int(d * up * 200)); m = len(f)
    v = np.nonzero(f > 0)[0]; h = min(v[0] + 4 if len(v) else 0, n // 2, m - 1); src = np.r_[np.arange(h), np.linspace(h, m - 1, n - h)]; i = src.astype(int).clip(0, m - 1)      # the consonant keeps its length, the vowel is held
    seg = np.minimum(len(notes) - 1, (np.arange(n) - h).clip(0) * len(notes) // max(1, n - h)); g = 440 * 2 ** ((np.array(notes)[seg] - 69) / 12.) / up; g = np.convolve(np.pad(g, 3, "edge"), np.ones(7) / 7, "valid"); return pw.synthesize(np.where(f[i] > 0, g, 0.), s[i].copy(), ap[i].copy(), SR)
def robotize(b, up, ring, comb):                                                                        # sound_iwry.robotize: a smaller body, a 70 Hz ring, a short comb
    b = np.interp(np.arange(0, len(b) - 1, up), np.arange(len(b)), b); t = np.arange(len(b)) / SR; b = b * (1 - ring) + b * np.sin(2 * np.pi * 70 * t) * ring * 1.6; d = int(.0038 * SR); c = b.copy(); c[d:] += b[:-d] * comb; c = sg.sosfilt(sg.butter(2, 220, "high", fs=SR, output="sos"), c); return c / np.sqrt((c ** 2).mean()) * .10
def line(k, tempo=1.25, octave=0, hum=(), voice="am_echo", semis=2, ring=.20, comb=.45):
    up = 2 ** (semis / 12.); T0 = N[0][1]; o = np.zeros(int(5 * SR * up)); W = parts(k, voice)
    for j, (ph, a, b, no) in enumerate(N):
        w = W[j] if j in W else tight(k.create("mˈʌm" if j in hum else ph, voice=voice, speed=.95, lang="en-us", is_phonemes=True)[0]).astype(np.float64); y = sung(w, (b - a) / tempo * (.97 if j < 6 else 1), [x + 12 * octave for x in no], up); y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * .1; r = 90; y[:r] *= np.linspace(0, 1, r); y[-240:] *= np.linspace(1, 0, 240); i = int((a - T0) / tempo * up * SR); o[i:i + len(y)] += y
    n = int((N[-1][2] - T0) / tempo * up * SR) + 600; return sg.resample_poly(robotize(o[:n], up, ring, comb), 2, 1)
if __name__ == "__main__":
    from kokoro_onnx import Kokoro; O = sys.argv[1] if len(sys.argv) > 1 else "."; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import wom_vote_voices as M
    d = os.environ.get("KOKORO_DIR", "/tmp/kkm"); k = Kokoro(d + "/kokoro-v1.0.onnx", d + "/voices-v1.0.bin"); h = M.ear(); os.makedirs(O, exist_ok=True)
    T = dict(robot_1=dict(octave=-1), robot_2=dict(octave=0), robot_3=dict(octave=-1, hum=(0, 1, 2)), robot_4=dict(octave=-1, tempo=1.05))
    for n, a in T.items(): y = line(k, **a); sf.write("%s/%s.wav" % (O, n), y, 48000); print(n, a, "%.2f s" % (len(y) / 48000), [h(y, p) for p in (.1, .4)])
