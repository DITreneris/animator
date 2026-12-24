"""Vote for Cain v7 (Tomas, the grill of 23 Dec 20:06-20:08, all "A", and "check the dead zones, TikTok and YT"): v6 with a camera that follows the hands, a hair wave that jumps on each Yes,
Suzan's earrings on springs (at the end she waits for them, then "Please."), a fire that lights the room and one guest who leans away, and every face, line and flame out of the apps' zones.
    RW=/tmp/rw python3 wom_cain_ad_v7.py [out.mp4 | sheet | sound]"""
import os, sys, math, subprocess, cv2, numpy as np, soundfile as sf
import wom_cain_ad_v6 as X, wom_cain_suzan_lips as SL
from scipy.interpolate import PchipInterpolator
P, A, V, Q = X.P, X.A, X.V, X.Q; W, HH, FPS, SR = P.W, P.HH, P.FPS, P.SR; text = X._text; INK = A.INK
TOP, LOW, RAIL = 192, 1440, 940                                    # the apps' zones at 1080x1920: under the top bar, the description, the buttons (x > 940 from y 760)
_6b = [i for i, s in enumerate(V.S) if s[0] == "6b"][0]; V.S[_6b] = ("6b", .62, "please", .60)      # she waits for her earrings


# ---- the captions: never under the buttons
def strap(im, s, u=1., y=1330, z=66):
    def fn(c):
        c.select_font_face("Inter", 0, 1); c.set_font_size(z); w = c.text_extents(s).width; k = z * min(1, 800 / w); c.set_font_size(k); e = c.text_extents(s); x = max(66, min(540, 916 - e.width / 2) - e.width / 2); c.rectangle(x - 40, y - 68, (e.width + 70) * u, 96); c.clip(); c.set_source_rgb(.98, .96, .92); c.rectangle(x - 26, y - 68, e.width + 54, 96); c.fill(); c.set_source_rgb(.68, .06, .15); c.rectangle(x - 40, y - 68, 15, 96); c.fill(); c.set_source_rgb(*INK); c.move_to(x - e.x_bearing, y - (z - k) * .3); c.show_text(s)
    return A.ink(im, fn)


A.strap = strap


# ---- the campaign's frame: title, picture and HE SAYS YES. all above the description; m = 1: the picture has grown over the whole screen
BAND = np.zeros((HH, W, 3), np.uint8); BAND[:, :540] = [int(v * 255) for v in V.BL[::-1]]; BAND[:, 540:] = [int(v * 255) for v in V.RD[::-1]]
Y0, Y1 = 366, 1196


def panel(q, cx, w, y=34., m=0.):
    o = BAND.copy(); k = W / w; a, b = int(round(Y0 * (1 - m))), int(round(Y1 + (HH - Y1) * m)); o[a:b] = cv2.warpAffine(q, np.float32([[k, 0, -(cx - w / 2) * k], [0, k, -y * k]]), (W, b - a), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    if m >= 1:
        return o

    def fn(c):
        c.set_source_rgb(1, 1, 1); c.rectangle(0, a - 14, W, 14); c.rectangle(0, b, W, 14); c.fill(); text(c, "MIKE CAIN", 540, a - 48, 128, line=14); text(c, "HE SAYS", 330, b + 172, 84, line=12); text(c, "YES.", 720, b + 182, 150, (1, .85, .30), 16)
    return A.ink(o, fn)


# ---- a damped spring: 0 at its start, one swing over, then rest
def ring(t, hz=1.7, tau=.38):
    return math.exp(-t / tau) * math.sin(2 * math.pi * hz * t) if t > 0 else 0.


def wave(im, x, y, a, rx=185, ry=95):
    """the hair's wave jumps by a px and settles: most at the tip, nothing at the forehead."""
    if abs(a) < .3:
        return im
    h, w = im.shape[:2]; m = A.hump(x, y, rx, ry) * np.clip((y + 62 - A.Y) / 80, 0, 1) * np.clip(1.15 - (A.X - (x - 150)) / 420, .25, 1.15); return A.warp(im, -m * a * .45, -m * a)


# ---- Suzan's earrings: the drawn hoops lifted off her hair and hung on their hooks
class Hoops:
    def __init__(s, im, boxes, grow, front=False):
        s.clean = im.copy(); s.L = []
        for (x0, y0, x1, y1), (px, py) in boxes:
            r = im[y0:y1, x0:x1]; h = cv2.cvtColor(r[..., :3], cv2.COLOR_BGR2HSV); g = ((h[..., 0] > 17) & (h[..., 0] < 34) & (h[..., 1] > 125) & (h[..., 2] > 140)).astype(np.uint8); n, lb, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))); g = (lb == 1 + st[1:, 4].argmax()).astype(np.uint8); m = cv2.dilate(g, cv2.getStructuringElement(2, (2 * grow + 1,) * 2)); skin = (h[..., 0] > 5) & (h[..., 0] < 17) & (h[..., 1] < 160) & (h[..., 2] > 135) & (m == 0); m[cv2.dilate(skin.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0] = 0
            skin = skin & (not front); a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .7); s.L.append((x0, y0, r.copy(), a, 1 - cv2.GaussianBlur(cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), .7), px - x0, py - y0)); s.clean[y0:y1, x0:x1, :3] = cv2.inpaint(r[..., :3].copy(), cv2.dilate(m, np.ones((3, 3), np.uint8)), 4, cv2.INPAINT_TELEA)

    def at(s, deg, im=None):
        if abs(deg) < .25:
            return None
        o = s.clean.copy()
        for i, (x, y, r, a, free, px, py) in enumerate(s.L):
            M = cv2.getRotationMatrix2D((px, py), deg * (1, .82)[i], 1); z = (r.shape[1], r.shape[0]); b = np.clip(cv2.warpAffine(a, M, z, flags=cv2.INTER_CUBIC) * free, 0, 1)[..., None]; c = cv2.warpAffine(r[..., :3], M, z, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); q = o[y:y + z[1], x:x + z[0]]; q[..., :3] = (q[..., :3] * (1 - b) + c * b).astype(np.uint8)
        return o


# she talks with her own drawn lips (20:15), not with the shared mouths
P.lips_on = lambda im, x, y, w, h, z, c, *a, **k: SL.close(im, c, 60); P.BUST = {c: SL.tired(A.TIRED, c) for c in "CEAOUF"}
HOLD0, HI0 = P.HOLD.copy(), P.HI.copy(); EH = Hoops(HOLD0, [((520, 308, 590, 392), (560, 326)), ((700, 318, 760, 392), (735, 336))], 3); EI = Hoops(HI0, [((694, 420, 790, 524), (759, 440)), ((932, 430, 1020, 524), (985, 452))], 4)
EB = {k: Hoops(b, [((48, 226, 124, 312), (86, 243)), ((250, 226, 326, 312), (288, 243))], 3, True) for k, b in dict(P.BUST, _=A.TIRED).items()}; BUST0 = dict(P.BUST, _=A.TIRED)


TOPUP = 120


def beam(q):
    """one more ceiling beam over the picture, for a camera that looks a little higher."""
    o = cv2.copyMakeBorder(q, TOPUP, 0, 0, 0, cv2.BORDER_CONSTANT, value=(37, 47, 70)); cv2.rectangle(o, (0, TOPUP - 34), (o.shape[1], TOPUP - 6), (30, 38, 58), -1); cv2.line(o, (0, TOPUP - 36), (o.shape[1], TOPUP - 36), (20, 24, 36), 3, cv2.LINE_AA); cv2.line(o, (0, TOPUP - 4), (o.shape[1], TOPUP - 4), (18, 20, 30), 5, cv2.LINE_AA); return o


# ---- the hand: both of them, her palm, his two handshakes, her eyes
HK = [(1, 1062, 34, 1236, 0), (9, 1040, 60, 1060, .25), (20, 1040, 285, 520, 1), (33, 1050, 270, 500, 1), (43, 1330, -36, 648, 1), (68, 1356, -36, 648, 1), (82, 756, 0, 607, 1), (99, 750, 0, 594, 1)]; HC = PchipInterpolator([h[0] for h in HK], [h[1:] for h in HK])


def hand(im, n):
    x, y, w, m = [float(v) for v in HC(min(99, max(1, n)))]; m = min(1, max(0, m)); return panel(beam(im), x, w, y + TOPUP, m)


def mouth_at(n):
    ks = sorted(P.MK); n = min(97, max(41, n)); j = max(0, np.searchsorted(ks, n, "right") - 1); a, b = ks[j], ks[min(j + 1, len(ks) - 1)]; u = (n - a) / max(1, b - a); q = [p + (r - p) * u for p, r in zip(P.MK[a], P.MK[b])]; return (q[0] + q[1]) / 2, (q[2] + q[3]) / 2


# ---- the rally: every YES card waves in its own time
def rally(f, g):
    im = P.rally(f); t = f / FPS; dx = np.zeros_like(A.X); dy = np.zeros_like(A.X)
    for i, (x, y, r, d, hz) in enumerate(((584, 294, 46, 11, 2.3), (764, 326, 40, 13, 3.1), (1174, 366, 62, 9, 2.7))):
        a, b = A.turn(A.hump(x, y, r, r * .8), x, y + r * 1.3, d * math.sin(2 * math.pi * hz * t + i * 2.1)); dx += a; dy += b
    return wave(A.warp(im, dx, dy), 945, 150, 26 * (ring(g / FPS) + ring((g - 11) / FPS)), 190, 100)


# ---- the fire lights him and the room; sparks; the guest behind leans away
SPARK = np.random.default_rng(4).uniform(0, 1, (16, 5))


def fire(g, d, cam, base):
    u = min(1, max(0, (g - 8) / 34.)); im = base
    e = min(1, max(0, (g - 26) / 26.)); e = e * e * (3 - 2 * e)      # he has felt the heat
    if e > 0:
        a, b = A.turn(A.hump(1172, 380, 62, 105) * np.clip((520 - A.Y) / 120, 0, 1) * np.clip((1262 - A.X) / 75, 0, 1) * np.clip((A.X - 1088) / 45, 0, 1), 1180, 520, -13 * e); im = A.warp(im, a, b)
    fl = .78 + .22 * math.sin(g * 1.9) * math.sin(g * .83 + 1); r = np.sqrt(((A.X - 1340) / 330) ** 2 + ((A.Y - 190) / 360) ** 2); m = (np.clip(1.25 - r, 0, 1) * u * fl)[..., None]; im = np.clip(im.astype(np.float32) * (1 + m * np.float32((-.22, .10, .34))) + m * np.float32((0, 12, 34)), 0, 255).astype(np.uint8)
    Q.BASE = im; keep = A.crop; A.crop = lambda q, *_: q
    try:
        im = Q.fire_b(g, d)
    finally:
        A.crop = keep

    def fn(c):
        for a, b, s, p, z in SPARK:
            t = (g / 26. + p) % 1
            if g < 14 or t > .92:
                continue
            x = 1190 + 310 * a * (.4 + .6 * u) + 26 * math.sin(6 * t + 9 * b); y = 96 - 175 * t * (.6 + .6 * s); h = (5.5 - 4 * t) * (.6 + z); c.save(); c.translate(x, y + TOPUP); c.rotate(b * 6 + t * 3); c.rectangle(-h / 2, -h / 2, h, h); c.set_source_rgb(1, .80 - .35 * t, .12); c.fill(); c.restore()
    big = ink_any(beam(im), fn)
    q = min(1, cam / 24.); q = q * q * (3 - 2 * q); s = cam / d; return A.crop(big, 1290 + 40 * s, TOPUP - 104 * q, 540 + 20 * q - 8 * s)


def ink_any(im, fn):
    import cairo
    h, w = im.shape[:2]; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); fn(cairo.Context(s)); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(h, w, 4).astype(np.float32); return (im * (1 - a[..., 3:] / 255) + a[..., :3]).astype(np.uint8)


# ---- the end: the card steps up, she stands in the middle of the screen
def end(g6, g, code, deg):
    t = A.text; A.text = lambda *a, **k: None
    try:
        im = A.end(g6)
    finally:
        A.text = t
    u = min(1, max(0, g / 8.)); u = u * u * (3 - 2 * u); mix = lambda a, b: a + (b - a) * u

    def fn(c):
        text(c, "VOTE FOR", 540, mix(470, 292), mix(140, 92), line=16 - 5 * u); text(c, "CAIN", 540, mix(780, 486), mix(360, 224), line=28 - 9 * u); text(c, "YES.", 540, mix(1000, 606), mix(160, 116), (1, .85, .30), 16 - 4 * u); text(c, "a film by Mr. Vale", 540, mix(1078, 668), mix(62, 46), line=12 - 3 * u)
    im = A.ink(im, fn); b = EB[code].at(deg); b = BUST0[code] if b is None else b; k = 900 / b.shape[0]; up = A.back(min(1, g / 9.), 1.1) if g < 9 else 1.; y = int(700 + 1240 * (1 - up)); r = cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); r = r[:-14]; r = np.vstack([r, np.repeat(r[-1:], 420, 0)]); return paste(im, r, int(540 - r.shape[1] / 2), y)


def paste(im, r, x, y):
    y1 = min(HH, y + r.shape[0])
    if y < HH:
        q = r[:y1 - y]; a = q[..., 3:] / 255.; im[y:y1, x:x + q.shape[1]] = (im[y:y1, x:x + q.shape[1]] * (1 - a) + q[..., :3] * a).astype(np.uint8)
    return im


def swing_end(g):
    return 34 * ring((g - 5) / FPS, 2.3, .20)


def frame(f0):
    T = V.T; i = [k for k in T if T[k][0] <= f0 < T[k][0] + T[k][1]][0]; t0, d, l0, l = T[i]; g = f0 - t0; f = max(t0, f0 // 2 * 2); s = f - t0; S = P.SAY; ln = lambda k: S[k] - 2 <= f0 < S[k] + len(V.VO[k]) / SR * FPS + 5; st = lambda im, x, a, y=1330: strap(im, x, min(1, (f0 - a + 3) / 5.), y)
    if i == "1":
        look = S["meet"] + len(V.VO["meet"]) / SR * FPS * .409; e = EH.at(11 * ring((f - look - 2) / FPS) + 1.6 * math.sin(f / 9.)); P.HOLD = HOLD0 if e is None else e
        try:
            return P.frame(f0)
        finally:
            P.HOLD = HOLD0
    if i in ("2", "h"):
        if i == "2":
            im = panel(P.hold(f, T["h"][0], T["1"][0]), 1062, 1236); n = 1
        else:
            n = 1 + int(g / FPS * 24 * P.XH); im = P.take_hand(n, f); mx, my = mouth_at(n); im = wave(im, mx - 18, my - 206, 30 * (ring((f - S["yes1"]) / FPS) + ring((f - S["yes2"]) / FPS))) if n > 38 else im; im = hand(im, 1 + g / FPS * 24 * P.XH)
        for k in ("yes2", "yes1", "listens"):
            if ln(k):
                return st(im, V.LINES[k][0], S[k], 1190 if k != "listens" else 1176 if i == "2" or n < 9 else int(np.interp(n, (9, 20), (1176, 1412))))
        return im
    if i == "r":
        return panel(rally(f, s), 991, 1046 - 24 * g / d, 60)
    if i == "3":
        e = EI.at(8 * ring((f - S[l] - 2) / FPS) + 5 * ring((f - S[l] - 26) / FPS) + 1.4 * math.sin(f / 8.)); P.HI = HI0 if e is None else e
        try:
            return P.frame(f0)
        finally:
            P.HI = HI0
    if i == "4":
        e = P.K0 + int((T["k"][1] - 1) / FPS * 24 * P.XK); m = e + int(s / FPS * 24); m = m if m <= 97 else 97 - X.pong(m - 97, 0, 7); im = fire(s, d, g, P.TK(5, m)); return st(im, V.LINES[l][0], l0) if ln(l) else im
    if i == "5":
        n = P.W0 + int(g / FPS * 24 * P.X5); q = A.rd(n); q = A.fire_on(q, n) if n < 48 else q; sh = 7 * math.exp(-(n - 48) / 4.) * (1, -1)[n % 2] if n >= 48 else 0; return panel(q, 1045 + sh, 1110, 0)
    if i == "6":
        return P.frame(f0)
    if i == "6b":
        c = P.code(l, f); c = c if c and c != "M" else "_"; im = end(g + T["6"][1], g, c, swing_end(s)); return st(im, V.LINES[l][0], l0, 1418) if ln(l) else im
    return X.frame(f0)


def zones(im):
    o = im.copy(); o[:TOP] = o[:TOP] * .6 + np.float32((200, 0, 255)) * .4; o[LOW:] = o[LOW:] * .6 + np.float32((200, 0, 255)) * .4; o[760:LOW, RAIL:] = o[760:LOW, RAIL:] * .6 + np.float32((120, 255, 0)) * .4; return o


if __name__ == "__main__":
    P.plan(); T = V.T; S = P.SAY; print("%.2f s" % (V.N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()})
    if sys.argv[1:] == ["sheet"]:
        from PIL import Image, ImageDraw, ImageFont
        h, b, z, e = T["h"][0], T["4"][0], T["6b"][0], S["everyone"]; nf = lambda n: h + int((n - 1) / 24 / P.XH * FPS) + 1
        L = [(T["2"][0] + 12, "1. Abu", "Rėmas pakeltas virš aprašymo."), (nf(30), "2. Tuščias delnas", "Kamera nusileidžia prie rankos."), (S["yes1"] + 5, "3. „Yes.“", "Plaukai pašoka."), (S["yes2"] + 6, "4. „Yes!“", "Antras paspaudimas."), (nf(89), "5. Jos žvilgsnis", "Juokas baigiasi ja."), (T["r"][0] + 14, "6. Mitingas", "Kortelės mojuoja."),
             (e + 6, "7. Auskarai", "Seka galvą."), (b + 18, "8. Ugnis", "Šviesa ant veido."), (b + 62, "9. Vyras fone", "Pasilenkia toliau nuo ugnies."), (T["5"][0] + 26, "10. Vanduo", "Viskas virš aprašymo."), (z + 9, "11. Ji iššoka", "Auskarai smarkiai supasi."), (S["please"] + 8, "12. „Please.“", "Auskarai nurimo.")]
        f_ = lambda q, bb=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bb else ""), q); G = Image.new("RGB", (6 * 446 + 26, 2 * 850 + 20), "white"); D = ImageDraw.Draw(G)
        for i, (f, a, c) in enumerate(L):
            im = frame(f); cv2.imwrite("/tmp/rv/v7_%02d.png" % (i + 1), im); x, y = 26 + i % 6 * 446, 20 + i // 6 * 850; G.paste(Image.fromarray(cv2.resize(zones(im), (420, 747), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); D.text((x, y + 755), a, font=f_(23), fill=(20, 20, 20)); D.text((x, y + 788), c, font=f_(18, False), fill=(90, 90, 90))
        R = [cv2.resize(frame(z + q)[660:1440, 90:990], (450, 390), interpolation=cv2.INTER_AREA) for q in (6, 10, 14, 18, 22, 28)]; cv2.imwrite("/tmp/Vote_for_Cain_v7_auskarai.png", np.vstack([np.hstack(R[:3]), np.hstack(R[3:])]))
        cv2.imwrite("/tmp/rv/hair.jpg", np.hstack([cv2.resize(frame(S["yes1"] + q), (300, 533)) for q in (-2, 1, 3, 5, 7, 10, 14, 20)])); G.save("/tmp/Vote_for_Cain_v7_lapas.png"); sys.exit()
    w = "/tmp/cain7.wav"; out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/Vote_for_Cain_v7.mp4"; sf.write(w, X.mix(), SR)
    if out == "sound":
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-13.2:TP=-1.8:LRA=9,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "slow" if "final" in out else "veryfast", "-crf", "14" if "final" in out else "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(V.N):
        p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait()
