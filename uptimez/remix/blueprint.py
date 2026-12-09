"""THE BLUEPRINT: a music clip to "Corporate Paradise" (bridge, last chorus, spoken report;
song 113.5-180.0 s). The Client's plan through the season: handed over, shredded, searched for,
dreamt of, taped back by Pam, credited to AI, burnt in Father's garage. The last hit cuts to frame 0.

  python3 blueprint.py out.mp4 [--res 540|1080]
Cuts only, on the song's beats; no clip sound. Episodes 12-14 appear only from shot 21 on.
Each shot is one continuous piece of its master; if the master cuts before the slot ends, the
last frame holds.
"""
import os, subprocess, sys, tempfile
import numpy as np
import soundfile as sf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import staff_v2 as sv  # noqa: E402
import staff_trailer as tr  # noqa: E402
import remix  # noqa: E402
import paradise as pa  # noqa: E402

FPS, SR = sv.FPS, sv.SR
SONG = os.environ.get("BLUEPRINT_SONG", "/tmp/cp2/song.mp3")   # Corporate_Paradise.mp3
EP = dict(tr.EP)
EP["N2"] = sv.CACHE + "/on2_film_v44_1080.mp4"
EP["12"] = sv.CACHE + "/uptimez_ep12_daddys_home_v11_1080.mp4"
EP["13"] = sv.CACHE + "/uptimez_ep13_the_offer_v63_1080.mp4"
EP["14"] = sv.CACHE + "/uptimez_ep14_pick_a_side_v8_1080.mp4"
PARTS = {"1": (113.52, 151.88), "2": (150.88, 180.0)}   # THE BLUEPRINT, UPTIME 99.9 (cut where the chorus ends)
DOWN = {"06": 220, "26": 320}   # px at 1080: lower the picture so the master's sign or bubble clears the lyric bar
B = 0.3483                      # 172.3 bpm
GRAIN = 7
# id, song in, episode, master second shown at the slot's start (None: pick the frame), face centre
SHOTS = [
    ("00", 113.52, "9", 29.0, (0.50, 0.55)),   # part 1 frame 0: the shredder eats the roll (the hook, the loop)
    ("01", 114.22, "9", 26.3, (0.45, 0.45)),   # "Here, you will never lose anything again." -> the handover
    ("02", 117.05, "9", 28.0, (0.50, 0.40)),   # "We'll take care of it." Don feeds the roll into the shredder
    ("03", 119.14, "9", 29.3, (0.50, 0.55)),   # the same shredder, strips piling up (cold test: "shredded twice?")
    ("04", 120.60, "9", 50.2, (0.50, 0.40)),   # strips as confetti
    ("05", 122.11, "10", 4.2, (0.45, 0.40)),   # "Friday, the bank. I need my blueprint."
    ("06", 123.86, "10", 7.2, (0.50, 0.40)),   # GUARANTEED BY FRIDAY
    ("07", 125.74, "10", 23.47, (0.50, 0.45)),  # robot approves the interface change -> the zero made green
    ("08", 127.87, "10", 45.2, (0.40, 0.40)),  # "Where's my blueprint?"
    ("09", 129.64, "11", 4.6, (0.50, 0.40)),   # his post: they lost my blueprint
    ("10", 131.36, "11", 26.9, (0.50, 0.45)),  # AI SITE PLAN, 99% CONFIDENT
    ("11", 133.10, "10", 55.8, (0.35, 0.40)),  # "See you in court."
    ("12", 134.49, "N3", 42.9, (0.50, 0.55)),  # dream: the plan over the ring
    ("13", 136.21, "N3", 54.2, (0.50, 0.50)),  # dream: knocked down
    ("14", 137.86, "N2", 50.6, (0.50, 0.55)),  # dream: Sofia finds it whole
    ("15", 139.60, "N2", 64.0, (0.40, 0.45)),  # dream: "I only want my blueprint-"
    ("16", 141.43, "11", 36.2, (0.50, 0.50)),  # Pam's taped plan
    ("17", 142.50, "11", 40.6, (0.50, 0.40)),  # the Client raises strip 7
    ("18", 144.22, "11", 42.2, (0.50, 0.55)),  # bay 7 complete
    ("19", 145.96, "11", 44.2, (0.45, 0.40)),  # THE RESULT WAS OBTAINED BY A HUMAN
    ("20", 148.42, "11", 54.8, (0.50, 0.40)),  # "Customer success."
    ("21", 150.88, "13", 0.0, (0.45, 0.45)),   # part 2 frame 0: "Off the car." (The Offer's own opening)
    ("22", 152.97, "13", 2.1, (0.50, 0.40)),   # runs on from "Off the car." to Father in the garage (cold test: the off-screen line read as the Client's)
    ("23", 155.41, "13", 49.8, (0.50, 0.40)),  # SYSTEM OPERATIONAL: Don on the throne
    ("24", 158.55, "14", 65.8, (0.45, 0.45)),  # EMPLOYEE CONDITION CRITICAL: they all hold DAD's invitation
    ("25", 161.68, "14", 45.6, (0.50, 0.45)),  # CLIENT SATISFACTION UNKNOWN: the Client in Father's booth
    ("26", 165.54, "13", 8.6, (0.55, 0.40)),   # UPTIME: GARAGE 7 burns
    ("27", 168.67, "13", 18.2, (0.50, 0.45)),  # 99.9: Father under the burnt hole
    ("28", 172.52, "13", 32.9, (0.50, 0.45)),  # PAM, finds things -> "One month. I ask. She finds it." (who "her" is)
    ("28b", 174.40, "13", 37.95, (0.50, 0.45)), # "Done."
    ("29", 175.82, "13", 60.2, (0.50, 0.50)),  # DONNIE, declined (the band's break)
    ("30", 177.89, "13", 64.1, (0.45, 0.45)),  # palm hits the bonnet on the 178.4 hit
]
# words on screen: (first shot, last shot, lines, green words). Unheard lines (09-11) get none.
LYRICS = [("01", "01", ["FOUR EMPLOYEES"], {"FOUR"}), ("02", "02", ["ONE CORPORATION"], {"ONE"}),
          ("03", "04", ["ZERO", "DOCUMENTATION"], {"ZERO"}), ("05", "06", ["INFINITE", "EXPECTATIONS"], {"INFINITE"}),
          ("07", "08", ["WORKING DAYS,", "SLEEPLESS NIGHTS"], {"SLEEPLESS"}),
          ("12", "13", ["WELCOME TO OUR", "CORPORATE PARADISE"], {"PARADISE"}),
          ("14", "15", ["NO ESCAPE,", "NO VACATION"], {"NO"}), ("17", "18", ["RAISE YOUR COFFEE", "TO THE SKIES"], {"SKIES"}),
          ("19", "20", ["WELCOME TO OUR", "CORPORATE PARADISE"], {"PARADISE"}),
          ("23", "23", ["SYSTEM", "OPERATIONAL"], {"OPERATIONAL"}), ("24", "24", ["EMPLOYEE CONDITION:", "CRITICAL"], {"CRITICAL"}),
          ("25", "25", ["CLIENT SATISFACTION:", "UNKNOWN"], {"UNKNOWN"}), ("26", "27", ["UPTIME", "99.9"], {"99.9"})]
THR = {}
# last master second to play; the slot holds on it (part 1 ends on "Customer success." into black)
END = {"19": 46.05, "20": 55.86}
FADE = {"1": 1.0}   # part 1: the last second goes to black while the vocal dies away
# start second when the slot runs across a master cut on purpose (the master's own editing plays on)
TIN = {"00": 29.03, "01": 24.40, "02": 27.23, "07": 23.47, "03": 29.32, "08": 44.30, "09": 3.90, "10": 26.84,
       "11": 55.55, "12": 42.00, "13": 54.27, "14": 50.10, "15": 63.34, "17": 40.50, "18": 42.23,
       "19": 43.96, "20": 53.43, "21": 0.0, "22": 2.09, "23": 47.40, "25": 45.30, "26": 7.45,
       "28": 32.90, "28b": 37.95, "29": 60.20, "30": 63.37}


def lower(im, px):
    """Move the picture down by px, filling the top with its own top row (flat wall or sky)."""
    if px <= 0:
        return im
    a = np.asarray(im)
    top = np.repeat(a[:1], px, axis=0)
    return Image.fromarray(np.concatenate([top, a[:-px]], axis=0))


def build(out, res, fx, part="1"):
    global T0, T1
    T0, T1 = PARTS[part]
    W, H = res, res * 16 // 9
    tmp = tempfile.mkdtemp(prefix="bp_")
    shots = [x for x in SHOTS if T0 <= x[1] < T1]
    ids = [x[0] for x in shots]
    fe = [int(round((x[1] - T0) * FPS)) for x in shots] + [int(round((T1 - T0) * FPS))]
    caps = {}
    for a, b, lines, hi in LYRICS:
        if a not in ids:
            continue
        nw = sum(len(l.split(" ")) for l in lines)
        ims = [pa.caption(lines, hi, W, False, f"{tmp}/cap_{a}_{n}.png", n) for n in range(1, nw + 1)]
        for k in range(ids.index(a), ids.index(b) + 1):
            caps[k] = (fe[ids.index(a)], ims)
    enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                            "-crf", "16", "-pix_fmt", "yuv420p", f"{tmp}/v.mp4"], stdin=subprocess.PIPE)
    moves, report = [], []
    for k, (sid, s_in, ep, t, (cx, cy)) in enumerate(shots):
        n = fe[k + 1] - fe[k]
        dur = n / FPS
        s0, s1 = pa.segment(EP[ep], t + 0.3, THR.get(sid, 18))
        if sid in TIN:
            tin, have = TIN[sid], n
            if sid in END:
                have = max(1, min(n, int((END[sid] - tin) * FPS)))
        else:
            tin = max(s0 + 2 / FPS, t)
            have = max(1, min(n, int((s1 - 2 / FPS - tin) * FPS)))
        d = f"{tmp}/{sid}"; os.makedirs(d)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{tin:.3f}", "-i", EP[ep], "-frames:v", str(have),
                        "-vf", f"fps={FPS},scale={int(W * 1.25)}:{int(H * 1.25)}:flags=lanczos", f"{d}/%03d.png"], check=True)
        fs = sorted(os.listdir(d))
        hold = max(0, n - len(fs))
        report.append((sid, ep, tin, dur, s0, s1, hold))
        print(f"{sid} ep{ep} in {tin:.2f} slot {dur:.2f}s  master shot {s0:.2f}-{s1:.2f}  hold {hold} fr")
        snap = int(round(B * FPS)) if dur >= 2.5 * B else 0
        moves.append((fe[k] + snap - 1, fe[k] + snap + 4))
        for f in range(n):
            im = Image.open(f"{d}/{fs[min(f, len(fs) - 1)]}").convert("RGB")
            z, w = 1.0 + 0.05 * f / n, 0.25
            if f >= snap:
                z += 0.12 * min(1.0, (f - snap + 1) / 3)
                w = 1.0
            F = fe[k] + f
            z *= 1 + (pa.BOUNCE if fx else 0) * np.exp(-((F / FPS) % (2 * B)) * 12)
            im = sv.crop_zoom(im, z, 0.5 + (cx - 0.5) * w, 0.5 + (cy - 0.5) * w, (W, H))
            im = lower(im, int(DOWN.get(sid, 0) * W / 1080))
            if fx and 0 <= f - snap < 3:
                im = pa.split_rgb(im, max(1, int(pa.SPLIT * W / 1080 * (3 - (f - snap)) / 3)))
            if k in caps:
                g0, ims = caps[k]
                shown = min(len(ims), 1 + int((F - g0) / (B * FPS) + 1e-6))
                im = Image.alpha_composite(im.convert("RGBA"), ims[shown - 1]).convert("RGB")
            fd = FADE.get(part, 0)
            if fd and F > fe[-1] - fd * FPS:
                im = Image.fromarray((np.asarray(im) * max(0.0, (fe[-1] - 1 - F) / (fd * FPS))).astype(np.uint8))
            enc.stdin.write(im.tobytes())
    enc.stdin.close(); enc.wait()
    total = fe[-1] / FPS
    mus = sv.song(SONG, T0, total)
    k = int(0.02 * SR)
    mus[:k] *= np.linspace(0, 1, k)[:, None]
    kf = int(FADE.get(part, 0.02) * SR)
    mus[-kf:] *= np.linspace(1, 0, kf)[:, None] ** 1.5
    sf.write(f"{tmp}/a0.wav", mus / max(1.0, np.abs(mus).max() / 0.9), SR)
    # two-pass loudnorm: one pass left the dense song at -12.9 LUFS
    import json
    meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{tmp}/a0.wav", "-af",
                           "loudnorm=I=-15:TP=-2:LRA=11:print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    m = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{tmp}/a0.wav", "-af",
                    f"loudnorm=I=-15:TP=-2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                    f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true",
                    "-ar", str(SR), f"{tmp}/a.wav"], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{tmp}/v.mp4", "-i", f"{tmp}/a.wav",
                    "-map", "0:v", "-map", "1:a", "-vf", f"noise=alls={GRAIN if fx else 0}:allf=t", "-af",
                    "alimiter=limit=0.7:attack=2:release=40:level=false,aresample=48000",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{total}", out], check=True)
    if fx:
        remix.check(out, tmp, None, moves=[(0, 10 ** 6)])
    else:
        remix.check(out, tmp, fe[:-1] + [0], moves=moves)
    return report


def main():
    out = sys.argv[1]
    res = int(sys.argv[sys.argv.index("--res") + 1]) if "--res" in sys.argv else 540
    part = sys.argv[sys.argv.index("--part") + 1] if "--part" in sys.argv else "1"
    build(tempfile.mktemp(suffix="_plain.mp4"), 540, False, part)
    build(out, res, True, part)


if __name__ == "__main__":
    main()
