"""v7: MY AI's "Try journaling." in the series' LOCKED voice (same chain as perfect-date/vo/voices.py):
Kokoro am_puck at speed 0.85 (as perfect-date's lines: clearer under the latch), pitched 1.35x with a light echo.
Set KOKORO_DIR to the folder with kokoro.onnx and voices.bin."""
import os, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
D = os.environ.get('KOKORO_DIR', '.')
CHAIN = 'asetrate=24000*1.35,aresample=24000,aecho=0.8:0.5:20:0.22,highpass=f=90'
k = Kokoro(os.path.join(D, 'kokoro.onnx'), os.path.join(D, 'voices.bin'))
a, sr = k.create('Try journaling.', voice='am_puck', lang='en-us', speed=0.85)
nz = np.where(np.abs(a) > .01)[0]; a = a[max(0, nz[0] - 120):nz[-1] + 1500]
here = os.path.dirname(os.path.abspath(__file__))
sf.write(os.path.join(here, 'raw_ai.wav'), a, sr)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', os.path.join(here, 'raw_ai.wav'), '-af', CHAIN, '-ar', '48000', '-ac', '1', os.path.join(here, 'ai_journaling.wav')], check=True)
os.remove(os.path.join(here, 'raw_ai.wav'))
print('ai_journaling', round(len(sf.read(os.path.join(here, 'ai_journaling.wav'))[0]) / 48000, 2), 's')
