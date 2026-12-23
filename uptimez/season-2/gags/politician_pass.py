"""Reusable gag "Two of him" (Tomas 23 Dec 15:00): the politician crosses the picture blue, comes back red; whoever stands there notices. Any place, 4.8 s, a loop, no words.
    from politician_pass import passes;  passes(before, after, "out.mp4", feet=1640, k=1.2)
before / after = the place (BGR 1080x1920) with the witness calm / with the witness who has seen it; front = an optional BGRA layer that he passes behind (a counter, a table).
    E02_DIR=... E02_CUT=... python3 politician_pass.py  -> /tmp/pol/pass_{kiosk,dentist}.mp4"""
import os, sys, subprocess, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "..", "characters", "politician"); STEP = 55          # px of ground per drawing at k = 1: the shoe on the ground does not slide


def sprite(s, n, k):
    i = cv2.imread(os.path.join(D, "walk_%s_%02d.png" % (s, n)), -1).astype(np.float32); i[..., :3] *= i[..., 3:] / 255; return cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)


def over(im, c, x, y):
    h, w = c.shape[:2]; a0, a1, b0, b1 = max(0, x), min(im.shape[1], x + w), max(0, y), min(im.shape[0], y + h)
    if a1 > a0 and b1 > b0:
        q = c[b0 - y:b1 - y, a0 - x:a1 - x]; im[b0:b1, a0:a1] = im[b0:b1, a0:a1] * (1 - np.clip(q[..., 3:] / 255, 0, 1)) + q[..., :3]
    return im


def frames(before, after, feet=1640, k=1.2, front=None, on=3, beat=0):
    """one drawing every `on` frames (3 = 10 a second); beat = frames the witness is left alone after each crossing."""
    P = {(s, n): sprite(s, n, k) for s in "RL" for n in range(1, 9)}; h, w = P["R", 1].shape[:2]; st = round(STEP * k); W, HH = before.shape[1], before.shape[0]; N = (W + w) // st + 1; fr = None if front is None else np.dstack([front[..., :3] * (front[..., 3:] / 255.), front[..., 3]]).astype(np.float32)
    for s, bg in (("R", before), ("L", after)):
        for j in range(N):
            x = -w + j * st if s == "R" else W - j * st; im = bg[..., :3].astype(np.float32).copy(); sh = np.zeros((HH, W), np.uint8); cv2.ellipse(sh, (int(x + w / 2), feet - 6), (int(175 * k), int(17 * k)), 0, 0, 360, 90, -1); im *= 1 - cv2.GaussianBlur(sh, (0, 0), 8)[..., None] / 255.; over(im, P[s, j % 8 + 1], x, feet - h)
            im = im if fr is None else over(im, fr, 0, 0); im = np.clip(im, 0, 255).astype(np.uint8)
            for _ in range(on):
                yield im
        for _ in range(beat):
            yield bg[..., :3]


def turns(before, after, feet=1640, k=1.2, stop=540, front=None, on=4, hold=(2, 1, 3, 9, 6, 2, 1, 2)):
    """the second gag, "Caught": he comes in blue, stops at x = stop, turns through the half and half (teeth), goes back out red. hold = drawings each of the turn's eight poses stays."""
    rd = lambda n: (lambda i: cv2.resize(np.dstack([i[..., :3] * (i[..., 3:] / 255.), i[..., 3]]).astype(np.float32), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC))(cv2.imread(os.path.join(D, n + ".png"), -1)); R, L = [[rd("smile_%s_%02d" % (s, n)) for n in range(1, 7)] for s in "RL"]; T = [rd("turn_%02d" % n) for n in range(1, 9)]
    h, w = T[0].shape[:2]; W, HH = before.shape[1], before.shape[0]; st = 75 * k; N = int((stop + w / 2) // st) + 1; fr = None if front is None else np.dstack([front[..., :3] * (front[..., 3:] / 255.), front[..., 3]]).astype(np.float32)
    Q = [(R[(j - N) % 6], stop - (N - j) * st, before) for j in range(N)] + [(T[i], stop, before if i < 3 else after) for i in range(8) for _ in range(hold[i])] + [(L[j % 6], stop - j * st, after) for j in range(1, N + 1)]
    for c, cx, bg in Q:
        im = bg[..., :3].astype(np.float32).copy(); sh = np.zeros((HH, W), np.uint8); cv2.ellipse(sh, (int(cx), feet - 6), (int(150 * k), int(16 * k)), 0, 0, 360, 90, -1); im *= 1 - cv2.GaussianBlur(sh, (0, 0), 8)[..., None] / 255.; over(im, c, int(cx - w / 2), int(feet - h + 6 * k)); im = im if fr is None else over(im, fr, 0, 0); im = np.clip(im, 0, 255).astype(np.uint8)
        for _ in range(on):
            yield im


def passes(before, after, out, size=(720, 1280), how=None, **q):
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "%dx%d" % (before.shape[1], before.shape[0]), "-r", "30", "-i", "-", "-vf", "scale=%d:%d:out_color_matrix=bt709" % size, "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE); n = 0
    for f in (how or frames)(before, after, **q):
        p.stdin.write(np.ascontiguousarray(f).tobytes()); n += 1
    p.stdin.close(); p.wait(); return n / 30


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(H, "..", "episodes", "inserts", "word-of-mouth")); sys.argv = sys.argv[:1]; import wom_toothgate_board_v1 as T
    print("kiosk", passes(T.street([], 9), T.street([], 15), "/tmp/pol/pass_kiosk.mp4"))
    print("kiosk, caught", passes(T.street([], 9), T.street([], 15), "/tmp/pol/caught_kiosk.mp4", how=turns, stop=300))
    A, P = T.A, T.P; y = 1330

    def room(cell, face):
        im = A.zoom(cv2.resize(cv2.imread(os.path.join(A.DENT, "gemini", "27b_front_room.jpg")), (1080, 1920), interpolation=cv2.INTER_AREA), 0, 330, 1080 * .88); t = P.who(cell); im = A.put(im, t[0], .98, 512, t[2], (540, 1210))

        def fn(c):
            for y0, h, col in ((1206, 50, (.95, .95, .93)), (1256, 250, (.17, .50, .49))):
                c.rectangle(230, y0, 620, h); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(.13, .09, .09); c.set_line_width(8); c.stroke()
        im = A.ink(im, fn); return A.put(im, t[1], .98, 512, t[2], (540, 1210))
    print("dentist", passes(room("otto", 0), room("otto_price", 0), "/tmp/pol/pass_dentist.mp4", feet=1720, k=1.25))
