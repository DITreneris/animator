"""The seam (27 Dec, 16:46 "A"): his bow upstairs shakes the ceiling off Vale's desk and the wave off his head, crumbs start to fall, and that is frame 0.
    end(t): the film's last seconds, T = 34.0; start(t): its first. python3 wom_03_loop_v1.py <out.mp4> -> 32.0-34.0 and 0-2.0, twice"""
import sys, os, json, math, subprocess, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if __name__ == "__main__" else None; sys.argv = ["x"]; sys.path.insert(0, HERE)
import wom_03_board_v1 as B, wom_03_props_v1 as K, wom_03_open_v1 as OP
B.shut(); TT = B.AT["12b"]; BOW, HIT, CUT = B.AT["11a"], B.AT["11b"], B.AT["11c"]; sys.path.insert(0, HERE); import wom_03_voices as VO
LIPS = json.load(open(HERE + "/voices03/lips.json")); sm = lambda u: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., u)))
PH = (5, 5, 8, 9, 10, 11, 12, 13, 14)                                                     # nine drawings in 0.3 s: he drops at once, the smile goes last


def shake(im, a, n): return cv2.warpAffine(im, np.float32([[1, 0, a * (-1) ** n * .6], [0, 1, a * (-1) ** (n // 2)]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE) if a >= .5 else im


def cain_bows(t):
    if t < HIT: return K.shot9(PH[min(len(PH) - 1, int((t - BOW) * 30 + 1e-3))])
    u = t - HIT; n = int(round(u * 30)); sway = 6. * math.exp(-4.6 * u) * math.cos(17 * u); N = []
    for x, y, a, vx, vy in ((60, 60, .3, 90, -1500), (330, 60, -.5, 20, -1850), (690, 60, .6, -120, -1600)): N.append((x + vx * u, y + vy * u + 2600 * u * u, a + 3 * u))
    im = K.shot9(15 if n < 2 else 16, tuple(N), sway); im = B.hit(im, 600, 1400, 250) if n < 5 else im; return shake(im, 16 * math.exp(-u * 11), n)


def vale_falls(t):
    """0-3 frames: the blow; the ceiling slides off the front of the desk, the wave off his head after it; the screen is dead from the second frame."""
    u = t - CUT; n = int(round(u * 30)); K.DUST[:] = [t - TT, max(0., t - (TT - .6))]
    on = n in (0, 2); w = max(0., u - .04); q = min(1., w / .42)
    if q >= 1: st = "thread"
    else: st = ((30 * q + 230 * q ** 1.4), (-26 * math.sin(math.pi * min(1, q * 3)) + 1180 * q ** 2.3), 1.25 * q ** 1.2)
    img, base = B.room("3" if on else None, 10., on); K.cells(img, "vale_phone_shut", 300, B.KV, "thread" if t > TT - .6 else None, base=base)
    d = 40 * u + 2300 * u * u
    if d < 640: k = 26 * u; img = K.slab(img, [(-60, 1424 + d), (1060, 1404 + d * .93), (1130, 1560 + d * .95), (-130, 1586 + d * 1.04)], False, 58, 1., .6, .3, holes=[K.ring(300, 1470 + d, 205, 34, 7)])[0]
    if isinstance(st, tuple): img = K.cv(img, lambda c: (c.translate(int(300 - K.C / 2 * B.KV), 1439 - int(round(K.P.who("vale_phone_shut")[2] * B.KV))), c.scale(B.KV, B.KV), K.plaster(c, st)))
    return shake(B.cut(img, B.CAM1), 22 * math.exp(-u * 13), n)


def says(name, t): u = t - VO.TIMES[name]; return next((c for a, b, c in LIPS[name] if a <= u < b), None)


def phone_call(t):
    """the call at the start: crumbs in motion, the mouth on the letters; the bubble as long as its line."""
    K.DUST[:] = [t, 9.]
    for n, text, end in (("vale_benny", "Benny.", B.AT["1a"]), ("vale_crisis", "You have a crisis.", B.AT["1b"]), ("vale_invite", "Be on my show tonight.", B.AT["2b"])):
        if VO.TIMES[n] - .02 <= t < end:
            c = says(n, t); who = "vale_phone_shut" if c in (None, "M") else "vale_phone"; return B.say(B.call("thread", who), n, text, "vale_phone", 300, B.KV, B.CAM1)
    return B.call("thread", "vale_phone_shut")


def end(t): return cain_bows(t) if t >= BOW and t < CUT else vale_falls(t) if t >= CUT else B.say(B.cut(K.shot7b("vale_phone", 0, "wave_call"), (45, 716, 500)), "11a", "Now he's sorry.", "vale_phone", 285, .84, (45, 716, 500)) if 0 else cv2.imread("/tmp/cb/11a.png")
def start(t): return phone_call(t) if t < B.AT["1a"] or t >= B.AT["2a"] else OP.bite(int(round((t - B.AT["1a"]) * 30)) - 11)


if __name__ == "__main__":
    F = [end(32 + i / 30 + 1e-4) for i in range(60)] + [start(i / 30 + 1e-4) for i in range(60)]; print("seam", round(float(cv2.absdiff(F[59], F[60]).mean()), 2), "next", round(float(cv2.absdiff(F[60], F[61]).mean()), 2), "before", round(float(cv2.absdiff(F[58], F[59]).mean()), 2)); [cv2.imwrite("/tmp/lp/%03d.png" % i, f) for i, f in enumerate(F)] if os.path.isdir("/tmp/lp") else 0
    import soundfile as sf; sr = 48000; r = lambda c: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *c, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32); x = np.zeros(4 * sr, np.float32)
    v = sf.read("/tmp/crisis_balsai.wav", dtype="float32")[0]; x[:2 * sr] += v[32 * sr:34 * sr]; x[2 * sr:] += v[:2 * sr]
    b = r(["-ss", "%.3f" % (171 / 30), "-t", "%.3f" % (B.AT["2a"] - B.AT["1a"]), "-i", "/tmp/Toothgate_1080.mp4"]); s = int((2 + B.AT["1a"]) * sr); b = b[:4 * sr - s]; x[s:s + len(b)] += b * .8
    g = r(["-ss", "%.3f" % (45 / 24 - .02), "-t", ".7", "-i", HERE + "/gemini_clips/49d_ceiling_1.mp4"]).copy(); g *= np.interp(np.arange(len(g)) / sr, [0, .4, .7], [1, .7, 0])
    for t0, a in ((HIT - 32, .75), (CUT + .22 - 32, .35)): s = int(t0 * sr); x[s:s + len(g)] += g * a
    x = np.tile(x, 2); x *= min(1, .9 / np.abs(x).max()); sf.write("/tmp/lp.wav", x, sr)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", "/tmp/lp.wav", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", OUT], stdin=subprocess.PIPE); [p.stdin.write(np.ascontiguousarray(f).tobytes()) for f in F * 2]; p.stdin.close(); p.wait(); print(B.FAULT)
