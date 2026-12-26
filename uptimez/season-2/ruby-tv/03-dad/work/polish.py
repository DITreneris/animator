"""LOST COUNT, the grill's picks of 25 Dec: Ruby's close-up with three looks, Father's one eyebrow, the finger in one movement."""
import os
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/animatic.py').read().split("\nif __name__")[0])
HR = cv2.imread(G_ + 'ruby_push_take.jpg'); HK = HR.shape[1] / 1920.                     # her picture at its full size
EYE = (((183, 250), (250, 212), (340, 190), (480, 192), (600, 248), (638, 292), (596, 364), (500, 348), (330, 307), (230, 292)), ((900, 298), (960, 238), (1035, 203), (1150, 183), (1240, 188), (1310, 213), (1358, 238), (1290, 287), (1150, 327), (948, 358)))
def looks(dx, dy, lid=0.):
    """her picture, the irises at (dx, dy) from straight ahead (units of a quarter pixel of the full picture)."""
    def g(c):
        c.translate(980, 370); c.scale(.25, .25)
        for P, (cx, cy) in zip(EYE, ((408, 262), (1130, 262))):
            c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.save(); c.clip(); c.set_source_rgb(.965, .965, .955); c.paint(); x, y = cx + dx, cy + dy
            for r, col in ((142, (.25, .12, .06)), (128, (.47, .25, .11)), (54, (.05, .03, .03))): c.arc(x, y, r, 0, 7); c.set_source_rgb(*col); c.fill()
            c.arc(x + 28, y - 26, 34, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
    h, w = HR.shape[:2]; b = np.dstack([HR, np.full((h, w), 255, np.uint8)]).copy(); sf = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, w, h); c = cairo.Context(sf); g(c); sf.flush(); return b[..., :3]
BA = cv2.resize(RIG.body[..., 3], (HR.shape[1], HR.shape[0]), interpolation=cv2.INTER_CUBIC); q_ = HR.astype(int); BA = np.minimum(BA, cv2.GaussianBlur(cv2.erode((~((np.minimum(q_[..., 0], q_[..., 2]) - q_[..., 1] > 60) & (q_[..., 0] > 95))).astype(np.uint8) * 255, np.ones((5, 5), np.uint8)), (3, 3), 0)); BA[int(545 * HK):, int(975 * HK):] = 0
def close(dx, dy, k=1.45, at=(470, 372)):
    """hair to blouse, the arm down behind the table; at: where the top of her hair is."""
    s = k / HK; ox, oy = at[0] - 828 * k, at[1] - 50 * k; im = over_(np.zeros((H, W, 3), np.uint8), cairo_layer(wall)); sl = RIG.draw(math.radians(84), math.radians(88), math.radians(70), 1.); sl[:420 + 530] = 0
    im = over_(im, cv2.warpAffine(sl, np.float32([[k, 0, ox], [0, k, oy - 420 * k]]), (W, H), flags=cv2.INTER_LINEAR)); im = over_(im, cv2.warpAffine(np.dstack([looks(dx, dy), BA]), np.float32([[s, 0, ox], [0, s, oy]]), (W, H), flags=cv2.INTER_AREA)); return _lv(over_(im, cairo_layer(table)))
DADL, US, TOWER = (84, -8), (-10, 0), (86, 56)
def brow(im, q, dx=-170):
    """his left eyebrow (right in the picture) goes up by q (0-1); in the coordinates of his single, before the camera."""
    X = lambda x: (x * 2352 / 1932 - 1324) * DS + 775 + dx; Y = lambda y: (y * 2352 / 1932 - 2352) * DS + 1372
    sk = tuple(float(v) / 255 for v in np.median(im[int(Y(640)):int(Y(690)), int(X(1150)):int(X(1290)), :3].reshape(-1, 3), 0)[::-1])
    def g(c):
        c.rectangle(X(1108), Y(690), X(1332) - X(1108), Y(764) - Y(690)); c.set_source_rgb(*sk); c.fill(); c.set_line_cap(1); r = (Y(750) - Y(700)) / 2; a = -.10 * q; m = (X(1218), Y(725) - 30 * q); L_ = (X(1320) - X(1117)) / 2 - r
        c.move_to(m[0] - L_ * math.cos(a), m[1] - L_ * math.sin(a)); c.line_to(m[0] + L_ * math.cos(a), m[1] + L_ * math.sin(a)); c.set_line_width(2 * r); c.set_source_rgb(.624, .624, .639); c.stroke()
        c.move_to(X(1141), Y(751) - 9 * q); c.curve_to(X(1180), Y(751) - 15 * q, X(1250), Y(751) - 15 * q, X(1297), Y(751) - 9 * q); c.set_line_width(5.2); c.set_source_rgb(*INK); c.stroke()
    return over_(im[..., :3], cairo_layer(g))
_two = two1
def two_b(u, q):
    global live_; keep = live_; live_ = lambda im, on=True: keep(brow(im, q), on); o = DK(lambda: dad(lambda: _two(u), 605, 0.)); live_ = keep; return o
AF = (-545, TY + 120)
def arc(f, lips=None, gaze=0.):
    """0: the finger up; 1: its tip on the tower. One movement of shoulder, elbow and wrist."""
    e = f * f * (3 - 2 * f); tip = np.array([(tx - 100 - AF[0]) / RK, 1080 + (985 - AF[1]) / RK]); w = tip - (np.array([FX, FY]) - RM.WR); b1, b2 = r2.solve(w); a1, a2, m = lerp_(math.radians(30), b1, e), lerp_(math.radians(-84), b2, sm(min(1, f * 1.15))), lerp_(math.radians(-68), 0, e ** 1.2)
    im = over_(bg(), cairo_layer(lambda c: MT.tower(c, tx, TOP))); return live_(patch(over_(im, pic(r2.draw(a1, a2, r2.a0[2] + m, gaze, POSE[lips] if lips else None), AF)), 672))
lerp_ = lambda a, b, f: a + (b - a) * f
if __name__ == '__main__':
    F = [('opening', C(shot(0.), None, "Ninety-nine.")), ('1. Dad', close(*DADL)), ('2. us', close(*US)), ('3. tower', close(*TOWER)), ('finger up', C(R_(lambda: arc(0., 'U')), None, "Oops.")), ('halfway', R_(lambda: arc(.55))), ('touch', R_(lambda: arc(1.))), ('eyebrow', C(two_b(1., 1.), None, "Two."))]; R = []
    for t, f in F: cv2.imwrite(W_ + '/pol_%s.png' % t.replace('. ', '').replace(' ', ''), f); g = cv2.resize(f, (540, 960), interpolation=cv2.INTER_AREA); cv2.putText(g, t, (330, 44), 0, .9, (235, 235, 235), 2, cv2.LINE_AA); R.append(cv2.copyMakeBorder(g, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(240,) * 3))
    cv2.imwrite(W_ + '/polish.png', np.vstack([np.hstack(R[:4]), np.hstack(R[4:])]))
