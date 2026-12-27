"""Gemini order 1b: the whole Benny held by the ankles. python3 work_ankles.py <season-2> <uptimez repo> <work dir>"""
import os
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/sheet_door.py').read().split("\nif __name__")[0])
UP = 123                                                                                     # a shorter belly: the head stays large in the shot
N = 2048; F, YO, S8 = .88, 592, 3.14
def lay(o, q, m, clip=None):
    z = cv2.warpAffine(q, np.float32(m), (N, N), flags=cv2.INTER_CUBIC if abs(m[0][0]) + abs(m[0][1]) > 1 else cv2.INTER_AREA)
    if clip is not None: z[..., 3] = z[..., 3] * clip
    a = z[..., 3:] / 255.; return np.dstack([(o[..., :3] * (1 - a) + z[..., :3] * a).astype(np.uint8), np.maximum(o[..., 3], z[..., 3])])
def key(p): a = cv2.imread(p); q = a.astype(int); m = ((q[..., 0] > 140) & (q[..., 2] > 140) & (q[..., 1] < 110) & (np.minimum(q[..., 0], q[..., 2]) - q[..., 1] > 70)).astype(np.uint8); return np.dstack([a, cv2.GaussianBlur(cv2.erode((1 - m) * 255, np.ones((5, 5), np.uint8)), (3, 3), 0)])
def ankles(ang=50, hk=.92, E=70):
    o = np.zeros((N, N, 4), np.uint8); b = benny(8); s = S8 * F; g_ = np.abs(b[..., :3].astype(int) - np.array([222, 208, 206])).max(2) < 24; b[490:, :, 3] = b[490:, :, 3] * (1 - cv2.dilate(g_[490:].astype(np.uint8), np.ones((3, 3), np.uint8))); b[606:, :242, 3] = 0; b[606:, 300:320, 3] = 0; b[606:, 394:, 3] = 0; b[616:, :, 3] = 0; b[:, 400:, 3] = 0; b[:, :225, 3] = 0; b[:508, :, 3] = 0
    e = int(round(E / s)); b = np.vstack([b[:512], np.repeat(b[512:513], e, 0), b[512:]])                                                                               # his legs, a little longer: the jeans must be seen between the apron and the fists
    q_ = lambda x, y: (x * 1.06, y * 1.06 + UP); sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, N, N); c = cairo.Context(sf); c.set_line_join(1)
    def poly(P_, col): c.new_path(); c.move_to(*q_(*P_[0])); [c.line_to(*q_(*p)) for p in P_[1:]]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    o = lay(o, b, [[-s, 0, 1024 + 312 * s + 12], [0, -s, F * (991 + 222 * S8) + YO + UP]])
    poly([(772, 850), (790, 700), (797, 500), (958, 500), (966, 672), (984, 690), (1006, 672), (1014, 500), (1176, 500), (1190, 640), (1283, 850)], (.235, .32, .385))
    c.new_path(); c.move_to(*q_(858, 845)); c.line_to(*q_(812, 712)); c.curve_to(*q_(920, 680), *q_(1110, 680), *q_(1222, 712)); c.line_to(*q_(1240, 845)); c.set_source_rgb(.957, .937, .855); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke(); z = np.ndarray((N, N, 4), np.uint8, sf.get_data()).copy(); a = z[..., 3:] / 255.; o = np.dstack([(o[..., :3] * (1 - a) + z[..., :3]).astype(np.uint8), np.maximum(o[..., 3], z[..., 3])])
    T = [[F, 0, 1024 - 1024 * F], [0, F, YO]]; yy = np.arange(N)[:, None]; cut_ = F * 700 + YO; top_ = F * 330 + YO + UP
    q = benny(7); m = cv2.getRotationMatrix2D((330, 636), 180, WK); m[:, 2] += (1024 - 330, 330 - 636); m = np.array(T) @ np.vstack([m, [0, 0, 1]])
    o = lay(o, q, m, ((yy < cut_ + 2) & (yy > top_)) * np.ones((1, N))); o = lay(o, key(G4 + 'benny_fists_take1.jpg'), T, (yy >= cut_) * np.ones((1, N)))
    ya = F * (991 - (548 - 222) * S8) + YO - E + 22 + UP; X = [1024 + 12 - (n - 312) * s for n in (351, 272)]; print('ankles', X, ya)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, N, N); c = cairo.Context(sf); c.set_line_join(1); H_ = []
    for sd, x in ((-1, X[0]), (1, X[1])):
        A = math.radians(ang); ux, uy = sd * math.sin(A), -math.cos(A); wx, wy = x + sd * 34 + ux * 104, ya + uy * 104; px, py = -uy, ux; P0 = lambda d, w: (wx + ux * d + px * w, wy + uy * d + py * w)
        for a0, a1, w0, w1, col in ((44, 1100, 128, 205, (.085, .085, .10)), (0, 52, 122, 130, (.98, .97, .94))): c.new_path(); [c.line_to(*p) for p in (P0(a0, -w0), P0(a1, -w1), P0(a1, w1), P0(a0, w0))]; c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
        H_.append((sd, x))
    z = np.ndarray((N, N, 4), np.uint8, sf.get_data()).copy(); a = z[..., 3:] / 255.; o = np.dstack([(o[..., :3] * (1 - a) + z[..., :3]).astype(np.uint8), np.maximum(o[..., 3], z[..., 3])])
    g = grip()
    for sd, x in H_:
        h = g if sd < 0 else g[:, ::-1].copy(); hh, hw = h.shape[:2]; m = cv2.getRotationMatrix2D((hw / 2, hh / 2), -sd * ang, hk); m[:, 2] += (x + sd * 34 - hw / 2, ya - hh / 2); o = lay(o, h, m)
    return o
G4 = os.path.dirname(os.path.abspath(__file__)) + '/gemini/'
if __name__ == '__main__':
    o = ankles(); m = np.zeros((N, N, 3), np.uint8); m[:] = (255, 0, 255); a = o[..., 3:] / 255.; cv2.imwrite(W_ + '/benny_ankles_work.png', (m * (1 - a) + o[..., :3] * a).astype(np.uint8))
    q = .85; im = Z(booth); im = over_(im, cv2.warpAffine(o, np.float32([[q, 0, 728 - 1024 * q], [0, q, 1452 - 1960 * q]]), (W, H), flags=cv2.INTER_AREA)); im = ruby(im, 'A'); im = over_(im, lam(table)); cv2.imwrite(W_ + '/ankles_test.png', C(live_(im), None, "the first one's on the house!"))
