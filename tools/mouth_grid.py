#!/usr/bin/env python3
"""Every frame of every spoken line, cut to the mouth, with the sound under it (rules-lipsync 4b, lesson 333). It judges nothing: look at the sheet.

  python3 mouth_grid.py FILM.mp4 --voice NAME,t0,t1,x,y,w,h [--voice ...] [--out DIR] [--cols 16]

The box is in the film's own pixels, wider than the mouth (nose to chin). Two frames before the line and five after it are shown too: the mouth must be shut there.
One PNG per NAME up to the first '_' (ruby_pol, ruby_who -> ruby.png). The green bar is the loudness of the film's sound at that frame, with the music in it."""
import argparse, os, subprocess, cv2, numpy as np


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("film"); p.add_argument("--voice", action="append", required=True); p.add_argument("--out", default="."); p.add_argument("--cols", type=int, default=16); a = p.parse_args()
    cap = cv2.VideoCapture(a.film); fps, n = cap.get(cv2.CAP_PROP_FPS), int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); SR = 48000
    snd = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", a.film, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); loud = np.array([np.sqrt((snd[int(k * SR / fps):int((k + 1) * SR / fps)] ** 2).mean() + 1e-12) if int(k * SR / fps) < len(snd) else 0 for k in range(n)])
    L = []
    for v in a.voice: q = v.split(","); L.append((q[0], round(float(q[1]) * fps), round(float(q[2]) * fps), *map(int, q[3:7])))
    want = {}
    for name, k0, k1, x, y, w, h in L:
        for k in range(k0 - 2, k1 + 5): want.setdefault(k % n, []).append((name, k))
    cell = {}; box = {l[0]: l[3:] for l in L}; W = 140
    for i in range(n):
        if not cap.grab(): break
        if i not in want: continue
        f = cap.retrieve()[1]
        for name, k in want[i]:
            x, y, w, h = box[name]; c = f[y:y + h, x:x + w]; c = cv2.resize(c, (W, max(1, W * h // w)), interpolation=cv2.INTER_AREA if w > W else cv2.INTER_CUBIC); cell[name, k] = c
    sheets = {}
    for name, k0, k1, x, y, w, h in L:
        r = []
        for k in range(k0 - 2, k1 + 5):
            c = cell.get((name, k)); c = np.zeros((max(1, W * h // w), W, 3), np.uint8) if c is None else c; s = np.full((46, W, 3), 255, np.uint8); v = min(1., loud[k % n] / (loud.max() * .8 + 1e-9)); on = k0 <= k < k1
            cv2.rectangle(s, (0, 45), (W - 2, 45 - int(v * 27)), (80, 160, 60) if on else (200, 200, 200), -1); cv2.putText(s, str(k), (3, 14), 0, .42, (0, 0, 0) if on else (150, 150, 150), 1); r.append(np.vstack([c, s]))
        while len(r) % a.cols: r.append(np.full_like(r[0], 255))
        g = np.vstack([np.hstack(r[j:j + a.cols]) for j in range(0, len(r), a.cols)]); t = np.full((30, g.shape[1], 3), 235, np.uint8); cv2.putText(t, "%s  %.2f-%.2f s" % (name, k0 / fps, k1 / fps), (6, 22), 0, .7, (0, 0, 160), 2); sheets.setdefault(name.split("_")[0], []).append(np.vstack([t, g]))
    os.makedirs(a.out, exist_ok=True)
    for who, g in sheets.items(): f = os.path.join(a.out, who + ".png"); cv2.imwrite(f, np.vstack(g)); print(f)


if __name__ == "__main__": main()
