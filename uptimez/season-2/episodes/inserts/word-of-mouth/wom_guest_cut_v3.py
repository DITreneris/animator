"""Word of Mouth "Be My Guest", rough cut v3 (Tomas, 24 Dec 14:09: "Proceed" on the receipt and Father's money, Don's poses, the empty bubble). People move on twos (docs/rules-motion.md 5), the camera and the blows on ones.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_cut_v3.py [out.mp4 | sheet | sound]"""
import sys; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import os, math, subprocess, cv2, numpy as np, soundfile as sf, wom_guest_board_v4 as R
Q, G, S, E, B1, B3, C0, N6 = R.Q, R.G, R.S, R.E, R.G.B1, R.B3, R.C0, R.S.N; W, HH, FPS, SR, e3 = G.W, G.HH, 30, 48000, G.e3; STEP = 2; G.QUIET.update(paying=.22, what=.22, call=.35)
G.PRESS, G.TALK = 27, (6, 21, 1.0, .75); t0, _ = G.T["fee"]; G.T["fee"] = (t0, 74); G.N = N = t0 + 74; T, L0, wd = G.T, G.L0, G.wd
def blink(g, *at):
    """half, shut, half: two frames each."""
    return next((1 if q <= g < q + 2 else 2 for q in at if q - 2 <= g < q + 4), 0)


G.blink = blink
def act(sched, g):
    """[(frame, pose)]: back, across in one drawing, past it, settle (rules-motion 1). -> pose, lean, squash"""
    i = max(0, sum(g >= a for a, _ in sched) - 1); a, pose = sched[i]; nx = sched[i + 1][0] - g if i + 1 < len(sched) else 99; ln = nx + g - a; ant = e3((5 - nx) / 4.) if nx <= 4 and ln > 7 else 0; d = g - a; r = math.exp(-d / 4.2) * math.cos(d * .78) if i or d < 12 else 0; r = 0 if i == 0 else r
    return pose, (-9 if pose == "high" else -28) * r + 20 * ant, -.045 * r + .035 * ant


GAB = "AEOCAUEMAOEC"
MS = [(0, "calm"), (10, "point"), (18, "low"), (25, "high"), (31, "point"), (37, "low"), (42, "point"), (47, "low"), (51, "point"), (54, "low")]
def mont(g):
    i = min(2, g // 19); a, b = G.MONT[i]; p = int(round((a + (b - a) * (g - 19 * i) / 18.) / 100.)) * 100; pose, ln, sq = act(MS, g); G.vale("vale_phone" if g >= 38 else "vale", shut=blink(g, 28), smk=2 if g < 38 else 0); G.don(pose, GAB[(g // 2) % 12], lean=ln, sq=sq)
    return G.crop(G.meter(G.STU(dx=Q.PX.get(pose, 0)), p, z=1.05 if g % 3 == 0 else 1.), *(S.TWO, (60, 555, 900), S.TWO)[i])


CYC = (0, 1, 2, 3, 4, 4, 8, 9, 10, 11); WD = ["MY", "DAD", "AND", "ANOTHER", "THING"]
def father(n, f, g):
    on, shape = G.on, G.shape
    if n == "what":                                                 # he counts and does not look up; the two words he has just heard roll out
        c = shape("what", f) if on("what", f, 1) else ""; q = 1 if g < 7 else 2; u = e3((g if q == 1 else g - 7) / 5.); m = "AECO"[(f // 3) % 4] if g % 24 < 17 else ""; return R.money(CYC[(g // 2) % 10], WD[:q], u, c or None, "What am I paying for?" if on("what", f) else None, (m, 13200, (g // 6) % 2))
    if n == "another":                                              # a word: a note goes out of the pack, a cell onto the paper. At the last one the hand stops
        w = wd("another"); q = sum(f >= x for x in w); p = f - w[q - 1] if q else 0; nx = w[q] - f if 0 < q < 3 else 99; i = 0 if not q else 9 if nx <= 2 else (1, 2, 3, 4)[min(3, p // 2)]; br = 0 if q < 3 else round(26 * e3((p - 9) / 4.) / 2) * 2; c = shape("another", f) if on("another", f, 1) else ""
        im = R.money(i, WD[:2 + q], e3(p / 5.) if q else 1., key=(c, 13200 + 100 * q, int(p < 3)), brow=br); return S.tvline(im, "And another thing!") if on("another", f, 4) else im
    c = shape("silence", f) if on("silence", f, 1) else ""; im = R.last(c or None, "How much for silence?" if on("silence", f) else None, .8 if g < 12 else 0)      # the total first, then us; the camera comes in slowly
    k = 1 + .05 * e3((G.CAMF[0] - T["silence"][0]) / 62.); return cv2.warpAffine(im, np.float32([[k, 0, 90 * (1 - k)], [0, k, 560 * (1 - k)]]), (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


PR, POP = 27, 58; FS = [(0, "point"), (17, "low"), (PR + 5, "high"), (PR + 15, "low"), (PR + 23, "high"), (POP, "point")]
def fee(f, g, gc):
    """the price turns, he starts again, the button: the words fall out of his bubble and he does not notice."""
    h = PR if PR <= g < PR + 3 else g; pose, ln, sq = act(FS, h); off = g >= PR; last = g >= T["fee"][1] - 8; c = "" if last or g >= POP + 2 else G.shape("finds", L := L0["finds"] + g - 6) if 6 <= g < PR else GAB[(h // 2) % 12]
    k = 0 if g < PR + 8 else min(3, 1 + (g - PR - 8) // 3) if not last else max(0, 3 - (g - T["fee"][1] + 8) // 2); G.vale("vale_press" if g >= PR - 2 else "vale", smk=k, shut=blink(g, 14), sq=.02 * G.hit(g, [PR])); G.don(pose, c, lean=0 if last else ln, sq=0 if last else sq, shut=blink(g, PR + 12))
    im = S.scene([("@v", B1.XV, B1.KV), ("don_@d", B1.XD + Q.PX.get(pose, 0), B1.KD)], press=True); z = 1 + .10 * (G.hit(g, [8], 4.) + G.hit(g, [PR], 4.)); im = G.fee(im, "$13,500" if g < 8 else "PAID" if off else "$27,000", 8 <= g < PR, z if z > 1.004 else 1.); im = G.offair(im) if off else im
    if POP + 5 <= gc or g < 6: return G.crop(im, *G.mixc(S.TWO, G.ENDC, e3((gc - POP - 4) / float(T["fee"][1] - POP - 6))))
    if g >= POP: return Q.burst(G.crop(im, *S.TWO), (g - POP) / 5.)
    o = S.psay("cf", im, "UptimeZ finds everyone!", "point", S.TWO); o = Q.blank(o, e3((g - PR + 1) / 4.)) if off else o; j = 10 * math.exp(-(gc - PR) / 2.) * (-1) ** gc if off and gc < PR + 7 else 0; return G.jolt(o, 0, j) if abs(j) > .8 else o


ONES = {"flip": (0, 24), "smear": (8, 24), "gasp": (0, 8), "mont": (0, 99)}
def frame(f):
    n = [k for k in T if T[k][0] <= f < T[k][0] + T[k][1]][0]; t, d = T[n]; gc = f - t; a, b = ONES.get(n, (0, 0)); g = gc if a <= gc < b else gc - gc % STEP; G.CAMF[0] = f
    if n == "flip": g = 13 if 13 <= g < 16 else g - 3 if g >= 16 else g                                             # the bagel lands: three frames of nothing
    f2 = t + g; G.NOW[0] = f2; G.LIFE[0] = .011 * e3((f - 20) / 20.) * e3((N - 14 - f) / 14.)
    if n == "ben":
        w = wd("found"); u = f2 - w[2]; N6.STK[0] = .20 * math.exp(-u / 6.) * math.sin(u * 1.1) if u > 0 else 0.; N6.HY = HY0 - 7 * G.hit(f2, w); c = G.shape("found", f2); said = G.on("found", f2, 2); bl = blink(g, 3); im = N6.benny({"": 1, "M": 1, "A": 11, "O": 11, "E": 10}.get(c, 11) if said else 6 if bl == 1 else 5 if bl else 1 if g < 6 else 3); N6.HY = HY0
        return N6.bsay("c3", im, "He already found me.") if G.on("found", f2) else im
    if n == "finds": return Q.shot(f2)
    if n == "mont": return mont(g)
    if n in ("what", "another", "silence"): return father(n, f2, g)
    if n == "fee": return fee(f2, g, gc)
    return G.frame(f2)


HY0 = N6.HY
if __name__ == "__main__":
    bad = lambda: [(s, k[1]) for s, k in C0.BUB.items() if ("c" in s or s.startswith("mon") or s.startswith("r7")) and (k[1] is None or k[1][0] < 18 or k[1][2] > 522 or k[1][3] > 720)]; print("%.2f s" % (N / FPS), {k: round(v[0] / FPS, 2) for k, v in T.items()})
    if ARGS and ARGS[0] == "sheet":
        a = lambda n, *q: [T[n][0] + x for x in q]; p = a("flip", 0, 12, 13, 21) + a("ben", 4, 20, 30, 44) + a("finds", 6, 20, 30, 45) + a("mont", 6, 14, 21, 28, 34, 44) + a("what", 2, 8, 14, 20, 30, 50, 70) + a("another", 3, 7, 12, 20, 24, 30, 40, 45) + a("silence", 2, 20, 50) + a("fee", 3, 10, 20, 26, 28, 30, 36, 44, 52, 57, 59, 61, 64, 68, 73); P = []
        for f in p:
            i = cv2.resize(frame(f), (216, 384), interpolation=cv2.INTER_AREA); cv2.putText(i, "%.2f" % (f / 30.), (4, 14), 0, .45, (255, 255, 255), 3); cv2.putText(i, "%.2f" % (f / 30.), (4, 14), 0, .45, (0, 0, 0), 1); P.append(i)
        P += [np.full_like(P[0], 255)] * (-len(P) % 12); cv2.imwrite("/tmp/rv/g3.png", np.vstack([np.hstack(P[k:k + 12]) for k in range(0, len(P), 12)])); print("bubbles", bad()); sys.exit()
    w = "/tmp/guest3.wav"; sf.write(w, G.mix(), SR); out = ARGS[0] if ARGS else "/tmp/Be_My_Guest_juodrastis.mp4"
    if out == "sound": sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-14.5:TP=-1.8:LRA=11,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait(); print("bubbles", bad())
