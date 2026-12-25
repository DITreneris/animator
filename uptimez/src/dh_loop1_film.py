"""DADDY'S HOME loop 1 in the office: every drawing of the cut, in order (plan steps 5-6). The film's own timing (dh_two_loops_film
LOOP1 and its trims); the booth and the other inserts are the film's, with Father's bubble and his painted hands.
  python3 dh_loop1_film.py OUT PART PARTS [HI]    -> OUT/<n>.png and OUT/list_<part>.json (n, scene, shot, faults)
  python3 dh_loop1_film.py join OUT WAVS FILM     WAVS: dh_two_loops_film's scene sound (s1, s4, s5, s6, s8 .wav)"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import dh_loop1 as L
import dh_two_loops_film as F2
import cairo
import kit
import dh_anim_v8 as E
from kit import Ctx

MODS = {1: L.A1, 4: L.A4, 5: L.A5, 6: L.A6, 8: L.A8}
SKIP = {(6, "8.2'''"): 0}


def cut():
    """[(scene, shot, drawing in the scene, drawing in the shot)] for the 12-a-second drawings the 30 fps cut uses, and the frame list"""
    out, frames = [], []
    for seg in F2.LOOP1:
        if len(seg) == 2:
            base = len(out); out += [("sit", "SIT", i, i) for i in range(seg[1])]
            frames += [base + min(seg[1] - 1, int(j * 12 / 30.0 + 1e-6)) for j in range(int(round(seg[1] * 30 / 12.0)))]; continue
        n, a, b = seg; T0 = MODS[n].T0 if hasattr(MODS[n], "T0") else MODS[n].sc.T0; total = L.M._setup(n)[1] if TOTAL.get(n) is None else TOTAL[n]; TOTAL[n] = total
        sids = [max((v, k) for k, v in T0.items() if v <= i / 12.0 + 1e-6)[1] for i in range(int(round(total * 12)))]
        i0, i1 = sids.index(a), len(sids) - sids[::-1].index(b); base = len(out) - i0; out += [(n, sids[i], i, i - sids.index(sids[i])) for i in range(i0, i1)]
        frames += [base + int(j * 12 / 30.0 + 1e-6) for j in range(-(-i0 * 30 // 12), -(-i1 * 30 // 12)) if not any(p <= j < q for p, q in F2.CUTS.get(n, ()))]
    return out, frames


TOTAL = {}


def case_shot(i, hi):
    """7.1b: the film's case on the office's own desk"""
    t = i / 12.0 - L.A5.sc.T0["7.1b"]; s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540 * hi, 960 * hi); c = cairo.Context(s); c.scale(hi, hi); k = Ctx(c, 0)
    L.O.CAMS["case"] = ((782, 260, 3.5), "7.1b"); m = L.O.MACHINE; L.O.MACHINE = (2000,) + tuple(m[1:])
    try:
        L.O.room(k, "case", throne=False)
    finally:
        L.O.MACHINE = m; L.O.CAMS.pop("case")
    c.identity_matrix(); c.scale(hi, hi); lid = 0.0 if t < 0.5 else L.V1.ease((t - 0.5) / 0.7)
    L.dc.case_open(k, 270, 690, 3.6, lid=max(0.04, lid), brush_in=lid > 0.25)
    for at_, x_ in ((0.10, 130), (0.30, 410)):              # the latches, as the film's
        if at_ <= t < at_ + 0.17:
            c.set_source_rgb(*kit.INK); c.set_line_width(5); c.set_line_cap(1)
            for a_ in (-2.4, -1.57, -0.74):
                c.move_to(x_ + math.cos(a_) * 26, 550 + math.sin(a_) * 26); c.line_to(x_ + math.cos(a_) * 48, 550 + math.sin(a_) * 48); c.stroke()
    return s


def insert(n, sid, i, hi):
    if sid == "7.1b":
        return case_shot(i, hi)
    """a shot out of the room: the film's own drawing"""
    E.NOBUB[0] = True; L.GH.SHOT[0] = sid; L.MF.FACE[0] = L.MF.SHOTS.get(sid); L.MH.use(sid); tt = i / 12.0
    r = getattr(MODS[n], "frame8", getattr(MODS[n], "frame", None))(tt, i, hi); s = r[0] if isinstance(r, tuple) else r
    if n == 1:
        c = cairo.Context(s); c.scale(hi, hi); L.SAY.father(Ctx(c, 0), sid, tt)
    return s


def sound(wavs, frames_n, out):
    """the scenes' own sound cut as their picture; new: the call rings on over the seam, a room under everything, the feet up"""
    import numpy as np
    import soundfile as sf
    import cs_sfx as fx
    SR, au, at = 48000, [], {}
    for seg in F2.LOOP1:
        at[seg[1] if len(seg) == 3 else seg[0]] = sum(map(len, au))
        if len(seg) == 2:
            au.append(np.zeros(int(round(seg[1] * 30 / 12.0)) * SR // 30)); continue
        n, a, b = seg; T0 = MODS[n].T0 if hasattr(MODS[n], "T0") else MODS[n].sc.T0
        sids = [max((v, k) for k, v in T0.items() if v <= i / 12.0 + 1e-6)[1] for i in range(int(round(TOTAL[n] * 12)))]
        i0, i1 = sids.index(a), len(sids) - sids[::-1].index(b); wav, _ = sf.read("%s/s%d.wav" % (wavs, n)); wav = np.pad(wav, (0, SR)); run = []
        j0, j1 = -(-i0 * 30 // 12), -(-i1 * 30 // 12)
        for j in range(j0, j1 + 1):
            if j < j1 and not any(p <= j < q for p, q in F2.CUTS.get(n, ())):
                run.append(j)
            elif run:
                x = wav[run[0] * SR // 30:(run[-1] + 1) * SR // 30].copy(); e = np.linspace(0, 1, 240); x[:240] *= e; x[-240:] *= e[::-1]; au.append(x); run = []
    x = np.concatenate(au); N = len(x); assert N == frames_n * SR // 30, (N, frames_n * SR // 30)

    def put(a, t0, g):                                      # wraps: what runs past the end goes on at the start
        i = (int(t0) + np.arange(len(a))) % N; np.add.at(x, i, a * g)
    put(fx.step(), at["sit"] + 0.08 * SR, 0.45); put(fx.tap(150.0), at["sit"] + 0.30 * SR, 0.35)      # his feet, up on the files
    x[at["11.7"]:] = 0
    r = fx.ring(0.78); put(r, at["11.7"] + 0.02 * SR, 0.35)  # the phone, as in frame 0, up to the seam and over it
    f = np.fft.rfftfreq(N, 1.0 / SR); a = np.where((f > 45) & (f < 1400), 1 / np.sqrt(np.maximum(f, 45)), 0)
    y = np.fft.irfft(a * np.exp(2j * np.pi * np.random.default_rng(12).random(len(f))), N); y /= np.sqrt(np.mean(y ** 2))
    x = x + y * np.sqrt(np.mean(x ** 2)) * 10 ** (-25 / 20.0); sf.write(out, x, SR); return x


def join(out, wavs, film):
    import subprocess
    import soundfile as sf
    q = json.load(open(out + "/cut.json")); fr = q["frames"]; cut(); w = out + "/loop1.wav"; sound(wavs, len(fr), w)
    open(out + "/list.txt", "w").write("".join("file '%s/%04d.png'\nduration %.6f\n" % (os.path.abspath(out), k, 1 / 30.0) for k in fr))
    r = subprocess.run(["ffmpeg", "-i", w, "-af", "loudnorm=I=-15:TP=-2.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):]); gain = -15.0 - float(m["input_i"]); peak = float(m["input_tp"]) + gain; print("loudness in", m["input_i"], "peak after gain", round(peak, 1))
    # one gain and a limiter: a loudness rider would pump at the seam
    af = "volume=%.2fdB,aresample=192000,alimiter=limit=0.70:attack=1:release=30:level=false,aresample=48000" % (gain + 0.8)
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-r", "30", "-f", "concat", "-safe", "0", "-i", out + "/list.txt", "-i", w,
                           "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-af", af, "-r", "30", "-frames:v", str(len(fr)), "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", film])
    print(film, len(fr) / 30.0, "s")


if __name__ == "__main__":
    if sys.argv[1] == "join":
        join(*sys.argv[2:5]); raise SystemExit
    out, part, parts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); hi = int(sys.argv[4]) if len(sys.argv) > 4 else 1; os.makedirs(out, exist_ok=True)
    D, frames = cut(); log = []
    if part == 0:
        json.dump(dict(drawings=D, frames=frames), open(out + "/cut.json", "w"))
    cuts = [0] + [k for k in range(1, len(D)) if D[k][:2] != D[k - 1][:2]] + [len(D)]; shots = list(zip(cuts, cuts[1:]))
    for j, (a, b) in enumerate(shots):                      # whole shots, in order: a line's box and a hand's gesture carry over inside one
        if j % parts != part:
            continue
        for k in range(a, b):
            n, sid, i, q = D[k]; m = len(L.SAY.CHECKS)
            s = L.frame(sid, q, hi)[0] if sid in L.SETUP else insert(n, sid, i, hi)
            s.write_to_png("%s/%04d.png" % (out, k)); log.append((k, n, sid, [c[3] for c in L.SAY.CHECKS[m:]]))
        print(part, D[a][:2], b - a, [c for c in log[-(b - a):] if c[3] and c[3][0]][:2], flush=True)
    json.dump(log, open("%s/list_%d.json" % (out, part), "w"))
