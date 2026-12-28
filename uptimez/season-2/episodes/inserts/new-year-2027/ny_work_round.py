"""Work frame C: Don as he is, round head, headset on, nothing pressed; the film's place and size, flat green.   python3 ny_work_round.py <face no> <out.png>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); NO, OUT = int(sys.argv[1]), sys.argv[2]; sys.argv = ["x", "1", ""]
import ny_stills_v3 as S, cairo, numpy as np, cv2
L, c, k = S.layer(); s, x = 1.50, 370; feet = 287 + (664 - 296.7) / 1.3 * s
S.don(k, x, feet, s, "rest", NO, step="down", mirror=True)                                   # one mouth: the rig's own is painted out; he looks at the bar (left)
a = S.arr(L).astype(np.float32); al = a[..., 3:] / 255; o = a[..., :3] + (1 - al) * np.float32([0, 255, 0]); o = o.clip(0, 255).astype(np.uint8)
o[(o[..., 0] < 45) & (o[..., 2] < 45) & (o[..., 1] > 110)] = (0, 255, 0); cv2.imwrite(OUT, o)
