#!/usr/bin/env python3
"""Continuity gate: per-frame change between neighbours. A spike that is not a declared cut, impact or move fails.
usage: continuity.py video.mp4 --cuts 36,54,... [--declared 121,122,...]   exit 1 on any undeclared spike
--cuts also allows the frame after each cut; --declared allows exactly the listed frames (a camera move, a reveal)."""
import sys, subprocess, numpy as np
def frames(flag):
    return {int(x) for x in sys.argv[sys.argv.index(flag) + 1].split(',') if x} if flag in sys.argv else set()
v = sys.argv[1]; allowed = frames('--cuts'); declared = frames('--declared')
W, H = 270, 480
p = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
a = np.frombuffer(p, np.uint8).reshape(-1, H, W).astype(np.float32)
d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))          # d[i] = change from frame i to i+1
med = np.median(d); thr = max(med * 4, 3.0)
spikes = [i + 1 for i, x in enumerate(d) if x > thr]
moves = [f for f in spikes if f not in allowed and f - 1 not in allowed]
bad = [f for f in moves if f not in declared]
print(f'frames {len(a)}  median {med:.2f}  threshold {thr:.2f}')
print('spikes:', [(f, round(float(d[f - 1]), 1)) for f in spikes])
print('DECLARED:', [f for f in moves if f in declared])
print('UNDECLARED:', bad)
sys.exit(1 if bad else 0)
