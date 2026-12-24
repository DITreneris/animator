"""E17 master loudness: high-pass 60 Hz, gain, a lookahead peak limiter (numpy), then AAC; the gain is searched so the
final AAC lands at -15 LUFS integrated with true peak <= -1 dBTP. ffmpeg's alimiter pumped speech down after every
foley click (a +16 dB gain moved the level 4 LU), so the limiter is our own: per-sample gain = min over a 5 ms
lookahead window of ceiling/|x|, attack ramp 5 ms, release 40 ms. Usage: bb_master_audio.py in.wav out.m4a"""
import sys, subprocess, re, wave
import numpy as np
from scipy.ndimage import minimum_filter1d, uniform_filter1d


def read(p):
    w = wave.open(p); sr = w.getframerate(); ch = w.getnchannels()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).astype(np.float64) / 32768
    return x, sr


def hp(x, sr, f=60.0):
    rc = 1 / (2 * np.pi * f); dt = 1 / sr; a = rc / (rc + dt); y = np.zeros_like(x)
    import scipy.signal as ss
    b, aa = ss.butter(2, f / (sr / 2), "high")
    return ss.filtfilt(b, aa, x, axis=0)


def limit(x, sr, ceil):
    pk = np.abs(x).max(1)
    need = np.minimum(1.0, ceil / np.maximum(pk, 1e-9))
    la = int(0.005 * sr)
    g = minimum_filter1d(need, size=2 * la + 1)                 # lookahead: the gain is down before the peak
    g = uniform_filter1d(g, size=la)                            # attack ramp
    rel = np.exp(-1 / (0.040 * sr)); out = g.copy()             # release: recover slowly
    for i in range(1, len(out)):                                # one pass, cheap enough for 45 s
        if out[i] > out[i - 1]:
            out[i] = out[i - 1] * rel + out[i] * (1 - rel)
    g = np.minimum(out, minimum_filter1d(need, size=2 * la + 1))
    return x * g[:, None]


def write_aac(x, sr, path):
    raw = (np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(sr), "-ac", str(x.shape[1]), "-i", "-",
                    "-c:a", "aac", "-b:a", "192k", path], input=raw, check=True)


def measure(path):
    o = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1]); P = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", o)[-1])
    return I, P


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    x, sr = read(src); x = hp(x, sr)
    G = float(sys.argv[3]) if len(sys.argv) > 3 else 11.5; ceil = 10 ** (-2.0 / 20)
    for it in range(6):
        y = limit(x * 10 ** (G / 20), sr, ceil); write_aac(y, sr, dst); I, P = measure(dst)
        print(f"gain {G:+.1f} dB -> {I} LUFS, {P} dBTP")
        if -16.0 <= I <= -14.6 and P <= -1.0:          # inside G5 (-14..-16); the mix's SFX sections take the limiting
            break
        if P > -1.0:
            ceil *= 10 ** ((-1.0 - P - 0.2) / 20)
        G += -15.0 - I
