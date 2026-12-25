"""Ruby TV 1: the dry lines. Ruby af_sarah, Otto am_puck (Tomas's picks). The fast voice of the side effects: A Mr. Vale (bm_george, he makes the ads), B a stranger (am_adam). Whisper picks the take."""
import os, re, json, difflib, numpy as np, soundfile as sf, sherpa_onnx, scipy.signal as sg
from kokoro_onnx import Kokoro
M = os.environ.get("KOKORO_DIR", "/home/claude/models").rstrip("/") + "/"; V = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voices") + "/"
K = Kokoro(M + 'kokoro-v1.0.onnx', M + 'voices-v1.0.bin'); A = M + 'sherpa-onnx-whisper-base.en/base.en-'; R = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=A + 'encoder.int8.onnx', decoder=A + 'decoder.int8.onnx', tokens=A + 'tokens.txt', num_threads=2)
FX = dict(smile="Side effects may include smiling,", fun="smiling at funerals,", ceil="ceiling loss,", candy="and coming back.")
L = dict(star=("I smile for a living.", 'af_sarah', .97), trust=("So I trust Doctor Otto.", 'af_sarah', .97), life=("This man changed my life!", 'af_sarah', 1.02), right=("Is Dr. Otto right for you?", 'af_sarah', 1.14), am=("I am.", 'am_puck', .9), off=("It won't turn off.", 'af_sarah', .9))
L['ad'] = ("The new Otto Smile! Clean! Cheap! Book now!", 'am_adam', 1.3)      # script v2, 25 Dec: the product gets a name, so it can have side effects
L.update({k + '_A': (t, 'bm_george', 1.22) for k, t in FX.items()}); L.update({k + '_B': (t, 'am_adam', 1.3) for k, t in FX.items()})
def tight(a, sr): w = sr // 100; e = np.array([np.sqrt((a[i:i + w] ** 2).mean()) for i in range(0, len(a) - w, w)]); q = np.nonzero(e > e.max() * .04)[0]; return a[max(0, (q[0] - 3) * w):min(len(a), (q[-1] + 6) * w)].copy()
norm = lambda t: re.sub('[^a-z ]', '', t.lower().replace('dr.', 'doctor').replace('auto', 'otto')).strip()
def hear(a, sr): x = sg.resample_poly(np.concatenate([np.zeros(sr // 3), a, np.zeros(sr // 2)]), 2, 3).astype(np.float32); s = R.create_stream(); s.accept_waveform(16000, x); R.decode_stream(s); return s.result.text.strip()
if __name__ == '__main__':
    out = {}
    for n, (t, v, s) in L.items():
        best = None
        for f in (1., .95, 1.05, .9):
            a, sr = K.create(t, voice=v, speed=s * f, lang='en-gb' if v[0] == 'b' else 'en-us'); a = tight(a, sr); h = hear(a, sr); q = difflib.SequenceMatcher(None, norm(t), norm(h)).ratio()
            if best is None or q > best[0] + .01: best = (q, a, f, h)
        a = best[1]; a[:120] *= np.linspace(0, 1, 120); a[-480:] *= np.linspace(1, 0, 480); a = np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.95, .95); sf.write(V + n + '.wav', a, sr); out[n] = dict(text=t, voice=v, dur=round(len(a) / sr, 2), speed=round(s * best[2], 3), heard=best[3], match=round(best[0], 2)); print(n, out[n]['dur'], best[3], out[n]['match'])
    json.dump(out, open(V + 'takes.json', 'w'), indent=1)
