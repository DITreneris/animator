"""Word of Mouth "Be My Guest", rough cut v11: the red button and the meter stay on the desk in every shot (Tomas, 25 Dec 06:58). Was v10, "Ruby. I found a guest." (Tomas, 25 Dec 06:40, A). Was v9 (Tomas, 25 Dec, the grill and 06:23 "A"): the studio's screen shows the mouth that is talking, as big as it goes, and dies with the button; his show opens with gestures; "Twelve grand, Ruby."; the receipt from close up on "And another thing!", it is the subtitle.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_cut_v11.py [out.mp4 | sheet]"""
import sys; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import math, subprocess, cv2, numpy as np, soundfile as sf, wom_guest_board_v6 as B
X, V, M, G, S, B1, C0, O = B.X, B.V, B.M, B.G, B.S, B.B1, B.C0, B.O; F, T, L0, N, SR, FPS, e3, wd = X.F, X.T, X.L0, X.N, 48000, 30, X.e3, X.wd; B2 = S.B2; G.SAYS.update(twelve="Twelve grand, Ruby.", hundred="I found a guest.")
# ---- the button is part of the desk, in every picture of the studio (Tomas, 25 Dec 06:58)
_scene = S.scene
S.scene = lambda who, card=None, press=True: _scene(who, card, True)
# ---- so is the meter once it has come up: the close shots had a bare desk
_stu = G.STU; BILL = [None]
G.STU = lambda *a, **k: _stu(*a, **k) if BILL[0] is None else G.meter(_stu(*a, **k), BILL[0], True)
def bill(n, f):
    return {"gasp": 12600, "who": 13000, "think": 13000, "double": 13500}.get(n) if n != "dad" else 13000 + 100 * sum(f >= x for x in wd("dad"))


# ---- the screen: the studio camera on the mouth that talks
SW, SH, CUT = 1080, 608, 330; OFF = [False]; DARK = np.full((SH, SW, 3), (30, 20, 24), np.uint8); cv2.fillPoly(DARK, [np.int32([(560, 0), (760, 0), (420, SH), (220, SH)])], (40, 28, 32))
def feed(cell, mx, my, bg=(96, 62, 70), w=CUT):
    k = SW / float(w); q = cv2.warpAffine(cell, np.float32([[k, 0, SW / 2 - mx * k], [0, k, SH * .72 - my * k]]), (SW, SH), flags=cv2.INTER_CUBIC); a = q[..., 3:] / 255.; return (q[..., :3] * a + np.array(bg) * (1 - a)).astype(np.uint8)


_don = G.don
def don(pose, c="", *a, **k):
    _don(pose, c, *a, **k); x, y = G.DM[pose][0][:2]; B2.CARD = DARK if OFF[0] else feed(G.DYN["d"][0], x, y + (6 if pose == "calm" else 0))


G.don = don; valecard = lambda v: feed(v, 516, 420, w=232)
# ---- his show
def vm(v, c):
    k = {"": "", "M": "", "A": "open", "O": "open"}.get(c, "mid"); return B.mouth(v, k)


lerp = lambda a, b, u: tuple(p + (q - p) * u for p, q in zip(a, b))
def shown(n, im, text, c0, c1, u, x, y, box, on):
    """the camera drifts in; the bubble's box stays where it was put."""
    cam = lerp(c0, c1, u); z = 540. / c0[2]; t = lambda a, b: ((a - c0[0]) * z, (b - c0[1]) * z); o = C0.crop(im, *cam); return C0.bubble("g9" + n, o, text, t(x, y - 60) + (120 * z,), t(x + 26, y + 44), t(*box)) if on else o


def hello(f, g):
    w = wd("hello"); c = G.shape("hello", f); two = f >= w[-3] - 3; L = 2 if g < 4 else 0; u = f - w[-3] + 3; G.don("calm", shut=F.blink(g, 20, 58), lean=(7 * math.sin(g / 5.) if not two else -14 * e3(u / 6.)), sq=.012 * math.sin(g / 5.) ** 2)
    if not two: v = vm(B.body("wave"), c); wob = 13 * math.sin(max(0, g - 2) * .75) * math.exp(-max(0, g - 8) / 14.); im = B.hall(v, valecard(v), lean=wob + M.spring(g, 20), sq=M.spring(g, -.03), dx=64); return shown("1", im, "Hello. This is Mr. Vale.", X.FULL, (18, 40, 1044), g / 48., 354, 1076, (390, 1296), G.on("hello", f))
    v = vm(B.body("chest"), c); im = B.hall(v, valecard(v), lean=M.spring(u, 18) + 8 * e3(u / 14.), sq=M.spring(u, -.03)); return shown("2", im, "Word of Mouth.", (40, 130, 1000), (52, 168, 968), u / 34., 290, 1076, (290, 1306), G.on("hello", f))


def today(f, g):
    w = wd("today"); c = G.shape("today", f); up = f >= w[2]; u = f - w[2]; G.don("calm" if not up or u > 26 else "calm", shut=F.blink(g, 14) if not up else F.blink(u, 24), lean=-8 * math.sin(g / 5.) if not up else M.spring(u, -30) - 10, sq=0 if not up else -.06 * math.exp(-u / 4.) * math.cos(u * .7)); card = B2.CARD; v = M.mic(c)
    im = B.hall(v, card if up else valecard(v), True, lean=M.spring(g, -24) + (12 * e3((f - w[2] + 3) / 4.)), sq=M.spring(g, -.03) + .014 * G.loud("today", f)); return shown("3", im, "Today's guest: Don from UptimeZ.", X.NEAR, (46, 362, 922), g / 66., 290, 1076, (290, 1274), G.on("today", f))


X.hello, X.today = hello, today
# ---- the receipt
_father = F.father
def father(n, f, g):
    if n != "another": return _father(n, f, g)
    w = wd("another"); q = sum(f >= x for x in w); p = f - w[q - 1] if q else 0; nx = w[q] - f if 0 < q < 3 else 99; i = 0 if not q else 9 if nx <= 2 else (1, 2, 3, 4)[min(3, p // 2)]; im = B.paper(F.WD[:2 + q], e3(p / 5.) if q else 1., i, 13200)
    k = 1 + .012 * q + .02 * (math.exp(-p / 2.5) if q else 0); return cv2.warpAffine(im, np.float32([[k, 0, 540 * (1 - k)], [0, k, 1300 * (1 - k)]]), (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


F.father = father; ON = {}
def frame(f):
    n = [k for k in T if T[k][0] <= f < T[k][0] + T[k][1]][0]; g = f - T[n][0]; OFF[0] = n == "fee" and F.PR <= g; g2 = g - g % 2
    if n == "next": X.LONE = valecard(B.body("wave"))
    if n in ("who", "double"): keep = G.DYN["d"]; G.don("point", "" if n == "who" else F.GAB[(g2 // 2) % 12]); G.DYN["d"] = keep
    BILL[0] = bill(n, f)
    try: return X.frame(f)
    finally: BILL[0] = None


if __name__ == "__main__":
    print("%.2f s" % (N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()}); bad = lambda: [(k, v[1]) for k, v in C0.BUB.items() if v[1] is None or v[1][0] < 18 or v[1][2] > 522 or v[1][3] > 720]
    if ARGS and ARGS[0] == "sheet":
        f0 = lambda n, *q: [T[n][0] + x for x in q]; P = [cv2.resize(frame(f), (246, 437), interpolation=cv2.INTER_AREA) for f in f0("call", 12, 30, 45, 58, 66, 74, 82) + f0("next", 5, 16) + f0("hello", 4, 14, 40, 56, 74) + f0("today", 8, 30, 44, 62) + f0("tell", 24) + f0("finds", 20, 40) + f0("mont", 14, 30) + f0("twelve", 20) + f0("gasp", 8) + f0("paying", 30) + f0("who", 15) + f0("dad", 16) + f0("what", 30) + f0("another", 2, 9, 20, 34) + f0("silence", 6, 30) + f0("double", 20) + f0("fee", 14, 30, 44, 60, 72)]
        P += [np.full_like(P[0], 255)] * (-len(P) % 12); cv2.imwrite("/tmp/rv/g11.png", np.vstack([np.hstack(P[k:k + 12]) for k in range(0, len(P), 12)])); print(bad()); sys.exit()
    w = "/tmp/guest11.wav"; sf.write(w, X.mix(), SR); out = ARGS[0] if ARGS else "/tmp/Be_My_Guest_juodrastis.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-14.5:TP=-1.8:LRA=11,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait(); print("bubbles", bad())
