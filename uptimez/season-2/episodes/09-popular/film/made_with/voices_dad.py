"""Dad's four lines by the series' own maker (dh_voices.father_line, voice B); each give heard back twice"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import where as WH
import os, sys, json, difflib, re; os.environ["KOKORO_DIR"] = "/tmp/kkm"; os.environ["ASR_DIR"] = "/tmp/kk/sherpa-onnx-whisper-base.en"; sys.path.insert(0, (WH.REPO + "uptimez/src"))
import numpy as np, soundfile as sf, sherpa_onnx as so, dh_voices as dv
A = "/tmp/kk/sherpa-onnx-whisper-base.en/base.en-"; R = so.OfflineRecognizer.from_whisper(encoder=A + "encoder.int8.onnx", decoder=A + "decoder.int8.onnx", tokens=A + "tokens.txt", num_threads=2); SR = getattr(dv.ob, "SR", 48000); print("rate", SR)
def hear(a, p): s = R.create_stream(); a = np.r_[np.zeros(int(p * SR)), a / max(np.abs(a).max(), 1e-6) * .6, np.zeros(int(1.2 * SR))]; s.accept_waveform(16000, np.interp(np.arange(int(len(a) * 16000 / SR)) / 16000, np.arange(len(a)) / SR, a).astype(np.float32)); R.decode_stream(s); return s.result.text.strip()
norm = lambda t: re.sub("[^a-z0-9 ]", "", t.lower()); J = {}
for n, t, gives in (("2_dad", "Son. We need to talk.", ("Son. We need to talk.", "Son... we need to talk.", "Son, we need to talk.")), ("3_dad", "Get rid of him.", ("Get rid of him.", "Get rid, of him.")), ("5_dad", "The quiet one.", ("The quiet one.", "The quiet, one.")), ("7_dad", "A fan.", ("A fan.", "A fan!", "Ah, fan.", "A... fan."))):
    best = None
    for g in gives:
        a = np.asarray(dv.father_line(g), float); h = [hear(a, p) for p in (.3, .8)]; q = sum(difflib.SequenceMatcher(None, norm(t), norm(x)).ratio() for x in h) / 2; print(n, g, round(len(a) / SR, 2), round(q, 2), h, flush=True); sf.write((WH.E + "voices/%s_%d.wav") % (n, gives.index(g)), a.astype(np.float32), SR)
        if best is None or q > best[0] + .01: best = (q, a, g, h)
    sf.write((WH.E + "voices/%s.wav") % n, (best[1] / np.sqrt((best[1] ** 2).mean()) * .1).clip(-.95, .95).astype(np.float32), SR); J[n] = dict(text=t, give=best[2], len=round(len(best[1]) / SR, 2), heard=best[3])
json.dump(J, open((WH.E + "voices/dad.json"), "w"), indent=1)
