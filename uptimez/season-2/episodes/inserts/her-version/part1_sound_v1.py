"""Part 1's sound: the whole film's, up to the mute; Ruby's theme comes back in under the last half second, so the end leads into the first drawing.  python3 part1_sound_v1.py <mastered whole.wav> <out.wav>"""
import sys, subprocess, numpy as np, soundfile as sf, os
H = os.path.dirname(os.path.abspath(__file__)); a, r = sf.read(sys.argv[1]); a = a if a.ndim == 1 else a.mean(1); n = round(706 / 30 * r); o = a[:n].copy(); k = int(.55 * r)
m = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H + "/../../../music-bank/ruby/good-morning-ruby-theme-a.mp3", "-ac", "1", "-ar", str(r), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
x = m[12 * r - k:12 * r]; ref = np.sqrt(np.mean(a[int(.7 * r):int(1.4 * r)] ** 2)); o[-k:] += x / x.std() * ref * .6 * np.linspace(0, 1, k) ** .7; sf.write(sys.argv[2], np.clip(o, -.7, .7), r, subtype="PCM_16"); print(len(o) / r, np.abs(o).max())
