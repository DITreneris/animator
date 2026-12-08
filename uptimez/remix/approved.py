"""APPROVED.: the robot asks, someone approves. Six "Human approval required." -> "Approved."
pairs from the public episodes, each shorter than the last; a red APPROVED stamp flashes on every
answer and goes (pop, 1/3 s hold, quick fade); the last one stays to the cut. Then the series sign-off.

  python3 approved.py out.mp4 [--res 540|1080]
Cuts only. Times are seconds in the masters; 'word' is where "Approved." ends (Whisper, 8 Dec).
"""
import os, subprocess, sys, tempfile
import cairo
import numpy as np
import soundfile as sf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import staff_frame as fr  # noqa: E402
import staff_v2 as sv  # noqa: E402
import remix  # noqa: E402

FPS, SR = sv.FPS, sv.SR
U, F = sv.U, sv.CACHE + "/"
# id, title, source, in, out, word end (stamp lands), stamp (cx, cy, rot, scale) at 1080
PAIRS = [
    ("ep10", "First Search", F + "uptimez_ep10_first_search_v38_1080.mp4", 21.0, 24.13, 23.85, (450, 1560, -0.13, 2.0)),
    ("ep11a", "One Star", F + "uptimez_ep11_one_star_v31_1080.mp4", 6.9, 9.6, 9.3, (720, 1740, 0.10, 2.0)),
    ("ep11b", "One Star", F + "uptimez_ep11_one_star_v31_1080.mp4", 19.3, 21.3, 20.9, (720, 1360, -0.08, 2.0)),
    ("ep4", "Mandatory Fun", U + "mandatory-fun/uptimez_mf_anim_v4.mp4", 24.9, 26.4, 26.0, (440, 600, 0.12, 1.9)),
    ("N3a", "Office Noir 3", U + "office-noir-3/office_noir_3_release_v6_540.mp4", 51.75, 53.25, 52.9, (700, 1150, -0.18, 1.9)),
    ("N3b", "Office Noir 3", U + "office-noir-3/office_noir_3_release_v6_540.mp4", 74.45, 77.8, 77.2, (540, 1020, -0.10, 2.9)),
]
# the punch-in on the answer: master second it starts, speaker's centre (share of the frame)
PUNCH = {"ep10": (23.12, 0.78, 0.40), "ep11a": (8.28, 0.62, 0.38), "ep11b": (20.08, 0.62, 0.40),
         "ep4": (25.5, 0.50, 0.55), "N3a": (51.76, 0.50, 0.50), "N3b": (76.2, 0.50, 0.50)}
ZOOM = 1.15
SHAKE = [(8, -6), (-6, 5), (4, -3)]           # px at 1080, on the stamp's first frames
GRAIN = 7                                      # ffmpeg noise strength: just visible at phone size
HOLD = 10                                      # frames a stamp stays before it fades
TEMPO = [1.0, 1.08, 1.16, 1.25, 1.33, 1.42]   # the riff bed speeds up pair by pair
RIFF = (6.1, 8.2)                              # MUSIC_B's opening riff, song seconds


def stamp_png(path, cx, cy, rot, sc, k, alpha, s):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(1080 * s), int(1920 * s))
    surf.set_device_scale(s, s)
    c = cairo.Context(surf)
    c.translate(cx, cy); c.scale(sc, sc); c.translate(-cx, -cy)
    fr.stamp(c, "APPROVED", cx, cy, maxw=520, rot=rot, alpha=alpha, k=k)
    surf.write_to_png(path)
    return Image.open(path)


def riff(dur, tempo):
    a = sv.song(sv.MUSIC["B"], RIFF[0], RIFF[1] - RIFF[0])
    p = tempfile.mktemp(suffix=".wav"); q = p + ".t.wav"
    sf.write(p, a, SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-stream_loop", "-1", "-i", p, "-t", f"{dur * tempo + 0.1}",
                    "-af", f"atempo={tempo}", q], check=True)
    b, _ = sf.read(q)
    n = int(round(dur * SR))
    return np.pad(b, ((0, max(0, n - len(b))), (0, 0)))[:n]


def main():
    out = sys.argv[1]
    res = int(sys.argv[sys.argv.index("--res") + 1]) if "--res" in sys.argv else 540
    s = res / 1080
    W, H = res, res * 16 // 9
    tmp = tempfile.mkdtemp(prefix="appr_")
    pops = [(2.0, 0.4), (1.5, 0.8), (1.15, 1), (0.95, 1), (1.0, 1)]
    landed = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                            "-crf", "16", "-pix_fmt", "yuv420p", f"{tmp}/v.mp4"], stdin=subprocess.PIPE)
    audio, t0, bounds, stamps = [], 0.0, [], []
    for i, (pid, title, src, a, b, word, st) in enumerate(PAIRS):
        d = f"{tmp}/{pid}"; os.makedirs(d)
        n = int(round((b - a) * FPS))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{a}", "-t", f"{b - a + 0.05}", "-i", src,
                        "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos", "-frames:v", str(n), f"{d}/%03d.png"], check=True)
        fs = sorted(os.listdir(d))
        anim = [stamp_png(f"{tmp}/s{i}_{j}.png", *st, k, al, s) for j, (k, al) in enumerate(pops)]
        fade = [stamp_png(f"{tmp}/f{i}_{j}.png", *st, 1.0 + 0.04 * (j + 1), al, s) for j, al in enumerate((0.6, 0.3))]
        fw = int(round((word - a) * FPS))
        bounds.append(int(round(t0 * FPS))); stamps.append(t0 + (word - a))
        pt, pcx, pcy = PUNCH[pid]
        fz = int(round((pt - a) * FPS))
        last = i == len(PAIRS) - 1
        for f in range(n):
            im = Image.open(f"{d}/{fs[min(f, len(fs) - 1)]}").convert("RGB")
            if f >= fz:   # snap in over 3 frames, then hold
                z = 1 + (ZOOM - 1) * min(1.0, (f - fz + 1) / 3)
                im = sv.crop_zoom(im, z, pcx, pcy, (W, H))
            j = f - fw
            if 0 <= j < len(SHAKE):
                dx, dy = [v * s * (2 if last else 1) for v in SHAKE[j]]
                im = im.transform((W, H), Image.AFFINE, (1, 0, -dx, 0, 1, -dy), resample=Image.BILINEAR)
            if last and j >= 0:   # the final answer: the colour drains, the red stamp stays
                g = min(1.0, (j + 1) / 6)
                im = Image.blend(im, im.convert("L").convert("RGB"), g)
            im = im.convert("RGBA")
            # the stamp flashes on the answer and goes: pop, a short hold, a quick fade
            if 0 <= j and (last or j < HOLD + len(fade)):
                im = Image.alpha_composite(im, anim[min(4, j)] if (last or j < HOLD) else fade[j - HOLD])
            enc.stdin.write(im.convert("RGB").tobytes())
        raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-ss", f"{a}", "-t", f"{n / FPS}", "-i", src,
                                       "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"])
        x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float)
        x = np.pad(x, ((0, max(0, int(round(n / FPS * SR)) - len(x))), (0, 0)))[:int(round(n / FPS * SR))]
        k = int(0.012 * SR); x[:k] *= np.linspace(0, 1, k)[:, None]; x[-k:] *= np.linspace(1, 0, k)[:, None]
        x += riff(n / FPS, TEMPO[i]) * 0.16
        audio.append(x); t0 += n / FPS
    for im in sv.sign_frames(W, H, tmp):
        enc.stdin.write(im.tobytes())
    enc.stdin.close(); enc.wait()
    body = t0
    mix = np.concatenate(audio + [sv.sign_audio()])
    for i, t in enumerate(stamps):
        sv.put(mix, sv.thud(), t, 1.4 if i == len(stamps) - 1 else 1.0)
    sf.write(f"{tmp}/a.wav", mix / max(1.0, np.abs(mix).max() / 0.9), SR)
    total = body + sv.SIGN_LEN
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{tmp}/v.mp4", "-i", f"{tmp}/a.wav",
                    "-map", "0:v", "-map", "1:a",
                    "-vf", f"noise=alls={GRAIN}:allf=t",   # a light, moving film grain over the whole film
                    "-af",
                    "loudnorm=I=-13.3:TP=-2.5,alimiter=limit=0.7:attack=2:release=40:level=false,aresample=48000",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{total}", out], check=True)
    nf = int(round(body * FPS))
    moves = sv.sign_moves(nf)
    t = 0.0
    for pid, title, src, a, b, word, st in PAIRS:   # the punch-ins and the shakes are declared moves
        f0 = int(round(t * FPS))
        moves += [(f0 + int(round((PUNCH[pid][0] - a) * FPS)) - 1, f0 + int(round((PUNCH[pid][0] - a) * FPS)) + 4),
                  (f0 + int(round((word - a) * FPS)) - 1, f0 + int(round((word - a) * FPS)) + len(SHAKE) + 2)]
        t += int(round((b - a) * FPS)) / FPS
    remix.check(out, tmp, bounds + [0], moves=moves)


if __name__ == "__main__":
    main()
