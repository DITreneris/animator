"""Fail if any 100 ms window of mix.wav is under -60 dB."""
import sys, wave, numpy as np
w = wave.open('mix.wav')
sr = w.getframerate()
pcm = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(np.float32) / 32767
win = int(0.1 * sr)
bad = 0
for i in range(0, len(pcm) - win, win):
    rms = float(np.sqrt(np.mean(pcm[i:i + win] ** 2)) + 1e-12)
    db = 20 * np.log10(rms)
    if db < -60:
        bad += 1
        print(f'FAIL {i / sr:5.2f}s {db:7.1f} dB')
print(f'windows under -60 dB: {bad}')
print('ROOM PASS' if not bad else 'ROOM FAIL')
sys.exit(1 if bad else 0)
