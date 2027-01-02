#!/usr/bin/env python3
"""Continuity gate: per-frame change between neighbours. A spike that is not a declared cut, impact or story snap fails.
usage: continuity.py video.mp4 [--cuts 36,66,...]  exit 1 on any undeclared spike"""
import sys, subprocess, numpy as np

# Camera cuts, planned impacts, and declared story snaps for this episode.
# Story snaps: wake 10-11, lamp/rail 259-261, reach 284-285, grip transfer 287-294,
# settle 299-300, turn 438-440, spin settle 449/452/453.
DEFAULT = '36,66,165,339,465,120,227,258,282,435,10,11,259,260,261,284,285,287,288,289,290,291,292,293,294,299,300,438,439,440,449,452,453'
if len(sys.argv) < 2 or sys.argv[1].startswith('-'):
    print('usage: continuity.py video.mp4 [--cuts 36,66,...]', file=sys.stderr)
    sys.exit(2)
v = sys.argv[1]
allowed = {int(x) for x in DEFAULT.split(',')}
if '--cuts' in sys.argv:
    allowed = {int(x) for x in sys.argv[sys.argv.index('--cuts') + 1].split(',') if x}
W, H = 270, 480
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True)
if r.returncode or not r.stdout:
    print('ffmpeg decode failed', file=sys.stderr)
    sys.exit(2)
p = r.stdout
if len(p) % (W * H):
    print('ffmpeg decode failed', file=sys.stderr)
    sys.exit(2)
a = np.frombuffer(p, np.uint8).reshape(-1, H, W).astype(np.float32)
d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))  # d[i] = change from frame i to i+1
med = np.median(d)
thr = max(med * 4, 3.0)
bad = [i + 1 for i, x in enumerate(d) if x > thr and (i + 1) not in allowed]
print(f'frames {len(a)} median {med:.2f} threshold {thr:.2f}')
print('spikes:', [(i + 1, round(float(d[i]), 1)) for i, x in enumerate(d) if x > thr])
print('UNDECLARED:', bad)
sys.exit(1 if bad else 0)
