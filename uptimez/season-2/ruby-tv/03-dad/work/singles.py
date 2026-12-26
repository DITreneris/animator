"""Singles as a real cut: closer camera, their own wall (no sign), after the 8.1 audit."""
import os
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/board.py').read().split("\nif __name__")[0])
_b, _l = booth, live_; CAM = None
def wall(c):
    """the bench from the front: buttoned back, brass rail, no sign: another camera, the same club."""
    c.rectangle(0, 0, W, H); c.set_source_rgb(.22, .065, .075); c.fill(); c.rectangle(-20, 470, W + 40, 960); c.set_source_rgb(.44, .085, .115); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.rectangle(-20, 452, W + 40, 20); c.set_source_rgb(.72, .55, .20); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for j, y in enumerate(range(560, 1400, 150)):
        for x in range(-40 + 90 * (j % 2), W + 100, 180): c.arc(x, y, 12, 0, 7); c.set_source_rgb(.27, .04, .065); c.fill()
def live_(im, on=True): return _l(im if CAM is None else cv2.warpAffine(np.ascontiguousarray(im[..., :3]), np.float32([[CAM[0], 0, CAM[1]], [0, CAM[0], CAM[2]]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), on)
def one1(): im = over_(over_(np.zeros((H, W, 3), np.uint8), cairo_layer(booth)), ONE); im = over_(im, cairo_layer(table)); im = over_(im, cairo_layer(lambda c: MT.note(c, 214, TY - 10, -.03, 1.12, .5))); return live_(over_(im, cv2.warpAffine(OHAND, np.float32([[1, 0, 0], [0, 1, 8]]), (W, H))))
def cut(f, k, x0, x1, y0, y1):
    """x0 -> x1, y0 -> y1 at scale k."""
    global booth, CAM; booth, CAM = wall, (k, x1 - x0 * k, y1 - y0 * k); r_ = f(); booth, CAM = _b, None; return r_
D = lambda f, k=1.16: cut(f, k, 330, 330 if k < 1.2 else 260, 562, 480); R_ = lambda f: cut(f, 1.1, 830, 822, 630, 560)
if __name__ == '__main__':
    F = [('5.0', D(sweep, 1.2)), ('5.6', C(cut(one1, 1.2, 104, 40, 562, 480), None, "One.")), ('7.6', C(R_(offer), None, "I'll count.|You talk.")), ('13.2', C(R_(lambda: lay(30, 'Æ')), None, "Ninety-nine.")), ('18.2', R_(lambda: finger(tx - 98, 985))), ('18.8', C(R_(lambda: finger(tx - 20, 985, 'U')), None, "Oops.")), ('19.8', C(R_(lambda: lay(0, 'A', gaze=0.)), None, "One.")), ('21.2', D(lambda: live_(over_(bg(), mic('dad_mic_take_out.jpg', -120))), 1.2))]
    R = []
    for t, f in F: g = cv2.resize(f[:1760], (540, 880), interpolation=cv2.INTER_AREA); cv2.putText(g, t + ' s', (400, 48), 0, .9, (235, 235, 235), 2, cv2.LINE_AA); R.append(cv2.copyMakeBorder(g, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(240,) * 3))
    cv2.imwrite(W_ + '/singles.png', np.vstack([np.hstack(R[:4]), np.hstack(R[4:])]))
