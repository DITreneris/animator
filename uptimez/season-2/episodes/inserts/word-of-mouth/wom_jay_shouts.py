"""Jay shaken by his feet: his own voice B (dj-jay/01-corporate-paradise/film/voices/balsas_f1.py: am_eric .7 + am_michael .3), pushed up and out of breath.
python3 wom_jay_shouts.py <folder with kokoro-v1.0.onnx and voices-v1.0.bin> <out dir>"""
import sys, os, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
D, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); k = Kokoro(D + "/kokoro-v1.0.onnx", D + "/voices-v1.0.bin"); g = k.get_voice_style; v = g("am_eric") * .7 + g("am_michael") * .3
for n, t, sp, st in (("two", "Two!", 1.0, 1.5), ("three", "Three!", 1.0, 2.2), ("four", "Four!", 1.0, 2.9), ("five", "FIVE! Out of FIVE!", 1.0, 3.4)):
    a, sr = k.create(t, voice=v, speed=sp, lang="en-us"); e = np.convolve(np.abs(a), np.ones(480) / 480, "same"); q = np.nonzero(e > e.max() * .05)[0]; a = a[max(0, q[0] - 240):q[-1] + 1200]
    sf.write("/tmp/_i.wav", a, sr); r = 2 ** (st / 12); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/_i.wav", "-af", f"asetrate={sr * r},aresample=48000,atempo={1 / r},acompressor=threshold=-22dB:ratio=5:attack=4:release=90:makeup=3", O + "/" + n + ".wav"], check=True); x, s = sf.read(O + "/" + n + ".wav"); print(n, round(len(x) / s, 2))
