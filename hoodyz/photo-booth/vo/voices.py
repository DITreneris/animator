"""Photo Booth voices (13 Dec). Hoody: Tomas's recordings (raw/rec74-79.wav from My_recording_74-79.m4a), one take per line,
picked by measurement (takes.json: duration, peak, pitch rise, speech recognition), cut with 15 ms fades, high-passed and
lightly compressed. MY AI: the series' locked voice (perfect-date/vo/voices.py: Kokoro am_puck, speed 0.85, pitched 1.35x,
light echo). Needs kokoro-onnx; KOKORO_DIR with kokoro.onnx and voices.bin.
Writes vo/<name>.wav, mono 48 kHz."""
import os, json, subprocess, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, 'raw'); SR = 48000
TAKES = json.load(open(os.path.join(R, 'takes.json')))
# line: (recording, take index from takes.json, why)
PICK = {'h_together': (74, 'together', 2),   # take 3: 0.63 s, the strongest, rises +129 Hz (a question), ASR "one together"
        'h_where':    (75, 'where', 4),      # take 5: the only one ASR hears as "Where am I?" in all tempo variants
        'h_huh':      (77, 'huh', 4),        # take 5: rises +69 Hz, ASR "Huh?"
        'h_mmf':      (76, 'mmf', 1),        # take 2: 0.41 s, the strongest
        'h_oof':      (78, 'oof', 0),        # take 1: the strongest
        'h_sigh':     (79, 'sigh', 3)}       # take 4: the fuller of the two sighs (1.0 s)
HOODY = 'highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=2dB'

def ff(src, dst, af):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-af', af, '-ar', str(SR), '-ac', '1', dst], check=True)

for name, (n, key, i) in PICK.items():
    a, sr = sf.read(os.path.join(R, f'rec{n}.wav')); t = TAKES[key][i]
    x = a[max(0, int((t['a'] - .03) * sr)):int((t['b'] + .06) * sr)].copy()
    f = int(.015 * sr); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    sf.write('/tmp/_v.wav', x, sr); ff('/tmp/_v.wav', os.path.join(HERE, name + '.wav'), HOODY)

from kokoro_onnx import Kokoro
k = Kokoro(os.path.join(os.environ.get('KOKORO_DIR', '/tmp/kokoro'), 'kokoro.onnx'), os.path.join(os.environ.get('KOKORO_DIR', '/tmp/kokoro'), 'voices.bin'))
def say(name, text, voice, speed, chain):
    a, sr = k.create(text, voice=voice, speed=speed, lang='en-us')
    nz = np.where(np.abs(a) > .01)[0]; a = a[max(0, nz[0] - 120):nz[-1] + 1500]
    sf.write('/tmp/_k.wav', a, sr); ff('/tmp/_k.wav', os.path.join(HERE, name + '.wav'), chain)
say('ai_inside', "You're in it.", 'am_puck', .85, 'asetrate=24000*1.35,aresample=24000,aecho=0.8:0.5:20:0.22,highpass=f=90')   # MY AI, locked
# Eva: silent in this episode (Tomas 13 Dec: no Eva voice).
for f in sorted(os.listdir(HERE)):
    if f.endswith('.wav'): print(f, round(sf.info(os.path.join(HERE, f)).duration, 2))
