"""E09 the seven lines, dry. Don am_onyx (Uptimez's Don), Dad = his series' voice B, the guard's three candidates from Coming to the Meeting. Each heard back by a listener. python3 voices_e09.py"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import where as WH
import sys, difflib, json, re, numpy as np, soundfile as sf, kokoro_onnx, sherpa_onnx as so
M = "/tmp/kk/"; A = M + "sherpa-onnx-whisper-base.en/base.en-"; SR = 24000; O = (WH.E + "voices/")
K = kokoro_onnx.Kokoro(M + "kokoro-v1.0.onnx", M + "voices-v1.0.bin"); R = so.OfflineRecognizer.from_whisper(encoder=A + "encoder.int8.onnx", decoder=A + "decoder.int8.onnx", tokens=A + "tokens.txt", num_threads=2); V = K.get_voice_style
def hear(a): s = R.create_stream(); s.accept_waveform(16000, np.interp(np.arange(int(len(a) * 16000 / SR)) / 16000, np.arange(len(a)) / SR, a).astype(np.float32)); R.decode_stream(s); return s.result.text.strip()
def tight(a, th=.02): i = np.nonzero(np.abs(a) > th * np.abs(a).max())[0]; a = a[max(0, i[0] - 240):i[-1] + 900].copy(); n = min(700, len(a)); a[-n:] *= np.linspace(1, 0, n); return a
norm = lambda t: re.sub("[^a-z ]", "", t.lower()); mixv = lambda a, b, k: ((1 - k) * V(a) + k * V(b)).astype(np.float32)
W = dict(don=(V("am_onyx"), "en-us", 0), dad=(mixv("am_onyx", "bm_george", .45), "en-us", -3), gA=(V("am_michael"), "en-us", -4), gB=(V("bm_daniel"), "en-gb", -3), gC=(mixv("am_echo", "am_onyx", .35), "en-us", -5))
L = [("1_don", "don", "Goodnight, superstar.", ("Goodnight, superstar.", "Good night... superstar."), (.92, .86)), ("2_dad", "dad", "Son. We need to talk.", ("Son. We need to talk.", "Son... We need to talk."), (.88, .84)), ("3_dad", "dad", "Get rid of him.", ("Get rid of him.",), (.86, .80, .92)),
     ("4_guard_A", "gA", "Which one?", ("Which one?",), (.92, .86, 1.)), ("4_guard_B", "gB", "Which one?", ("Which one?",), (.92, .86, 1.)), ("4_guard_C", "gC", "Which one?", ("Which one?",), (.92, .86, 1.)), ("5_dad", "dad", "The quiet one.", ("The quiet one.", "The... quiet one."), (.84, .80, .90)), ("6_don", "don", "Who did this?", ("Who did this?",), (.90, .84, .96)), ("7_dad", "dad", "A fan.", ("A fan.", "A... fan.", "A fan!"), (.84, .90, .80, 1.))]
J = {}
for n, w, t, gives, sps in L:
    v, lang, st = W[w]; best = None
    for g in gives:
        for s in sps:
            a = np.asarray(K.create(g, voice=v, speed=s, lang=lang)[0], float)
            if st: f = 2 ** (st / 12); a = np.interp(np.arange(0, len(a), f), np.arange(len(a)), a)
            a = tight(a); h = [hear(x) for x in (np.r_[np.zeros(7000), a, np.zeros(9000)], np.r_[np.zeros(2400), a, np.zeros(14000)], np.r_[a, np.zeros(12000)])]; q = sum(difflib.SequenceMatcher(None, norm(t), norm(x)).ratio() for x in h) / 3
            if best is None or q > best[0] + .01: best = (q, a, g, s, h)
    q, a, g, s, h = best; a = np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.95, .95); sf.write(O + n + ".wav", a.astype(np.float32), SR); J[n] = dict(text=t, give=g, speed=s, len=round(len(a) / SR, 2), heard=h); print(n, g, s, round(len(a) / SR, 2), round(q, 2), h, flush=True)
json.dump(J, open(O + "takes.json", "w"), indent=1)
G = lambda s: np.zeros(int(s * SR)); r = lambda n: sf.read(O + n + ".wav")[0]
for c in "ABC": sf.write(O + "all_%s.wav" % c, np.r_[G(.3), r("1_don"), G(.9), r("2_dad"), G(.9), r("3_dad"), G(.7), r("4_guard_" + c), G(.8), r("5_dad"), G(1.1), r("6_don"), G(.6), r("7_dad"), G(.6)].astype(np.float32), SR)
sf.write(O + "guards.wav", np.r_[G(.2), r("4_guard_A"), G(.8), r("4_guard_B"), G(.8), r("4_guard_C"), G(.4)].astype(np.float32), SR)
