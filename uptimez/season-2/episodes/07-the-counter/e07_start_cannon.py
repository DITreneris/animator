"""The start frame for the Gemini clip of the cannon shot: shot 1 at 0:00, the TV dark (Ruby and the count are laid on by code).   python3 e07_start_cannon.py <out.png>"""
import sys; OUT = sys.argv[1]; sys.argv = ["x", "/tmp/e07"]
import e07_props_v2 as P, numpy as np, cv2
P.tv = lambda *a: np.full((608, 1080, 3), (52, 44, 40), np.uint8)
im = P.shot("proud"); print(im.shape); cv2.imwrite(OUT, im)
