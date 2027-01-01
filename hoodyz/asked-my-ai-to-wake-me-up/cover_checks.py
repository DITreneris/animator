"""Write cover checks: full already exists; 120x213 and grid crop y 240-1680."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'cover_checks')
os.makedirs(OUT, exist_ok=True)
for name in 'ABC':
    src = os.path.join(HERE, f'HOODYZ_Five_More_{name}.png')
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', 'scale=120:213', os.path.join(OUT, f'{name}_120.png')])
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', 'crop=1080:1440:0:240', os.path.join(OUT, f'{name}_grid.png')])
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', src, os.path.join(OUT, f'{name}_full.png')])
print('COVER CHECKS written', OUT)
