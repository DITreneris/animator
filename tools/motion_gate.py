#!/usr/bin/env python3
"""Motion and silence gate for a rendered film (lesson 285, Prompt Telephone loop, 9 Dec: every static gate was
green and the film was dead: no mouths, frozen holds, 5.6 s of digital silence after the punchline).

  python3 tools/motion_gate.py FILM.mp4 [--cuts shots.json] [--hold NAME ...] [--max-still 30] [--silence-db -60] [--voice t0,t1,x,y,w,h ...]

M1 holds     the longest run of frames in which nothing moves (grain and line boil ignored: a boiling outline
             on a frozen pose is still a frozen pose). FAIL over --max-still frames
             (1 s at 30 fps). An insert of a still screen needs its own life (a cursor, a blink, a push-in).
M2 silence   no 100 ms window under --silence-db (digital zero reads as a dropout). FAIL on any.
M3 mouths    for each --voice (a line's start and end in seconds and its speaker's mouth box in 1080x1920 px):
             the box must change in at least 60 % of the line's frames. FAIL under. No --voice: reported as NOT RUN.
M4 acting    shot by shot, the camera's move taken out: how much of the time somebody ACTS, how much is only a WRIGGLE
             (a mouth, eyes, breath, a bob), how much is a pose that JUMPS with nothing between, how much is STILL.
             FAIL a shot of 1 s or more in which nobody acts for longer than 0.25 s, and a film that acts under 40 % of
             its time. --cuts [[name, start s, end s], ...] names the shots (without it they are found);
             --hold NAME lets one shot stand still because Tomas chose the pause: it is printed, never silent.
             It joins the per-shot check of hoodyz/motion.py (18 Nov) and two that were written in chats and lost
             (25 and 28 Dec). A green M1 is not animation: a film with 32 % acting passed it six times (lesson 323).
M5 sway      a painted figure that code BENDS (rules-motion 5g): the whole figure slides along one smooth curve, its feet stay, nothing
             comes out from behind anything. A drawn or filmed move never does that. Such frames are not ACT in M4 any more:
             *Mom Is Leaving* passed M4 at 0 of 14 shots while Tomas saw "labai daug lingavimo" (30 Dec).
             FAIL a shot that sways in 25 % of its frames or a film that sways in 8 %; from 10 % a shot is named: look at it.
             Measured: the refused cut 46 and 42 % in its worst two shots, 10 % of the film; the approved one 1 %; ten live clips 0-3 %.
Exit 1 on any FAIL. Self-test: python3 tools/motion_gate_test.py. Validate on a known failure: uptimez_pt_loop_v3.mp4 fails M1 and M2."""
import subprocess
import sys
import numpy as np

ACT_PX, ACT_AREA, JUMP_AREA = 9, 1.0, 1.5              # px of 1080 in 1/6 s; per cent of the picture; per cent of the picture
SWAY_SHOT, SWAY_FILM, SWAY_LOOK = .25, .08, .10            # share of the frames in which a figure is bent
SHOT_MIN, ACT_RUN, FILM_ACT = 1.0, .25, .40                 # s; s (one changed drawing alone already reads as .17); of the film


def frames(path, vf, w, h):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", vf + ",format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16)


def _shots(g, cuts):
    """the shots: from --cuts JSON ([[name, start s, end s], ...]), else found: a frame where a third of the picture changes at once and stays changed"""
    if cuts:
        import json
        return [(str(n), int(round(a * 30)), min(len(g), int(round(b * 30)))) for n, a, b in json.load(open(cuts, encoding="utf-8"))]
    at = [0] + [i for i in range(1, len(g)) if (np.abs(g[i].astype(int) - g[i - 1]) > 18).mean() > .34] + [len(g)]
    at = [at[0]] + [b for a, b in zip(at, at[1:]) if b - a > 4 or b == len(g)]
    return [("%02d" % (k + 1), a, b) for k, (a, b) in enumerate(zip(at, at[1:]))]


def bent(p, q):
    """M5: is some figure in picture q the one of picture p, only bent? Both 540x960 grey, 1/6 s apart.
    The camera is taken out; in every changed patch the corners are followed there and back. Bent: 88 % of them lie on ONE smooth curve (second degree in x and y),
    under 45 % on a plain shift (then it is carried or walks), under 20 % are lost (a real move hides and uncovers), and they go more than 4.4 px of 1080."""
    import cv2
    H, W = p.shape; K = lambda im, n, mask=None, gap=5, ql=.005: cv2.goodFeaturesToTrack(im, n, ql, gap, mask=mask); LK = lambda a, b, k, lv: cv2.calcOpticalFlowPyrLK(a, b, k, None, winSize=(21, 21), maxLevel=lv)
    k = K(p, 400, gap=10, ql=.01)
    if k is None: return False
    w, s, _ = LK(p, q, k, 3); ok = s[:, 0] == 1
    if ok.sum() >= 12:
        M, _ = cv2.estimateAffinePartial2D(k[ok], w[ok], ransacReprojThreshold=1.)
        if M is not None and abs(M[0, 0] - 1) < .12: p = cv2.warpAffine(p, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
    m = cv2.morphologyEx((cv2.absdiff(p, q) > 13).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); m[:125] = 0; m[:8] = m[-8:] = 0; m[:, :8] = m[:, -8:] = 0          # the top: a show's band
    n, lab, _, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((25, 25), np.uint8)))
    for j in range(1, n):
        here = lab == j
        if m[here].sum() < .008 * W * H: continue
        k = K(p, 500, here.astype(np.uint8) * 255)
        if k is None or len(k) < 80: continue
        w, s, _ = LK(p, q, k, 4); r, s2, _ = LK(q, p, w, 4); good = (s[:, 0] == 1) & (s2[:, 0] == 1) & (np.hypot(*(r - k)[:, 0].T) < 1)
        if good.mean() < .8: continue
        A, V = k[good][:, 0], (w - k)[good][:, 0]; u = np.hypot(*V.T) > .8
        if u.sum() < 80: continue
        A, V = A[u], V[u]; amp = np.percentile(np.hypot(*V.T), 90)
        if amp < 2.2: continue
        x, y = ((A - A.mean(0)) / 100).T; B = np.stack([np.ones_like(x), x, y, x * y, x * x, y * y], 1); tol = max(.6, .12 * amp)

        def fit(B):
            t = np.ones(len(B))
            for _ in range(12): r = np.hypot(*(V - B @ np.linalg.lstsq(B * t[:, None], V * t[:, None], rcond=None)[0]).T); t = np.maximum(r, .3) ** -.5
            return (r < tol).mean()
        if fit(B) >= .88 and fit(B[:, :1]) < .45: return True
    return False


def acting(path, cuts=None):
    """M4: what each frame does, shot by shot, with the camera's own move taken out (against 1/6 s earlier, so 12, 15 or 30 drawings a second read the same):
    ACT      a body, an arm, a head goes somewhere: more than ACT_AREA of the picture travels more than ACT_PX
    WRIGGLE  only something small: a mouth, eyes, breath, a bob, a pen
    JUMP     one picture replaced by another in a single drawing, nothing between them (a pose that snaps)
    STILL    nothing
    SWAY     a painted figure bent by code (bent()): it looks like ACT to any count of moving pixels, and is not"""
    import cv2
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", "fps=30,scale=270:480:flags=area", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    c = np.frombuffer(raw, np.uint8).reshape(-1, 480, 270, 3); g = [cv2.GaussianBlur(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), (0, 0), .8) for x in c]
    white = [cv2.morphologyEx(np.uint8((x.min(2) > 222)) * 255, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)) > 0 for x in c]                    # bubbles and captions are not acting
    big = frames(path, "fps=30,scale=540:960:flags=area", 540, 960).astype(np.uint8)
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)

    def unmoved(p, q):
        k = cv2.goodFeaturesToTrack(p, 260, .01, 6)
        if k is None: return p
        w, s, _ = cv2.calcOpticalFlowPyrLK(p, q, k, None); ok = s[:, 0] == 1
        if ok.sum() < 12: return p
        M, _ = cv2.estimateAffinePartial2D(k[ok], w[ok], ransacReprojThreshold=.6)
        return p if M is None or abs(M[0, 0] - 1) > .12 else cv2.warpAffine(p, M, (270, 480), borderMode=cv2.BORDER_REPLICATE)

    def change(i, j, th=13):
        r = unmoved(g[i], g[j]); d = cv2.morphologyEx(np.uint8(cv2.absdiff(r, g[j]) > th), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)); d[:5] = d[-5:] = 0; d[:, :5] = d[:, -5:] = 0; d[white[i] | white[j]] = 0
        return r, d
    rows = []
    for name, a, b in _shots(g, cuts):
        one = np.array([0.] + [change(i - 1, i)[1].mean() * 100 for i in range(a + 1, b)]); n = b - a; kind = np.zeros(n, int); jumps = []
        for i in range(1, n):
            near = np.r_[one[max(1, i - 5):i], one[i + 1:i + 6]]
            if one[i] > JUMP_AREA and (not len(near) or near.max() < .3 * one[i]): jumps.append(i)
        for i in range(1, n):
            p = max(0, i - 5); r, d = change(a + p, a + i); f = dis.calc(r, g[a + i], None); m = np.hypot(f[..., 0], f[..., 1]); go = ((m > ACT_PX * 270 / 1080) & (cv2.dilate(d, np.ones((5, 5), np.uint8)) > 0)).mean() * 100
            kind[i] = 3 if any(p < j <= i for j in jumps) else 2 if go > ACT_AREA else 1 if d.mean() * 100 > .05 else 0
            if kind[i] in (1, 2) and i >= 5 and bent(big[a + i - 5], big[a + i]): kind[i] = 4
        if n > 1: kind[0] = kind[1]
        run = best = 0
        for k in kind: run = run + 1 if k == 2 else 0; best = max(best, run)
        rows.append((name, a, b, [float((kind == k).mean()) for k in range(5)], best, [(a + j) / 30 for j in jumps]))
    return rows


def acting_report(rows, holds=()):
    """FAIL a shot of SHOT_MIN s or more whose longest stretch of ACT is under ACT_RUN s; FAIL the film when ACT is under FILM_ACT of it"""
    bad = []; tot = sum(b - a for _, a, b, *_ in rows); S = [sum(r[3][k] * (r[2] - r[1]) for r in rows) / tot for k in range(5)]
    print("M4_acting   shot        time            act  wriggle  jump  still  sway   longest act")
    for name, a, b, s, run, jumps in rows:
        f = (b - a) / 30 >= SHOT_MIN and run / 30 < ACT_RUN; held = f and name in holds; f = f and not held; bad += [name] * f
        print("            %-10s %5.2f-%5.2f s  %4.0f %%  %4.0f %%  %3.0f %%  %3.0f %%  %3.0f %%   %.2f s%s%s" % (name, a / 30, b / 30, 100 * s[2], 100 * s[1], 100 * s[3], 100 * s[0], 100 * s[4], run / 30, "  FAIL nobody moves" if f else "  HELD on his word" if held else "", "  snaps at " + ", ".join("%.2f" % j for j in jumps) if jumps else ""))
    film = S[2] >= FILM_ACT; ok = film and not bad
    print("M4_acting   %s  the film: act %.0f %% (%.0f needed), wriggle %.0f %%, jumps %.0f %%, still %.0f %%; %d of %d shots fail" % ("OK  " if ok else "FAIL", 100 * S[2], 100 * FILM_ACT, 100 * S[1], 100 * S[3], 100 * S[0], len(bad), len(rows)))
    share = [(r[0], r[1], r[2], r[3][4]) for r in rows]; sw = [q for q in share if q[3] >= SWAY_SHOT and q[3] * (q[2] - q[1]) >= 8 and q[0] not in holds]; look = [q for q in share if q[3] >= SWAY_LOOK and q not in sw]; good = not sw and S[4] < SWAY_FILM
    names = lambda w: ", ".join("%s %.2f s %.0f %%" % (n, a / 30, 100 * v) for n, a, b, v in w)
    print("M5_sway     %s  a figure is bent by code in %.0f %% of the film (under %.0f)%s%s" % ("OK  " if good else "FAIL", 100 * S[4], 100 * SWAY_FILM, "; it sways: " + names(sw) if sw else "", "; look at: " + names(look) if look else ""))
    return ok and good


def main(argv):
    path = argv[0]
    max_still, sil_db, voices, cuts, holds = 30, -60.0, [], None, []
    i = 1
    while i < len(argv):
        if argv[i] == "--max-still":
            max_still = int(argv[i + 1]); i += 2
        elif argv[i] == "--silence-db":
            sil_db = float(argv[i + 1]); i += 2
        elif argv[i] == "--voice":
            voices.append([float(v) for v in argv[i + 1].split(",")]); i += 2
        elif argv[i] == "--cuts":
            cuts = argv[i + 1]; i += 2
        elif argv[i] == "--hold":
            holds.append(argv[i + 1]); i += 2
        else:
            raise SystemExit("unknown argument " + argv[i])
    fps = 30.0
    fail = False
    fr = frames(path, "scale=27:48:flags=area", 27, 48)             # grain averages out at this size
    still = np.zeros(len(fr) - 1, bool)                                # frame f+1 is "still" when it repeats one of
    for j in range(1, len(fr)):                                        # the 8 frames before it: a frozen pose whose
        lo = max(0, j - 8)                                             # outline boils (3 seeds at 12 fps) only cycles
        still[j - 1] = min(int(np.abs(fr[j] - fr[q]).max()) for q in range(lo, j)) <= 6   # through the same pictures
    best = run = start = 0
    at = 0
    for j, s in enumerate(still):
        if s:
            if run == 0:
                start = j
            run += 1
            if run > best:
                best, at = run, start
        else:
            run = 0
    ok = best <= max_still
    fail |= not ok
    print("M1_holds    %s  longest still run %d frames at %.2f s (limit %d); %.0f %% of all frames still"
          % ("OK  " if ok else "FAIL", best, at / fps, max_still, 100 * still.mean()))
    if not subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", path], capture_output=True).stdout.strip():
        print("M2_silence  NOT RUN (no sound track)")
    else:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        a = np.frombuffer(raw, np.float32)
        w = 4800
        lv = np.array([20 * np.log10(np.sqrt((a[j:j + w] ** 2).mean()) + 1e-9) for j in range(0, len(a) - w, w // 2)])
        n = int((lv < sil_db).sum())
        fail |= n > 0
        print("M2_silence  %s  %d of %d windows under %.0f dB; quietest %.1f dB at %.2f s"
              % ("OK  " if n == 0 else "FAIL", n, len(lv), sil_db, lv.min(), lv.argmin() * 0.05))
    if not voices:
        print("M3_mouths   NOT RUN (no --voice given)")
    for t0, t1, x, y, bw, bh in voices:
        m = frames(path, "trim=%f:%f,setpts=PTS-STARTPTS,crop=%d:%d:%d:%d" % (t0, t1, bw, bh, x, y), int(bw), int(bh))   # setpts: without it ffmpeg pads the line with copies of its first frame from 0 s (found 9 Dec: every line after the first read 0-4 %)
        ch = ((np.abs(np.diff(m, axis=0)) > 20).mean(axis=(1, 2)) > 0.01).mean() * 100 if len(m) > 1 else 0.0
        ok = ch >= 60
        fail |= not ok
        print("M3_mouths   %s  %.2f-%.2f s: the mouth box changes in %.0f %% of frames (60 needed)"
              % ("OK  " if ok else "FAIL", t0, t1, ch))
    fail |= not acting_report(acting(path, cuts), holds)
    print("MOTION GATE:", "FAIL" if fail else "PASS")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
