"""Tomas's take of 27 Dec (YES.mp4, 1080x1920, 12 fps, 32 pictures, magenta): Ruby pulls the bag twice, the second time Cain leaves the ground, she stops smiling.
Cleaned here: a dark scrap under the bag's right corner (pictures 11-18, 28-32), the seam at her wrist (1-19, 28-32: the forearm and the hand did not meet), his shoes from black to the brown of the library. The mp4 is not in git: Tomas has it.
python3 tug.py <YES.mp4> -> take/tug_01..32.png (BGRA)"""
import os, sys, math, subprocess, cairo, cv2, numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); D = H_ + '/take/'
def scrap(f):
    """right of the jacket: the bag's lower outline is a smooth curve; what hangs below it goes."""
    f = f.copy(); z = f.astype(int); red = (z[..., 2] > 150) & (z[..., 1] < 90) & (z[..., 0] < 90); mag = np.minimum(z[..., 0], z[..., 2]) - z[..., 1] > 150; ink = z.max(-1) < 46; solid = ~mag[880:1160]; XR = np.where(solid[60:110].any(0))[0].max(); xs, ys = [], []
    x0 = np.where(red[1075:1130].any(0))[0].max() + 15
    for x in range(x0, XR - 62):
        b = 1000 + int(np.argmax(mag[1000:1200, x]))
        r = [y for y in range(b - 34, b) if ink[y, x] and ink[y:y + 6, x].all()]
        if r: xs.append(x); ys.append(r[0])
    xs, ys = np.array(xs), np.array(ys, float); ok = np.ones(len(xs), bool)
    for _ in range(6): p = np.polyfit(xs[ok], ys[ok], 1); e = np.abs(np.polyval(p, xs) - ys); ok = e < max(2.5, np.median(e) * 2)
    for x in range(x0, XR - 38):
        y = int(round(np.polyval(p, x))) + 8; b = 1000 + int(np.argmax(mag[1000:1200, x]))
        if y < b: f[y:b + 4, x] = (255, 0, 255)
    return f
HAND = [(0, 640, 728), (0, 640, 728), (0, 643, 728), (-1, 647, 728), (-1, 647, 728), (1, 614, 724), (4, 566, 720), (3, 576, 725), (3, 572, 725), (3, 580, 727), (-2, 681, 727), (-3, 712, 726), (-2, 683, 727), (-1, 670, 727), (-1, 673, 727), (-2, 677, 727), (-2, 686, 726), (-2, 689, 727), (1, 621, 708)] + [None] * 8 + [(0, 648, 728), (-3, 720, 726), (-3, 699, 726), (-1, 677, 727), (-2, 679, 727)]      # where the hand is: its turn, its box (measured)
def wrist(f, h):
    """the two outlines of the forearm run on into the hand's own."""
    d, x0, y0 = h; t = -math.radians(d); R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]); P = lambda x, y: R @ np.array([x - 690., y - 804.]) + (x0 + 50, y0 + 76); V = lambda x, y: R @ np.array([x, y], float); xc = P(636, 772)[0]
    def edges(x):
        s = np.abs(f[:, int(x)].astype(int) - (128, 180, 255)).sum(-1) < 60; s = np.convolve(s, np.ones(5), 'same') > 2; b = np.flatnonzero(np.diff(np.concatenate([[0], s[640:960].astype(int), [0]]))).reshape(-1, 2); q = b[np.argmax(b[:, 1] - b[:, 0])]; return np.array([x, 640 + q[0] - 5.]), np.array([x, 640 + q[1] + 4.])
    (u0, l0), (u1, l1) = edges(xc - 60), edges(xc - 26); tu = (u1 - u0) / np.linalg.norm(u1 - u0); tl = (l1 - l0) / np.linalg.norm(l1 - l0); hu, hl = P(656, 740), P(662, 812); vu, vl = V(.94, -.34), V(.72, .69)
    q = np.zeros((1920, 1080, 4), np.uint8); q = np.ascontiguousarray(q); c = cairo.Context(cairo.ImageSurface.create_for_data(q, cairo.FORMAT_ARGB32, 1080, 1920)); top = (*(u1 + tu * 18), *(hu - vu * 18), *hu); bot = (*(l1 + tl * 14), *(hl - vl * 14), *hl)
    c.move_to(*u1); c.curve_to(*top); c.curve_to(*P(644, 752), *P(642, 792), *hl); c.curve_to(*(hl - vl * 14), *(l1 + tl * 14), *l1); c.close_path(); g = cairo.LinearGradient(*((u1 + l1) / 2), *((hu + hl) / 2)); g.add_color_stop_rgb(.35, 1, 180 / 255, 128 / 255); hx, hy = P(657, 760).astype(int); hs = np.median(f[hy - 4:hy + 5, hx - 6:hx + 7].reshape(-1, 3), 0) / 255.; g.add_color_stop_rgb(1, hs[2], hs[1], hs[0]); c.set_source(g); c.fill()
    c.set_source_rgb(.11, .03, .02); c.set_line_width(9.5); c.set_line_cap(1); c.move_to(*(u1 - tu * 3)); c.curve_to(*top); c.stroke(); c.move_to(*(l1 - tl * 3)); c.curve_to(*bot); c.stroke()
    a = q[..., 3:] / 255.; return (f * (1 - a) + q[..., :3]).clip(0, 255).astype(np.uint8)
def brown(f):
    r = f[1290:]; z = r.astype(int); neutral = (z.max(-1) - z.min(-1) < 34); shoe = neutral & (z.max(-1) > 24); shoe[:, :560] = False; m = z.mean(-1); t = np.clip((m - 24) / 40, 0, 1)[..., None]; c = np.float32([26, 34, 74]) * (1 - t) + np.float32([44, 62, 118]) * t; h = np.clip((m - 110) / 120, 0, 1)[..., None]; c = c * (1 - h) + np.float32([190, 214, 240]) * h; r[shoe] = c[shoe]; return f
def key(f):
    f = f.astype(np.float32); m = np.minimum(f[..., 0], f[..., 2]) - f[..., 1]; a = (1 - (m - 105) / 125).clip(0, 1)[..., None]; c = ((f - (1 - a) * np.float32([255, 0, 255])) / np.maximum(a, .05)).clip(0, 255); s = np.minimum(c[..., 0], c[..., 2]) - c[..., 1]; e = (cv2.erode(a, np.ones((7, 7))) < .99) & (s > 14) & (c.max(-1) < 170); c[e, 0] = c[e, 2] = c[e, 1] + 8; e = (cv2.erode(a, np.ones((9, 9))) < .99) & (c[..., 0] > 110) & (c[..., 2] > c[..., 1] + 12) & (c[..., 0] > c[..., 1] + 40); c[e, 2] = c[e, 1] * .5; return np.dstack([c, a * 255]).astype(np.uint8)
def read(): return [cv2.imread(D + 'tug_%02d.png' % i, -1) for i in range(1, 33)]
if __name__ == '__main__':
    os.makedirs(D, exist_ok=True); p = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout; F = np.frombuffer(p, np.uint8).reshape(-1, 1920, 1080, 3); assert len(F) == 32
    for i, f in enumerate(F, 1):
        f = f.copy(); f = wrist(f, HAND[i - 1]) if HAND[i - 1] else f; f = scrap(f) if 11 <= i <= 18 or i >= 28 else f; cv2.imwrite(D + 'tug_%02d.png' % i, key(brown(f)))
