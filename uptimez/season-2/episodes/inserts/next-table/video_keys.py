"""First and last frames for the Gemini video clips V1-V5 (28 Dec), 1080x1920, from the pictures the film already uses. python3 video_keys.py"""
import os, sys; sys.argv = ['x', '/tmp/nt']; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import cv2, numpy as np, film as F
O = H + '/gemini/video/'; P = F.pic; s = lambda n, im: cv2.imwrite(O + n + '.png', cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_AREA))
s('V1_first', P('S0')); s('V1_last', P('B3')); s('V2_first', P('B3')); s('V2_last', P('B6')); s('V3_first', F.RF.PLATE); s('V3_last', F.rub('R1')); s('V4_first', P('C1')); s('V4_last', P('C2')); s('V5_first_and_last', P('E21'))
n = ['V1_first', 'V1_last', 'V2_first', 'V2_last', 'V3_first', 'V3_last', 'V4_first', 'V4_last', 'V5_first_and_last']; I = [cv2.imread(O + k + '.png') for k in n]
for a, b in ((0, 1), (2, 3), (4, 5), (6, 7)):
    d = cv2.absdiff(I[a], I[b]).max(2) > 30; y, x = np.where(cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))); print(n[a], n[b], 'changed box', x.min(), y.min(), x.max(), y.max(), int(d.sum()))
cv2.imwrite('/tmp/v.jpg', np.hstack([cv2.resize(i[380:1560], (330, 360), interpolation=3) for i in I[:4]] + [I[0][:360, :1] * 0])); cv2.imwrite('/tmp/v.jpg', np.vstack([np.hstack([cv2.resize(i[380:1560], (500, 546), interpolation=3) for i in q]) for q in (I[:4], I[4:8])])); cv2.imwrite('/tmp/v5.jpg', I[8][380:1560])
