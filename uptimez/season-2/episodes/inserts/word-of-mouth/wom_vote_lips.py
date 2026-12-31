"""Vote for Her: lips from the voice model's own clock (Tomas, 30 Dec 18:33: "revise lip sync"). The old lips.json spread a line's sounds evenly over the take, up to a quarter of a second off.
Kokoro decides how long every sound lasts (/encoder/Round); that number is read out of the model, the spoken piece is said again exactly as in wom_vote_voices.py, and DTW carries its times onto the finished take (its tempo, tone and pauses changed on the way; a take from another voice works the same).
  KOKORO_DIR=/tmp/kkm python3 wom_vote_lips.py   -> voices_vote/lips.json : [start, end, letter] per film frame, 24 a second, picture LEAD ahead; voices_vote/lips_report.json"""
import os, sys, json, numpy as np, soundfile as sf, scipy.signal as sg
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import wom_vote_voices as M
sys.path.insert(0, os.path.join(H, "..", "..", "02-risen")); import e02_lips as LP
from wom_vote_robot_clean import feat, dtw
D = os.path.join(H, "voices_vote"); FPS = 24; LEAD = .06; SR = 24000
MAP = dict(LP.MAP); MAP.update({"ɚ": "C", "ɝ": "C", "ɜ": "C", "ʤ": "C", "ʧ": "C", "ʃ": "C", "ʒ": "C", "j": "E", "O": "O", "I": "A", "A": "E", "W": "A", "Y": "O", "ᵊ": "C", "f": "F", "v": "F", "ɒ": "A"})
VOW = LP.VOW | set("ɚɝɒ")
def clock():
    import onnx, onnxruntime as ort; d = os.environ.get("KOKORO_DIR", "/tmp/kkm"); p = "/tmp/kokoro_clock.onnx"
    if not os.path.exists(p): m = onnx.load(d + "/kokoro-v1.0.onnx"); m.graph.output.append(onnx.helper.make_tensor_value_info("/encoder/Round_output_0", onnx.TensorProto.FLOAT, None)); onnx.save(m, p)
    return ort.InferenceSession(p, providers=["CPUExecutionProvider"])
def say(S, k, V, who, t, sp):
    """the piece as the model says it, and [start, end, sound]"""
    v, lang = V[who]; v = k.get_voice_style(v) if isinstance(v, str) else v; ph = t[1:] if t[0] == "@" else k.tokenizer.phonemize(t, lang); ph = "".join(c for c in ph if c in k.tokenizer.vocab); tk = k.tokenizer.tokenize(ph)
    a, du = S.run(["audio", "/encoder/Round_output_0"], dict(tokens=[[0, *tk, 0]], style=np.asarray(v[len(tk)], np.float32).reshape(1, -1), speed=np.array([sp], np.float32))); du = np.asarray(du).reshape(-1); a = np.asarray(a).reshape(-1); u = len(a) / SR / du.sum(); e = np.r_[0, np.cumsum(du)] * u
    return a, [[e[i + 1], e[i + 2], c] for i, c in enumerate(ph)]
def pieces(y, n):
    """the finished take cut at its n-1 longest silences: [start, end] in seconds"""
    h = SR // 100; e = np.array([np.sqrt((y[i:i + h] ** 2).mean()) for i in range(0, len(y) - h, h)]); v = np.nonzero(e > e.max() * .04)[0]; g = sorted([(v[i + 1] - v[i], v[i], v[i + 1]) for i in range(len(v) - 1)], reverse=True)[:n - 1]; g = sorted(g, key=lambda x: x[1]); ed = [v[0]] + [q for _, p, r in g for q in (p + 1, r)] + [v[-1] + 1]; return [(ed[2 * i] / 100, ed[2 * i + 1] / 100) for i in range(n)]
def sounds(S, k, V, who, read, sp, y):
    P = read.split("|"); out = []
    for t, (s, e) in zip(P, pieces(y, len(P))):
        a, ph = say(S, k, V, who, t, sp); r = pieces(a, 1)[0]; x = a[int(r[0] * SR):int(r[1] * SR)]; z = y[int(s * SR):int(e * SR)]; W = dtw(feat(x), feat(z)); f = lambda q: float(np.interp((q - r[0]) * 200, W[:, 0], W[:, 1]) / 200 + s)
        lead = None                                                                                 # a stress mark and the space before a word last too: that time is the next sound's, unless the take is silent there
        for a0, a1, c in ph:
            if c in "ˈˌ": lead = f(a0) if lead is None else lead; continue
            if c == " ":
                q = z[max(0, int((f(a0) - s) * SR)):int((f(a1) - s) * SR) + 1]
                if len(q) and np.sqrt((q ** 2).mean()) > .12 * np.sqrt((z ** 2).mean()): lead = f(a0) if lead is None else lead; continue
            if c == "ː":
                if out: out[-1][1] = f(a1)
            elif c in LP.SKIP or c in "?!.,… ": out.append([f(a0), f(a1), " "])
            else: out.append([f(a0) if lead is None else lead, f(a1), c]); lead = None
        out.append([e, e + .001, " "])
    out = [o for o in out if o[1] - o[0] > .0005]
    for i, o in enumerate(out[:-1]):
        if o[2] == "ə" and out[i + 1][2] == "ʊ": o[2] = "o"                                       # the British "vote", "Zoe"
        if o[2] == "h": o[2] = out[i + 1][2]                                                       # h has no mouth of its own: it takes the vowel's
    return out
def letters(ph, dur):
    """one letter per film frame: the sound that fills most of it; m b p f v always seen, two frames; nothing for one frame only"""
    n = int(np.ceil((dur + LEAD) * FPS)) + 1; L = []; T0 = -LEAD
    for i in range(n):
        a, b = i / FPS, (i + 1) / FPS; w = {}                                                    # the sound's own time; the frame is shown LEAD earlier
        for s, e, c in ph:
            o = min(b, e) - max(a, s)
            if o > 0: m = "" if c == " " else MAP.get(c, "C"); w[m] = w.get(m, 0) + o * (1.25 if c in VOW else 1.)
        L.append(max(w, key=w.get) if w else "")
    for i in range(1, n - 1):
        if L[i] == "" and L[i - 1] and any(L[i + 1:i + 3]): L[i] = L[i - 1]                       # a gap of a frame or two inside a phrase is no rest
    keep = np.zeros(n, bool)
    for s, e, c in ph:
        m = MAP.get(c, "C") if c != " " else ""
        if m in ("M", "F"): i = min(n - 2, max(0, int(round((s + e) / 2 * FPS - 1)))); L[i] = L[i + 1] = m; keep[i:i + 2] = True
    i = 0
    while i < n:
        j = i
        while j < n and L[j] == L[i]: j += 1
        if j - i == 1 and L[i] and not keep[i]:
            if L[i] in "AEOU" and j < n and L[j] == "C" and not keep[j]: L[j] = L[i]; i = j + 1; continue      # a short vowel is seen: it borrows a frame from the consonant after it
            if j < n and L[j] and not keep[j] and (i == 0 or not L[i - 1] or keep[i - 1] or L[i] == "C"): L[i] = L[j]
            elif i and L[i - 1] and not keep[i - 1]: L[i] = L[i - 1]
        i = max(j, i + 1)
    return [[round(i / FPS + T0, 3), round((i + 1) / FPS + T0, 3), c] for i, c in enumerate(L) if c]
if __name__ == "__main__":
    S = clock(); k, V = M.model(); T = json.load(open(D + "/takes.json")); old = json.load(open(D + "/lips.json")); out, rep = {}, {}
    for n, t in T.items():
        y = sf.read(D + "/%s.wav" % n)[0]; y = sg.resample_poly(y if y.ndim == 1 else y.mean(1), 1, 2); ph = sounds(S, k, V, t["who"], t["read"], t["speed"], y); out[n] = letters(ph, len(y) / SR); en = lambda t: float(np.sqrt((y[max(0, int(t * SR)):int(t * SR) + 1000] ** 2).mean() + 1e-12)) if t * SR < len(y) else 0.; pk = max(en(i / FPS) for i in range(int(len(y) / SR * FPS)))
        while out[n] and en(out[n][-1][0] + LEAD) < .12 * pk: out[n].pop()                          # the word dies away: the mouth closes with it
        rep[n] = [[round(a, 3), round(b, 3), c] for a, b, c in ph]
        at = lambda q, x: next((c for a, b, c in q if a <= x < b), ""); X = np.arange(0, len(y) / SR, 1 / FPS); print("%-13s" % n, "same as before %3d %%" % (100 * np.mean([at(old[n], x) == at(out[n], x) for x in X])), "".join(at(out[n], x) or "." for x in X), "|", "".join(at(old[n], x) or "." for x in X), "|", " ".join("%s%.2f" % (c, a) for a, b, c in ph if c != " "))
    json.dump(out, open(D + "/lips.json", "w")); json.dump(rep, open(D + "/lips_report.json", "w"), ensure_ascii=False)
