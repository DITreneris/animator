"""WoM "A star for you": the dry lines and their lips from the phonemes. Ruby af_sarah, Vale bm_george (Tomas's picks for #0); "Obviously." calm (his pick, 23 Dec 18:17).   KOKORO_DIR=/tmp/kkm python3 wom_star_voices.py"""
import os, sys, json, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "voices_star"); sys.path[:0] = [os.path.join(H, "..", "..", "02-risen")]; sys.argv = sys.argv[:1]
L = {"star": ("Ruby. I have a star for you.", "bm_george", .95, "en-gb", ["Ruby.", "I have a star for you."]), "who": ("Who?", "af_sarah", .95, "en-us", None), "see": ("You'll see.", "bm_george", 1.05, "en-gb", None), "favor": ("I'll return the favor.", "af_sarah", 1.0, "en-us", None), "obv": ("Obviously.", "bm_george", .85, "en-gb", None), "air": ("I'm on air.", "af_sarah", 1.05, "en-us", None)}
if __name__ == "__main__":
    from kokoro_onnx import Kokoro
    k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", os.path.join(os.environ.get("KOKORO_DIR", "/tmp/kkm"), "voices-v1.0.bin")); import e02_lips as LP; LP.HERE = "/tmp/starlips"; os.makedirs(LP.HERE + "/voices", exist_ok=True); out = {}
    for n, (t, v, s, l, parts) in L.items():
        a, sr = k.create("juːl sˈiː." if n == "see" else t, voice=v, speed=s, lang=l, is_phonemes=n == "see")                    # "see" from its phonemes: Whisper heard "say" in the plain take
        q = np.nonzero(np.abs(a) > .012)[0]; a = a[max(0, q[0] - 400):q[-1] + 1500]; a = sg.resample_poly(a, 2, 1).astype(np.float32); a[-700:] *= np.linspace(1, 0, 700); a = a / np.sqrt((a ** 2).mean()) * .11; sf.write(os.path.join(D, n + ".wav"), a, 48000); sf.write("%s/voices/%s.wav" % (LP.HERE, n), a, 48000); LP.SAID[n] = parts or [t]; out[n] = [[round(x, 3), round(y, 3), c] for x, y, c in LP.Line(n, 0.).seq]; print(n, round(len(a) / 48000, 2), "".join(c for _, _, c in out[n]))
    json.dump(out, open(os.path.join(D, "lips.json"), "w"))
