#!/usr/bin/env python3
"""Picture gate only. Fails on size, frame rate, frame count, or BT.709 tags.
Usage: python picture_qa.py film.mp4 [frames]
Does not check loudness or speech."""
import json, subprocess, sys

def run(*a):
    p=subprocess.run(a, capture_output=True, text=True)
    return p.stdout+p.stderr

film=sys.argv[1]
frames=int(sys.argv[2]) if len(sys.argv)>2 else 510
raw=run('ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries',
        'stream=width,height,r_frame_rate,nb_read_frames,color_primaries,color_transfer,color_space','-of','json',film)
v=json.loads(raw)['streams'][0]
checks=[
    ('size', (v['width'], v['height'])==(1080, 1920), f"{v['width']}x{v['height']}"),
    ('frame rate', v['r_frame_rate']=='30/1', v['r_frame_rate']),
    ('frame count', int(v['nb_read_frames'])==frames, f"{v['nb_read_frames']} (expected {frames})"),
    ('BT.709 tags', v.get('color_primaries')=='bt709' and v.get('color_transfer')=='bt709' and v.get('color_space')=='bt709',
     f"{v.get('color_primaries')}/{v.get('color_transfer')}/{v.get('color_space')}"),
]
fails=[]
for name, ok, detail in checks:
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    if not ok: fails.append(name)
print(('GATE FAIL: '+', '.join(fails)) if fails else 'GATE PASS')
sys.exit(1 if fails else 0)
