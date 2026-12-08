"""Meet the staff v2: the canon office pan, six badges with a freeze frame and a stamp.

  python3 staff_v2.py A out.mp4 [--res 540|1080]   robot narrates, instrumental, stop-time pauses
  python3 staff_v2.py B out.mp4 [--res 540|1080]   the song narrates, robot only in the opening
Cuts only: the clips come from the masters, the room is the locked Blueprint still
(bp_frame.paint at a taller scale). The clips' own sound is not used.
Needs: ROOM (tall PNG of bp_still_s0), MUSIC_A / MUSIC_B (the two tracks), VO (robot takes).
"""
import os, subprocess, sys, tempfile
import numpy as np
import soundfile as sf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import staff_frame as fr  # noqa: E402
import remix  # noqa: E402

FPS, SR = 30, 48000
U = os.path.join(HERE, "..") + "/"
CACHE = os.environ.get("CACHE", "/tmp/finals")
ROOM = os.environ.get("ROOM", "/tmp/canon/s0_tall.png")
ROOM_HI = os.environ.get("ROOM_HI", "/tmp/canon/s0_hi.png")   # the same still at 1.6x, for the snap zoom
VO = os.environ.get("VO", "/tmp/remix/vo2")
MUSIC = {"A": os.environ.get("MUSIC_A", "/tmp/remix/music/minutes_until_monday.mp3"),
         "B": os.environ.get("MUSIC_B", "/tmp/remix/music/zero_documentation.mp3")}
SLOT = 2.972   # 4 beats of A (0.743 s)
HALF = SLOT / 2
CAST = {  # key: name, title, stamp, source, in, freeze
    "don": ("DON", "CEO", "Fully briefed.", U + "happy-compliance/uptimez_xmas_anim_v11.mp4", 0.0, 1.5),
    "sofia": ("SOFÍA", "Open to work", "Team player.", U + "i-will-replace-you/uptimez_iwry_anim_v2_1080.mp4", 2.97, 4.2),
    "pam": ("PAM", "Office Manager", "Very discreet.", U + "secret-santa/uptimez_ss_anim_v5.mp4", 24.4, 25.9),
    "robot": ("HR", "Robot", "Tact: enabled.", U + "happy-compliance/uptimez_xmas_anim_v11.mp4", 14.3, 15.8),
    "client": ("CLIENT", "", "Easily amused.", CACHE + "/uptimez_ep11_one_star_v31_1080.mp4", 29.4, 30.9),
    "mom": ("MOM", "Assistant to Don", "Boundaries: none.", U + "office-noir/uptimez_on_anim_v9.mp4", 36.8, 38.15),
}
VAR = {
    "A": dict(order=["don", "sofia", "pam", "robot", "client", "mom"], open=5.944, song0=6.0,
              lines=[0.9, 1.9, 2.9], pan=[(0, 0), (0.6, 0), (2.9, 640), (4.0, 880), (5.6, 2333), (5.944, 2333)]),
    # B's cards follow the sung lines (song times): Don 14.9, robot 17.85, Sofía 20.55,
    # "Pam, the client wants..." 23.3, "nobody knows what she's..." 25.35, then Mom to the phrase end.
    "B": dict(order=["don", "robot", "sofia", "client", "pam", "mom"], open=8.71, song0=6.19,
              sung=[14.9, 17.85, 20.55, 23.3, 25.35, 27.2, 29.95],
              lines=[2.2, 3.4, 4.6], pan=[(0, 0), (0.6, 0), (4.5, 640), (5.8, 880), (8.3, 2333), (8.71, 2333)]),
}
# B only: where the photo zooms when the stamp lands (centre in the photo, zoom). The zoom is
# as strong as the clip's own bubble allows: a bubble stays whole or leaves the photo whole.
ZOOM = {"don": (0.52, 0.50, 1.15), "robot": (0.50, 0.42, 1.3), "sofia": (0.50, 0.42, 1.5),
        "client": (0.39, 0.62, 1.38), "pam": (0.50, 0.80, 1.45), "mom": (0.50, 0.40, 1.1)}
POSTER = (1244 / 1920, 1.6)   # the 0 FOUND poster: x centre as a share of the room's height, zoom
BIG = 1.5                      # clip frames are kept this much larger than the photo window


# The remix series' sign-off, the same on every film: the last sung line of MUSIC_B
# ("uptime ninety-nine point nine", 146.35 s to the song's own stop at 150.0), the office
# with the lockup and the brand tagline, a snap to the 0 FOUND poster on a hit.
SIGN = dict(song=(146.35, 150.0), snap=148.675 - 146.35, last=149.84 - 146.35, cx0=1300 / 1920, gain=0.5)
SIGN_LEN = round((SIGN["song"][1] - SIGN["song"][0]) * FPS) / FPS


def sign_frames(W, H, tmp):
    """Yields the sign-off's RGB frames."""
    s = W / 1080
    room = Image.open(ROOM_HI if os.path.exists(ROOM_HI) else ROOM).convert("RGB")
    rk = room.height / H
    plate_im = Image.open(fr.sign_plate(f"{tmp}/sign.png", s))
    pz = POSTER[1]
    for f in range(int(round(SIGN_LEN * FPS))):
        t = f / FPS
        a, b = t - SIGN["snap"], t - SIGN["last"]
        if a < 0:
            z, w = 1 + 0.06 * t / SIGN["snap"], 0.0
        else:
            d = int(a * FPS)
            z = [1.06 + (pz - 1.06) * 0.6, pz * 1.05, pz * 1.02][d] if d < 3 else pz
            w = 1.0 if d >= 1 else 0.6
            if b >= 0:
                z = pz * (1.09 if int(b * FPS) < 2 else 1.07)
        cx = ((1 - w) * SIGN["cx0"] + w * POSTER[0]) * H
        l = min(max(cx - W / (2 * z), 0), room.width / rk - W / z)
        im = room.resize((W, H), Image.BILINEAR, box=(l * rk, 0, (l + W / z) * rk, H / z * rk)).convert("RGBA")
        yield Image.alpha_composite(im, plate_im).convert("RGB")


def sign_audio():
    a = song(MUSIC["B"], SIGN["song"][0], SIGN_LEN) * SIGN["gain"]
    k = int(0.03 * SR)
    a[:k] *= np.linspace(0, 1, k)[:, None]
    return a


def sign_moves(f0):
    f2 = lambda t: f0 + int(t * FPS)
    return [(f2(SIGN["snap"]) - 1, f2(SIGN["snap"]) + 5), (f2(SIGN["last"]) - 1, f2(SIGN["last"]) + 4)]


def sign_part(res, path):
    """The sign-off as its own part (picture + PCM), for remix.py --tail."""
    W, H = res, res * 16 // 9
    tmp = tempfile.mkdtemp(prefix="sign_")
    sf.write(f"{tmp}/a.wav", sign_audio(), SR)
    enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"{tmp}/a.wav",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                            "-c:a", "pcm_s16le", "-t", f"{SIGN_LEN}", path], stdin=subprocess.PIPE)
    for im in sign_frames(W, H, tmp):
        enc.stdin.write(im.tobytes())
    enc.stdin.close(); enc.wait()
    return path


def cam(u, half, key):
    """Photo camera for B: in from close, a slow push, then the snap on the stamp."""
    tx, ty, Z = ZOOM[key]
    if u < 0.35:
        e = 1 - (1 - u / 0.35) ** 3
        return 1.3 - 0.3 * e, tx + (0.5 - tx) * e, ty + (0.5 - ty) * e
    if u < half:
        e = (u - 0.35) / max(1e-6, half - 0.35)
        return 1 + 0.05 * e, 0.5 + (tx - 0.5) * 0.15 * e, 0.5 + (ty - 0.5) * 0.15 * e
    d = int((u - half) * FPS)
    z = [1.05 + (Z - 1.05) * 0.6, Z * 1.06, Z * 1.02][d] if d < 3 else Z * (1 + 0.012 * (u - half))
    return z, tx, ty


def crop_zoom(im, z, cx, cy, size):
    w, h = im.size
    cw, ch = w / z, h / z
    l = min(max(cx * w - cw / 2, 0), w - cw)
    t = min(max(cy * h - ch / 2, 0), h - ch)
    return im.resize(size, Image.BILINEAR, box=(l, t, l + cw, t + ch))


def chime():
    t = np.arange(int(0.45 * SR)) / SR
    a = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((2093, 9), (3136, 12), (4186, 16)))
    return np.stack([a, a], 1) * 0.10


LINE = [[("One office.", "w")], [("One team.", "w")], [("Zero ", "g"), ("results.", "w")]]


def wav(p):
    a, sr = sf.read(p)
    assert sr == SR
    return np.stack([a, a], 1) if a.ndim == 1 else a


def song(path, t0, dur):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-ss", f"{t0}", "-t", f"{dur}",
                                   "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"])
    a = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float)
    n = int(round(dur * SR))
    return np.pad(a, ((0, max(0, n - len(a))), (0, 0)))[:n]


def put(mix, a, t, g=1.0):
    i = int(round(t * SR))
    j = min(len(mix), i + len(a))
    mix[i:j] += a[:j - i] * g


def env(n, spans, lo, ramp=0.03):
    """Gain curve: 1 everywhere, lo inside the spans, with short ramps."""
    e = np.ones(n)
    for a, b in spans:
        e[int(a * SR):int(b * SR)] = lo
    k = int(ramp * SR)
    return np.convolve(np.pad(e, k, mode="edge"), np.ones(k) / k, "same")[k:-k]


def thud():
    t = np.arange(int(0.12 * SR)) / SR
    a = np.sin(2 * np.pi * (110 - 300 * t) * t) * np.exp(-t * 38)
    a += np.random.RandomState(1).randn(len(t)) * np.exp(-t * 90) * 0.35
    return np.stack([a, a], 1) * 0.55


def main():
    v, out = sys.argv[1], sys.argv[2]
    res = int(sys.argv[sys.argv.index("--res") + 1]) if "--res" in sys.argv else 540
    s = res / 1080
    W, H = res, res * 16 // 9
    cfg = VAR[v]
    tmp = tempfile.mkdtemp(prefix="staff_")
    if "sung" in cfg:
        edges = [t - cfg["song0"] for t in cfg["sung"]]
    else:
        edges = [cfg["open"] + i * SLOT for i in range(7)]
    body = round(edges[-1] * FPS) / FPS
    total = body + SIGN_LEN
    nf = int(round(body * FPS))
    fx = v == "B"
    room = Image.open(ROOM_HI if fx and os.path.exists(ROOM_HI) else ROOM).convert("RGB")
    rk = room.height / H            # room pixels per output pixel
    if not fx:
        room = room.resize((round(room.width / rk), H), Image.LANCZOS)
        rk = 1.0
    k = H / 1920
    # opening overlays
    title = Image.open(fr.title_plate(f"{tmp}/title.png", s))
    caps = [Image.open(fr.plate(f"{tmp}/cap{i}.png", sp, s)) for i, sp in enumerate(LINE)]
    kt = np.array([p[0] for p in cfg["pan"]]); kx = np.array([p[1] for p in cfg["pan"]], float)
    tt = np.arange(nf) / FPS
    px = np.interp(tt, kt, kx)
    px = np.convolve(np.pad(px, 9, mode="edge"), np.ones(19) / 19, "valid")  # ease the corners
    # badges and clips
    x0, y0, pw, ph = [round(q * s) for q in fr.PHOTO]
    cards = []
    for n, key in enumerate(cfg["order"]):
        name, ttl, st, src, tin, tfz = CAST[key]
        d = f"{tmp}/{key}"; os.makedirs(d)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{tin}", "-t", f"{tfz - tin + 0.04}", "-i", src,
                        "-vf", f"fps={FPS},scale={int(pw * (BIG if fx else 1))}:{int(ph * (BIG if fx else 1))}"
                               f":flags=lanczos", f"{d}/%03d.png"], check=True)
        fs = sorted(os.listdir(d))
        base = Image.open(fr.badge(f"{tmp}/b_{key}.png", n + 1, name, ttl, s=s))
        pops = [Image.open(fr.stamp_png(f"{tmp}/s_{key}_{i}.png", st, kk, s, al))
                for i, (kk, al) in enumerate([(1.7, 0.5), (1.35, 0.85), (1.1, 1), (0.96, 1), (1.0, 1)])]
        cards.append((key, d, fs, base, pops))
    bling = [Image.open(fr.bling_png(f"{tmp}/bl{i}.png", i / 16, s)) for i in range(17)] if fx else []
    enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                            "-crf", "16", "-pix_fmt", "yuv420p", f"{tmp}/v.mp4"], stdin=subprocess.PIPE)
    lines = cfg["lines"]
    for f in range(nf):
        t = f / FPS
        if t < cfg["open"]:
            x = min(px[f] * k, room.width / rk - W)
            z = 1.0
            if fx:   # snap to the poster on "Zero results.", hold, and back out
                a = t - lines[2]
                pz = POSTER[1]
                z = 1 + (pz - 1) * (min(1, max(0, a / 0.13)) - min(1, max(0, (a - 1.05) / 0.25)))
            wgt = (z - 1) / (POSTER[1] - 1) if fx else 0
            cx = (1 - wgt) * (x + W / 2) + wgt * POSTER[0] * H
            l = min(max(cx - W / (2 * z), 0), room.width / rk - W / z)
            im = room.resize((W, H), Image.BILINEAR, box=(l * rk, 0, (l + W / z) * rk, H / z * rk)).convert("RGBA")
            if t < lines[0]:
                im = Image.alpha_composite(im, title)
            else:
                i = max(j for j in range(3) if t >= lines[j])
                if t < lines[i] + (lines[i + 1] - lines[i] if i < 2 else 1.3):
                    im = Image.alpha_composite(im, caps[i])
        else:
            n = max(i for i in range(6) if t >= edges[i] - 1e-6)
            u = t - edges[n]
            HALF = (edges[n + 1] - edges[n]) / 2
            key, d, fs, base, pops = cards[n]
            i = min(len(fs) - 1, int(round(min(u, HALF) / HALF * (len(fs) - 1))))
            im = Image.new("RGBA", (W, H), (0, 0, 0, 255))
            ph_im = Image.open(f"{d}/{fs[i]}")
            if fx:
                ph_im = crop_zoom(ph_im.convert("RGB"), *cam(u, HALF, key), (pw, ph))
            im.paste(ph_im, (x0, y0))
            im = Image.alpha_composite(im, base)
            if u >= HALF:
                j = int((u - HALF) * FPS)
                im = Image.alpha_composite(im, pops[min(4, j)])
                if fx and j < len(bling):
                    im = Image.alpha_composite(im, bling[j])
        enc.stdin.write(im.convert("RGB").tobytes())
    for im in sign_frames(W, H, tmp):
        enc.stdin.write(im.tobytes())
    enc.stdin.close(); enc.wait()
    # sound
    n = int(round(total * SR))
    mus = song(MUSIC[v], cfg["song0"], total) * 0.5
    mus[int(body * SR):] = 0
    mix = np.zeros((n, 2))
    starts = edges[:6]
    HALF = SLOT / 2
    vo_spans = [(t, t + 1.1) for t in lines]
    if v == "A":
        gate = [(t + HALF - 0.02, t + SLOT - 0.02) for t in starts[:-1]]
        gate.append((starts[-1] + HALF - 0.02, body))   # silent into the sign-off
        mus *= env(n, gate, 0.0)[:, None]
        mus *= env(n, vo_spans + [(t, t + 1.4) for t in starts], 0.25, 0.06)[:, None]
        for t, key in zip(starts, cfg["order"]):
            put(mix, wav(f"{VO}/n_{key}.wav"), t + 0.06)
            put(mix, wav(f"{VO}/p_{key}.wav"), t + HALF + 0.14)
    for t, kname in zip(lines, ["o1", "o2", "o3"]):
        put(mix, wav(f"{VO}/{kname}.wav"), t)
    for i, t in enumerate(starts):
        put(mix, thud(), t + (edges[i + 1] - t) / 2, 1.0 if v == "A" else 0.6)
        if fx:
            put(mix, chime(), t + (edges[i + 1] - t) / 2)
    mix += mus
    put(mix, sign_audio(), body)
    sf.write(f"{tmp}/a.wav", mix / max(1.0, np.abs(mix).max() / 0.9), SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{tmp}/v.mp4", "-i", f"{tmp}/a.wav",
                    "-map", "0:v", "-map", "1:a", "-af", f"loudnorm=I={-12.6 if v == 'A' else -13.3}:TP=-2.5,alimiter=limit=0.7:attack=2:release=40:level=false,aresample=48000",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{total}", out], check=True)
    moves = []
    if fx:   # the declared snaps: the poster in and out, each card's way in and its stamp
        f2 = lambda t: int(t * FPS)
        moves = [(f2(lines[2]) - 1, f2(lines[2]) + 6), (f2(lines[2] + 1.05) - 1, f2(lines[2] + 1.3) + 2)]
        for i in range(6):
            mid = (edges[i] + edges[i + 1]) / 2
            moves += [(f2(edges[i]) - 1, f2(edges[i] + 0.35) + 1), (f2(mid) - 1, f2(mid) + 5)]
    moves += sign_moves(nf)
    remix.check(out, tmp, None, max_gap=0.6, moves=moves)  # the stop-time rests after each stamp are meant


if __name__ == "__main__":
    main()
