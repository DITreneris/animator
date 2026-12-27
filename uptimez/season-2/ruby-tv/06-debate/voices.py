"""Ruby TV 6, The Debate: the dry lines. Ruby af_sarah, Cain am_michael as in Vote for Cain (his two Yes are those same takes). Whisper hears each. KOKORO_DIR=... python3 voices.py"""
import sys, os, json, shutil, difflib, numpy as np, soundfile as sf, importlib.util
R0 = os.path.abspath(__file__).split('season-2/')[0]; V = R0 + 'season-2/ruby-tv/06-debate/voices/'; sys.path[:0] = [R0 + 'season-2/ruby-tv/01-otto/film', R0 + 'src']
sp = importlib.util.spec_from_file_location('ov', R0 + 'season-2/ruby-tv/01-otto/film/voices.py'); ov = importlib.util.module_from_spec(sp); sp.loader.exec_module(ov)
R, C = 'af_sarah', 'am_michael'; L = dict(hi=("Good morning!", R, 1.1), i1=("Everybody complains about taxes!", R, 1.08), i2=("Our guest today: politician Mike Cain!", R, 1.08), i3=("He promises to fix everything. Before the election!", R, 1.05), low=("Lower taxes?", R, 1.), high=("Higher taxes?", R, 1.), bag=("Is this your bag?", R, .95), have=("Can I have it?", R, .98), fin=("Finally! Both sides agree.", R, 1.02), no1=("No.", C, .95), no2=("No!", C, 1.05), yes3=("Yes.", C, .8)); out = {}
for k in ('yes1', 'yes2'): shutil.copy(R0 + 'season-2/episodes/inserts/word-of-mouth/voices_cain/%s.wav' % k, V + k + '_src.wav')
def fin(a, sr, k, **q): a = ov.tight(a, sr); a[:120] *= np.linspace(0, 1, 120); a[-480:] *= np.linspace(1, 0, 480); a = np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.95, .95); sf.write(V + k + '.wav', a, sr); out[k] = dict(q, dur=round(len(a) / sr, 2), heard=ov.hear(a, sr)); print(k, out[k])
for k, (t, v, s) in L.items():
    best = None
    for f in (1., .95, 1.05, .9):
        a, sr = ov.K.create(t, voice=v, speed=s * f, lang='en-us'); q = difflib.SequenceMatcher(None, ov.norm(t), ov.norm(ov.hear(ov.tight(a, sr), sr))).ratio()
        if best is None or q > best[1] + .01: best = (a, q, f)
    fin(best[0], sr, k, text=t, voice=v, speed=s * best[2])
for k, t in (('yes1', 'Yes.'), ('yes2', 'Yes!')): a, sr = sf.read(V + k + '_src.wav'); os.remove(V + k + '_src.wav'); fin(a, sr, k, text=t, voice=C, speed=.9 if k == 'yes1' else 1.)
json.dump(out, open(V + 'takes.json', 'w'), indent=1)
