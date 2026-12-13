"""Dead-zone gate for Photo Booth shot 1 (frames 0-36), the series' way (thank-you/v2/safe.py; lessons 79, 98, 125, 170),
at 1080x1920 for Reels, TikTok and Shorts together:
  T  every text box (the caption) inside x 60-960, y 210-1600;
  R  no story box (faces, the thumb, the elbow contact) under the right button rail: x > 940 while y is in 760-1720;
  B  no story box below y 1700 (caption, likes, buttons).
The series bar is the series' own (every episode ships it) and is not a text box here.
Exits 1 on any miss.  python3 safe.py   |   python3 safe.py --plant  (moves the caption and the robot: must FAIL)"""
import sys, os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('f0', os.path.join(HERE, 'frame0.py')); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)
F.THUMB[0] = 'v5b'
if '--plant' in sys.argv:
    F.AX += 120; F.CAPTION = ('Asked my AI for ONE photo together, a very long line',) 
bad = []; nt = ns = 0
for f in range(0, 37):
    F.booth(f)
    for lab, x0, y0, x1, y1 in F.BOXES:
        nt += 1
        if x0 < 60 or x1 > 960 or y0 < 210 or y1 > 1600: bad.append(f'T f{f} {lab!r} ({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f})')
    for lab, x0, y0, x1, y1 in F.STORY:
        ns += 1
        if x1 > 940 and y1 > 760 and y0 < 1720: bad.append(f'R f{f} {lab} ({x0:.0f},{y0:.0f})-({x1:.0f},{y1:.0f}) under the right rail by {x1 - 940:.0f} px')
        if y1 > 1700: bad.append(f'B f{f} {lab} bottom at {y1:.0f}')
seen = set()
for b in bad:
    k = b.split(' (')[0].split(' ', 2)[2] if b.startswith(('R', 'B')) else b[:40]
    if (b[0], k) in seen: continue
    seen.add((b[0], k)); print('FAIL', b)
print(f'{nt} text boxes, {ns} story boxes checked over 37 frames; {len(bad)} misses')
print('SAFE PASS' if not bad else 'SAFE FAIL'); sys.exit(1 if bad else 0)
