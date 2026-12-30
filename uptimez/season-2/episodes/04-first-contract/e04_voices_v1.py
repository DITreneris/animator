"""E04: the passer-by's line (5.4), three Kokoro candidates in voices no named character has; tight, dry, at most 1.4 s; heard by the ASR.
  KOKORO_DIR=/home/claude/models/kokoro python3 e04_voices_v1.py <out dir>"""
import os, sys, subprocess, json, numpy as np, soundfile as sf
import kokoro_onnx, sherpa_onnx as so
SR = 24000; D = os.environ.get("KOKORO_DIR", "/home/claude/models/kokoro"); A = os.environ.get("ASR_DIR", "/home/claude/models/asr/sherpa-onnx-whisper-base.en") + "/base.en-"
K = kokoro_onnx.Kokoro(D + "/kokoro-v1.0.int8.onnx", D + "/voices-v1.0.bin"); R = so.OfflineRecognizer.from_whisper(encoder=A + "encoder.int8.onnx", decoder=A + "decoder.int8.onnx", tokens=A + "tokens.txt")
def hear(a, r=SR): s = R.create_stream(); q = np.interp(np.arange(int(len(a) * 16000 / r)) / 16000, np.arange(len(a)) / r, a).astype(np.float32); s.accept_waveform(16000, q); R.decode_stream(s); return s.result.text.strip()
def tight(a, th=.015): i = np.nonzero(np.abs(a) > th * np.abs(a).max())[0]; a = a[max(0, i[0] - int(.01 * SR)):i[-1] + int(.03 * SR)].copy(); n = int(.03 * SR); a[-n:] *= np.linspace(1, 0, n); return a
if __name__ == "__main__":
    out = sys.argv[1]; al = []
    for L, v, sp in [("A", "am_eric", 1.0), ("B", "bm_daniel", 1.0), ("C", "bm_fable", 1.0)] if len(sys.argv) < 3 else [tuple(x.split(":")) for x in sys.argv[2:]]:
        best = None
        for g in ("Did you hear about Uptime Z?", "Did you hear about Uptime Zee?", "Did you hear, about Uptime Zee?"):
            s = float(sp); a = tight(K.create(g, voice=v, speed=s, lang="en-us")[0])
            if len(a) / SR > 1.4: s *= len(a) / SR / 1.36; a = tight(K.create(g, voice=v, speed=s, lang="en-us")[0])
            h = [hear(x) for x in (a, np.r_[np.zeros(7200), a], np.r_[a, np.zeros(7200)])]; ok = sum("did you hear about up" in x.lower() for x in h); print(L, v, "%.2f x%.2f" % (len(a) / SR, s), ok, h, g, flush=True)
            if len(a) / SR <= 1.4 and (best is None or ok > best[0]): best = (ok, a)
            if ok == 3: break
        a = best[1] / np.sqrt(np.mean(best[1] ** 2)) * .1; a = np.clip(a, -.95, .95); sf.write("%s/passer_%s.wav" % (out, L), a.astype(np.float32), SR); al += [a, np.zeros(int(.8 * SR))]
    sf.write("/tmp/e04w/pas.wav", np.concatenate(al).astype(np.float32), SR); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/e04w/pas.wav", "-b:a", "160k", out + "/passer_ABC.mp3"], check=True)
