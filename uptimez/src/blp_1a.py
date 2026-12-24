"""Blooper 1a (Tomas 22 Dec), 11.13 s = 4 bars: the hall TV with Father on it. "I said, take it to repair." / Pam: "Some say. Others work." /
the TV loses him; they look at each other and go. v4 (22 Dec audit): his CCTV full screen, the robot pushes Pam; Father; again, faster, with a coffee;
he closes his eyes. v5 (Tomas): the last shot pushes in on his face, it is the TV's picture, the camera pulls out to the hall = frame 0: no cut at the loop.
python3 blp_1a.py <canon> <takeA.mp4> <takeB.mp4> <out.mp4> [still times]"""
import sys
CAN, A, BB, DST, STILLS = *sys.argv[1:5], [float(v) for v in sys.argv[5:]]
sys.argv = [sys.argv[0], CAN]
import blp_two as W, blp_take as K, blp_board as B, dh_cast, kit, speech, cairo, cv2, subprocess, numpy as np, soundfile as sf
K.HANDS[0] = True; K.load("A", A); K.load("B", BB, 0, 97)
FPS, END = 30, 334 / 30
STOP, DAD, PAM, OFF, DEAD, HUSH, GO, CUT, F2, F3, F4 = 1.1, 1.15, 3.98, 5.93, 6.1, 6.27, 6.7, 7.3, 8.42, 9.07, 9.72
OUT, Z1, G = END - .5, 5.2, (270, 470)                                             # the pull-out; the TV's size on screen when its picture fills the frame; where his head is then
TV, HZ, FEET, S, THR = (100, 128, 340), 596, 714, .78, 158
NOW, CLK = [0.0], [0.0]


def env(f):
    v, r = sf.read(f"blp_voices/{f}.wav"); e = np.array([np.sqrt(np.mean(v[int(i / FPS * r):int((i + 1) / FPS * r)] ** 2)) for i in range(int(len(v) / r * FPS))]); return e / e.max()


ED, EP = env("father_1a"), env("pam_1a_whole")
on = lambda e, t, t0: 0 <= (i := round((t - t0) * FPS)) < len(e) and e[i] > .30
q = [i for i in range(8, len(EP) - 8) if EP[i] < .2]; TURN = PAM + (np.median(q) + 1) / FPS                                    # her pause: the second bubble
ride0 = B.ride; m0 = B.MUG; hair = np.where(m0[12:40, :, 3] > 128)[1]; mid = int(hair.min() + hair.max()) // 2; q = max(mid, m0.shape[1] - mid)
MUG = np.zeros((m0.shape[0], 2 * q, 4), np.uint8); MUG[:, q - mid:q - mid + m0.shape[1]] = m0; MUG = np.ascontiguousarray(MUG)          # her middle in the middle
B.ride = lambda k, x, feet, s=.60, side=-1, look=(1, 0): K.draw(k, "A", x, feet, s, 1.52 + (NOW[0] - CUT) * 1.12)
B.ride_back = lambda k, x, feet, s=.60, look=(-1, 0): K.draw(k, "B", x, feet, s, CLK[0])
fa0, LID, FACE = W.father, [6.5], ["hard"]


def father(k, look, face="hard"):
    f = dh_cast.father
    def lidded(*a, **kw): dh_cast.FATHER_LID[0] = LID[0]; kw["face"] = FACE[0]; return f(*a, **kw)
    dh_cast.father = lidded
    try: return fa0(k, look, face)
    finally: dh_cast.father = f


W.father = father; PIC = {}


def dad(face, lid=6.5, big=False):
    """Father on the hall TV: his office with the blinds down. big: for the camera close to the screen."""
    if (face, lid, big) not in PIC:
        FACE[0], LID[0] = face, lid; q = 3 if big else 1; f = cairo.ImageSurface(cairo.FORMAT_RGB24, 800 * q, 450 * q); c = cairo.Context(f); k = kit.Ctx(c, 0)
        c.scale(2 * q, 2 * q); c.translate(-(HEAD[0] - 280), -(HEAD[1] - 103.5)); office(k); father(k, (0, .2)); f.flush()
        PIC[face, lid, big] = np.ndarray((450 * q, 800 * q, 4), np.uint8, f.get_data())[..., :3].copy()
    return PIC[face, lid, big]


HEAD = (278, 537)


def office(k):
    c = k.c; W.S8.office_wall(k); x, y, w, h = W.S8.G; c.set_source_rgb(*kit.WALL); c.rectangle(x, y, w, h); c.fill(); keep = W.O.soft_cords()
    try: W.S8.glass(k, "none"); W.O.closed_blinds(k)
    finally: W.O.pss._cord = keep


def lost(pic, u, n):
    """the signal going: bands slip, snow comes up (u 0..1); u = 1: NO SIGNAL."""
    r = np.random.default_rng(n // 3); h, w = pic.shape[:2]; o = pic.copy()
    if u < 1:
        for _ in range(int(3 + 9 * u)): y, d = int(r.integers(0, h - 40)), int(r.integers(12, 60)); o[y:y + d] = np.roll(o[y:y + d], int(r.normal() * 130 * (u + .3)), 1)
    else: o[:] = (46, 38, 34)
    sn = cv2.resize(r.integers(0, 255, (h // 5, w // 5), np.uint8), (w, h), interpolation=cv2.INTER_NEAREST)[..., None]
    o = cv2.addWeighted(o, 1 - (.55 * u if u < 1 else .16), np.repeat(sn, 3, 2), .55 * u if u < 1 else .16, 0)
    if u >= 1:
        b = np.ascontiguousarray(cv2.cvtColor(o, cv2.COLOR_BGR2BGRA)); f = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_RGB24, w, h); c = cairo.Context(f)
        c.select_font_face("Inter", 0, 1); c.set_font_size(74); e = c.text_extents("NO SIGNAL"); c.set_source_rgb(.10, .11, .14); c.rectangle(w / 2 - e.width / 2 - 34, h / 2 - 66, e.width + 68, 132); c.fill()
        c.move_to(w / 2 - e.width / 2 - e.x_bearing, h / 2 + e.height / 2); c.set_source_rgb(.96, .96, .94); c.show_text("NO SIGNAL"); f.flush(); o = b[..., :3].copy()
    return o


def wall():
    s, c, k = W.surf(); c.set_source_rgb(.70, .60, .46); c.rectangle(0, HZ, 540, 400); c.fill()
    f = cairo.ImageSurface.create_for_data(W.FAR, cairo.FORMAT_RGB24, W.FAR.shape[1], W.FAR.shape[0]); z = max(540 / W.FAR.shape[1], HZ / W.FAR.shape[0])
    c.save(); c.rectangle(0, 0, 540, HZ); c.clip(); c.translate(0, HZ - W.FAR.shape[0] * z); c.scale(z, z); c.set_source_surface(f, 0, 0); c.paint(); c.restore()
    kit.rect(k, -6, HZ - 12, 552, 14, W.S8.SKIRT, 5601, shadow=False, lw=1.8)
    for a, b in ((470, 640), (30, 790), (380, 830)): kit.cut(k, [(a, b), (a + 34, b - 9), (a + 52, b + 3), (a + 17, b + 13)], (.95, .93, .88), lw=1.6)
    s.flush(); a = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()); R = a[860:1090, 690:860]                                     # the splat behind Pam's head: off
    dk = (R[..., :3].max(2) < 190).astype(np.uint8); n, l, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(dk, np.ones((3, 3), np.uint8))); m = np.zeros_like(dk)
    for q in range(1, n):
        if st[q][0] > 0 and st[q][1] > 0 and st[q][0] + st[q][2] < R.shape[1] and st[q][1] + st[q][3] < R.shape[0]: m[l == q] = 1                  # whole pieces only: the long tongue stays
    R[..., :3] = cv2.inpaint(R[..., :3].copy(), cv2.dilate(m, np.ones((7, 7), np.uint8)), 7, cv2.INPAINT_TELEA); s.mark_dirty(); return s


WALL = [None]


def hall(t):
    if WALL[0] is None: WALL[0] = wall()
    s, c, k = W.surf(); n = round(t * FPS); far = 0.0
    if t < 0:                                                                             # the pull-out: from his picture to the whole hall
        far = -t / (END - OUT); far = far * far * (3 - 2 * far); z = Z1 ** far; hx, hy = TV[0] + .70 * TV[2], TV[1] + .46 * TV[2] * 9 / 16
        c.translate(hx + (G[0] - hx) * far, hy + (G[1] - hy) * far); c.scale(z, z); c.translate(-hx, -hy)
    c.save(); c.scale(.5, .5); c.set_source_surface(WALL[0], 0, 0); c.paint(); c.restore()
    b = 2.5 <= t < 2.64 or 4.9 <= t < 5.04
    talks = on(ED, t, DAD) or OFF - .07 <= t < OFF + .18                                       # he has the mouth open for the answer when the line drops
    p = dad("talk" if talks else "hard", 20.5 if b or t < .1 else 13 if t < .17 else 6.5, big=t < 0)
    if t >= OFF: p = lost(p, min(1, .25 + .7 * (t - OFF) / (DEAD - OFF)) if t < DEAD else 1, n)
    x, y, w = TV; W.SP.tv(k, x, y, w, p)
    if t < STOP: u = t / STOP; px = THR + 176 * (1 - u) ** 1.7
    elif t < GO: px = THR
    else: u = t - GO; px = THR - 470 * u ** 1.35 / (CUT - GO) ** .35
    still = STOP <= t < GO
    K.UP[0] = STOP + .12 <= t < HUSH; K.TALK[0] = on(EP, t, PAM); K.LOOK[0] = float(np.clip((t - HUSH) / .07, 0, 1)) if HUSH <= t < GO else 0.0
    K.LID[0] = 3.2 <= t < 3.32 or 6.02 <= t < 6.14
    K.SWING[0] = -9.0 * np.exp(-1.7 * (t - STOP)) * np.sin(2 * np.pi * 1.45 * (t - STOP)) if still else 0.0
    clk = (min(96, 90 - (STOP - t) * 24 * 1.12) if t < GO else (t - GO) * 24 * 1.12) / 24 + .001
    z = S / .60; pf = px + 116 * z; B.shadow(k, pf, FEET + 5 * z, 44 * z)
    if still: [B.shadow(k, pf + d * 13 * z, FEET + 4 * z, 17 * z) for d in (-1, 1)]
    K.draw(k, "B", px, FEET, S, clk, still=still)
    speech.series_look()
    if DAD <= t < DAD + len(ED) / FPS + .15:
        h = w * 9 / 16; r = 57 * 2 / 800 * w; hx, hy = x + .70 * w, y + .46 * h; speech.MAX_W[0] = 150; speech.draw(k, "I said, take it to repair.", (hx, hy, r), mouth=(hx, hy + .52 * r))
    if PAM <= t < PAM + len(EP) / FPS + .1:
        z = S / .60; g = K.GEO["B"]; hx, hy, r = THR + (790 / K.ZT - g[0]) * z, FEET + (325 / K.ZT - g[1]) * z, 46 / K.ZT * z
        speech.MAX_W[0] = 122; speech.draw(k, "Some say." if t < TURN else "Others work.", (hx, hy, r), mouth=(hx, hy + 32 / K.ZT * z), avoid=((40, 340, 262, 712),))
    return W.arr(s)


def cam(t):
    """his CCTV, full screen: the robot pushes Pam; then again past the machine, faster, and she has a coffee."""
    K.UP[0] = K.TALK[0] = K.LID[0] = False; K.LOOK[0] = K.SWING[0] = 0.0; W.CLOCK[0] = "09:41:%02d" % (7 + int((t - CUT) * 1.0 + (5 if t >= F3 else 0))); W.CAMN[0] = "CAM 1" if t < F3 else "CAM 2"
    if t < F2: return W.full(338 + 235 * (t - CUT), (258, 70, 573), cam=True)
    keep, B.ride, B.PAM, B.PAM_H[0] = (B.ride, B.PAM), ride0, MUG, B.pam_cut(3, 1).shape[0]; u = t - F3
    try: return W.full(632 + 500 * u, (624, 102, 530), cam=True)
    finally: (B.ride, B.PAM), B.PAM_H[0] = keep, None


def close(t):
    """Father at his screen: we look out of the monitor at him. The last time we go in until his face is the hall TV's picture."""
    FACE[0] = "hard"; LID[0] = 6.5; top = Z1 * TV[2] / 400
    if t < F3: u = (t - F2) / (F3 - F2); ex, ey = (float(np.clip(.2 + 1.5 * u, 0, 1)), 0) if u < .55 else (0.0, .1); Z, gy = 1.62 + .1 * u, 420
    else:
        u = t - F4; ex, ey = (1.0, 0) if u < .1 else (0.0, .1); LID[0] = 6.5 + 14 * float(np.clip((u - .28) / .4, 0, 1)) ** 1.3
        e = float(np.clip((u - .06) / (OUT - F4 - .12), 0, 1)); e = e * e * (3 - 2 * e); Z, gy = 1.9 * (top / 1.9) ** e, 420 + (G[1] - 420) * e
    if t > F4 + .7: ex, ey = 0.0, .2
    ex = round(ex * 4) / 4; s, c, k = W.surf(); c.save(); c.translate(270, gy); c.scale(Z, Z); c.translate(-HEAD[0], -HEAD[1]); office(k); father(k, (ex, ey)); c.restore()
    c.save(); q = Z / 1.62; c.translate(270, gy + 30 * (q - 1)); c.scale(q, q); c.translate(-270, -420)                                                  # the monitor's back, nearer than he is
    kit.rect(k, 226, 800, 88, 60, (.13, .13, .15), 7301, shadow=False, lw=2.4); kit.rect(k, 170, 852, 200, 20, (.17, .17, .19), 7302, shadow=True, lw=2.4)
    kit.rect(k, 98, 640, 344, 178, (.15, .15, .17), 7303, shadow=True, lw=3); kit.rect(k, 112, 654, 316, 150, (.19, .19, .22), 7304, shadow=False, lw=1.6)
    for i in range(5): c.set_source_rgb(.11, .11, .13); c.rectangle(232, 676 + i * 9, 76, 3.4); c.fill()
    c.restore(); return W.arr(s)


def frame(t):
    NOW[0] = t; e = 1e-6
    if t >= OUT - e: return hall(t - END)
    return hall(t) if t < CUT - e else cam(t) if t < F2 - e or F3 - e <= t < F4 - e else close(t)


if __name__ == "__main__":
    print("turn", TURN)
    if STILLS:
        for t in STILLS: cv2.imwrite(DST % t, frame(t))
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", "-movflags", "+faststart", DST], stdin=subprocess.PIPE)
    for i in range(round(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
