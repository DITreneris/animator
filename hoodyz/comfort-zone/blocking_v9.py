"""Comfort Zone V9 - step 2: the blocking animatic. Every shot holds its G3 keys for their share of the shot (stepped: no in-betweens),
in the shot's own camera, on the timing sheet's frames (timing_v9, the one source). The card's frames are the loop's own (loop_v9).
Review copy: 540x960, 30 fps, silent, the frame and shot number in the corner. It approves TIMING only, not motion.
  python3 blocking_v9.py -> cz9_blocking.mp4 (not committed), blocking_test/ sheets"""
import os, sys, subprocess, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import timing_v9 as T, cam_v9 as CAM, loop_v9 as LP
from PIL import Image, ImageDraw, ImageFont
W2, H2 = 540, 960
FONT = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 18)

def bar_at(n): return 'HIS MEDAL' if 20 <= n < 420 else 'ITS MEDAL'
def key_at(n):
    for num, cam, a, b, keys, what in T.SHOTS:
        if a <= n < b:
            if keys == ['card']: return num, cam, None
            return num, cam, keys[min(len(keys) - 1, (n - a) * len(keys) // (b - a))]
_cache = {}
def picture(n):
    num, cam, key = key_at(n)
    if key is None: im = LP.pil(LP.opening(n) if n < 100 else LP.ending(n))
    else:
        tag = (key, cam, bar_at(n))
        if tag not in _cache: _cache[tag] = CAM.shot(CAM.K[key], CAM.CAMS[cam], bar_at(n)).resize((W2, H2), Image.LANCZOS)
        return _cache[tag], num
    return im.resize((W2, H2), Image.LANCZOS), num

if __name__ == '__main__':
    out = os.path.join(HERE, 'cz9_blocking.mp4'); tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W2, H2), '-r', '30', '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for n in range(T.TOTAL):
        im, num = picture(n); im = im.copy(); d = ImageDraw.Draw(im)
        d.rectangle((0, H2 - 30, 150, H2), fill=(0, 0, 0)); d.text((6, H2 - 26), 'f %03d  shot %d' % (n, num), fill=(255, 255, 0), font=FONT)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); os.replace(tmp, out)
    print(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-show_entries', 'stream=width,height,r_frame_rate,nb_read_frames', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip())
