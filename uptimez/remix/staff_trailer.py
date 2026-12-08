"""Meet the staff, the trailer cut (variant T): MUSIC_B narrates, quick tilted shots cut on
the beat, each character's badge as the name card, the series sign-off at the end.

  python3 staff_trailer.py out.mp4 [--res 540|1080]
Cuts only. Shots come from the public masters; times are (episode, seconds).
"""
import os, subprocess, sys, tempfile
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
EP = {"1": U + "sofia-day-one/uptimez_day1_loop_v3_1080.mp4", "2": U + "i-will-replace-you/uptimez_iwry_anim_v2_1080.mp4",
      "3": U + "raises-for-everyone/uptimez_tg_anim_v4.mp4", "4": U + "mandatory-fun/uptimez_mf_anim_v4.mp4",
      "5": U + "secret-santa/uptimez_ss_anim_v5.mp4", "6": U + "happy-compliance/uptimez_xmas_anim_v11.mp4",
      "7": U + "office-noir/uptimez_on_anim_v9.mp4", "8": U + "the-best-candidate/uptimez_bc_anim_v4.mp4",
      "9": F + "uptimez_ob_anim_v22_1080.mp4", "10": F + "uptimez_ep10_first_search_v38_1080.mp4",
      "11": F + "uptimez_ep11_one_star_v31_1080.mp4", "N3": U + "office-noir-3/office_noir_3_release_v6_540.mp4"}
B = 0.3715                      # one beat of MUSIC_B
SONG0 = 6.19                    # song time of frame 0
BAND = 12.12 - SONG0            # the band comes in
SUNG = [t - SONG0 for t in (14.9, 17.85, 20.55, 23.3, 25.35, 27.2, 29.95)]
LINES = [2.2, 3.4, 4.6]
FLASH = [("4", 5.6), ("4", 2.0), ("2", 23.5), ("11", 40.2), ("5", 21.85), ("8", 76.55)]      # D5 R5 S6 C4 P6 M3
TITLE = [("9", 49.35, 2), ("6", 30.2, 1), ("3", 1.6, 2), ("N3", 21.0, 1), ("10", 54.6, 1.5)]  # T1 T2 T4 T5 T6, beats
SHOTS = {"don": [("11", 0.25, 2), ("2", 14.42, 2)], "robot": [("4", 18.4, 2), ("3", 10.0, 1.5)],
         "sofia": [("9", 17.0, 2), ("10", 27.68, 1.5)], "client": [("9", 9.1, 2)],
         "pam": [("10", 41.6, 1.5)], "mom": [("10", 35.88, 2), ("10", 33.48, 1.5)]}
ORDER = ["don", "robot", "sofia", "client", "pam", "mom"]
PLAY = 0.5                      # the badge's clip runs this long before the freeze and the stamp
TILT = 5.5


def grab(src, t, dur, size, d):
    os.makedirs(d)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t}", "-t", f"{dur + 0.04}", "-i", src,
                    "-vf", f"fps={FPS},scale={size[0]}:{size[1]}:flags=lanczos", f"{d}/%03d.png"], check=True)
    return [f"{d}/{x}" for x in sorted(os.listdir(d))]


def dutch(im, ang, push, W, H):
    r = im.rotate(ang, resample=Image.BICUBIC)
    k = 1.17 * push
    bw, bh = im.width / k, im.height / k
    l, t = (im.width - bw) / 2, (im.height - bh) / 2
    return r.resize((W, H), Image.BILINEAR, box=(l, t, l + bw, t + bh))


def noise(n, seed):
    return np.random.RandomState(seed).randn(n)


def riser(dur):
    t = np.arange(int(dur * SR)) / SR
    x = t / dur
    a = np.sin(2 * np.pi * np.cumsum(180 + 1500 * x ** 2) / SR) * 0.5 + np.diff(noise(len(t) + 1, 3)) * 0.6
    a *= x ** 2.2
    a[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
    return np.stack([a, a], 1) * 0.22


def boom():
    t = np.arange(int(1.0 * SR)) / SR
    a = np.sin(2 * np.pi * (52 + 40 * np.exp(-t * 18)) * t) * np.exp(-t * 4.5) + noise(len(t), 5) * np.exp(-t * 30) * 0.5
    return np.stack([a, a], 1) * 0.8


def whoosh():
    n = int(0.24 * SR)
    t = np.arange(n) / n
    a = np.convolve(noise(n, 7), np.ones(24) / 24, "same") * np.sin(np.pi * t) ** 2
    return np.stack([a, a], 1) * 1.6


def main():
    out = sys.argv[1]
    res = int(sys.argv[sys.argv.index("--res") + 1]) if "--res" in sys.argv else 540
    s = res / 1080
    W, H = res, res * 16 // 9
    big = (int(W * 1.25), int(H * 1.25))
    tmp = tempfile.mkdtemp(prefix="trl_")
    # --- the timeline: (start, end, kind, data), in seconds
    seg, moves = [], []
    fl = BAND and (2.01 / len(FLASH))
    for i, (e, t) in enumerate(FLASH):
        seg.append((i * fl, (i + 1) * fl, "shot", (grab(EP[e], t, fl, big, f"{tmp}/f{i}"), TILT * (-1) ** i)))
    seg.append((len(FLASH) * fl, BAND, "room", None))
    t0 = BAND
    for i, (e, t, beats) in enumerate(TITLE):
        d = beats * B
        t1 = min(SUNG[0], t0 + d) if i < len(TITLE) - 1 else SUNG[0]
        seg.append((t0, t1, "title", (grab(EP[e], t, t1 - t0, big, f"{tmp}/t{i}"), TILT * (-1) ** i)))
        t0 = t1
    x0, y0, pw, ph = [round(q * s) for q in fr.PHOTO]
    stamps, badges = [], []
    for n, key in enumerate(ORDER):
        name, ttl, st, src, tin, tfz = sv.CAST[key]
        t0 = SUNG[n]
        for j, (e, t, beats) in enumerate(SHOTS[key]):
            d = beats * B
            seg.append((t0, t0 + d, "shot", (grab(EP[e], t, d, big, f"{tmp}/{key}{j}"), TILT * (-1) ** (n + j))))
            t0 += d
        clip = grab(src, tfz - PLAY, PLAY, (int(pw * sv.BIG), int(ph * sv.BIG)), f"{tmp}/c_{key}")
        base = Image.open(fr.badge(f"{tmp}/b_{key}.png", n + 1, name, ttl, s=s))
        pops = [Image.open(fr.stamp_png(f"{tmp}/s_{key}_{i}.png", st, kk, s, al))
                for i, (kk, al) in enumerate([(1.7, 0.5), (1.35, 0.85), (1.1, 1), (0.96, 1), (1.0, 1)])]
        seg.append((t0, SUNG[n + 1], "badge", (key, clip, base, pops)))
        badges.append(t0); stamps.append(t0 + PLAY)
        f2 = lambda t: int(t * FPS)
        moves += [(f2(t0) - 1, f2(t0 + 0.35) + 1), (f2(t0 + PLAY) - 1, f2(t0 + PLAY) + 5)]
    body = round(SUNG[-1] * FPS) / FPS
    nf = int(round(body * FPS))
    moves += [(int(LINES[2] * FPS) - 1, int(LINES[2] * FPS) + 6), (int((LINES[2] + 1.05) * FPS) - 1, int((LINES[2] + 1.3) * FPS) + 2)]
    moves += [(int(BAND * FPS) - 1, int(BAND * FPS) + 5)]
    # One Star's own two-frame beat (the robot's phone bounce) sits inside Don's first shot: frozen, not ours
    moves += [(int(SUNG[0] * FPS) + 8, int(SUNG[0] * FPS) + 14)]
    # --- room, plates
    room = Image.open(sv.ROOM_HI).convert("RGB"); rk = room.height / H
    caps = [Image.open(fr.plate(f"{tmp}/cap{i}.png", sp, s)) for i, sp in enumerate(sv.LINE)]
    slam = [Image.open(fr.big_title(f"{tmp}/bt{i}.png", s, kk)) for i, kk in enumerate([1.7, 1.3, 1.08, 1.0])]
    bling = [Image.open(fr.bling_png(f"{tmp}/bl{i}.png", i / 16, s)) for i in range(17)]
    rt0, rt1 = len(FLASH) * fl, BAND
    enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                            "-crf", "16", "-pix_fmt", "yuv420p", f"{tmp}/v.mp4"], stdin=subprocess.PIPE)
    for f in range(nf):
        t = f / FPS
        a, b, kind, data = next(x for x in seg if x[0] - 1e-6 <= t < x[1] - 1e-6) if t < seg[-1][1] - 1e-6 else seg[-1]
        u = t - a
        if kind in ("shot", "title"):
            fs, ang = data
            im = dutch(Image.open(fs[min(len(fs) - 1, int(round(u * FPS)))]).convert("RGB"), ang, 1 + 0.06 * u / (b - a), W, H)
            if kind == "title":
                im = Image.alpha_composite(im.convert("RGBA"), slam[min(3, int((t - BAND) * FPS))])
        elif kind == "room":
            x = np.interp(t, [rt0, 4.5, 5.6, rt1], [300, 640, 880, 1050]) * (H / 1920)
            pz = sv.POSTER[1]; q = t - LINES[2]
            z = 1 + (pz - 1) * (min(1, max(0, q / 0.13)) - min(1, max(0, (q - 1.05) / 0.25)))
            w = (z - 1) / (pz - 1)
            cx = (1 - w) * (x + W / 2) + w * sv.POSTER[0] * H
            l = min(max(cx - W / (2 * z), 0), room.width / rk - W / z)
            im = room.resize((W, H), Image.BILINEAR, box=(l * rk, 0, (l + W / z) * rk, H / z * rk)).convert("RGBA")
            i = max([j for j in range(3) if t >= LINES[j]], default=-1)
            if i >= 0 and t < LINES[i] + (LINES[i + 1] - LINES[i] if i < 2 else 1.3):
                im = Image.alpha_composite(im, caps[i])
        else:
            key, clip, base, pops = data
            i = min(len(clip) - 1, int(round(min(u, PLAY) * FPS)))
            im = Image.new("RGBA", (W, H), (0, 0, 0, 255))
            im.paste(sv.crop_zoom(Image.open(clip[i]).convert("RGB"), *sv.cam(u, PLAY, key), (pw, ph)), (x0, y0))
            im = Image.alpha_composite(im, base)
            if u >= PLAY:
                j = int((u - PLAY) * FPS)
                im = Image.alpha_composite(im, pops[min(4, j)])
                if j < len(bling):
                    im = Image.alpha_composite(im, bling[j])
        enc.stdin.write(im.convert("RGB").tobytes())
    for im in sv.sign_frames(W, H, tmp):
        enc.stdin.write(im.tobytes())
    enc.stdin.close(); enc.wait()
    # --- sound
    total = body + sv.SIGN_LEN
    n = int(round(total * SR))
    mix = sv.song(sv.MUSIC["B"], SONG0, total) * 0.5
    mix[int(body * SR):] = 0
    for t, k in zip(LINES, ["o1", "o2", "o3"]):
        sv.put(mix, sv.wav(f"{sv.VO}/{k}.wav"), t)
    sv.put(mix, riser(rt1 - rt0 - 0.05), rt0)
    sv.put(mix, boom(), BAND)
    for t in badges:
        sv.put(mix, whoosh(), t - 0.14)
    for t in stamps:
        sv.put(mix, sv.thud(), t, 0.7)
        sv.put(mix, sv.chime(), t)
    sv.put(mix, sv.sign_audio(), body)
    sf.write(f"{tmp}/a.wav", mix / max(1.0, np.abs(mix).max() / 0.9), SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{tmp}/v.mp4", "-i", f"{tmp}/a.wav",
                    "-map", "0:v", "-map", "1:a", "-af",
                    "loudnorm=I=-12.4:TP=-2.5,alimiter=limit=0.7:attack=2:release=40:level=false,aresample=48000",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{total}", out], check=True)
    moves += sv.sign_moves(nf)
    remix.check(out, tmp, None, max_gap=0.6, moves=moves)


if __name__ == "__main__":
    main()
