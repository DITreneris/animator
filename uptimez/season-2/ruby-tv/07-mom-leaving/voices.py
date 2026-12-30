"""The lines. Mom: her voice F shouting, as in The Best Candidate (sound_on.age, shout_hard). Ruby af_sarah.   KOKORO_DIR=... python3 voices.py"""
import os, sys; D = os.path.dirname(os.path.abspath(__file__)) + "/"; sys.path.insert(0, D + "../../../src")
import numpy as np, soundfile as sf, sherpa_onnx, scipy.signal as sg, difflib, re, json
_c = os.getcwd(); os.chdir(D + "../../../src"); import sound_on as so; si = so.si; import sound_bc as bc, dh_voices as dv; os.chdir(_c); SR = so.SR; MD = os.environ.get("KOKORO_DIR", "/home/claude/models") + "/sherpa-onnx-whisper-base.en/base.en-"
R = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=MD + "encoder.int8.onnx", decoder=MD + "decoder.int8.onnx", tokens=MD + "tokens.txt", num_threads=2)
def hear(a): x = sg.resample_poly(np.concatenate([np.zeros(SR // 3), a, np.zeros(SR // 2)]), 16000 // np.gcd(16000, SR), SR // np.gcd(16000, SR)).astype(np.float32); s = R.create_stream(); s.accept_waveform(16000, x); R.decode_stream(s); return s.result.text.strip()
def clean(a): a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / 24000)), np.arange(len(a)), a); i = np.where(np.abs(a) > .01)[0]; return a[max(0, i[0] - 600):i[-1] + 2400]
V = so.blend("bf_alice", "bm_lewis", .30); n_ = lambda t: re.sub("[^a-z ]", "", t.lower()); out = {}
def mom(t, sp): return so.shout_hard(so.age(clean(np.asarray(si.K.create(t, voice=V, speed=sp, lang="en-gb")[0], np.float64))), drive=5., strain=1.2)
def ruby(t, sp): a = clean(np.asarray(si.K.create(t, voice="af_sarah", speed=sp, lang="en-us")[0], np.float64)); return a / np.sqrt((a ** 2).mean()) * .12
for k, f, t, S in (("mthing", lambda t, s: bc.mom(t, s), "One more thing.", (1., .95, 1.05)), ("mcoat", lambda t, s: bc.mom(t, s), "Take a coat.", (1., .95, 1.05)), ("mcall", lambda t, s: bc.mom(t, s), "Call your mother!", (1.05, 1., .95)), ("dout", lambda t, s: dv.father_line(t), "Take her out.", (1.,)), ("dnot", lambda t, s: dv.father_line(t), "Not her.", (1.,)), ("down", mom, "Put me down!", (.86, .92, .8, 1.)), ("stay", mom, "I'm not leaving!", (.9, .96, .84, 1.)), ("finally", ruby, "Finally.", (.85, .9, .8))):
    best = max(((difflib.SequenceMatcher(None, n_(t), n_(h)).ratio(), -i, a, h) for i, a, h in ((i, a, hear(a)) for i, a in enumerate(f(t, s) for s in S))), key=lambda q: q[:2]); sf.write(D + "voices/%s.wav" % k, best[2], SR); out[k] = dict(text=t, heard=best[3], dur=round(len(best[2]) / SR, 2)); print(k, out[k])
json.dump(out, open(D + "voices/takes.json", "w"), indent=1)
