"""Local snap gate (Photo Booth): a 1-2 frame jump, i.e. a frame-to-frame change far above its neighbours' (median of
the 6 around it, x4 and over 4.0 grey levels). Sustained motion (a push, a walk) is not a snap; continuity.py's
global threshold (median x4) flags every ramp in a film with holds. Declared cuts, flashes and impacts are allowed.
usage: snaps.py film.mp4 --cuts 36,80,...   exit 1 on an undeclared snap"""
import sys, subprocess, numpy as np
v = sys.argv[1]; allowed = set()
if '--cuts' in sys.argv: allowed = {int(x) for x in sys.argv[sys.argv.index('--cuts') + 1].split(',') if x}
W, H = 270, 480
p = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
a = np.frombuffer(p, np.uint8).reshape(-1, H, W).astype(np.float32)
d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))                # d[i]: frame i -> i+1
snaps = []
for i, x in enumerate(d):
    nb = [d[j] for j in range(max(0, i - 3), min(len(d), i + 4)) if j != i]
    if x > 4.0 and x > 4 * max(np.median(nb), .5): snaps.append((i + 1, round(float(x), 1)))
bad = [(f, x) for f, x in snaps if not any(abs(f - c) <= 1 for c in allowed)]
print('snaps:', snaps); print('UNDECLARED:', bad)
print('SNAPS PASS' if not bad else 'SNAPS FAIL'); sys.exit(1 if bad else 0)
