"""Father's "Good investment." in his series voice (follow-the-money/ftm_father_kokoro_v1.py: am_onyx + bm_george .45, speed .84, three semitones down with the formants kept).
python3 wom_good_investment.py <folder with the Kokoro model> <out.wav>"""
import sys, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
D, O = sys.argv[1:3]; k = Kokoro(D + "/kokoro-v1.0.onnx", D + "/voices-v1.0.bin"); g = k.get_voice_style; v = g("am_onyx") * .55 + g("bm_george") * .45
a, sr = k.create("Good investment.", voice=v, speed=.84, lang="en-us"); e = np.convolve(np.abs(a), np.ones(480) / 480, "same"); q = np.nonzero(e > e.max() * .04)[0]; a = a[max(0, q[0] - 240):q[-1] + 1200]; sf.write("/tmp/_g.wav", a, sr)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_g.wav", "-af", "aresample=48000,rubberband=pitch=%f:formant=preserved" % 2 ** (-3 / 12), O], check=True); x, r = sf.read(O); print(len(x) / r)
