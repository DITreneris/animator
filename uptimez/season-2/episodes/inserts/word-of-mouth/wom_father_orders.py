"""Father's two orders again, his series voice (see wom_good_investment.py): the 26 Dec takes were not heard as words even dry (30 Dec). Takes named by speed.
python3 wom_father_orders.py <Kokoro folder> <out dir>"""
import sys, os, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
D, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); k = Kokoro(D + "/kokoro-v1.0.onnx", D + "/voices-v1.0.bin"); g = k.get_voice_style; v = g("am_onyx") * .55 + g("bm_george") * .45
for n, ts in (("visit", ("Visit him.", "Visit, him.")), ("polite", ("Be polite.", "Be, polite.", "Be polite!"))):
    for j, t in enumerate(ts):
        for sp in (.84, .92, 1.0):
            a, sr = k.create(t, voice=v, speed=sp, lang="en-us"); e = np.convolve(np.abs(a), np.ones(240) / 240, "same"); q = np.nonzero(e > e.max() * .03)[0]; a = a[max(0, q[0] - 480):q[-1] + 1200]; sf.write("/tmp/_g.wav", a, sr)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_g.wav", "-af", "aresample=48000,rubberband=pitch=%f:formant=preserved" % 2 ** (-3 / 12), "%s/%s_%d_%03d.wav" % (O, n, j, sp * 100)], check=True)
