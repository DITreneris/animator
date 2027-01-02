"""VOTE FOR HER: motion test of the hardest gag, 4 s at 24. The fan stands on the cafe's table; Vale presses it, it turns from Sofia to Zoe, her ponytail falls, the letters go out one by one, Z stays.
Zoe is Tomas's Runway take (order 59, 97 frames on magenta), her legs under the clip's edge are her library drawing.   UPTIMEZ_CANON=.. python3 wom_vote_fan_test.py <parts> <work> <sofia clip> <Sofia's frames> <out.mp4> <Zoe's clip frames>"""
import sys, os, math; AR = sys.argv[1:]; sys.argv = ["x"] + AR[:3]                       # the film (wom_vote_film_v1.py) imports this set
import wom_vote_stills_v1 as S, cv2, numpy as np, cairo, multiprocessing as mp
from wom_vote_stills_v1 import put, on, unmul, zoe, VP, PR, W, HH, C
cv2.setNumThreads(0)
WK, DV, N = AR[1], AR[3], 96; ez = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, u))); OFF = {l: 36 + 4 * i for i, l in enumerate("UPTIME")}; PRESS, T0, T1 = 18, 24, 36; TX, TY = 525, 1062
def lit(f):
    s = "".join(l for l in "UPTIME" if f < OFF[l] or f == OFF[l] + 2); return s + "Z"                          # each flickers once
def angle(f):                                                                                            # 1: at Sofia, 0: at us, -1: at Zoe
    if f < T0: return 1.
    u = (f - T0) / (T1 - T0)
    return 1 - 2 * ez(u) if u < 1 else -1 - .10 * math.sin((f - T1) * .9) * math.exp(-(f - T1) * .28)
def fan(c, a, turn, x, y, r=112):
    """props.fan seen from any side: a = 1 right .. -1 left; the head swivels on its stand."""
    s = 1 if a >= 0 else -1; b = min(1.06, abs(a)); rx = r * math.sqrt(max(0, 1 - (.70 * b) ** 2)); c.save(); c.translate(x, y); c.scale(s, 1); PR.fan(c, 46 * b, 0, rx, r, -62 * b - 1, (-34, 34, r * .55, r * 1.52), turn=turn * s, lw=8); c.restore()
    c.save(); PR.ell(c, x, y + r * 1.52, 96, 28); PR.fs(c, "#4B4753", 8); c.restore()
def button(c, x, y, down):
    """Vale's own button from his studio (vale_people_v1.button: brass ring, red cap), set into the fan's foot; down: how far the cap has gone in."""
    b = [int(v * 255) for v in VP.V.BRASS]; PR.ell(c, x, y + 9, 40, 15); PR.fs(c, "#%02X%02X%02X" % tuple(b), 5); PR.ell(c, x, y + down, 27, 13); PR.fs(c, "#E01F26", 5)
def bg(l): 
    if l not in S._c: S._c[l] = S.CAFE(l)
    return S._c[l].copy()
def table():
    if "tab" not in S._c:
        m = np.zeros((HH, W), np.uint8); cv2.ellipse(m, (524, 1501 - 402), (284, 82), 0, 0, 360, 255, -1); cv2.ellipse(m, (524, 1101 + 24), (284, 64), 0, 0, 360, 255, -1); cv2.rectangle(m, (240, 1098), (808, 1126), 255, -1); cv2.rectangle(m, (492, 1150), (556, 1900), 255, -1); S._c["tab"] = cv2.GaussianBlur(m, (0, 0), 1)[..., None] / 255.
    return S._c["tab"]
def wind(o, f, a):
    if abs(a) < .9: return
    s = 1 if a > 0 else -1
    def d(c):
        c.set_line_cap(1)
        for i in range(4):
            u = ((f * .085 + i * .27) % 1); x = TX + s * (120 + u * 150); y = 868 + i * 38 + 5 * math.sin(f * .6 + i); L = 46 * math.sin(math.pi * u) + 4; c.set_source_rgba(1, 1, 1, .75 * math.sin(math.pi * u)); c.set_line_width(5); c.move_to(x, y); c.curve_to(x + s * L * .3, y - 7, x + s * L * .7, y + 7, x + s * L, y); c.stroke()
    on(o, d)
SOF = tuple(float(v) for v in os.environ.get("SOF", "858,1738,.52").split(","))                              # her middle, her hem, her size
PAD = 220
def zkey(c):
    """a clip frame, keyed off the magenta and laid on zoe(0)'s own scale (PAD px of air each side); under the clip's lower edge her own library legs."""
    z = zoe(0); h, w = z.shape[:2]; c = c.astype(np.float32); m = np.minimum(c[..., 0], c[..., 2]) - c[..., 1]; m = cv2.GaussianBlur(m, (0, 0), .6); a = np.clip((1 - np.clip(m / np.median(m[:60]), 0, 1) - .12) / .80, 0, 1)
    n, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(a > .4)); a = a * cv2.dilate(np.uint8(l == 1 + st[1:, 4].argmax()), np.ones((5, 5))); M = np.median(c[:60].reshape(-1, 3), 0); A = a[..., None]; f = np.where(A > .05, (c - (1 - A) * M) / np.maximum(A, .05), 0).clip(0, 255)
    e = (a > .02) & (cv2.erode(np.uint8(a > .97), np.ones((5, 5))) == 0); v = f[..., 1] + 14; f[..., 0] = np.where(e & (f[..., 2] > v), np.minimum(f[..., 0], v), f[..., 0]); f[..., 2] = np.where(e & (f[..., 0] >= v - 1) & (f[..., 2] > v), v, f[..., 2])      # no magenta left in the outline
    s = 1.5 / 1.02; q = cv2.warpAffine(np.dstack([f * A, A]), np.float32([[s, 0, (-1010 + w * .51) / 1.02 + PAD], [0, s, -165 / 1.02]]), (w + 2 * PAD, h), flags=cv2.INTER_CUBIC); q[..., 3] = q[..., 3].clip(0, 1)
    p = np.zeros_like(q); za = z[..., 3:] / 255.; p[:, PAD:PAD + w] = np.dstack([z[..., :3] * za, za]); p[850:904] = p[904]; t = np.clip((np.arange(h) - 877) / 13., 0, 1)[:, None, None]; q = q * (1 - t) + p * t
    return np.uint8(np.dstack([(q[..., :3] / np.maximum(q[..., 3:], 1e-3)).clip(0, 255), q[..., 3] * 255]))
def zi(f):                                                                                              # which clip frame: she blinks, waits, the wind reaches her as the fan comes round
    if f <= 17: return f
    if f <= 30: return 17 + (f - 17) // 7
    i = f - 12; return i if i <= 74 else 50 + (i - 50) % BACK                                                         # the clip's second blink would end the test on shut eyes
BACK = 25
def zoew(f): return zkey(cv2.imread(AR[5] + "/%03d.png" % (zi(f) + 1)))
def head(body, n, y=470):                                                                                # another drawing's head on this body: same sheet, same place
    b = body.copy(); b[:y] = VP.who(n)[0][:y]; return b
def arms(body, press=False):
    """the sleeves from the table's back edge down to the wrists: they lie over the table with the palms, else the table cuts them and the hands come through it (Tomas, 30 Dec 18:28)."""
    m = np.zeros(body.shape[:2], np.uint8); m[766:, :360] = 255; p = np.array([[588, 752], [676, 676], [762, 670], [758, 715], [655, 803], [646, 780], [620, 752]])
    if press: cv2.fillPoly(m, [p], 255); m[:766] = 0
    else: m[766:, 670:] = 255
    a = body.copy(); a[..., 3] = np.uint8(a[..., 3] * (m / 255.)); return a
def frame(f, with_zoe=True, sof=None, mouth=None, zoe_=None, extra=None):
    """sof: another picture of Sofia; mouth: vale_mid / vale_open; zoe_: another picture of Zoe on zkey's canvas; extra(o): props on the table, under Zoe and Sofia."""
    l = lit(f); b = bg(l); o = b.copy(); p = f >= PRESS; body, hand, T = VP.who("vale_press" if p else "vale"); k = .64; dip = 0 if not p else int(round(5 * math.exp(-abs(f - 21) / 1.6))); bx = TX
    if f in (50, 51, 52) or mouth: body = head(body, mouth or "vale_blink")
    def lay(r, dy): put(o, r, bx, TY + (r.shape[0] - T) * k + dy, k)
    lay(body, 0); t = table(); o = np.uint8(o * (1 - t) + b * t); a = angle(f); on(o, lambda c: (fan(c, a, f * .83, TX - 2, 920, 100), button(c, 522, 1084, 7 * (dip > 1)))); lay(arms(body, p), 0); hl, hr = hand.copy(), hand.copy(); hl[:, 455:, 3] = 0; hr[:, :455, 3] = 0; lay(hl, 0); lay(hr, (dip - 3) if p else 0); wind(o, f, a)
    if extra: extra(o)
    if with_zoe: put(o, zoew(f) if zoe_ is None else zoe_, 232, 1935, .86)
    put(o, unmul(cv2.imread(DV + "/%03d.png" % f, -1)) if sof is None else sof, *SOF)
    if f >= 60: g = np.zeros((HH, W), np.float32); cv2.circle(g, (586, 446), 60, 1, -1); q = cv2.GaussianBlur(g, (0, 0), 42)[..., None] * (1.5 * math.exp(-(f - 60) / 3.5) + .25); o = np.uint8((o + q * np.array([60, 210, 80])).clip(0, 255))
    return o
def cam(o, z, cx, cy): return cv2.warpAffine(o, np.float32([[z, 0, 540 - cx * z], [0, z, 960 - cy * z]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
zoe(0); [VP.who(n) for n in ("vale", "vale_press", "vale_blink")]                                                # cut once, before the workers
def job(f): cv2.setNumThreads(1); cv2.imwrite(WK + "/%03d.png" % f, frame(f))
if __name__ == "__main__":
    if "BOARD" in os.environ: cv2.imwrite(S.OUT + "/s2.png", cam(frame(10, False), 1.42, 698, 1200)); cv2.imwrite(S.OUT + "/s7.png", frame(64)); sys.exit()      # the board's two cafe frames, on this same set
    ks = [int(x) for x in os.environ["ONLY_F"].split(",")] if "ONLY_F" in os.environ else range(N)
    with mp.get_context("fork").Pool(4) as p: p.map(job, ks, chunksize=4)
    if "ONLY_F" in os.environ: sys.exit()
    import soundfile as sf, subprocess                                                                      # made sounds: motor, press, six relays, one bell
    R = 48000; n = int(N / 24 * R); t = np.arange(n) / R; r = np.random.default_rng(3); no = r.standard_normal(n); lp = np.convolve(no, np.ones(90) / 90, "same") * 6; x = .030 * (np.sin(2 * np.pi * 118 * t) + .5 * np.sin(2 * np.pi * 236 * t)) + .05 * lp * (1 + .35 * np.sin(2 * np.pi * 19 * t)); ss = np.interp(t, [T0 / 24, (T0 + 6) / 24, T1 / 24], [1, .45, 1]); x *= ss
    def add(f, y): i = int(f / 24 * R); y = y[:n - i]; x[i:i + len(y)] += y
    e = lambda d, k: np.exp(-np.arange(int(d * R)) / R * k)
    add(21, .5 * e(.05, 90) * np.sin(2 * np.pi * 420 * np.arange(int(.05 * R)) / R))
    for i, l in enumerate("UPTIME"): m = int(.06 * R); add(OFF[l], .42 * e(.06, 110) * (r.standard_normal(m) * .5 + np.sin(2 * np.pi * (1500 - i * 110) * np.arange(m) / R)))
    m = int(1.4 * R); q = np.arange(m) / R; add(60, .30 * (np.sin(2 * np.pi * 1568 * q) * np.exp(-q * 4) + .5 * np.sin(2 * np.pi * 3136 * q) * np.exp(-q * 7) + .25 * np.sin(2 * np.pi * 4710 * q) * np.exp(-q * 10)))
    sf.write(WK + "/s.wav", np.clip(x, -.95, .95), R); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i", WK + "/%03d.png", "-i", WK + "/s.wav", "-vf", "scale=720:-2:out_color_matrix=bt709", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", AR[4]], check=True)
