"""DADDY'S HOME loop 2 "find my money" in the office (plan step 6): every drawing of the cut in order, the lines, the effects, one gain.
  python3 dh_loop2_film.py draw OUT PART PARTS      1080 drawings, whole shots (a line's box holds inside one)
  python3 dh_loop2_film.py jump OUT TAKE.mp4        4.2 (dh_loop2_jump)
  python3 dh_loop2_film.py wipe OUT TAKE WORK.png   the camera's way, the wipe, Mom's line (dh_cut2)
  python3 dh_loop2_film.py join OUT FILM.mp4        540; FILM_1080.mp4 beside it with MASTER=1
Effects are synthesised (cs_sfx); times are counted from each shot's own start, so a shot may change its length."""
import json
import math
import os
import subprocess
import sys

import cairo
import cv2
import numpy as np

import dh_anim
import dh_cam2 as CM
import dh_cut2 as C2
import dh_enter2 as EN
import dh_insert2 as N
import dh_loop2 as Q
import dh_loop2_jump as J
import dh_loop2_say as SY

SR, FPS = dh_anim.SR, 30
O, ds, fx, S = Q.O2, Q.ds, J.fx, SY.S
A2, A3, s6, s7, s8 = Q.A2, Q.A3, Q.A6.sc, Q.A7.sc, Q.A8.sc
INS = ("3.3", "3.3'", "8.1", "10.1")
ORDER = ("TAG 2.1 2.2 2.3a 2.3b 2.4 2.5 2.5' 1.2 1.1 1.3 1.3b 1.3b' 3.1 3.2 3.3 3.3' 3.4 3.5 PAN 4.0 4.1 4.2 4.3 8.1 8.2' 8.2'' 8.2''' 8.3 8.4a 8.4b 8.4c 9.1 9.1r 9.1b 9.2 9.2' 9.3 9.4 9.4' 9.5 9.5' 9.5'' "
         "9.6 9.6' 10.1 10.2 10.3 10.4a 10.4a' 10.4b 10.5a 10.6a 10.5b 10.6b 10.6d 11.1 11.2 11.3 11.4 PUSH").split()
LEN = dict(EN.LEN, **{"TAG": 5, "PUSH": 12, "8.1": 8, "3.5": 20}, **CM.LEN)
CHAIR = 6                                                    # drawings of Mom looking at the empty throne before "Different chair."
ENDS = {A3: A3.TOTAL}
WIPE = [58]                                                  # pictures of Mom's wiping (Runway)


def T(sid):
    m = Q.mod(sid); return m.T0 if hasattr(m, "T0") else m.sc.T0


def first(sid):
    return int(round(T(sid)[sid] * 12))


def count(sid):
    if sid in LEN:
        return LEN[sid]
    t = T(sid); v = [q for q in t.values() if q > t[sid] + 1e-6]; m = Q.mod(sid)
    return int(round((min(v) if v else ENDS.get(m) or m.sc.total) * 12)) - first(sid)


def don_leaves(u):
    """PUSH: Don, found out, slides off to the right while the robot's eyes close in on the price"""
    def f(k):
        c = k.c; c.save(); c.translate(Q.TH - 452, Q.DY); Q.L.PEOPLE[0] = True; e = min(1.0, u / 0.45) ** 1.6
        try:
            ds._sweat8(k, ds.dq.don_block(k, ds.THR5 + 24 + 230 * e, ds.DON6[1], 0.60, face="panic", look=(1, 0))["head"], 2)
        finally:
            Q.L.PEOPLE[0] = False; c.restore()
    return f


def push(i, n):
    u = i / (n - 1.0); Q.GH.SHOT[0] = "10.6d"; Q.DF.T[0] = 0.5; Q.GH._AT.clear(); Q.kit.HAND[0] = Q.hp.hand
    try:
        return O.push(u, 2, [don_leaves(u)] if u < 0.45 else [], i)
    finally:
        Q.kit.HAND[0] = None


def picture(sid, i):
    if sid == "TAG":
        return O.arr(O.tag(2))
    if sid == "PUSH":
        return O.arr(push(i, LEN["PUSH"]))
    if sid in INS:
        s = N.frame(sid, i, 2); return O.arr(SY.insert(s, sid, (first(sid) + i) / 12.0, i, 2) if sid in SY.CARD else s)
    return O.arr(Q.frame(sid, i, 2)[0])


def path(out, sid, i):
    return "%s/%s_%03d.png" % (out, sid.replace("'", "p"), i)


def save(p, a):
    cv2.imwrite(p, a, [cv2.IMWRITE_PNG_COMPRESSION, 1])


def cut(out):
    """[(file, seconds, shot)] and where each shot starts"""
    items, at, t = [], {}, 0.0
    for sid in ORDER:
        at[sid] = t
        if sid == "4.2":
            r = [(path(out, sid, i), 1 / 30.0, sid) for i in range(J.OFF_ + J.END)]
        elif sid in ("PAN", "4.0", "4.1"):                  # the camera moves: 30 pictures a second (dh_cut2)
            r = [(path(out, sid, i), 1 / 30.0, sid) for i in range({"PAN": C2.PAN, "4.0": WIPE[0], "4.1": C2.TALK}[sid])]
        elif sid in CM.MOVE:
            r = [(path(out, sid, i), 1 / 30.0, sid) for i in range(CM.count(sid, count(sid)))]
        elif sid == "4.3":
            r = [(path(out, sid, 0), CHAIR / 12.0, sid)] + [(path(out, sid, i), 1 / 12.0, sid) for i in range(1, count(sid))]
        else:
            r = [(path(out, sid, i), 1 / 12.0, sid) for i in range(count(sid))]
        items += r; t += sum(q[1] for q in r)
    return items, at, t


def sound(at, total, wav):
    import soundfile as sf
    n = int(round(total * FPS)) * SR // FPS; x = np.zeros(n); y = np.zeros(n)

    def put(b, w, t, g=1.0):                                 # wraps: what runs past the end goes on at the start
        w = np.asarray(w, float); np.add.at(b, (int(t * SR) + np.arange(len(w))) % n, w * g)

    def where(m, t):
        """a time in a scene of the film -> the cut: counted from the start of the shot it falls in"""
        d = m.T0 if hasattr(m, "T0") else m.sc.T0; sid = max((v, k) for k, v in d.items() if v <= t + 1e-6)[1]; return (at[sid] + t - first(sid) / 12.0) if sid in at else None
    talk = []
    for m, sc, keys in ((A2, A2.V7, "1.2 1.3 2.2 2.3 2.4"), (A3, A3.V7, "3.1 3.2 3.3 3.4 3.5 4.1 4.3"), (Q.A6, s6, "8.2 8.3"), (Q.A7, s7, "9.3 9.4 9.5"), (Q.A8, s8, "10.1 10.2 10.4a")):
        for q in keys.split():
            t = where(m, sc.AT[q])
            if q == "4.3":
                t = at["4.3"] + CHAIR / 12.0 + max(0.0, sc.AT[q] - (first(q) + 1) / 12.0)
            if q == "8.2":                                   # "Mom! I'm..." / "...the CEO!"
                t = at["8.2'"] + sc.AT[q] - first("8.2'") / 12.0
            put(x, sc.WAV[q], t); talk.append((q, round(t, 2), round(t + len(sc.WAV[q]) / SR, 2)))
    a = lambda sid, d=0.0: at[sid] + d
    E = [(fx.rustle(0.35), a("2.1"), 0.5), (fx.whoosh(0.25), a("2.2"), 0.4), (fx.step(), a("2.2", 1.0), 0.6), (fx.tap(160.0), a("2.3a", 0.17), 0.5), (fx.whoosh(0.3), a("2.3b", 0.08), 0.5), (fx.scratch(0.5), a("2.3b", 0.2), 0.3),
         (fx.scratch(0.55), a("2.5"), 0.3), (fx.step(), a("2.5'", 0.17), 0.7), (fx.whoosh(0.25), a("1.2", 0.08), 0.35), (fx.rustle(0.3), a("1.3b'", 0.05), 0.45), (fx.tap(220.0), a("3.3", 0.17), 0.6), (fx.chime(), a("3.3'", 0.05), 0.6),
         (fx.whoosh(0.2), a("3.5", 1.6), 0.3), (fx.whoosh(0.55), a("PAN", 0.05), 0.25)] + [(fx.rustle(0.24), a("4.0", q), 0.28) for q in (0.05, 0.5, 0.95, 1.4)] + [(fx.rustle(0.22), a("4.1", q), 0.14) for q in (0.1, 0.77, 1.43)]
    for w, t, g in list(s6.sfx) + list(s7.sfx) + list(s8.sfx):
        pass
    for m, sc in ((Q.A6, s6), (Q.A7, s7), (Q.A8, s8)):
        for w, t, g in sc.sfx:
            q = where(m, t)
            if q is not None:
                E.append((w, q, g))
    E += [(fx.tap(210.0), a("9.4'", 7 / 12.0), 0.35), (fx.sweep(260.0, 820.0, 0.16), a("9.4'", 9.5 / 12.0), 0.22), (fx.beep(1180.0, 0.09), a("9.4'", 10 / 12.0), 0.3)]       # his finger on the button, the spring back, the green
    E += [(fx.step(), a("9.1b", j / 12.0), 0.45) for j in (3, 6, 9, 12)] + [(fx.beep(880.0, 0.10), a("8.1", 0.53), 0.3), (fx.whoosh(0.25), a("10.6b", 0.05), 0.4), (fx.whoosh(0.25), a("10.6d", 0.05), 0.4),
          (fx.whoosh(0.7), a("PUSH", 0.1), 0.7), (fx.sweep(500.0, 1300.0, 0.6), a("PUSH", 0.25), 0.12)]
    for w, t, g in E:
        put(y, w, t, g)
    J.SR = SR; J.effects(lambda w, t, g: put(y, w, t, g), at["4.2"]); x = x + y
    rms = lambda q: np.sqrt(np.mean(q ** 2)); f = np.fft.rfftfreq(n, 1.0 / SR); q = np.where((f > 45) & (f < 1400), 1 / np.sqrt(np.maximum(f, 45)), 0)
    r = np.fft.irfft(q * np.exp(2j * np.pi * np.random.default_rng(12).random(len(f))), n); x = x + r / rms(r) * rms(x) * 10 ** (-25 / 20.0); sf.write(wav, x, SR, subtype="FLOAT"); return talk


def join(out, film):
    items, at, total = cut(out); n = int(round(total * FPS)); ends = np.cumsum([s for _, s, _ in items]); idx = [min(len(items) - 1, int(np.searchsorted(ends, j / 30.0 + 1e-4, side="right"))) for j in range(n)]
    w = out + "/loop2.wav"; talk = sound(at, total, w); json.dump(dict(at={k: round(v, 3) for k, v in at.items()}, talk=talk, shots=[items[i][2] for i in idx]), open(out + "/cut.json", "w"))
    open(out + "/list.txt", "w").write("".join("file '%s'\nduration %.6f\n" % (items[i][0], 1 / 30.0) for i in idx))
    r = subprocess.run(["ffmpeg", "-i", w, "-af", "loudnorm=I=-15:TP=-2.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; m = json.loads(r[r.rindex("{"):]); gain = -15.0 - float(m["input_i"])
    af = "volume=%.2fdB,aresample=192000,alimiter=limit=0.70:attack=1:release=30:level=false,aresample=48000" % (gain + float(os.environ.get("LIFT", "1.2")))
    for f, size in ((film, "540:960"), (film.replace(".mp4", "_1080.mp4"), "1080:1920"))[:2 if os.environ.get("MASTER") else 1]:
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-r", "30", "-f", "concat", "-safe", "0", "-i", out + "/list.txt", "-i", w, "-vf", "scale=" + size + ":flags=area:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-af", af, "-r", "30", "-frames:v", str(n),
                               "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f])
    print(film, n, "frames", round(n / 30.0, 2), "s; loudness in", m["input_i"]); print(talk)


if __name__ == "__main__":
    what, out = sys.argv[1], os.path.abspath(sys.argv[2]); os.makedirs(out, exist_ok=True); SY.install()
    if what == "draw":
        part, parts = int(sys.argv[3]), int(sys.argv[4]); only = sys.argv[5:]
        for j, sid in enumerate(q for q in ORDER if q not in ("4.2", "PAN", "4.0", "4.1") and (not only or q in only)):
            if j % parts == part:
                m = len(S.CHECKS)
                for i in range(CM.count(sid, count(sid))):
                    save(path(out, sid, i), O.arr(CM.picture(Q, sid, i)) if sid in CM.MOVE else picture(sid, i))
                print(sid, count(sid), [c[3] for c in S.CHECKS[m:] if c[3]][:1], flush=True)
    elif what == "wipe":                                     # OUT TAKE WORK_FRAME
        m = len(S.CHECKS)
        for sid, v in C2.shots(sys.argv[3], sys.argv[4]).items():
            assert sid != "4.0" or len(v) == WIPE[0], len(v)
            for i, p in enumerate(v):
                save(path(out, sid, i), p)
            print(sid, len(v))
        print([c for c in S.CHECKS[m:] if c[3]][:4], len(S.CHECKS) - m, "bubble drawings")
    elif what == "jump":
        m = len(S.CHECKS)
        for i, p in enumerate(J.frames(sys.argv[3])):
            save(path(out, "4.2", i), p)
        print("jump", i + 1, [c[3] for c in S.CHECKS[m:] if c[3]][:3])
    else:
        join(out, os.path.abspath(sys.argv[3]))
