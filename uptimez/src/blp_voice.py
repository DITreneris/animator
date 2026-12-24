"""Bloopers' one line, Father voice B (dh_voices, Tomas' pick 21 Nov). KOKORO_DIR=... ASR_DIR=... python3 blp_voice.py -> blp_voices/"""
import os, numpy as np, soundfile as sf, sherpa_onnx as S, dh_voices as D
os.makedirs("blp_voices", exist_ok=True)
d = os.environ["ASR_DIR"] + "/"
r = S.OfflineRecognizer.from_whisper(encoder=d + "base.en-encoder.int8.onnx", decoder=d + "base.en-decoder.int8.onnx", tokens=d + "base.en-tokens.txt")
def hear(a):
    a16 = np.interp(np.arange(0, len(a), 3), np.arange(len(a)), a).astype(np.float32); p = np.zeros(4800, np.float32); o = []
    for w in (a16, np.r_[p, a16], np.r_[a16, p]):
        s = r.create_stream(); s.accept_waveform(16000, w); r.decode_stream(s); o.append(s.result.text.strip())
    return o
if __name__ == "__main__":
    v, sp, st, n = D.FATHER["B"]
    for k, txt, speed in (("A", "Take it to repair.", sp), ("B", "Take it. To repair.", sp), ("C", "Take it to repair.", .92)):
        a = D.one((v, speed, st, n), txt); sf.write(f"blp_voices/father_{k}.wav", a.astype(np.float32), D.SR); print(k, round(len(a) / D.SR, 2), "s", round(float(D.bc.f0(a))), "Hz", hear(a))
    for t in ("approved", "answer"):
        a, _ = sf.read(f"dh_voices/audition/father_B_{t}.wav"); b = D.father_line(dict(D.FATHER_LINES)[t]); print("ref", t, round(len(a)/D.SR,2), round(float(D.bc.f0(a))), "| now", round(len(b)/D.SR,2), round(float(D.bc.f0(b))))
