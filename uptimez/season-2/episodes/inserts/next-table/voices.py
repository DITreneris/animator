"""The Next Table: the dry lines. Ruby af_sarah, Mike am_michael ; the Client am_fenrir -4 semitones, Suzan ef_dora. KOKORO_DIR=... python3 voices.py"""
import os, sys, json, difflib, numpy as np, soundfile as sf, importlib.util
R0 = os.path.abspath(__file__).split('season-2/')[0]; V = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voices/'); sys.path[:0] = [R0 + 'season-2/ruby-tv/01-otto/film', R0 + 'src']
sp = importlib.util.spec_from_file_location('ov', R0 + 'season-2/ruby-tv/01-otto/film/voices.py'); ov = importlib.util.module_from_spec(sp); sp.loader.exec_module(ov)
L = dict(mayor=("Mike Cain! Our next mayor!", 'af_sarah', 1.05), show=("Come on my show.", 'af_sarah', .95), prob=("Bring your problems.", 'af_sarah', .92), none=("I have no problems!", 'am_michael', 1.05), wife=("I'm his wife.", 'ef_dora', .88),
         smile=("Smile, honey.", 'am_michael', 1.), am=("I AM smiling.", 'ef_dora', .92), vote=("Yes! Vote for me!", 'am_michael', 1.05), know=("You two know each other?", 'af_sarah', 1.05), no_c=("No!", 'am_fenrir', 1.1), no_m=("No!", 'am_michael', 1.),
         tip=("Ooh! A big tipper!", 'af_sarah', .98), windy=("It's windy!", 'am_michael', 1.), her=("Bring her too!", 'af_sarah', 1.), smile2=("Smile, honey.", 'ef_dora', .88)); out = {}
def fin(a, sr, k, t, **q): a = ov.tight(a, sr); a[:120] *= np.linspace(0, 1, 120); a[-480:] *= np.linspace(1, 0, 480); a = np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.95, .95); sf.write(V + k + '.wav', a, sr); out[k] = dict(q, text=t, dur=round(len(a) / sr, 2), heard=ov.hear(a, sr)); print(k, out[k])
for k, (t, v, s) in L.items():
    best = None
    for f in (1., .95, 1.05, .9):
        a, sr = ov.K.create(t, voice=v, speed=s * f, lang='en-us'); a = np.interp(np.arange(0, len(a), 2 ** (-4 / 12)), np.arange(len(a)), a) if v == 'am_fenrir' else a; q = difflib.SequenceMatcher(None, ov.norm(t), ov.norm(ov.hear(ov.tight(a, sr), sr))).ratio()
        if best is None or q > best[1] + .01: best = (a, q, f)
    fin(best[0], sr, k, t, voice=v, speed=s * best[2])
json.dump(out, open(V + 'takes.json', 'w'), indent=1)
