"""E08 "Good Judgement", the whole film. Whoever holds the remote sits higher; the chairs only rise and sink, once and smoothly (Tomas, 1 Jan). python3 film.py OUT.mp4 | OUT.jpg t t t"""
import os, sys; ARG = sys.argv[1:2] and [os.path.abspath(sys.argv[1])] + sys.argv[2:]; sys.argv = ["x"]
import paths, subprocess, cairo, cv2, numpy as np, soundfile as sf
import client_say as SAY, ending as E, stage as T, plate as K, client_p5 as CP, finger as FG, sofia_faces as SF, board_post as BP
import speech
speech.series_look(); FPS, Z, N0 = 24, T.Z, E.N0; ON, LV, (A, B, C), SN, CH, OFF = E.ON, E.LV, E.PRESS, E.SN, E.CH, E.OFF_T; W, H = 1080, 1920; NF = int(round(E.DUR * FPS)); ez = T.ease
LIFT = .85          # seconds: one smooth way up or down, no overshoot, no tremble, no lean (Tomas, 1 Jan: "geriau tik kyla ir leidziasi")
def jump(t, t0, d): u = np.clip((t - t0) / LIFT, 0, 1); return d * u * u * (3 - 2 * u)
def ramp(t): u = np.clip((t - SN + .4) / .4, 0, 1); return u * u * (3 - 2 * u)
def levels(t):
    """how high he is, how low she is"""
    h = 100 + jump(t, ON + .06, 35) + jump(t, A + .1, -220) + jump(t, B + .06, -100) + jump(t, C + .06, -100) + 267 * ramp(t) + jump(t, CH[0] + .06, 38) + jump(t, CH[1] + .06, 40) + jump(t, CH[2] + .06, 40)
    s = 262 + jump(t, ON + .06, 23) + jump(t, A + .1, -310) + jump(t, B + .06, -70) + jump(t, C + .06, -70) + 165 * ramp(t) + jump(t, CH[0] + .06, 85) + jump(t, CH[1] + .06, 85) + jump(t, CH[2] + .06, 92)
    return h, s
def put(p, q, x, y, k, deg, px, py):
    """like K.put, turned by deg about (px, py) of the drawing (under the desk)"""
    a, b = np.cos(np.radians(deg)) * k, np.sin(np.radians(deg)) * k; X, Y = x + px * k, y + py * k; M = np.float32([[a, -b, X - a * px + b * py], [b, a, Y - b * px - a * py]]); z = q[..., 3:].astype(np.float32) / 255; c = cv2.warpAffine(np.dstack([q[..., :3] * z, z * 255]), M, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); return np.uint8(np.clip(p * (1 - c[..., 3:] / 255) + c[..., :3], 0, 255))
longer = lambda q: np.vstack([q, np.repeat(q[-3:-2], 230, 0)])          # the chair goes on below the picture's edge
# ---- the words
def span(n, tail=.25): x, q = sf.read("v/%s.wav" % n); v = np.nonzero(np.abs(x) > .03)[0]; at = next(l[3] for l in E.LINES if l[0] == n); return at + v[0] / q - .06, at + v[-1] / q + tail
STR = [(span(n), t) for n, t in (("scandal", "Tonight, a scandal!"), ("stay", "Stay with me!"), ("hand", "What is my hand doing?!"), ("stop", "Somebody stop my hand!"), ("work", "I am NOT open to work!"))]
def strap(p, text, S=1):
    """her words in the show's caption strap, on her own screen: cream, a red bar, Inter bold"""
    b, c = BP.ctx(p); c.scale(S, S); y, h, x0 = T.TH - 80, 68, 14; c.rectangle(x0, y, T.TW - 2 * x0, h); c.set_source_rgb(.98, .95, .88); c.fill_preserve(); c.set_source_rgb(.12, .08, .08); c.set_line_width(4); c.stroke(); c.rectangle(x0 + 2, y + 2, 16, h - 4); c.set_source_rgb(.76, .08, .14); c.fill()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(50); e = c.text_extents(text); c.move_to(x0 + 8 + (T.TW - 2 * x0 - e.width) / 2 - e.x_bearing, y + 51); c.set_source_rgb(.12, .08, .08); c.show_text(text); return b[..., :3].copy()
def balloon(text, face, mouth, chin, others, avoid, wide=300):          # the free part of a phone: nothing under the app's buttons (x over 470)
    speech.MAX_W[0] = wide
    s = np.zeros((H, W, 4), np.uint8); c = cairo.Context(cairo.ImageSurface.create_for_data(s, cairo.FORMAT_ARGB32, W, H)); c.scale(2, 2); box, tip = speech.draw(c, text, face, mouth=mouth, others=others, avoid=avoid, below=True, chin=chin, safe=(18, 96, 466, 720)); print(text, box and [round(v) for v in box], flush=True); assert box, text; return s.astype(np.float32)
def say_s(text, t): h, s = levels(t); y = lambda v: (T.BASE + s + (v - 1190) * Z) / 2; x = lambda v: (800 + (v - 1948) * Z) / 2; hy = (T.BASE - h + (380 - 1073) * Z) / 2; return balloon(text, (x(1943), y(545), 58), (x(1940), y(697)), (x(1940), y(752)), [(150, hy, 48)], [(x(1470), y(380), x(1600), y(745))], 170)
def say_c(text, t): h, s = levels(t); y = lambda v: (T.BASE - h + (v - 1073) * Z) / 2; x = lambda v: (300 + (v - 755) * Z) / 2; return balloon(text, (x(745), y(400), 52), (x(826), y(512)), (x(800), y(582)), [(399, (T.BASE + s + (545 - 1190) * Z) / 2, 58)], [(x(1240), y(260), x(1460), y(700))])
o0, h1, d0, d1, h2, m0, m1, v0, v1 = *span("oops", .3), *span("didnt"), span("hee2")[1], *span("mistake", .3), *span("vol", .3)
BAL = [((v0, min(v1, .98)), say_c("Volume up.", .5)), ((o0, min(h1, B - .1)), say_s("Oops!", 3.5)), ((d0, span('hee2')[0]), say_s("I didn't want that!", 7.3)), ((m0, SN - .33), say_s("My mistake.", 10.9))]
# ---- the television
def label(p, ch, S=1): q_, x = BP.ctx(p); x.scale(S, S); x.select_font_face("Lilita One"); x.set_font_size(62); e = x.text_extents(ch); x.move_to(T.TW - 34 - e.width - e.x_bearing, 74); x.text_path(ch); x.set_source_rgb(.06, .06, .08); x.set_line_width(12); x.set_line_join(1); x.stroke_preserve(); x.set_source_rgb(.35, .95, .40); x.fill(); return q_[..., :3].copy()
_h = E.channel("18", 150, 640, ""); CHN = [E.channel("20", 150, 640, ""), E.channel("11", 196, 716, ""), _h]
# the same picture at twice the size, for the two places where the camera comes near
T.TW, T.TH = 2 * T.TW, 2 * T.TH; CH4 = E.channel("18", 150, 640, ""); T.TW, T.TH = T.TW // 2, T.TH // 2
def post2(f, t):
    w, h, cx, cy, rr = 2 * T.TW, 2 * T.TH, 2 * E.CX, 2 * E.CY, 2 * E.RR; face = E.Y.view(f, np.full((672, 672, 3), (120, 160, 235), np.uint8), 672, 672, 380, 215, 390); p = np.full((h, w, 3), (238, 242, 243), np.uint8); q = p.copy(); q[cy - rr:cy + rr, cx - rr:cx + rr] = face; m = np.zeros((h, w), np.uint8); cv2.circle(m, (cx, cy), rr, 255, -1, cv2.LINE_AA); m = m[..., None] / 255.; p = np.uint8(p * (1 - m) + q * m); b_, x = BP.ctx(p); x.scale(2, 2)
    x.set_line_width(40); x.set_source_rgb(.22, .62, .30); x.arc(E.CX, E.CY, E.RR - 18, .75, 2.4); x.stroke(); x.set_line_width(12); x.set_source_rgb(.10, .08, .10); x.arc(E.CX, E.CY, E.RR + 2, 0, 7); x.stroke()
    BP.text(x, "OPEN", 585, 150, 80, (.12, .10, .14)); BP.text(x, "TO WORK", 585, 236, 80, (.12, .10, .14)); x.set_source_rgb(.10, .42, .75); x.arc(462, 330, 34, 0, 7); x.fill(); x.set_source_rgb(1, 1, 1); x.rectangle(445, 326, 9, 22); x.fill(); x.move_to(458, 347); x.line_to(458, 327); x.line_to(468, 309); x.curve_to(476, 309, 474, 318, 472, 324); x.line_to(482, 325); x.line_to(478, 347); x.close_path(); x.fill()
    BP.text(x, format(int(12604 * ez(t, C + .5, C + 2.2)), ","), 512, 349, 54, (.12, .10, .14), mid=False); return b_[..., :3].copy()
def tv2(t, i):
    """the television at double size, or None where the camera stands"""
    w, h = 2 * T.TW, 2 * T.TH
    if C + .45 <= t < CH[0]:
        p = cv2.warpAffine(post2(E.ruby(t, i), t), np.float32([[.85, 0, w * .075], [0, .85, 0]]), (w, h), flags=cv2.INTER_AREA, borderValue=(238, 242, 243))
        for (x, y), q in STR:
            if x <= t < y: p = strap(p, q, 2)
        return p
    if CH[2] <= t < OFF:
        u = t - CH[2]; z = 1 + .08 * max(0, 1 - u / .17) ** 2 + sum(.075 * np.exp(-((u - b) / .055) ** 2) for b in (.35, .55, 1.05, 1.25, 1.75, 1.95, 2.45, 2.65)); return label(cv2.warpAffine(CH4, cv2.getRotationMatrix2D((470, 660), 0, z), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), "CH 4", 2)
def tv(t, i):
    if t < CH[0]:
        p = E.screen_at(t, i)
        if t >= C + .08:                                                             # the post a little smaller: room for her words under it
            u = ez(t, C + .3, C + .45)
            if u > 0: k = 1 - .15 * u; p = cv2.warpAffine(p, np.float32([[k, 0, T.TW * (1 - k) / 2], [0, k, 0]]), (T.TW, T.TH), flags=cv2.INTER_AREA, borderValue=(238, 242, 243))
        for (x, y), w in STR:
            if x <= t < y and t > ON + .17: p = strap(p, w)
        return p
    if t >= OFF: return E.screen_at(t, i)
    j = sum(t >= c for c in CH) - 1; u = t - CH[j]; z, r, cx, cy = 1 + .08 * max(0, 1 - u / .17) ** 2, 0., T.TW / 2, T.TH / 2
    if j == 0: z += .16 * (T.spring(u, .3) if u < .7 else 1); cx, cy = 330, 250                    # the palm comes at us
    if j == 1: z += .07 * ez(u, .3, .55); cx, cy = 190, 230       # she turns away, twice
    if j == 2: z += sum(.075 * np.exp(-((u - b) / .055) ** 2) for b in (.35, .55, 1.05, 1.25, 1.75, 1.95, 2.45, 2.65)); cx, cy = 235, 330          # the heart beats
    return label(cv2.warpAffine(CHN[j], cv2.getRotationMatrix2D((cx, cy), r, z), (T.TW, T.TH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), "CH %d" % (j + 2))
_s = cv2.resize(CP.SH[122:178, 518:572], None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC); _m = np.uint8((_s[..., 2].astype(int) - _s[..., 1] > 70)); _n, _l, _t, _ = cv2.connectedComponentsWithStats(_m); _m = cv2.dilate(np.uint8(_l == 1 + _t[1:, 4].argmax()), np.ones((7, 7), np.uint8)); HEART = np.dstack([_s, np.uint8(cv2.GaussianBlur(_m.astype(np.float32), (0, 0), 1.5) * 255)])
def hearts(o, t, h, cam):
    for k in range(7):
        u = (t - 15.65 - .2 * k) / 1.15
        if 0 < u < 1: z = .5 * min(1, u * 6) * (.75 + .35 * (k % 3) / 2) * (1 - ez(u, .8, 1.)); x = (128, 452, 205, 470, 140, 415, 250)[k] + 10 * (k % 2 * 2 - 1) * u; y = (880, 900, 790, 860, 850, 800, 770)[k] - 75 * u; o = K.put(o, HEART, (x - 81 * z - cam[1]) * cam[0], (y - 84 * z - cam[2]) * cam[0], max(z, .02) * cam[0])
    return o
# ---- the camera: it stands while the chairs work, and moves only for a reason
BACK = 12.4          # the close shot of his anger ends here
def camera(t):
    """zoom, and the window's left and top edge in the wide picture"""
    def near(u, z, x, y): k = 1 + (z - 1) * u; w = (1 - 1 / k) / (1 - 1 / z) if z > 1 else 0; return k, x * w, y * w
    if t < C: return 1., 0., 0.
    if t < SN: return near(ez(t, 8.95, 9.4) * (1 - ez(t, 10.1, 10.58)), 1.38, 150, 60)          # to the post; coming back shows what is left of him
    if t < BACK: return near(1., 1.60 + .06 * (t - SN) / (BACK - SN), 0, 480)                                  # a cut: the remote is in his hand, and he is furious
    return near(ez(t, 15.3, 15.8) * (1 - ez(t, 17.25, 17.72)), 1.5, 0, 330)          # to the man in love; coming back shows who is looking
FACES = ((SN, BACK, "anger"), (CH[0] + .17, CH[1] - .25, "surprise"), (CH[1] + .17, CH[2] - .25, "annoyed"), (CH[2] + .17, 15.55, "curious"), (15.55, 17.3, "love"), (17.3, 17.62, "surprise"))
blk = lambda t, *q: 1. if any(abs(t - v) < .07 for v in q) else 0.
def frame(i):
    t = i / FPS; h, s = levels(t); up = 0.; dx = 0.
    if t < 1:
        f = None if t < LV else {"A": "say_A", "O": "say_O", "U": "say_O", "E": "say_C", "C": "say_C", "L": "say_C"}.get(E.code(i, "c"), "curious"); f = SAY.face(f, E.loud(i, "c")) if f and f[:3] == "say" else f; cl = CP.client(f, t, (ON,)); q = T.SO; dx = 0.; d = (-15, 0, blk(t, -2.2, -1.05)) if t < ON + .2 or t > -.1 else (-9, -8, blk(t, -1.05)); look = 0. if f else ez(t, -1.4, -1.25) * (1 - ez(t, -.95, -.8))
    elif t < SN:
        q, _, own = E.her(i, False); q = FG.press(q, t, E.PRESS); w = ramp(t); dx = 34 * w; cl = T.CL
        talk = any(x <= t < y for x, y in ((o0, h1), (d0, h2), (m0, m1))); look = min(1, ez(t, 3.45, 3.6) * (1 - ez(t, B - .1, B + .05)) + ez(t, 6.9, 7.05) * (1 - ez(t, C - .1, C + .05)) + ez(t, 9.5, 9.65)); glance = 2.35 <= t < 2.9 or 4.2 <= t < 4.58 or 6.2 <= t < 6.7 or 9.6 <= t < 10.2 or 11.3 <= t
        d = ((-15, 3, 0) if glance else (0, 1, 0) if talk else (-8, -10, 0)) if own else (0, 0, 0); d = (d[0], d[1], blk(t, 2.95, 5.7, 9.4) if own else 0)
        if 1 <= t < A + .2: k = E.KZ; return K.put(E.BGI, E.look_at(q, d), 540 + (800 - 1948 * Z - E.CXI) * k, 960 + (T.BASE - 1190 * Z + 63 - E.CYI) * k, Z * k)
    else:
        f = next((n for x, y, n in FACES if x <= t < y), None); cl = CP.client(f, t, CH + (OFF,)); q = T.SO; dx = 34 * (1 - ez(t, SN + .15, SN + 1.2)); aside = t < CH[0] - .1 or 15.8 < t < 17.7 or t > OFF + .3; d = (-15, 0, blk(t, 12.45, 14.5, 18.4)) if aside else (-9, -8, blk(t, 14.5))
        look = 0. if f else (1 - ez(t, 17.84, 17.92))* (t < 17.95) + ez(t, 18.2, 18.35) * (1 - ez(t, 18.62, 18.75))
    k, wx, wy = cam = camera(t); M = np.float32([[k, 0, -wx * k], [0, k, -wy * k]]); room = T.P if k == 1 else cv2.warpAffine(T.P, M, (W, H), flags=cv2.INTER_CUBIC); o = room.copy(); v = tv2(t, i)
    if k == 1: o[T.TY:T.TY + T.TH, T.TX:T.TX + T.TW] = tv(t, i) if v is None else cv2.resize(v, (T.TW, T.TH), interpolation=cv2.INTER_AREA)
    else:
        v = tv(t, i) if v is None else v; r = T.TW / v.shape[1]; a = np.float32([[k * r, 0, (T.TX - wx) * k], [0, k * r, (T.TY - wy) * k]]); g = cv2.warpAffine(v, a, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); m = cv2.warpAffine(np.full(v.shape[:2], 255, np.uint8), a, (W, H), flags=cv2.INTER_LINEAR)[..., None] / 255.; o = np.uint8(o * (1 - m) + g * m)
    place = lambda p, q, x, y: put(p, q, (x - wx) * k, (y - wy) * k, Z * k, 0., 0, 0); o = place(o, T.eyes_client(cl, look), 300 + dx - 755 * Z, T.BASE - 1073 * Z - h); z_ = E.look_at(q, d); o = place(o, longer(z_) if s < -60 else z_, 800 - 1948 * Z, T.BASE - 1190 * Z + s - up)
    if 15.6 < t < 18.2: o = hearts(o, t, h, cam)
    y_ = int(round((T.BASE - wy) * k)); o[y_:] = room[y_:]
    for (x, y), b in BAL:
        if x <= t < y: k = b[..., 3:] / 255; o = np.uint8(np.clip(o * (1 - k) + b[..., :3], 0, 255))
    return o
if __name__ == "__main__":
    out = ARG[0]
    if len(ARG) > 1:
        L = [cv2.resize(frame(round(float(q) * FPS))[180:1480], (376, 453), interpolation=cv2.INTER_AREA) for q in ARG[1:]]; L += [L[0] * 0] * (-len(L) % 4); cv2.imwrite(out, np.vstack([np.hstack(L[j:j + 4]) for j in range(0, len(L), 4)])); sys.exit()
    E.sound(); cv2.setNumThreads(1); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-i", "v/mix.wav", "-c:v", "libx264", "-crf", "17", "-vf", "scale=out_color_matrix=bt709", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(-N0, NF): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
