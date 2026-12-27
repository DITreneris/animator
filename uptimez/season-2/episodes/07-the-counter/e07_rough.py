"""E07 The Counter: the film. The new order (Tomas, 27 Dec 17:28, 17:37): cannon | A: Pam alone makes the number | hands, Father sees them | B: "Who are all these people?" "Pam." | end: "Move over."
A and B are moved here (12 drawings a second); the clips come from their own scripts.
  python3 e07_rough.py <folder with cannon.mp4 hands.mp4 end.mp4> <out.mp4> [stills dir]
Make the three first: e07_shot1_clip.py, e07_shot6_clip.py, e07_shot8_clip.py (their sound, /tmp/e07/clip{2,3,4}_cut.wav, is used again)."""
import sys, os; SRC, DST = sys.argv[1:3]; ST = sys.argv[3] if len(sys.argv) > 3 else None; sys.argv = ["x", "x", "x"]
import e07_shot6_clip, e07_board_v5 as B, e07_shot1_clip as A, cv2, numpy as np, subprocess, soundfile as sf, cairo, re
from scipy import signal
M = B.M; P, S, kit, IM, EN = M.P, M.S, M.P.kit, A.IM, M.EN; FPS, TF, SR = 24, 12, 48000; ENDS = {"a": 1.75, "b": 4.50}
VO = {n: sf.read(os.path.join(P.HERE, "voices", n + ".wav")) for n in ("4_laptop", "5a_father", "5b_robot")}
SAY = {"a": [("4_laptop", .37), ("4_laptop", 1.07)], "b": [("5a_father", .42), ("5b_robot", 3.02)]}; TAPS = {"a": [.35, 1.05], "b": [.20, 3.70]}; FROM = {"a": 1000, "b": 1002}; ARM = 2.86          # the robot's arm goes up, then the name
A.SAY.clear(); A.SAY["5a_father"] = SAY["b"][0][1]; A.V = VO; LIP = A.lips("5a_father")
ease = lambda x: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, x))); long = lambda n: len(VO[n][0]) / VO[n][1]; said = lambda p, n, t, tail: any(m == n and q - .06 <= t < q + long(n) + tail for m, q in SAY[p])


def finger(p, t):
    """radians: up before each tap, down on it"""
    n = min((q - t for q in TAPS[p] if q - t > -.04), default=9); return (-.12 if n > .21 else -.24) if .04 < n < .30 else .03 if min((abs(q - t) for q in TAPS[p]), default=9) < .06 else -.03          # up, higher, down on it, off


def loud(t): v, r = VO["5b_robot"]; i = int((t - SAY["b"][1][1] + .05) * r); return float(np.sqrt(np.mean(v[max(0, i):i + r // 14] ** 2)) / np.sqrt(np.mean(v ** 2))) if 0 <= i < len(v) else 0.0


def dad_says(im, code):
    hx, hy = EN.HEAD["at"]; s = EN.DAD["s"]; x, y = S.to540((hx, hy + 16.4), B.WIDE); a = np.dstack([im, np.full((1920, 1080), 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(f)
    c.translate(2 * x, 2 * y); z = 2.75 * B.WIDE[2] / 2.6; c.scale(z, z); IM.mouth(kit.Ctx(c, 0), 0, 0, code, EN.DC.SKIN_F, erase=(16, 8)); f.flush(); return a[..., :3].copy()


def frame(p, d):
    t = d / TF + 1e-6; n = "{:,}".format(FROM[p] + 1 * (p == "b") + sum(t >= q for q in TAPS[p]))
    M.hit(min((t - q for q in TAPS[p] if t >= q), default=9))
    if p == "a": return B.beat2(n, finger(p, t), "MENTIONED." if said(p, "4_laptop", t, .05) else "MENTIONS")
    look = (-.9, .9) if t < 2.5 else (-1.1, -.1) if t < 2.95 else (-1.2, .1) if t < 3.75 else (-.9, .9)          # the screen; the robot; her; the screen: there is no crowd
    arm = None if t < ARM else .62 - 1.0 * (1 - ease((t - ARM) / .20)); rl = (1.0, -.1) if t < ARM - .1 else (.8, .1); say = "dad" if said(p, "5a_father", t, .15) else "robot" if said(p, "5b_robot", t, .75) else None
    rm = S.rp.dq.rm; old = rm.robot; rm.robot = lambda *a, **kw: old(*a, **{**kw, "talk": min(1, .55 * loud(t))})
    try: im = B.beat4(say, arm, n, look, (.7, .6) if t < 3.1 or t > 3.5 else (-1, .1), rl, finger(p, t))
    finally: rm.robot = old
    return dad_says(im, LIP[d]) if d in LIP else im


def middle(p, out):
    e = subprocess.Popen("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 12 -i - -r 24 -c:v libx264 -crf 15 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709".split() + [out], stdin=subprocess.PIPE)
    for d in range(round(ENDS[p] * TF)):
        im = frame(p, d); e.stdin.write(cv2.cvtColor(im, cv2.COLOR_BGR2RGB).tobytes())
        if ST: os.makedirs(ST, exist_ok=True); cv2.imwrite(ST + "/%s%03d.jpg" % (p, d), cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA))
    e.stdin.close(); e.wait()


def wav(p): a, r = sf.read(p, always_2d=True); a = a.mean(1); return a if r == SR else signal.resample_poly(a, SR, r)


def slam():
    """blinds let go: a run of slats, then the rail on the sill"""
    rng = np.random.default_rng(3); o = np.zeros(int(.6 * SR))
    for i, q in enumerate(np.linspace(0, .23, 11)): n = int(.018 * SR); j = int(q * SR); o[j:j + n] += signal.sosfilt(signal.butter(2, (1800, 6500), "band", fs=SR, output="sos"), rng.normal(0, 1, n)) * np.exp(-np.arange(n) / (.004 * SR)) * (.35 + .04 * i)
    n = int(.25 * SR); t = np.arange(n) / SR; j = int(.25 * SR); o[j:j + n] += np.sin(2 * np.pi * 120 * t) * np.exp(-t / .045) * 1.1 + signal.sosfilt(signal.butter(2, (500, 4000), "band", fs=SR, output="sos"), rng.normal(0, 1, n)) * np.exp(-t / .02) * 1.2; return o / np.abs(o).max() * .5


def sound(lens):
    c3 = wav("/tmp/e07/clip3.wav"); tick = c3[int(15 / 24 * SR):int(20 / 24 * SR)]; tick = tick / np.abs(tick).max() * np.linspace(1, 0, len(tick)) ** 2 * .22; mid = {}
    for p in "ab":
        m = mid[p] = np.zeros(int(ENDS[p] * SR))
        for q in TAPS[p]: j = int((q - .02) * SR); m[j:j + len(tick)] += tick[:len(m) - j]
        for n, q in SAY[p]: v, r = VO[n]; v = np.tanh(signal.resample_poly(v, SR, r) * 1.95) * .62; j = int(q * SR); m[j:j + len(v)] += v[:len(m) - j]
    hands = wav("/tmp/e07/clip3_cut.wav"); b = slam(); j = int(float(open("/tmp/e07/fall.txt").read()) * SR); b = b[:len(hands) - j]; hands[j:j + len(b)] += b
    parts = [wav("/tmp/e07/clip2_cut.wav"), mid["a"], hands, mid["b"], wav("/tmp/e07/clip4_cut.wav") * 1.6]; out = []
    for a, l in zip(parts, lens): n = round(l * SR); a = np.pad(a[:n], (0, max(0, n - len(a)))); r = 240; a[:r] *= np.linspace(0, 1, r); a[-r:] *= np.linspace(1, 0, r); out.append(a)
    out = np.concatenate(out); N = len(out); t = np.arange(N) / SR; m = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(P.HERE, "../../music-bank/ruby/good-morning-ruby-theme-a.mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
    on = sum(lens[:4]) + 1.35; i = np.arange(N); m = m[4 * SR:]; m = np.where(i < on * SR, m[i % len(m)], m[(i - N) % len(m)]); m = m / np.sqrt(np.mean(m ** 2)) * 10 ** (-33 / 20); off = sum(lens[:3]) - .55          # over the seam the tune runs on: the end plays the bars before the start. No music from the blinds to the end of "Move over."
    m *= np.clip((off - t) / .08, 0, 1) + np.clip((t - on) / .5, 0, 1); room = signal.sosfilt(signal.butter(2, 900, "low", fs=SR, output="sos"), np.random.default_rng(7).normal(0, 1, N)); out = out + m + room / room.std() * 10 ** (-58 / 20)
    sf.write("/tmp/e07/rough.wav", np.stack([out, out], 1) * .8, SR)


if __name__ == "__main__":
    if not os.environ.get("E07_KEEP"): middle("a", SRC + "/a.mp4"); middle("b", SRC + "/b.mp4")
    F = [SRC + "/%s.mp4" % n for n in ("cannon", "a", "hands", "b", "end")]; lens = [int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",")) / FPS for f in F]; sound(lens); print("cuts", [round(sum(lens[:i]), 2) for i in range(6)])
    q = subprocess.run(["ffmpeg", "-i", "/tmp/e07/rough.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", q)[-1]); g = -15 - lufs
    subprocess.run(["ffmpeg", "-v", "error", "-y", *sum((["-i", f] for f in F), []), "-i", "/tmp/e07/rough.wav", "-filter_complex", "[0:v][1:v][2:v][3:v][4:v]concat=n=5:v=1:a=0[v];[5:a]volume=%.2fdB,alimiter=limit=0.6:level=0[a]" % g, "-map", "[v]", "-map", "[a]", "-r", "24", "-c:v", "libx264", "-crf", os.environ.get("E07_CRF", "18"), "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", DST], check=True)
