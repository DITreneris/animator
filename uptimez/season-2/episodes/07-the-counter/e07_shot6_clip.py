"""E07 shots 6a-6b on Tomas's Gemini clip (27 Dec, 15:23): Don takes both of Pam's hands, asks for ten thousand, one hand goes back to the screen.
Left out: the pictures where hands melt (clip frames 160-162, 164); the quick ones beside them play at full speed. Ours: his voice and mouth, the bubbles, the count on her screen.
  python3 e07_shot6_clip.py <clip.mp4> <out.mp4> [stills dir]"""
import sys; CLIP, DST = sys.argv[1:3]; ST = sys.argv[3] if len(sys.argv) > 3 else None; sys.argv = ["x", CLIP, DST]
import e07_shot1_clip as A, e07_mid as HM, cv2, numpy as np, subprocess, soundfile as sf, os, cairo
from scipy import signal
P, kit, IM = A.P, A.kit, A.IM; W, H = 1080, 1920
ramp = lambda a, b, n: [int(round(x)) for x in np.linspace(a, b, n)]
PLAN = ramp(18, 46, 26) + [*range(58, 74)] + ramp(74, 130, 62) + ramp(134, 151, 16) + [152, 153, 154, 155, 156, 157, 158, 159, 163, 165, 166, 167] + ramp(168, 184, 16) + ramp(185, 196, 10); FPS = 24
A.SAY.clear(); A.SAY.update({"6a_don": .85, "6b_don": 3.20}); A.V = {n: sf.read(os.path.join(P.HERE, "voices", n + ".wav")) for n in A.SAY}; LIP = {n: A.lips(n) for n in A.SAY}
LINE = {"6a_don": "A thousand people love me!", "6b_don": "Can you do ten thousand?"}; K, YO = .80, 150                                                       # the clip a little smaller inside our own wider picture of the same room: the count is then left of the app's buttons (e07_zone_gate.py)
CAM = (HM.HN.CAM[0] + 540 * (1 - K) / (2 * HM.HN.CAM[2] * K), HM.HN.CAM[1] + (960 * (1 - K) - YO) / (2 * HM.HN.CAM[2] * K), HM.HN.CAM[2] * K); TIP = (166 * K, 267 * K + YO / 2); X0 = 152
TAP = next(i for i, n in enumerate(PLAN) if n >= 173)          # her finger is back on the screen


def mouth(o, code):
    x0, y0 = 150, 705; q = o[y0:815, x0:310]; m = (q.max(2) < 110).astype(np.uint8); n, L, st, ce = cv2.connectedComponentsWithStats(m, 8)
    b = max((i for i in range(1, n) if 40 < st[i][2] < 130 and st[i][3] < 55 and st[i][1] > 8), key=lambda i: st[i][4], default=None)
    if b is None: print("no mouth"); return o
    Y, X = np.nonzero(L == b); l, r = X.min(), X.max(); tilt = np.arctan2(Y[X >= r - 3].mean() - Y[X <= l + 3].mean(), r - l); x, y = x0 + ce[b][0], y0 + ce[b][1]
    sk = np.median(o[int(y) + 26:int(y) + 34, int(x) - 16:int(x) + 16].reshape(-1, 3), 0)[::-1] / 255; a = np.dstack([o, np.full((H, W), 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, W, H); c = cairo.Context(f)
    c.translate(x, y); c.rotate(tilt); c.scale(3.1, 3.1); IM.mouth(kit.Ctx(c, 0), 0, 0, code, tuple(sk), erase=(16.5, 9)); f.flush(); return a[..., :3].copy()


def count(o, n): return HM.count(o, n, CAM, HM.HN.LAP, white=222)          # the same button at the same place on her screen as in every shot


def room():
    keep = HM.HN.CAM; HM.HN.CAM = CAM
    try: return HM.HN.picture()
    finally: HM.HN.CAM = keep


def no_pull(v):
    """the pull of the side door's cord: beside Don's headset it reads as a part of it"""
    x0, x1, y0, y1 = (int(round((q - o) / .87 * K + p)) for q, o, p in ((350, 0, 0), (402, 0, 0), (630, 90, YO), (730, 90, YO))); v[y0:y1, x0:x1] = np.median(v[y0 - 25:y0 - 4, x0 + 28:x1 - 4].reshape(-1, 3), 0); return v


def glass():
    """the same room with the blinds up and Father behind the pane, one picture per look; where it differs from the clip's shut blinds"""
    global UP, SHUT, AREA; bs = HM.bs; keep = bs.BLINDS[0], bs.INSIDE[0]; wall = lambda k: (k.c.set_source_rgb(.50, .54, .57), k.c.rectangle(*bs.OFFICE_GLASS), k.c.fill()); SHUT = cv2.GaussianBlur(HM.SP.render(CAM, HM.TV, []), (3, 3), 0)
    try: bs.BLINDS[0], bs.INSIDE[0] = "raised", wall; UP = {s: HM.SP.render(CAM, HM.TV, [], behind=[lambda k: HM.in_window(k, s)]) for s in ("BACK", "ON", "TO")}
    finally: bs.BLINDS[0], bs.INSIDE[0] = keep
    for v in UP.values(): no_pull(v)
    AREA = cv2.morphologyEx((cv2.absdiff(UP["ON"], SHUT).max(2) > 8).astype(np.uint8), cv2.MORPH_CLOSE, E(15))


E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n)); FALL = TAP / FPS + .12          # after her tap the blinds come down in three drawings
def seen(o, state, down):
    """Father sees the two of them. What the clip has over the glass stays in front of him. down 0..1: how far the blinds have come"""
    if down >= 1: return o
    raw = cv2.absdiff(cv2.GaussianBlur(o, (3, 3), 0), SHUT).max(2); g = cv2.morphologyEx(cv2.morphologyEx((raw > 22).astype(np.uint8), cv2.MORPH_OPEN, E(3)), cv2.MORPH_CLOSE, E(7)); k, L, st, _ = cv2.connectedComponentsWithStats(g); g = np.isin(L, [i for i in range(1, k) if st[i, 4] > 1500]).astype(np.uint8)
    k, L, st, _ = cv2.connectedComponentsWithStats(1 - g, connectivity=4)          # a hole in them is theirs (a white sleeve) unless it is plainly the shut blinds, seen between two people
    for i in range(1, k):
        if st[i, 4] < 200000 and (st[i, 4] < 350 or np.median(raw[L == i]) > 9): g[L == i] = 1
    m = AREA * (1 - g); up = UP[state]
    if down > 0:
        y0, y1 = (int(2 * P.S.to540((0, v), CAM)[1]) for v in (HM.STACK, 312)); y = int(y0 + (y1 - y0) * down); m[:y] = 0; up = up.copy(); ink = [int(v * 255) for v in kit.INK[::-1]]; up[y:y + 26] = ink; up[y + 5:y + 21] = (196, 204, 204)
    a = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)[..., None]; return (o * (1 - a) + up * a).astype(np.uint8)


def bubble(o, line):
    q = A.speech.MAX_W; keep = q[0]; q[0] = 260 if "love" in line else keep          # two even rows, no lone "me!"
    try: k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8)), 0); bw = A.speech._metrics(k, line, False)[3]; return P.S.bubble(o, line, TIP, "above", X0 - TIP[0] + bw / 2)
    finally: q[0] = keep


def sound():
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", CLIP, "-ar", "48000", "/tmp/e07/clip3.wav"]); a, sr = sf.read("/tmp/e07/clip3.wav", always_2d=True); N = int(len(PLAN) / FPS * sr); out = np.zeros((N, a.shape[1]))
    tap = a[int(15 / 24 * sr):int(23 / 24 * sr)].copy(); tap *= np.linspace(1, 0, len(tap))[:, None]; j = int((TAP / FPS - .05) * sr); tap = tap[:N - j]; out[j:j + len(tap)] += tap * (.25 / np.abs(tap).max())
    for n in A.SAY:
        v, r = A.V[n]; v = np.tanh(signal.resample_poly(v, sr, r) * 1.95) * .62; j = int(A.SAY[n] * sr); v = v[:N - j]; out[j:j + len(v)] += v[:, None]
    sf.write("/tmp/e07/clip3_cut.wav", out, sr)


def main():
    cap = cv2.VideoCapture(CLIP); F = {}; n = 0
    while True:
        ok, f = cap.read(); n += 1
        if not ok: break
        if n in PLAN: F[n] = cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4)
    e = subprocess.Popen(("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r %d -i - -i /tmp/e07/clip3_cut.wav -c:v libx264 -crf 15 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart" % FPS).split() + [DST], stdin=subprocess.PIPE)
    base = room(); glass()
    for t, n in enumerate(PLAN):
        o = F[n].copy(); d = t // 2
        for k in A.SAY:
            if d in LIP[k]: o = mouth(o, LIP[k][d])
        full = base.copy(); full[YO:YO + round(H * K), :round(W * K)] = cv2.resize(o, (round(W * K), round(H * K)), interpolation=cv2.INTER_AREA); s = t / FPS; o = seen(full, "BACK" if s < 1.0 else "ON" if s < 2.6 else "BACK" if s < 4.5 else "TO", 0 if s < FALL else min(1, (int((s - FALL) * 12) + 1) / 3)); HM.hit((t - TAP) / FPS); o = count(o, "1,002" if t < TAP else "1,003")
        z = 1 + .015 * min(1, max(0, (t / FPS - 1.6) / 3.2)); f = cairo.ImageSurface.create_for_data(np.ascontiguousarray(np.dstack([o, np.full((H, W), 255, np.uint8)])), cairo.FORMAT_RGB24, W, H); c = cairo.Context(f); c.scale(2, 2); c.translate(270, 480); c.scale(CAM[2], CAM[2]); c.translate(-CAM[0], -CAM[1]); HM.shoes(c, HM.HN.DON["x"]); f.flush(); o = np.ndarray((H, W, 4), np.uint8, f.get_data())[..., :3].copy()
        o = cv2.warpAffine(o, np.float32([[z, 0, 920 * (1 - z)], [0, z, 900 * (1 - z)]]), (W, H), flags=cv2.INTER_CUBIC)          # a slow push: the long hold is alive
        for k in A.SAY:
            if A.SAY[k] - .06 <= t / FPS < A.SAY[k] + len(A.V[k][0]) / A.V[k][1] + .25: o = bubble(o, LINE[k])
        e.stdin.write(cv2.cvtColor(o, cv2.COLOR_BGR2RGB).tobytes())
        if ST: os.makedirs(ST, exist_ok=True); cv2.imwrite(ST + "/%03d.png" % t, cv2.resize(o, (540, 960), interpolation=cv2.INTER_AREA))
    open("/tmp/e07/fall.txt", "w").write(str(FALL)); e.stdin.close(); e.wait(); print(len(PLAN) / FPS, "s; tap", TAP / FPS, {n: (A.SAY[n], round(A.SAY[n] + len(A.V[n][0]) / A.V[n][1], 2)) for n in A.SAY})


if __name__ == "__main__": sound(); main()
