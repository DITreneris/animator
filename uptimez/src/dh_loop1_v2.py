"""DADDY'S HOME loop 1, v2: the whole loop with the four Runway gags (plan section 8).
  setup()      the closer cameras, Don's legs, the filter on the dead machine, the note on the floor
  stills(out)  one picture per film shot that changed"""
import math
import os
import sys

import cv2
import numpy as np

import dh_loop1_film as F
import dh_loop1_fix as FX
import dh_loop1_open as OP
import dh_loop1_wipe as WP

FL, P, RW, L, dp, O = WP.FL, WP.P, WP.RW, WP.L, WP.dp, WP.O
CLOSER = ("0.4", "0.5b", "0.6", "0.7b", "7.5", "7.7")
STANDS = {"0.2c", "0.4", "0.5b", "0.6", "0.7b", "5.2", "5.3", "6.1''", "6.3", "7.1a'", "7.3", "7.5", "7.7", "8.2", "8.2'", "8.2''"}
BEFORE = {"5.4", "5.4''", "7.1a", "7.1a'", "7.1c"}            # the machine dead, the filter still on its top
NOTE_DOWN = ("7.4", "7.6", "7.8")
AFTER_NOTE = {}


def setup():
    WP.setup(); WP.FIX = FX; WP.WIPE[:] = [8, 28, 18, 28, 34, 28, 40, 44]; WP.CEO[:] = [48, 62, 66, 70, 74, 70, 66, 74, 78, 82, 86]; FX.setup(); FX.head_at(); RW.LEGS.update(STANDS)
    L.SAY.PLACE["0.6"] = ["below"]                          # closer: no wall beside his cheek
    for s in CLOSER:
        L.SETUP[s] = "B2"
    mach = dp.coffee_machine

    def machine(k, x, base, s=1.0, state="broken", **kw):
        r = mach(k, x, base, s, state=state, **kw)
        if state == "broken" and L.GH.SHOT[0] in BEFORE:
            dp.wet_filter(k, x + 38 * s, base - 143 * s, 0.55 * s, 0.0)
        return r
    dp.coffee_machine = machine; room0 = O.room

    def room(k, name, behind=(), front=(), **kw):
        if L.GH.SHOT[0] in NOTE_DOWN and "7.2" not in L.GH.SHOT[0]:
            front = [lambda k_: RW.sheet_on_floor(k_, *P.FLOOR)] + list(front)
        return room0(k, name, behind=behind, front=front, **kw)
    O.room = room
    import dh_loop1_talk as TK
    TK.setup(sys.modules[__name__])


def film(sid, i):
    L.BUB[0] = True; n = len(L.SAY.CHECKS); p = P.arr(L.frame(sid, i, 2)[0]); return p, [c for c in L.SAY.CHECKS[n:] if c[3]]


# ---- the cut: film shots as [shot: its drawings]; the sound runs on from the first one's place
S1 = [("0.6", 12), ("0.7a", 13), ("0.7b", 6)]
# 5.2 (the three of them, 0.5 s, no beat) is out after the audits of v3; 5.4, 5.4', 5.4'' (Pam sees the COFFEE SERVICE card) are out: Tomas, 23 Dec
S4 = [("5.1", [1] + list(range(3, 23)), 2), ("5.3", 25), ("6.1''", list(range(16)) + [15] * 3, 0, 16), ("6.2", 22), ("6.3", 20), ("6.4", 5)]
S5a = [("7.1a", 7), ("7.1a'", 9, 0, 5), ("7.1b", [0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 14]), ("7.1c", 13, 0, 5)]
S5b = [("7.4", 11), ("7.5", 12), ("7.6", 16), ("7.7", 6), ("7.8", 25)]
LAND = list(range(2, 28, 2)) + [40, 58, 76, 88]
FALLS = [22, 26, 32, 46, 52, 58, 64, 70, 76]
SR = 48000


class Cut:
    def __init__(self, out, takes, wavs):
        import soundfile as sf
        self.out, self.takes, self.items, self.t, self.at, self.log, self.audio, self.bad = out, takes, [], 0.0, {}, [], [], []
        self.wav = {n: sf.read("%s/s%d.wav" % (wavs, n))[0] for n in (1, 4, 5, 6, 8)}

    def add(self, name, p, s=1 / 12.0):
        self.at.setdefault(name, self.t); f = "%s/%04d.png" % (self.out, len(self.items)); cv2.imwrite(f, p, [cv2.IMWRITE_PNG_COMPRESSION, 1]); self.items.append((f, s, name)); self.t += s

    def shots(self, n, rows):
        first = F.MODS[n].T0 if hasattr(F.MODS[n], "T0") else F.MODS[n].sc.T0
        for sid, pics, *a in rows:
            pics = list(range(pics)) if isinstance(pics, int) else pics; t0 = self.t; base = int(math.ceil(first[sid] * 12 - 1e-6)); m = len(L.SAY.CHECKS)
            for i in pics:
                own = max((v, k) for k, v in first.items() if v <= (base + i) / 12.0 + 1e-6)[1]
                assert sid in L.SETUP or own == sid, (sid, i, "draws", own)         # lesson 309: a leftover of the shot before
                L.BUB[0] = True; self.add(sid, P.arr(L.frame(sid, i, 2)[0] if sid in L.SETUP else F.insert(n, sid, base + i, 2)))
            self.bad += [c for c in L.SAY.CHECKS[m:] if c[3]]
            top = a[1] / 12.0 if len(a) > 1 else 99; a0 = (first[sid] if sid in L.SETUP else base / 12.0) + (a[0] if a else pics[0]) / 12.0; x = self.wav[n][int(a0 * SR):int(a0 * SR) + int(round((self.t - t0) * SR))].copy()
            e = np.linspace(0, 1, 240); x[int(top * SR):] = 0
            if sid == "7.8":                                # "drink": the voice runs on after the k
                j = int(1.912 * SR); x[j:j + 480] *= np.linspace(1, 0, 480); x[j + 480:] = 0
            x[:240] *= e; x[-240:] *= e[::-1]; self.audio.append((t0, x)); print(sid, len(pics), flush=True)


EASE = [u * u * (3 - 2 * u) for u in np.linspace(0, 1, 101)]     # undone below: the booth's lean goes at one speed, so his pause is not a frozen picture


def call(c):
    """the call in Tomas's order and with his pauses (23 Dec): "My men go in first." . "I arrive at five." . . "Dad!" . "Great timing!" ."""
    S = L.SAY; first = lambda sid: L.T0(sid); up = lambda sid: int(math.ceil(first(sid) * 12 - 1e-6)); w1 = c.wav[1]

    def say(t0, a, n):
        x = w1[int(a * SR):int(a * SR) + int(round(n / 12.0 * SR))].copy(); e = np.linspace(0, 1, 240); x[:240] *= e; x[-240:] *= e[::-1]; c.audio.append((t0, x))
    L.BUB[0] = True; m = len(S.CHECKS); k = 0
    for sid, pics in (("0.3", list(range(11))), ("0.5a", list(range(24)) + [23] * 7)):                      # one booth, one slow lean over all of it
        say(c.t, up(sid) / 12.0, 11 if sid == "0.3" else 24)
        for j, i in enumerate(pics):
            FX.TAP[0] = {26: 1.0, 27: 0.5}.get(j, 0.0) if sid == "0.5a" else 0.0; FX.LEAN[0] = 1.6 * float(np.interp(k / 41.0, EASE, np.linspace(0, 1, 101))); k += 1; c.add(sid, P.arr(F.insert(1, sid, up(sid) + i, 2)))
    FX.LEAN[0] = None; FX.TAP[0] = 0.0; say(c.t, first("0.5b"), 23)
    for i in list(range(23)) + [22, 22, 22, 18, 18, 22, 22, 22, 22]:                                        # he hears it, blinks, and it sinks in
        c.add("0.5b", P.arr(L.frame("0.5b", i, 2)[0]))
    keep = S.LINES["0.4"]
    for text, pics, hold, n in (("Dad!", range(6), 0, 7), ("Great timing!", range(6, 17), 16, 7)):
        S.LINES["0.4"] = ("don", lambda tt, q=text: q); say(c.t, first("0.4") + pics[0] / 12.0, len(pics))
        for i in list(pics) + [hold] * n:                    # the pause: the same grin, the line still up
            c.add("0.4", P.arr(L.frame("0.4", i, 2)[0]))
    S.LINES["0.4"] = keep; c.bad += [q for q in S.CHECKS[m:] if q[3]]


def build(c):
    a = c.at
    for n, p, s in OP.build(c.takes["open"]):
        c.add(n, p, s)
    call(c); c.shots(1, S1); c.at["hours"] = c.t; c.run = []
    for p, m in FX.later():                                  # Tomas, 23 Dec: time has to pass before the man is at the door
        c.run.append((c.t, m)); c.add("hours", p)
    import dh_loop1_talk as TK
    for j in range(len(TK.STEPS)):                           # v10: he walks in, then the line
        TK.WALK[0] = j; c.add("in", P.arr(L.frame("5.1", 1, 2)[0]))
    TK.WALK[0] = None; c.shots(4, S4); c.shots(5, S5a); L.BUB[0] = False
    pop = P.Take(c.takes["pop"])
    for b in (34, 22, 10):
        c.add("tap", P.tap(b, False, "7.2a"))
    for b, t in ((0, True), (0, True), (6, False), (40, False), (110, False)):
        c.add("tap", P.tap(b, t))
    c.add("beat", pop.a, 3 / 12.0)
    for i in range(12, 20, 2):
        c.add("pop", pop(i)[0])
    one = lambda i: pop(i)[0]; one.a, one.b = pop.a, pop.b
    for p, s in FL.pan(one, FL.wide()):
        c.add("pan", p, s)
    note = [P.hung(pop)]
    for i in FALLS:
        p = pop(i)[0]; p[:P.NOTE_Y] = pop.b[:P.NOTE_Y]; note.append(p)
    note += [pop.b] + [P.fixed(i) for i in range(6)]; del pop, one; land = FX.Land(c.takes["land"])
    for i in LAND:
        c.add("land", land(i))
    c.add("hold", land.full, 2 / 12.0); del land
    c.shots(5, [("7.3b", 20)])
    for j, p in enumerate(note):
        c.add("lamp" if j >= 11 else "note", p)
    c.shots(5, S5b); L.BUB[0] = False
    for i in range(9):
        c.add("8.1", FX.clock(i))
    for n, p, s in WP.build(c.takes["wipe"]):
        if n != "sit":
            c.add("wp_" + n, p, s if n != "hold" else 2 / 12.0)
    L.BUB[0] = False; keep = WP.CAM
    for i in range(12):
        WP.CAM = "A"; c.add("SIT", P.arr(WP.over(L.frame("SIT", i, 2)[0], *WP.FLOOR, 0.52)))
    WP.CAM = keep; c.shots(8, [("11.7", 9)])


def sound(c, wav):
    import soundfile as sf
    from scipy.signal import butter, sosfilt
    fx = OP.fx; N = int(round(c.frames * SR / 30.0)); x = np.zeros(N); a = c.at

    def put(w, t, g=1.0):                                   # wraps: what runs past the end goes on at the start
        i = (int(t * SR) + np.arange(len(w))) % N; np.add.at(x, i, np.asarray(w) * g)
    for t, w in c.audio:
        put(w, t)
    i = int(a["11.7"] * SR); x[i:] = 0
    put(fx.tap(260.0), a["0.5a"] + 26 / 12.0, 0.45)      # one finger, while Don waits
    for t, m in c.run:                                       # the wall clock: a tick, the ratchet of the hours, the last tock
        for j in range(3 if m > 4 else 0):
            put(fx.tap(1500.0), t + j / 36.0, 0.30)
    put(fx.tap(1100.0), a["hours"] + 0.02, 0.45); put(fx.whirr(0.7), a["hours"] + 0.25, 0.22); put(fx.tap(700.0), a["hours"] + 1.0, 0.75)
    put(fx.beep(880.0, 0.10), a["8.1"] + 0.03, 0.30); put(fx.tap(1200.0), a["8.1"] + 0.25, 0.35); put(fx.beep(880.0, 0.10), a["8.1"] + 0.50, 0.30)      # the clock
    put(fx.ring(0.71), a["11.7"] + 0.02, 0.35)      # over before the seam: ringing across it clicked in the file
    put(fx.ring(0.40), 0.03, 0.30); put(fx.ring(0.40), a["zoom"] + 0.62, 0.22); put(fx.ring(0.40), a["up"] + 0.02, 0.26); h = a["drop"] + 6.5 / 12          # the opening
    put(fx.whoosh(0.5), h - 0.42, 0.6); put(fx.sweep(900.0, 180.0, 0.32), h - 0.30, 0.18); put(fx.step(), h, 1.0); put(fx.tap(95.0), h + 0.02, 0.8); put(fx.tap(140.0), h + 0.17, 0.35); put(fx.rustle(0.3), a["up"] + 0.1, 0.4)
    for j in (0, 3, 6):                                      # the walk-in: a big man's feet
        put(fx.step(), a["in"] + j / 12.0, 0.42)
    for j in range(5):                                       # the brush on the dead machine
        put(fx.scratch(0.10), a["7.1c"] + (3 + 2 * j) / 12.0, 0.20)
    put(fx.tap(400.0), a["tap"] + 3.2 / 12, 0.5); put(fx.whirr(0.4), a["tap"] + 0.3, 0.25); put(fx.pop(), a["pop"], 1.0); put(fx.whoosh(0.4), a["pop"] + 0.05, 0.5); put(fx.whoosh(0.85), a["pan"] + 0.1, 0.9)       # the POP
    h = a["land"] + 7.5 / 12; put(fx.whoosh(0.35), h - 0.4, 0.45); put(fx.step(), h, 1.0); put(fx.rustle(0.25), h, 0.9)
    put(fx.rustle(0.5), a["note"] + 0.15, 0.35); put(fx.rustle(0.2), a["lamp"] - 0.15, 0.5); put(fx.key(), a["lamp"], 0.8)
    v = np.asarray(L.A6.sc.WAV["8.2"], float); cut = int((L.A6.sc.T0["8.2''"] - L.A6.sc.AT["8.2"]) * SR); s6 = c.wav[6]                        # the wipe
    rms = lambda q: np.sqrt(np.mean(q ** 2)); g = rms(s6[int(1.0 * SR):int(1.5 * SR)]) / max(1e-6, rms(v[int(0.06 * SR):int(0.56 * SR)]))

    def fade(q):
        q = q.copy(); e = np.linspace(0, 1, 360); q[:360] *= e; q[-360:] *= e[::-1]; return q
    put(fade(v[:cut]), a["wp_lick"] + 0.04, g); put(fade(sosfilt(butter(4, 1500, "low", fs=SR, output="sos"), v[cut:])), a["wp_ceo"], g * 1.7)
    put(fx.whoosh(0.2), a["wp_peel"], 0.5); put(fx.tap(300.0), a["wp_peel"] + 1 / 12.0, 0.5); put(fx.rustle(0.25), a["wp_peel"] + 5 / 12.0, 0.6)
    for j in range(5):
        put(fx.scratch(0.12), a["wp_wipe"] + 0.05 + j * 0.3, 0.22)
    put(fx.step(), a["SIT"] + 0.08, 0.45); put(fx.tap(150.0), a["SIT"] + 0.30, 0.35)
    f = np.fft.rfftfreq(N, 1.0 / SR); q = np.where((f > 45) & (f < 1400), 1 / np.sqrt(np.maximum(f, 45)), 0)                                    # the room under everything
    y = np.fft.irfft(q * np.exp(2j * np.pi * np.random.default_rng(12).random(len(f))), N); y /= rms(y); x = x + y * rms(x) * 10 ** (-25 / 20.0); sf.write(wav, x, SR, subtype="FLOAT")


def join(c, film):
    """the timeline at 30 a second, one gain and a limiter (F.join's way)"""
    import json
    import subprocess
    n = int(round(c.t * 30)); ends = np.cumsum([s for _, s, _ in c.items]); idx = [int(np.searchsorted(ends, j / 30.0 + 1e-4, side="right")) for j in range(n)]; c.frames = n
    json.dump(dict(items=[(n_, round(s, 4)) for _, s, n_ in c.items], at=c.at, idx=idx), open(c.out + "/cut.json", "w")); w = c.out + "/v2.wav"; sound(c, w)
    open(c.out + "/list.txt", "w").write("".join("file '%s'\nduration %.6f\n" % (c.items[min(k, len(c.items) - 1)][0], 1 / 30.0) for k in idx))
    r = subprocess.run(["ffmpeg", "-i", w, "-af", "loudnorm=I=-15:TP=-2.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; m = json.loads(r[r.rindex("{"):]); gain = -15.0 - float(m["input_i"])
    af = "volume=%.2fdB,aresample=192000,alimiter=limit=0.70:attack=1:release=30:level=false,aresample=48000" % (gain + 1.7)
    for film, size in ((film, "540:960"), (film.replace(".mp4", "_1080.mp4"), "1080:1920")):       # the check film and the master, from the same 1080 drawings
      subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-r", "30", "-f", "concat", "-safe", "0", "-i", c.out + "/list.txt", "-i", w, "-vf", "scale=" + size + ":flags=area:out_color_matrix=bt709:out_range=tv,format=yuv420p", "-af", af, "-r", "30",
                           "-frames:v", str(n), "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", film])
    print(c.out, n, "frames", round(n / 30.0, 2), "s; loudness in", m["input_i"], "bubble faults", c.bad)


if __name__ == "__main__" and sys.argv[1] == "cut":
    out, tk, wavs, film_ = [os.path.abspath(p) for p in sys.argv[2:6]]; os.makedirs(out, exist_ok=True); setup()
    c = Cut(out, {k: "%s/rw_%s.mp4" % (tk, v) for k, v in dict(open="open_v1", pop="pop_v1", land="land_v1", wipe="wipe_v2").items()}, wavs); build(c); join(c, film_)
    raise SystemExit


if __name__ == "__main__":
    out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True); setup(); T = []
    for sid, i in (("0.4", 6), ("0.4", 14), ("0.5b", 12), ("0.6", 6), ("0.7b", 5), ("5.2", 3), ("5.3", 10), ("5.4''", 8), ("6.1''", 5), ("6.3", 8), ("7.1a", 3), ("7.1a'", 2), ("7.1c", 3), ("7.4", 5), ("7.5", 6), ("7.6", 8), ("7.7", 4), ("7.8", 8)):
        p, bad = film(sid, i); t = cv2.resize(p, (324, 576), interpolation=cv2.INTER_AREA); cv2.putText(t, sid, (5, 568), 0, .7, (0, 0, 255), 2); T.append(t); print(sid, L.SETUP[sid], bad, flush=True)
        cv2.imwrite("%s/%s_%d.png" % (out, sid.replace("'", "p"), i), p)
    cv2.imwrite(out + "/sheet.png", np.vstack([np.hstack(T[i:i + 6]) for i in range(0, 18, 6)]))
