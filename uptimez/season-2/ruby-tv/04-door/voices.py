"""Ruby TV 4, WHAT DOOR?: the dry lines. Benny im_nicola (C, Tomas 24 Dec). Ruby af_sarah as in Ruby TV 1-2, Father his Daddy's Home voice (dh_voices.father_line, Tomas's pick B). Whisper hears each. The comma in b2 is for the voice only (heard right with it); the caption is "How old am I?"."""
import sys, os, json, difflib, numpy as np, soundfile as sf, scipy.signal as sg
R0 = __import__('os').path.abspath(__file__).split('season-2/')[0]; V = R0 + 'season-2/ruby-tv/04-door/voices/'; sys.path[:0] = [R0 + 'season-2/ruby-tv/01-otto/film', R0 + 'src']
import importlib.util; sp = importlib.util.spec_from_file_location('ov', R0 + 'season-2/ruby-tv/01-otto/film/voices.py'); ov = importlib.util.module_from_spec(sp); sp.loader.exec_module(ov)
os.chdir(R0 + 'src'); import dh_voices as dh
N_ = 'im_nicola'; L = dict(r0=("At the Golden Lion, the first one's on the house!", 1.08), r1=("Today is Benny's birthday!", 1.05), b1=("It's not my birthday.", N_), d1=('It is now.', 'dad'), r2=('How old are you, Benny?', 1.04), b2=('How old, am I?', N_), d2=('Ninety-nine.', 'dad'), b3=('Is that the door out?', N_), d3=('What door?', 'dad'), r3=('What Benny?', .98)); out = {}
for k, (t, v) in L.items():
    if v == 'dad': z = dh.FATHER[dh.FATHER_VOICE]; a, sr = dh.one((z[0], z[1] * {'d1': 1.12, 'd2': 1.12, 'd3': 1.08}.get(k, 1.), z[2], ''), t), 48000; a = sg.resample_poly(a, 1, 2); sr = 24000; best = (ov.tight(a, sr),)
    else:
        best = None
        for f in (1., .95, 1.05, .9):
            a, sr = ov.K.create(t, voice=N_ if v == N_ else 'af_sarah', speed=(1. if v == N_ else v) * f, lang='en-us'); a = ov.tight(a, sr); q = difflib.SequenceMatcher(None, ov.norm(t), ov.norm(ov.hear(a, sr))).ratio()
            if best is None or q > best[1] + .01: best = (a, q, f)
    a = best[0]; a[:120] *= np.linspace(0, 1, 120); a[-480:] *= np.linspace(1, 0, 480); a = np.clip(a / np.sqrt((a ** 2).mean()) * .1, -.95, .95); sf.write(V + k + '.wav', a, sr); out[k] = dict(text=t, voice=v if v in ('dad', N_) else 'af_sarah', speed=(z[1] * {'d1': 1.12, 'd2': 1.12, 'd3': 1.08}.get(k, 1.)) if v == 'dad' else (1. if v == N_ else v) * best[2], dur=round(len(a) / sr, 2), heard=ov.hear(a, sr)); print(k, out[k])
json.dump(out, open(V + 'takes.json', 'w'), indent=1)
