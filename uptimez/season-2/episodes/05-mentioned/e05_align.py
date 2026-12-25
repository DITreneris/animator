"""E05: when each sound is said, measured, not spread. Kokoro's own frame durations (its duration predictor, read as a second output of the same model) for the
same words, voice and speed, laid on the take by its loudness curve.   KOKORO_DIR=... python3 e05_align.py  -> voices/phones.json: {line: [[phoneme, start, end], ...]} in seconds of the take
Replaces e02_lips' even spread for this film (docs/rules-lipsync.md, 3.1): that spread slid over the pauses inside "Buy FIND. Be like me." and "Uptime Z"."""
import os, json, glob, tempfile, numpy as np, soundfile as sf, onnx
from kokoro_onnx import Kokoro
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.environ.get("KOKORO_DIR", "/home/claude/models/kokoro"); SRC = sorted(glob.glob(D + "/*.onnx"))[0]; TIMED = os.path.join(tempfile.gettempdir(), "kokoro_timed.onnx")
V = {"otto": ("am_puck", 1.0), "don": ("am_onyx", 1.0), "ruby": ("af_sarah", 1.05), "robot": None}
LINES = {"1_ruby": ("ruby", ["Yesterday,", "Uptime Z exploded."]), "1b_otto": ("otto", None), "2_angry": ("otto", None), "2_otto": ("otto", None), "3a_don": ("don", None), "3b_don": ("don", None), "4a_don": ("don", None), "4c_don": ("don", None), "6r_ruby": ("ruby", None), "6s_ruby": ("ruby", None), "8_robot": ("robot", None)}
STEP = .005


def model():
    if not os.path.exists(TIMED):
        m = onnx.load(SRC); m.graph.output.append(onnx.helper.make_tensor_value_info("/encoder/Clip_output_0", onnx.TensorProto.FLOAT, None)); onnx.save(m, TIMED)
    return Kokoro(TIMED, sorted(glob.glob(D + "/voices*"))[0])


def env(a, sr): h = int(sr * STEP); e = np.array([np.sqrt((a[i:i + h] ** 2).mean()) for i in range(0, len(a) - h, h)]); e = np.convolve(e, np.ones(3) / 3, "same"); return np.sqrt(e / e.max())


def synth(k, text, voice, speed):
    ph = k.tokenizer.phonemize(text, "en-us"); tk = k.tokenizer.tokenize(ph); a, d = k.sess.run(None, {"tokens": np.array([[0, *tk, 0]], np.int64), "style": np.asarray(k._style_for(k.get_voice_style(voice), len(tk)), np.float32).reshape(1, 256), "speed": np.array([speed], np.float32)})[:2]; a = np.ravel(a); d = np.ravel(d).astype(float); u = len(a) / d.sum() / 24000; t = np.concatenate([[0], np.cumsum(d)]) * u
    inv = {v: c for c, v in k.tokenizer.vocab.items()}; return a, [(inv[x], t[i + 1], t[i + 2]) for i, x in enumerate(tk)]


def fit(k, take, text, voice, base, lo, hi):
    """the start, the speed and the fit of these words inside lo..hi of the take"""
    best = (-1,)
    for f in (1.0, .97, 1.03):
        a, ph = synth(k, text, voice, base * f)
        for s in np.arange(.94, 1.07, .01):
            e = env(a, 24000); n = int(len(e) * s); e = np.interp(np.linspace(0, len(e) - 1, n), np.arange(len(e)), e); on = np.nonzero(e > .2)[0]; e = e[on[0]:on[-1] + 1]
            for o in range(int(lo / STEP), max(int(lo / STEP) + 1, int(hi / STEP) - len(e) + 4)):
                w = take[o:o + len(e)]
                if len(w) < len(e) * .95: continue
                x = e[:len(w)]; c = float(np.corrcoef(w, x)[0, 1]) - abs(s - 1) * .3
                if c > best[0]: best = (c, o * STEP - on[0] * STEP, s, ph, f)
    return best


if __name__ == "__main__":
    k = model(); meta = json.load(open(HERE + "/voices/takes.json")); out = {}
    for n, (who, parts) in LINES.items():
        a, sr = sf.read(HERE + "/voices/%s.wav" % n); t = env(a, sr); give = parts or meta[n]["give"].split("|"); lo, res = 0., []
        if who == "robot":
            import e05_voices as E; v = E.bc.si.ROBOTS["B"]; voice, base = v[0], v[1] * 1.12
        else: voice, base = V[who]
        for i, g in enumerate(give):
            c, o, s, ph, f = fit(k, t, g, voice, base, lo, len(a) / sr); P = [(p, round(o + x * s, 3), round(o + y * s, 3)) for p, x, y in ph]; res += P; lo = [q for q in P if q[0].isalpha()][-1][1] + .08; print("%-8s %-24s fit %.2f speed %.2f x%.2f" % (n, g, c, f, s))
        out[n] = res; print("   ", " ".join("%s%.2f" % (p, x) for p, x, y in res), "| %.2f" % (len(a) / sr))
    json.dump(out, open(HERE + "/voices/phones.json", "w"), ensure_ascii=False)
