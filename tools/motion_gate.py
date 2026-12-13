#!/usr/bin/env python3
"""Motion and silence gate for a rendered film (lesson 285, Prompt Telephone loop, 9 Dec: every static gate was
green and the film was dead: no mouths, frozen holds, 5.6 s of digital silence after the punchline).

  python3 tools/motion_gate.py FILM.mp4 [--max-still 30] [--silence-db -60] [--voice t0,t1,x,y,w,h ...]

M1 holds     the longest run of frames in which nothing moves (grain and line boil ignored: a boiling outline
             on a frozen pose is still a frozen pose). FAIL over --max-still frames
             (1 s at 30 fps). An insert of a still screen needs its own life (a cursor, a blink, a push-in).
M2 silence   no 100 ms window under --silence-db (digital zero reads as a dropout). FAIL on any.
M3 mouths    for each --voice (a line's start and end in seconds and its speaker's mouth box in 1080x1920 px):
             the box must change in at least 60 % of the line's frames. FAIL under. No --voice: reported as NOT RUN.
Exit 1 on any FAIL. Validate on a known failure: uptimez_pt_loop_v3.mp4 fails M1 and M2."""
import subprocess
import sys
import numpy as np


def frames(path, vf, w, h):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", vf + ",format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16)


def main(argv):
    path = argv[0]
    max_still, sil_db, voices = 30, -60.0, []
    i = 1
    while i < len(argv):
        if argv[i] == "--max-still":
            max_still = int(argv[i + 1]); i += 2
        elif argv[i] == "--silence-db":
            sil_db = float(argv[i + 1]); i += 2
        elif argv[i] == "--voice":
            voices.append([float(v) for v in argv[i + 1].split(",")]); i += 2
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
    print("MOTION GATE:", "FAIL" if fail else "PASS")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
