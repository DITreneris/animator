"""My AI Made Me Rich v5, stage 7: the voices.
MY AI: the series' LOCKED voice (Kokoro am_puck, pitched 1.35x + light echo; perfect-trip/vo/voices.py), three lines.
Hoody: Tomas's takes (14 Dec), picked by measurement (Tomas: "tu parink geriausius"): trimmed tight, H lines sped up
without a pitch change (atempo 1.25) and lightly compressed; each checked by speech recognition.
  KOKORO_DIR=~/kokoro python3 vo/voices.py     writes vo/final/*.wav (48 kHz mono) and vo/final/lines.json"""
import os, sys, json, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from takes import load, save, recogniser, asr
from fit import tight, norm

OUT = os.path.join(HERE, 'final'); os.makedirs(OUT, exist_ok=True)
AI_CHAIN = 'asetrate=24000*1.35,aresample=24000,aecho=0.8:0.5:20:0.22,highpass=f=90'
AI_LINES = [('ai_trust', 'Trust me.', .85), ('ai_reinvest', 'Reinvesting.', .85), ('ai_yousaid', "You said, make me rich.", .9)]
HOODY = [  # name, source, tempo, the words recognition must hear (None: a reaction)
    ('h_makemerich', 'fit/H1_rec81_t1_x1.25.wav', None, 'make me rich'),
    ('h_isaid', 'fit/H2_rec82_t1_x1.25.wav', None, 'i said make me rich'),
    ('h_effort', 'takes/rec83_t3.wav', 'tight', None),
    ('h_oh_gasp', 'takes/rec84_t2.wav', 'tight', None),
    ('h_sigh', 'takes/rec85_t4.wav', 'tight', None),
    ('h_oh_hope', 'takes/rec86_t3.wav', 'tight', None)]

if __name__ == '__main__':
    from kokoro_onnx import Kokoro
    D = os.environ.get('KOKORO_DIR', os.path.expanduser('~/kokoro'))
    k = Kokoro(os.path.join(D, 'kokoro-v1.0.onnx'), os.path.join(D, 'voices-v1.0.bin'))
    rec = recogniser(); meta = {}
    for name, text, speed in AI_LINES:
        a, sr = k.create(text, voice='am_puck', lang='en-us', speed=speed)
        nz = np.where(np.abs(a) > .01)[0]; a = a[max(0, nz[0] - 120):nz[-1] + 1500]
        raw = os.path.join(OUT, 'raw_' + name + '.wav'); sf.write(raw, a, sr)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', AI_CHAIN, '-ar', '48000', '-ac', '1', os.path.join(OUT, name + '.wav')], check=True); os.remove(raw)
        b, sr2 = load(os.path.join(OUT, name + '.wav')); heard = asr(rec, b, sr2)
        meta[name] = dict(text=text, dur=round(len(b) / sr2, 2), heard=heard, ok=norm(heard) == norm(text))
    for name, src, mode, words in HOODY:
        a, sr = load(os.path.join(HERE, src)); a = tight(a, sr) if mode == 'tight' else a
        save(os.path.join(OUT, name + '.wav'), a, sr); heard = asr(rec, a, sr)
        meta[name] = dict(src=src, dur=round(len(a) / sr, 2), heard=heard, ok=(norm(heard) == norm(words)) if words else None)
    json.dump(meta, open(os.path.join(OUT, 'lines.json'), 'w'), indent=1)
    for n, m in meta.items(): print('%-14s %.2f s  %-5s "%s"' % (n, m['dur'], {True: 'OK', False: 'MISS', None: '-'}[m['ok']], m['heard']))
