"""Photo Booth animatic v0 (Tomas A/A, 13 Dec): the 23 locked keys held on the shot list's timing, flashes on the three
shutters, no motion, no sound. Reads the locked baselines, so it shows exactly what is approved.
Usage: python3 animatic.py [--label]   -> photo_booth_animatic_v0.mp4 (+ cuts.json for motion.py)"""
import json, os, subprocess, sys
import cv2, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, 'baseline')
N = 498
# (key, first frame, last frame inclusive): the shot list in CONCEPT.md
HOLDS = [('k0_frame0', 0, 7), ('k1_contact', 8, 13), ('k2_out', 14, 19),            # 1a: frame 0, elbow bonk, Hoody out
         ('k3_photo', 20, 35),                                                       # 1b: flash, MY AI alone, ITS PHOTO
         ('s2a1', 36, 57), ('s2a2', 58, 79),                                         # 2a: climbs back, neck telescopes
         ('s2b', 80, 95),                                                            # 2b: flash, the head fills the photo
         ('s3a1', 96, 117), ('s3a2', 118, 139),                                      # 3a: squeezes in, the curtain
         ('s3b', 140, 155),                                                          # 3b: flash, the thumb
         ('ext_s4', 156, 199),                                                       # 4: the strip drops, Eva takes it
         ('ext_s5a', 200, 221), ('ext_s5ab', 222, 242), ('ext_s5b', 243, 263),       # 5: shock, deadpan, snatch
         ('ext_s6', 264, 305), ('ext_s6a', 306, 347),                                # 6: the strip, the push on photo 3
         ('ext_s7a', 348, 362), ('ext_s7b', 363, 377),                               # 7: Eva takes it back
         ('ext_s8a', 378, 402), ('ext_s8b', 403, 427),                               # 8: the kiss, she walks off
         ('ext_s9', 428, 479),                                                       # 9: the coin
         ('ext_s10a', 480, 496), ('k0_frame0', 497, 497)]                            # 10: they settle; last frame = frame 0
FLASH = (20, 80, 140)                                                                # the shutters: white, fading over 3 frames
SHOTS = [('1a', 0, 20), ('1b', 20, 36), ('2a', 36, 80), ('2b', 80, 96), ('3a', 96, 140), ('3b', 140, 156), ('4', 156, 200),
         ('5', 200, 264), ('6', 264, 348), ('7', 348, 378), ('8', 378, 428), ('9', 428, 480), ('10', 480, 498)]

def frames(label=False):
    assert [h[1] for h in HOLDS] == [0] + [h[2] + 1 for h in HOLDS[:-1]] and HOLDS[-1][2] == N - 1, 'holds must tile 0..497'
    cache = {}
    for key, a, b in HOLDS:
        if key not in cache: cache[key] = cv2.imread(os.path.join(B, key + '.png'))
        for f in range(a, b + 1):
            img = cache[key]
            k = [f - s for s in FLASH if 0 <= f - s < 3]
            if k: img = cv2.addWeighted(img, 1 - (.9, .55, .25)[k[0]], np.full_like(img, 255), (.9, .55, .25)[k[0]], 0)
            if label:
                img = img.copy(); cv2.putText(img, f'{key}  f{f}', (40, 1880), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (40, 40, 40), 3, cv2.LINE_AA)
            yield img

if __name__ == '__main__':
    label = '--label' in sys.argv
    out = os.path.join(HERE, 'photo_booth_animatic_v0' + ('_label' if label else '') + '.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out], stdin=subprocess.PIPE)
    for img in frames(label): p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
    json.dump([[n, a / 30, b / 30] for n, a, b in SHOTS], open(os.path.join(HERE, 'cuts.json'), 'w'))
    print(out)
