"""LOST COUNT, the whole story in stills. python3 board.py <season-2> <uptimez> <work dir>"""
import sys, os
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); D1 = os.path.dirname(os.path.abspath(__file__))
exec(open(D1 + '/p.py').read().split("def push(")[0]); exec(open(D1 + '/m.py').read().split('def mic(')[1].join(['def mic(', '']).split('R=[]')[0].replace('def mic(f):', 'def mic(f, dx=0):').replace('775-1572*DS]', '775-1572*DS+dx]'))
from lips import POSE
AT1 = (-545, TY + 120); AT = (-510, TY + 120); tx = 800; PZ = lambda k: (lambda t: POSE[k])
C = cap; bg = lambda: over_(over_(np.zeros((H, W, 3), np.uint8), cairo_layer(booth)), cairo_layer(table))
patch = lambda im, x: over_(im, cairo_layer(lambda c: (c.rectangle(0, TY - 40, x, 900), c.clip(), table(c))))
def pic(o, at): return cv2.warpAffine(o, np.float32([[RK, 0, at[0]], [0, RK, at[1] - 1500 * RK]]), (W, H), flags=cv2.INTER_AREA)
HEAP = MT.Fall(TX, TOP, PB, HB)
def q1():
    im = over_(over_(bg(), LAY), cairo_layer(lambda c: HEAP.draw(c, 9))); im = RIG.frame(.3, im, (783, 895), at=AT1, k=RK, talk=1.2, hold=3., gaze='camera', lips=PZ('A')); return live_(patch(im, 352))
def sweep():
    im = over_(bg(), mic('dad_wipe_take.jpg', -170)); im = over_(im, cairo_layer(lambda c: (c.translate(-450, 0), MT.Fall(TX, TOP, PB, HB).draw(c, 9)))); return live_(im)
def offer():
    im = over_(bg(), cairo_layer(lambda c: MT.note(c, 850, TY - 10, -.03, 1.12, .5))); im = RIG.frame(.3, im, (1500, 895), at=AT, k=RK, talk=9, hold=3., gaze='guest', lips=PZ('I')); return live_(patch(im, 600))
def lay(n, lips=None, one=False, gaze=1.):
    top = TY - 24 - 15 * n - 34 if n else TY - 30; im = bg()
    if n: im = over_(im, cairo_layer(lambda c: MT.tower(c, tx, TOP, n)))
    w = np.array([(tx + 6 - AT[0]) / RK, 1080 + (top + 0 - AT[1]) / RK]) - np.array([235., 9.]); a1, a2 = r.solve(w); return live_(over_(patch(over_(im, pic(r.draw(a1, a2, r.a0[2], gaze, POSE[lips] if lips else None), AT)), 700 if n else 560), np.zeros((H, W, 4), np.uint8)))
def back(gaze=1.):
    im = over_(bg(), cairo_layer(lambda c: MT.tower(c, TX, TOP))); o = np.zeros((1500, 1920, 4), np.uint8); o[420:] = RIG.body; f = (slice(700, 780), slice(700, 1040)); o[f] = RIG.draw(1.7, 1.5, 0, gaze)[f]
    im = patch(over_(im, pic(o, AT1)), 352); return live_(over_(im, mic('dad_mic_take_out.jpg')))
def finger(tipx, tipy, lips=None, gaze=0.):
    p = max(0, tipx + 4 - (tx - 98)); im = over_(bg(), cairo_layer(lambda c: MT.slip(c, tx, TOP, p, tipy) if p else MT.tower(c, tx, TOP))); w = np.array([(tipx - AT[0]) / RK, 1080 + (tipy - AT[1]) / RK]) - (np.array([FX, FY]) - RM.WR); a1, a2 = r2.solve(w); return live_(patch(over_(im, pic(r2.draw(a1, a2, r2.a0[2], gaze, POSE[lips] if lips else None), AT)), 672))
if __name__ == '__main__':
    F = [('0.0', C(shot(0.), None, "Ninety-nine.")), ('0.7', shot(.70)), ('1.8', shot(1.8)), ('2.2', C(q1(), None, "Where does your|money come from?")), ('5.0', sweep()), ('5.6', C(one(), None, "One.")), ('7.6', C(offer(), None, "I'll count.|You talk.")), ('11.2', lay(12)),
         ('13.2', C(lay(30, 'Æ'), None, "Ninety-nine.")), ('14.6', C(back(), None, "Where does yours|come from?")), ('16.8', back(0.)), ('18.2', finger(tx - 98, 985)), ('18.8', C(finger(tx - 20, 985, 'U'), None, "Oops.")), ('19.8', C(lay(0, 'A', gaze=0.), None, "One.")), ('21.2', live_(over_(bg(), mic('dad_mic_take_out.jpg', -120)))), ('24.0', shot(0.))]
    for k in (0, 1):
        R = []
        for t, f in F[k * 8:k * 8 + 8]: g = cv2.resize(f[:1760], (540, 880), interpolation=cv2.INTER_AREA); cv2.putText(g, t + ' s', (400, 48), 0, .9, (235, 235, 235), 2, cv2.LINE_AA); R.append(cv2.copyMakeBorder(g, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(240,) * 3))
        cv2.imwrite(W_ + '/board_%d.png' % (k + 1), np.vstack([np.hstack(R[:4]), np.hstack(R[4:])]))
