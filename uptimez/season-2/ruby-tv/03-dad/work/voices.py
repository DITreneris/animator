"""Ruby TV 3: the dry lines. Ruby af_sarah as in Ruby TV 1-2, Father his Daddy's Home voice (dh_voices.father_line, Tomas's pick B). Whisper hears each."""
import sys, os, json, difflib, numpy as np, soundfile as sf, scipy.signal as sg
R0 = __import__('os').path.abspath(__file__).split('season-2/')[0]; V = R0 + 'season-2/ruby-tv/03-dad/voices/'; sys.path[:0] = [R0 + 'season-2/ruby-tv/01-otto/film', R0 + 'src']
import importlib.util; sp = importlib.util.spec_from_file_location('ov', R0 + 'season-2/ruby-tv/01-otto/film/voices.py'); ov = importlib.util.module_from_spec(sp); sp.loader.exec_module(ov)
os.chdir(R0 + 'src'); import dh_voices as dh
L = dict(d99=('Ninety-nine.', 'dad'), q=("Where does your money come from?", 1.04), d1=('One.', 'dad'), what=('One what?', 1.0), d2=('Two.', 'dad'), talk=('You talk.', 1.0), count=("I'll count.", 1.05), skip=("One, two, skip a few, ninety-nine!", 1.08), money=('And your money?', 'dad'), oops=('Whoops.', 1.0), r1=('One', 1.0)); out = {}
for k, (t, v) in L.items():
    if v == 'dad': z = dh.FATHER[dh.FATHER_VOICE]; a, sr = dh.one((z[0], z[1] * {'d99': 1.18, 'money': 1.08}.get(k, 1.), z[2], ''), t), 48000; a = sg.resample_poly(a, 1, 2); sr = 24000; best = (ov.tight(a, sr),)
    else:
        best = None
        for f in (1., .95, 1.05, .9):
            a, sr = ov.K.create(t, voice='af_sarah', speed=v * f, lang='en-us'); a = ov.tight(a, sr); q = difflib.SequenceMatcher(None, ov.norm(t), ov.norm(ov.hear(a, sr))).ratio()
            if best is None or q > best[1] + .01: best = (a, q, f)
    a = best[0]; a[:120] *= np.linspace(0, 1, 120); a[-480:] *= np.linspace(1, 0, 480); a = np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.95, .95); sf.write(V + k + '.wav', a, sr); out[k] = dict(text=t, voice=v if v == 'dad' else 'af_sarah', speed=(z[1] * {'d99': 1.18, 'money': 1.08}.get(k, 1.)) if v == 'dad' else v * best[2], dur=round(len(a) / sr, 2), heard=ov.hear(a, sr)); print(k, out[k])
json.dump(out, open(V + 'takes.json', 'w'), indent=1)
