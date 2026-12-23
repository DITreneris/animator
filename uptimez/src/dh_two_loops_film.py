"""DADDY'S HOME as two seamless loops, the 540 test cut (22 Dec, Tomas: "taip"): the v8 scenes, Mom with her painted faces
and hands (dh_mom_faces, dh_mom_hands), the new shots of dh_two_loops, each scene's own sound cut with its picture.
  python3 dh_two_loops_film.py scene N OUT      drawings and sound of scene N (6 also without the filter: loop 2)
  python3 dh_two_loops_film.py new OUT          SIT, TAG, PUSH
  python3 dh_two_loops_film.py join OUT         loop1.mp4, loop2.mp4"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
FPS, DPS, SR = 30, 12, 48000
CUTS = {5: [(48, 54), (71, 78)], 7: [(36, 51)], 8: [(375, 386), (395, 405)]}          # dh_film_v11's trims
RUBS = (0, 3, -2, 3, -2, 2, 0, 0, 0, 0)                      # 8.2'': two and a half strokes, then the thumb rests: he is the CEO
# (scene, first shot, last shot) or (still, seconds); "6b" is scene 6 without the filter
LOOP1 = [(1, "0.1", "0.7b"), (4, "5.1", "6.4"), (5, "7.1a", "7.8"), (6, "8.1", "8.2'''"), ("sit", 12), (8, "11.7", "11.7")]
LOOP2 = [("tag", 4), (2, "2.1", "2.5'"), (2, "1.2", "1.3b'"), (3, "3.1", "4.3"), (6, "8.1", "8.1"), ("6b", "8.2'", "8.2'''"),
         (6, "8.3", "8.4c"), (7, "9.1", "9.5''"), (8, "9.6", "10.6d"), (8, "11.1", "11.4"), ("push", 10)]


def scene(n, out):
    import dh_two_loops as T
    import dh_mom_faces as F
    import dh_mom_hands as H
    import dh_master_v8 as M
    import dh_anim3_v8 as A3
    import dh_props as dp
    F.install(); H.install()
    if n == 6:
        pass
    for var in (("6", "6b") if n == 6 else (str(n),)):
        fr, total = M._setup(n); T._wipe_pose(); d = "%s/s%s" % (out, var); os.makedirs(d, exist_ok=True); sids = []; bad = []
        if n == 6:
            sc = T.A6.sc; real = getattr(sc.DRAW["8.2''"], "_real", sc.DRAW["8.2''"])

            def still(s, k, o, t, tt, nn):                   # the whole-frame shake off: the thumb rubs instead
                return real(s, k, o, t, tt, 4)
            still._real = real; sc.DRAW["8.2''"] = still
        if var == "6b":
            dp.wet_filter = dp.coffee_run = lambda *a, **k: None
            H.no_filter()
        ids = json.load(open("%s/s6/sids.json" % out)) if var == "6b" else None
        for i in range(int(round(total * DPS))):
            t = i / float(DPS); sid = ids[i] if ids else _sid(M, n, t)
            F.FACE[0] = F.SHOTS.get(sid); H.use(sid)
            T.HOLD[0] = var == "6"
            T.RUB[0] = RUBS[min(9, sids.count(sid))] if sid == "8.2''" else 0.0
            s, sid2 = fr(t, i, 1); assert sid2 == sid, (i, sid, sid2)
            s.write_to_png("%s/%04d.png" % (d, i)); sids.append(sid)
        json.dump(sids, open(d + "/sids.json", "w"))
        bad = [c[1:] for c in A3.CHECKS if c[2]]
        print("scene", var, len(sids), "drawings, bubble checks", len(A3.CHECKS), "faults", len(bad), bad[:2], flush=True)
    m = __import__("dh_anim%d_v8" % n)
    (m.sound if hasattr(m, "sound") else m.sc.sound)("%s/s%d.wav" % (out, n))


def _sid(M, n, t):
    m = __import__("dh_anim%d_v8" % n); sc = getattr(m, "sc", None); T0 = m.T0 if hasattr(m, "T0") else sc.T0
    return max((v, k) for k, v in T0.items() if v <= t + 1e-6)[1]


def new(out):
    import dh_two_loops as T
    for k, n, fn in (("sit", 12, T.sit), ("tag", 4, lambda i: T.tag()), ("push", 10, lambda i: T.push(i / 9.0))):
        d = "%s/%s" % (out, k); os.makedirs(d, exist_ok=True)
        for i in range(n):
            fn(i).write_to_png("%s/%04d.png" % (d, i))


def room(n):
    """synthesised room tone, a whole number of periods long, so it runs on over the seam; about 34 dB under the film"""
    f = np.fft.rfftfreq(n, 1.0 / SR); a = np.where((f > 40) & (f < 900), 1 / np.sqrt(np.maximum(f, 40)), 0)
    y = np.fft.irfft(a * np.exp(2j * np.pi * np.random.default_rng(12).random(len(f))), n)
    return y / np.sqrt(np.mean(y ** 2)) * 10 ** (-34 / 20.0)


def join(out):
    import soundfile as sf
    for name, L in (("loop1", LOOP1), ("loop2", LOOP2)):
        fr, au, marks = [], [], []
        for seg in L:
            marks.append((round(len(fr) / FPS, 2), seg))
            if len(seg) == 2:
                k, n = seg; f = [min(n - 1, int(j * DPS / FPS + 1e-6)) for j in range(int(round(n * FPS / DPS)))]
                fr += ["%s/%s/%04d.png" % (out, k, i) for i in f]; au.append(np.zeros(len(f) * SR // FPS)); continue
            n, a, b = seg; num = int(str(n)[0]); sids = json.load(open("%s/s%s/sids.json" % (out, n)))
            i0 = sids.index(a); i1 = len(sids) - sids[::-1].index(b)
            wav, _ = sf.read("%s/s%d.wav" % (out, num)); wav = np.pad(wav, (0, SR))
            j0, j1 = int(np.ceil(i0 * FPS / DPS)), int(np.ceil(i1 * FPS / DPS)); run = []
            for j in range(j0, j1 + 1):
                if j < j1 and not any(p <= j < q for p, q in CUTS.get(num, ())):
                    fr.append("%s/s%s/%04d.png" % (out, n, int(j * DPS / FPS + 1e-6))); run.append(j)
                elif run:
                    x = wav[run[0] * SR // FPS:(run[-1] + 1) * SR // FPS].copy(); e = np.linspace(0, 1, 240); x[:240] *= e; x[-240:] *= e[::-1]
                    au.append(x); run = []
        x = np.concatenate(au); x = x + room(len(x)) * np.sqrt(np.mean(x ** 2)); w = "%s/%s.wav" % (out, name); sf.write(w, x, SR)
        open("%s/%s.txt" % (out, name), "w").write("".join("file '%s'\nduration %.6f\n" % (p, 1.0 / FPS) for p in fr))
        r = subprocess.run(["ffmpeg", "-i", w, "-af", "loudnorm=I=-15:TP=-2.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
        q = json.loads(r[r.rindex("{"):])
        ln = "loudnorm=I=-15:TP=-2.5:LRA=11:linear=true:measured_I=%(input_i)s:measured_TP=%(input_tp)s:measured_LRA=%(input_lra)s:measured_thresh=%(input_thresh)s:offset=%(target_offset)s,aresample=48000" % q
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-r", str(FPS), "-f", "concat", "-safe", "0", "-i", "%s/%s.txt" % (out, name), "-i", w,
                               "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-af", ln, "-r", str(FPS), "-frames:v", str(len(fr)),
                               "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                               "-color_range", "tv", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "%s/%s.mp4" % (out, name)])
        json.dump({"frames": len(fr), "marks": marks}, open("%s/%s.json" % (out, name), "w"), indent=1)
        print(name, len(fr) / FPS, "s"); [print("  ", *m) for m in marks]


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "scene":
        scene(int(a[1]), a[2])
    elif a[0] == "new":
        new(a[1])
    else:
        join(a[1])
