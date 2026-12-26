"""Ruby TV 2: the lines. Suzan ef_dora, Ruby af_sarah (Tomas's picks). Dry. Each sentence alone, three speeds, Whisper picks the take it hears right."""
import json, re, difflib, numpy as np, soundfile as sf, sherpa_onnx, scipy.signal as sg
from kokoro_onnx import Kokoro
from paths import *
M = MODELS; K = Kokoro(M + 'kokoro-v1.0.onnx', M + 'voices-v1.0.bin'); A = M + 'sherpa-onnx-whisper-base.en/base.en-'
R = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=A + 'encoder.int8.onnx', decoder=A + 'decoder.int8.onnx', tokens=A + 'tokens.txt', num_threads=2)
L = dict(q1=("How do you become a politician's wife?", 'af_sarah', 1.05), a1=("Slowly.", 'ef_dora', .85), a2=("Then it's too late.", 'ef_dora', .92), r1=("Rule one. Smile.", 'ef_dora', .9), off1=("Until the red light goes off.", 'ef_dora', .9),
         r2=("Rule two.", 'ef_dora', .95), r2b=("Never touch his hair.", 'ef_dora', .92), r3=("Rule three.", 'ef_dora', .95), r3b=("Pack a suitcase.", 'ef_dora', .92), news=("My husband wants a world record!", 'ef_dora', 1.), q2=("In marriage?", 'af_sarah', 1.), hands=("In shaking hands.", 'ef_dora', .95), never=("He never shakes mine.", 'ef_dora', .86))
def tight(a, sr):
    w = sr // 100; e = np.array([np.sqrt((a[i:i + w] ** 2).mean()) for i in range(0, len(a) - w, w)]); q = np.nonzero(e > e.max() * .04)[0]; return a[max(0, (q[0] - 3) * w):min(len(a), (q[-1] + 6) * w)].copy()
norm = lambda t: re.sub('[^a-z ]', '', t.lower().replace('1', 'one').replace('2', 'two').replace('3', 'three')).strip()
def hear(a, sr):
    x = sg.resample_poly(np.concatenate([np.zeros(sr // 3), a, np.zeros(sr // 2)]), 2, 3).astype(np.float32); s = R.create_stream(); s.accept_waveform(16000, x); R.decode_stream(s); return s.result.text.strip()
out = {}
for n, (t, v, s) in L.items():
    best = None; heard = []
    for f in (1., .95, 1.05, .9):
        a, sr = K.create(t, voice=v, speed=s * f, lang='en-us'); a = tight(a, sr); h = hear(a, sr); q = difflib.SequenceMatcher(None, norm(t), norm(h)).ratio(); heard.append((h, round(q, 2)))
        if best is None or q > best[0] + .01: best = (q, a, f, h)
    a = best[1]; a[:120] *= np.linspace(0, 1, 120); a[-480:] *= np.linspace(1, 0, 480); a = a / np.sqrt((a ** 2).mean()) * .1; a = np.clip(a, -.95, .95); sf.write(VOX + '%s.wav' % n, a, sr); out[n] = dict(text=t, dur=round(len(a) / sr, 2), speed=round(s * best[2], 3), heard=best[3], match=round(best[0], 2)); print(n, out[n]['dur'], heard)
json.dump(out, open(VOX + 'takes.json', 'w'), indent=1)
