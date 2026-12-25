"""Word of Mouth "Be My Guest", rough cut v6: Ruby says "Oh, boy!", Don "I am not paying!" (Tomas, 24 Dec 19:39). Was v5 (Tomas, 24 Dec 19:19: Ruby's lips move badly and the smear looks warped; 19:32: his Runway take). Ruby is the Runway take in the call and at $12,600; the rest is v4.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_cut_v6.py [out.mp4 | sheet]"""
import sys; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import os, subprocess, cv2, numpy as np, soundfile as sf, wom_guest_cut_v4 as M
sys.path.insert(0, os.path.join(M.H, "..", "..", "..", "characters", "ruby_library", "runway")); import ruby_phone as RP
G, F, T, L0, N, SR, FPS, e3, C0 = M.G, M.F, M.T, M.L0, M.N, M.SR, 30, M.e3, M.C0; G.RUBY.append(1); G.RSAY[0] = "Oh, boy!"; ROOM = G.LIP0; t0 = T["call"][0]
K = int(round((L0["mmhm"] - t0 - 2) * .8)); FWD = list(range(0, 36)); BACK = list(range(18, 0, -1)); LEAD = (list(range(0, 20)) + BACK) * 3; ORDER = (LEAD[len(LEAD) - max(0, K - 36):] if K > 36 else []) + FWD[max(0, 36 - K):] + list(range(36, 58))      # she paints, blinks, takes the lipstick off, presses her lips: "Mm-hmm."
_c = {}; ART = C0.ART; YY, XX = np.mgrid[0:1920, 0:1080].astype(np.float32); MOUTH = (((XX - 472) / 84) ** 2 + ((YY - 572) / 58) ** 2)
def speak(im, code):
    """the lipstick is off her lips here: her own library mouths (the ones she talks with everywhere) over the take's shut one."""
    a = cv2.GaussianBlur((MOUTH < .92).astype(np.float32), (0, 0), 4)[..., None]; r = ART["base_" + code].astype(np.float32); ring = (MOUTH > .9) & (MOUTH < 1.1); r += np.median(im[ring].astype(np.float32), 0) - np.median(r[ring], 0); return np.clip(im * (1 - a) + r * a, 0, 255).astype(np.uint8)


def paints(g, bl=0, amp=1.):
    i = ORDER[min(len(ORDER) - 1, int(g * .8 + 1e-6))]; f = t0 + g; c = G.shape("mmhm", f) if G.on("mmhm", f, 0) else ""; c = c if c and i >= 36 else ""
    if (i, c) not in _c: _c[i, c] = speak(RP.wide(i, ROOM), c) if c else RP.wide(i, ROOM)
    return _c[i, c]


G.paints = paints; SLIP = 11                                       # the picture of the smear shot where the hand slips
def smear(g):
    i = int(74 + (g - SLIP) * .8 + 1e-6); z = 1 + .16 * e3((g - SLIP) / 5.) if g >= SLIP else 1 + .02 * g / SLIP; w = 720 / z; x = (720 - w) * .56; y = (1280 - w * 16 / 9) * .22; im = cv2.warpAffine(RP.frame(i), np.float32([[1080 / w, 0, -x * 1080 / w], [0, 1080 / w, -y * 1080 / w]]), (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    j = 12 * np.exp(-(g - SLIP) / 2.4) * (-1) ** g if g >= SLIP else 0; return G.jolt(im, -j, .4 * j) if abs(j) > .8 else im


def paying(f, g):
    """he refuses: the open hand goes up on "not". Four words more, $400 more."""
    w = G.wd("paying"); q = sum(f >= x for x in w); c = G.shape("paying", f) if G.on("paying", f, 2) else ""; up = f >= w[2] - 1; u = f - w[2] + 1; h = G.hit(f, w); G.vale("vale_turned", lean=6 * e3((g - 4) / 6.))
    if up: G.don("worry", c, lean=M.spring(u, -26) - 8 * h, sq=.02 * h - .03 * np.exp(-u / 4.))
    else: G.don("shock", c, lean=-12 * h + (16 * e3((f - w[2] + 5) / 4.) if f >= w[2] - 5 else 0), sq=.02 * h, look=(-10, 0) if g > 6 else (-6, 12), pup=10)
    h2 = G.hit(f, w, 4.); return G.line("paying", G.meter(G.STU(dx=G.B1.DX["worry"]) if up else G.STU(), 12600 + 100 * q, True, ray=q == 4, z=1 + .09 * h2 if h2 > .05 else 1.), f, "I am NOT paying!", G.ps("p6", "worry" if up else "shock", G.S.TWO))


def frame(f):
    a, d = T["paying"]
    if a <= f < a + d: g = f - a; g -= g % 2; G.CAMF[0] = f; G.NOW[0] = a + g; G.LIFE[0] = .011; return paying(a + g, g)
    a, d = T["smear"]; return smear(f - a) if a <= f < a + d else M.frame(f)


if __name__ == "__main__":
    print("%.2f s, Ruby's order %d pictures for %d" % (N / FPS, len(ORDER), T["call"][1] * .8)); bad = lambda: [(k, v[1]) for k, v in C0.BUB.items() if v[1] is None or v[1][0] < 18 or v[1][2] > 522 or v[1][3] > 720]
    if ARGS and ARGS[0] == "sheet":
        P = [cv2.resize(frame(f), (270, 480), interpolation=cv2.INTER_AREA) for f in [t0 + q for q in (60, 74, 78, 82, 86, 90, 94, 100)] + [T["paying"][0] + q for q in (2, 8, 12, 16, 20, 24, 32, 42)] + [T["dad"][0] + 8, T["what"][0] + 20, T["another"][0] + 10, T["another"][0] + 38, T["silence"][0] + 30, T["fee"][0] + 4, T["fee"][0] + 14, T["fee"][0] + 40]]; cv2.imwrite("/tmp/rv/g6.png", np.vstack([np.hstack(P[:8]), np.hstack(P[8:16]), np.hstack(P[16:])])); print(bad()); sys.exit()
    w = "/tmp/guest6.wav"; sf.write(w, M.mix(), SR); out = ARGS[0] if ARGS else "/tmp/Be_My_Guest_juodrastis.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", w, "-af", "loudnorm=I=-14.5:TP=-1.8:LRA=11,aresample=48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N): p.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    p.stdin.close(); p.wait(); print("bubbles", bad())
