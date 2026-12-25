"""Word of Mouth #0: the 1080 master of the accepted v5 (Tomas 23 Dec: "finalize, need film 1080"). The same frames, timing and sound as wom_00_cut_v5.py; the room, the TV and Vale
are composed at 2160x3840 from their sources, so his close shots are no longer an enlarged 1080 picture.
    python3 wom_00_master_v1.py [stills]  -> board/UptimeZ_WoM_00_Get_Me_This_Client_1080x1920.mp4 ; compares every frame with v5 (exit 1 if a shot differs)"""
import os, sys, subprocess
STILLS = "stills" in sys.argv; sys.argv = [sys.argv[0], "A"]
import cv2, cairo, numpy as np, soundfile as sf
import wom_00_cut_v5 as F
W, HH, Q = 1080, 1920, 2; surf1, crop1, bits1, crackle1 = F.surf, F.crop, F.bits, F.crackle
_src = cv2.imread(os.path.join(F.R.G, F.R.FILES[("living", 1)])); print("room source", _src.shape)
BASE = cv2.resize(_src, (W * Q, HH * Q), interpolation=cv2.INTER_CUBIC); BASE[690 * Q:960 * Q, 590 * Q:730 * Q] = cv2.resize(F.base[690:960, 590:730], (140 * Q, 270 * Q), interpolation=cv2.INTER_CUBIC)     # the filled-in crack


def surf2():
    b = np.zeros((HH * Q, W * Q, 4), np.uint8); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W * Q, HH * Q); c = cairo.Context(s); c.scale(Q, Q); return b, s, c


def lay(img, b):
    a = b[..., 3]; ys, xs = np.nonzero(a.any(1))[0], np.nonzero(a.any(0))[0]
    if len(ys):
        y0, y1, x0, x1 = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1; p = b[y0:y1, x0:x1].astype(np.float32); r = img[y0:y1, x0:x1]; img[y0:y1, x0:x1] = np.clip(r * (1 - p[..., 3:] / 255) + p[..., :3], 0, 255).astype(np.uint8)
    return img


def at2(fn):
    def g(img, *a):
        o = F.surf, F.over; F.surf, F.over = surf2, lay
        try:
            return fn(img, *a)
        finally:
            F.surf, F.over = o
    return g


crackle2, bits2 = at2(crackle1), at2(bits1); _room, _cells = {}, {}


def room(k, ck):
    if (k, ck) not in _room:
        _room.clear(); b = BASE.copy(); _room[(k, ck)] = F.V.s2_tv.on_plate(crackle2(b, ck) if ck else b, cv2.resize(F.TV[k], (1524, 858), interpolation=cv2.INTER_CUBIC), hang=True, std=F.V.s2_tv.STD)
    return _room[(k, ck)].copy()


def blit(base, src, x0, y0):
    h, w = src.shape[:2]; a0, a1, b0, b1 = max(0, x0), min(W * Q, x0 + w), max(0, y0), min(HH * Q, y0 + h); p = src[b0 - y0:b1 - y0, a0 - x0:a1 - x0]; a = p[..., 3:4].astype(np.float32) / 255; base[b0:b1, a0:a1] = (p[..., :3] * a + base[b0:b1, a0:a1] * (1 - a) + .5).astype(np.uint8)


def big(cell):
    k = id(cell)
    if k not in _cells:
        c = cell.astype(np.float32); al = c[..., 3:] / 255; k2 = F.K * Q; p = cv2.resize(np.dstack([c[..., :3] * al, c[..., 3]]), None, fx=k2, fy=k2, interpolation=cv2.INTER_CUBIC); a = np.clip(p[..., 3:], 0, 255); o = np.where(a > 1, p[..., :3] / np.maximum(a / 255, 1e-3), 0); _cells[k] = (cell, np.dstack([np.clip(o, 0, 255), a]).astype(np.uint8))
    return _cells[k][1]


def sit(body, hand, line_y, k=F.END, x=F.X, dy=0, ck=1):
    img = room(k, ck); x0 = int(x - F.C / 2 * F.K) * Q; y0 = (F.E - int(round(line_y * F.K))) * Q; blit(img, big(body)[: (int(line_y * F.K) + 6) * Q], x0, y0 + dy * Q); img[F.E * Q:] = BASE[F.E * Q:]; blit(img, big(hand), x0, y0); return img


def crop(im, x, y, w):
    if im.shape[1] == W:
        return crop1(im, x, y, w)
    s = W / w / Q; return cv2.warpAffine(im, np.float32([[s, 0, s * .5 - .5 - x * W / w], [0, s, s * .5 - .5 - y * W / w]]), (W, HH), borderMode=cv2.BORDER_REPLICATE, flags=cv2.INTER_CUBIC if s > .8 else cv2.INTER_LINEAR)


def vale_close(mouth, shut, angry=0, w=640):
    k = (mouth, shut, angry, w)
    if k not in F.cache:
        PH = F.PH; b = PH.patch(PH.body, PH.src[mouth], PH.MOUTH); b = PH.patch(b, PH.src["shut"], PH.EYES) if shut else b; r = sit(b, PH.hand, PH.T, x=300)
        if angry:
            z = F.cross(crop(r, 0, 700, 640)); u = 640 / W * Q; y0, x0, y1, x1 = 700 * Q + round(460 * u), round(340 * u), 700 * Q + round(600 * u), round(680 * u); r[y0:y1, x0:x1] = cv2.resize(z[460:600, 340:680], (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC)
        F.cache[k] = crop(r, 305 - 514 * w / 1080, 1026 - 550 * w / 1080, w)
    return F.cache[k]


F.sit, F.crop, F.vale_close = sit, crop, vale_close; F.bits = lambda im, L: (bits2 if im.shape[1] != W else bits1)(im, L); F.cache.clear()


def frame(f):
    i = F.frame(f); return i if i.shape[1] == W else cv2.resize(i, (W, HH), interpolation=cv2.INTER_AREA)


if __name__ == "__main__":
    OUT = os.path.join(F.H, "board"); mp4 = os.path.join(OUT, "UptimeZ_WoM_00_Get_Me_This_Client_1080x1920.mp4"); old = cv2.VideoCapture(os.path.join(OUT, "wom_00_v5_A.mp4")); wav = os.path.join(OUT, "wom_00_v5.wav")
    if STILLS:
        for f in (0, 90, 125, 190, 235, F.T["s3"][3] + 14, F.T["sv"][3] + 8, F.N - 1):
            cv2.imwrite("/tmp/m_%d.png" % f, frame(f))
        sys.exit()
    sf.write(wav, F.mix(), F.SR)
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "loudnorm=I=-13:TP=-2:LRA=9", "-f", "null", "-"], capture_output=True)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", wav, "-af", "loudnorm=I=-13:TP=-2:LRA=9,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-profile:v", "high", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    bad, ps = [], []; first = last = None
    for f in range(F.N):
        i = frame(f); p.stdin.write(i.tobytes()); first = i if f == 0 else first; last = i; ok, o = old.read()
        if ok:
            a, b = (cv2.resize(q, (270, 480), interpolation=cv2.INTER_AREA).astype(np.float32) for q in (i, o)); ps.append(10 * np.log10(255 ** 2 / max(((a - b) ** 2).mean(), .05)))
            if ps[-1] < 30:
                bad.append(f)
    p.stdin.close(); p.wait(); print("frames", F.N, "| against v5: lowest %.1f dB, median %.1f dB | seam %.2f | faults:" % (min(ps), np.median(ps), np.abs(first.astype(int) - last).mean()), bad or 0); sys.exit(bool(bad))
