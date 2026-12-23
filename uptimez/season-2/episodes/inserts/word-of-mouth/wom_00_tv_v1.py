"""Word of Mouth #0: what Vale's TV shows, from E02 Risen (his ask, 23 Dec): Don close "UptimeZ found me.", then E02's 7a, where the window behind him
falls, with a new line on it, "If it found me, it can find you.", and only after a silence; Ruby's "We'll be right back."; the signal breaks and the show is back as if nothing.
    E02_DIR=<.../episodes/02-risen of branch uptimez-s2-e02-board> E02_CUT=<E02_juodrastis_v15.mp4> KOKORO_DIR=... python3 wom_00_tv_v1.py
    -> board/wom_00_tv.mp4 (1080x608, 30 fps, high quality) and board/wom_00_tv.wav (E02's own sound of 7a). Lips: e02_lips (phonemes)."""
import os, sys, shutil, subprocess, cv2, cairo, numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); D, CUT = os.environ["E02_DIR"], os.environ["E02_CUT"]; OUT = os.path.join(H, "board"); sys.path.insert(0, D); sys.argv = [sys.argv[0], "/tmp/e2/sk"]
A7 = 39.1                                                                                                            # 7a in E02 v15
import e02_sketches_v2 as E, e02_lips as LP, e02_show_look as LK
FPS, C2, L2, HOLD = 30, 48, .06, 48                                                                                            # cam 2 from frame 48; line 2 starts .06 s into it
for n, f, s in (("w1", "don_uptimez_found_me", "Uptime Zee found me."), ("w2", "don_if_it_found_me", "If it found me it can find you.")):
    shutil.copy(os.path.join(H, "voices00", f + ".wav"), os.path.join(D, "voices", n + ".wav")); LP.SAID[n] = [s]
LP.MOUTH["don_w"] = (860, 909, 74, 40, 2.55, .74, None); LN = {"w1": LP.Line("w1", .12), "w2": LP.Line("w2", C2 / FPS + L2)}
cap = cv2.VideoCapture(CUT); cap.set(cv2.CAP_PROP_POS_FRAMES, round(A7 * 24) + 1); foot = []
while True:
    ok, f = cap.read()
    if not ok:
        break
    foot.append(f)


def strap(im, text, tag=None):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 608); c = cairo.Context(s); c.select_font_face("Inter", 0, 1); c.set_font_size(47)
    if tag is None:                                                                                                  # cam 2: E02's wall screen and clock are cut by the 16:9 crop; a title bar closes them
        c.set_source_rgb(.68, .06, .12); c.rectangle(0, 0, 1080, 17); c.fill(); c.set_source_rgb(.86, .62, .12); c.rectangle(0, 17, 1080, 3); c.fill()
    else:
        c.set_source_rgb(.78, .06, .15); c.rectangle(34, 28, 128, 54); c.fill(); c.set_font_size(38); c.set_source_rgb(1, 1, 1); c.move_to(52, 69); c.show_text("LIVE"); c.set_font_size(47)
    if text:                                                                                                         # low, and Ruby's own line to the right of her: her mouth stays free
        x, y, h = (30, 512, 74) if tag else (330 if text.startswith("We") else 30, 534, 66); c.set_font_size(47 if tag else 44); w = c.text_extents(text).x_advance
        c.set_source_rgb(.99, .98, .94); c.rectangle(x, y, w + 52, h); c.fill(); c.set_source_rgb(.78, .06, .15); c.rectangle(x, y, 10, h); c.fill(); c.set_source_rgb(.10, .08, .10); c.move_to(x + 28, y + h * .73); c.show_text(text)
    return LP.over(im, s)


close = {}


def cam1(code, line):
    if (code, line) not in close:
        im = LP.say(E.calm[..., :3], "don", *code); close[(code, line)] = strap(cv2.resize(im[566:566 + 428, 320:1080], (1080, 608), interpolation=cv2.INTER_CUBIC), line, 1)
    return close[(code, line)]


def tv(f):
    t = f / FPS
    if f < C2:
        return cam1(LN["w1"].at(t), "UptimeZ found me." if f >= 2 else "")
    r = (f - C2) / FPS; u = r * .7 if r < 1.97 else min(1.379, 1.379 + (r - 1.97) * .02) if r < 1.42 + HOLD / FPS else r - HOLD / FPS               # the line is said to its end, the picture waits a second, and then it falls
    k = min(int(u * 24 + 1e-6), len(foot) - 1); im = cv2.resize(foot[k], (1080, 1920), interpolation=cv2.INTER_CUBIC); code = LN["w2"].at(t) if r < 2.0 else ("", 1.0)
    im = LP.say(im, "don_w", *code) if code[0] else im
    return strap(im[400:1008], "If it found me, it can find you." if u < 1.95 else "We'll be right back." if 2.62 <= u < 4.25 else "")


if __name__ == "__main__":
    N = C2 + HOLD + int(len(foot) / 24 * FPS) + 1; enc = lambda n: ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x608", "-r", "30", "-i", "-", "-c:v", "libx264", "-qp", "8", "-pix_fmt", "yuv444p", os.path.join(OUT, n)]
    p = subprocess.Popen(enc("wom_00_tv.mp4"), stdin=subprocess.PIPE); grid = []
    for f in range(N + 1):                                                                                            # the last frame: Don close, grinning, no line (the film's end and the way back to frame 0)
        i = tv(f) if f < N else cam1(("", 1.0), ""); p.stdin.write(i.tobytes()); grid += [cv2.resize(i, (540, 304))] if f % 9 == 0 or f == N else []
    p.stdin.close(); p.wait(); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(A7), "-i", CUT, "-ac", "1", "-ar", "48000", os.path.join(OUT, "wom_00_tv.wav")], check=True)
    grid += [np.zeros_like(grid[0])] * (-len(grid) % 5); cv2.imwrite("/tmp/tvg.png", np.vstack([np.hstack(grid[i:i + 5]) for i in range(0, len(grid), 5)])); print(N + 1, "frames; footage", len(foot))
