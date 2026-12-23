"""One Star v32 (grill 22 Dec 5/5, review: "make Don look directly at the robot"): a library face laid on a finished
frame whose own face is cleared first (3.5b, the Gemini/clip frames after the hit). Opt-in: os32_anim.s3 calls it."""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
L = '/home/claude/uptimez/the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut/'
META = json.load(open(L + 'faces.json'))
DY = 0.28            # the library face sits lower on this head than its box (measured 22 Dec on b-last)
def put_face(im, n, hx=707, hy=497, hr=194):
    """Don's face n from the library on a finished frame whose head is at (hx, hy), radius hr (1080 px)"""
    im = im.copy()
    skin = im.getpixel((int(hx - 0.35 * hr), int(hy - 0.62 * hr)))
    d = ImageDraw.Draw(im)
    d.ellipse((hx - 0.76 * hr, hy - 0.32 * hr, hx + 0.88 * hr, hy + 1.04 * hr), fill=skin)
    f = Image.open(L + '%d.png' % n).convert('RGBA'); b = META[str(n)]['box']
    s = 2 * hr / b['w']
    f = f.resize((round(f.width * s), round(f.height * s)), Image.LANCZOS)
    im = im.convert('RGBA')
    im.alpha_composite(f, (round(hx - b["cx"] * s), round(hy + DY * hr - b["cy"] * s)))
    return im.convert('RGB')
