"""Photo Booth regression gate: what Tomas approved or locked must draw byte for byte the same (0/255).
  python3 regress.py --save   (only after Tomas approves a still: writes baseline/*.png)
  python3 regress.py          (exit 1 on any locked still that changed, on a broken loop seed, or a failed sub-gate)
Locked now (12 Dec): shot 1 keys k0-k3 (two cold rounds), the outside set (booth, park, props: the audit's lock), 3b and s6 (Tomas: taip, 12 Dec).
Also runs: frame 0 drawn twice (0/255), safe.py (dead zones, shot 1). Validate: --plant moves one pixel's worth (must FAIL)."""
import os, sys, subprocess, importlib.util, numpy as np, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, 'baseline')
def load(n):
    spec = importlib.util.spec_from_file_location(n, os.path.join(HERE, n + '.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
F = load('frame0'); F.THUMB[0] = 'v5b'
X = load('exterior')
S3 = load('shot3')
S2 = load('shot2')
LOCKED = {'k0_frame0': lambda: F.booth(0), 'k1_contact': lambda: F.booth(12), 'k2_out': lambda: F.booth(16), 'k3_photo': lambda: F.booth(30),
          'ext_set': X.shot_set, 'ext_s4': X.shot4,   # s4: Tomas "tinka" 12 Dec (Eva's canon grip + quiet hands)
          's3b': S3.booth3b, 'ext_s6': X.shot6, 'ext_s6a': X.shot6a,
          'ext_s5a': lambda: X.shot5('a'), 'ext_s5ab': lambda: X.shot5('ab'), 'ext_s5b': lambda: X.shot5('b'),
          'ext_s7a': lambda: X.shot7('a'), 'ext_s7b': lambda: X.shot7('b', ai=(112, None, 6)),   # 2A: MY AI rolled out (Tomas 'toliau' 13 Dec)
          'ext_s8a': lambda: X.shot8('a'), 'ext_s8b': lambda: X.shot8('b'),
          'ext_s9': X.shot9,
          'ext_s10a': lambda: X.shot10(0.45),
          's2a1': lambda: S2.shot2('a1'), 's2a2': lambda: S2.shot2('a2'),
          's2b': S2.shot2b,
          'ext_h5': lambda: X.handover('snatch', .3), 'ext_h7': lambda: X.handover('back', .3),   # 1A inserts: Tomas "good" 13 Dec
          's3a1': lambda: S2.shot3a('1'), 's3a2': lambda: S2.shot3a('2')}   # s3a: Tomas "tinka" 12 Dec   # pleated drapes (grill B/A/A): Tomas "tinka" 12 Dec, all relocked   # 2b = 2a2 frozen (Tomas A); photo 2 of the strip from it (5-7 relocked, photo 2 only)   # s2a: Tomas "tinka" 12 Dec   # s10: Tomas "tinka" 12 Dec
SEAM = lambda: X.shot10(1.0)   # the loop's last frame must equal frame 0 (checked below)   # s9: Tomas "tinka" 12 Dec   # s8: Tomas "tinka, keisk" 12 Dec   # s7: Tomas "priimam su kanonu" 12 Dec   # s5: Tomas "tinka" 12 Dec   # s6/s6a: Tomas "tinka" 12 Dec (one hand, claw, push 1.6x)             # 12 Dec: Tomas "taip" on 3b and s6 step 1; "tinka" on thumb v5b + wrist A (k0, k1, 3b, s6 rebaselined)
if '--plant' in sys.argv: F.AX += 1
arr = lambda s: np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_stride() // 4, 4)[:, :s.get_width(), :3].astype(int)
bad = []
for name, fn in LOCKED.items():
    s = fn(); p = os.path.join(B, name + '.png')
    if '--save' in sys.argv: s.write_to_png(p); continue
    if not os.path.exists(p): bad.append(f'{name}: no baseline'); continue
    d = np.abs(arr(s) - arr(cairo.ImageSurface.create_from_png(p))); m = int(d.max())
    print(f'{"PASS" if m == 0 else "FAIL"}  {name}: max diff {m}/255, {int((d.max(2) > 0).sum())} px changed')
    if m: bad.append(name)
if '--save' in sys.argv: print('baselines saved:', list(LOCKED)); sys.exit(0)
a, b = arr(F.booth(0)), arr(F.booth(0)); m = int(np.abs(a - b).max()); print(f'{"PASS" if m == 0 else "FAIL"}  frame 0 drawn twice: {m}/255')
z = int(np.abs(arr(SEAM()) - arr(F.booth(0))).max()); print(f'{"PASS" if z == 0 else "FAIL"}  loop seam (s10 end vs frame 0): {z}/255')
if z: bad.append('loop seam')
if m: bad.append('frame 0 seed')
r = subprocess.run([sys.executable, os.path.join(HERE, 'safe.py')], capture_output=True, text=True)
ok = r.returncode == 0; print(f'{"PASS" if ok else "FAIL"}  safe.py: ' + [l for l in r.stdout.splitlines() if 'checked' in l][0])
if not ok: bad.append('safe.py')
print('REGRESS PASS' if not bad else 'REGRESS FAIL: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
