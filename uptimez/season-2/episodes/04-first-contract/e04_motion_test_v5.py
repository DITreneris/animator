"""E04 twist motion test v5 (Tomas 21 Dec: "tvarkom pagal recenzentą" on the outside review of v4).
The review's cut, ACTION -> NOTICE -> EVIDENCE -> JUDGMENT, at 30 fps, hard cuts, no camera moves, silent:
  0.00-1.90 WIDE      she flicks, smiles; Father still in the glass
  1.90-2.25 FATHER CU ON (her)
  2.25-2.38 FATHER CU the pupils drop down-left (4 frames)         NOTICE
  2.38-2.55 FATHER CU held down
  2.55-3.35 EYELINE   the splash centred, closer; the cup; her sleeve and spoon framed on purpose (Tomas's rule:
                      a piece of the person, never one object; the review's objection was a fragment cut by accident)
  3.35-3.70 FATHER CU still down                                     (v4: the second close-up copied the first)
  3.70-3.83 FATHER CU the pupils come back to her (4 frames)
  3.83-4.50 FATHER CU held; the upper lids 12 % lower: JUDGMENT (lids only: D66, brows and mouth still)
The eyeline runs 0.8 s, not the review's 0.6 (v3 passed at 1.07 s; 0.6 untested).
  python3 e04_motion_test_v5.py <out dir>"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
sys.path.insert(0, HERE)
import e04_motion_test_v4 as V
M = V.M
import cv2, numpy as np

FPS = 30
M.AIM, M.SMILE_HOLD = 18, 22                      # shot 1: 18 + 3 + 14 + 22 = 57 frames = 1.90 s
V.CAM_POV = (526, 410, 5.5)                       # the splash nearer the centre, 22 % closer, the sleeve and spoon in
LID_ON, LID_JUDGE = 6.5, 8.6                      # +2.1 units of an eye 17 high: 12 %
ON, TO, BACK = M.LOOKS["ON"], M.LOOKS["TO"], M.LOOKS["BACK"]
CU = []                                           # (look, lid, frames)


def lerp(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def close_frames(plan):
    out, cache = [], {}
    for a, b, la, lb, n in plan:
        for i in range(n):
            t = (i + 1) / float(n) if a != b or la != lb else 0.0
            look, lid = lerp(a, b, t), la + (lb - la) * t
            key = (round(look[0], 3), round(look[1], 3), round(lid, 2))
            if key not in cache:
                cache[key] = V.glass_over(M.father_close_v2(look, lid, 0.0))
            out.append(cache[key])
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    frames = M.shot1()
    frames += close_frames([(ON, ON, LID_ON, LID_ON, 11), (ON, TO, LID_ON, 7.3, 4), (TO, TO, 7.3, 7.3, 5)])
    frames += [V.pov()] * 24
    frames += close_frames([(TO, TO, 7.3, 7.3, 11), (TO, BACK, 7.3, LID_ON, 4), (BACK, BACK, LID_ON, LID_JUDGE, 4),
                            (BACK, BACK, LID_JUDGE, LID_JUDGE, 16)])
    raw = os.path.join(OUT, "e04_motion_v5.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                          raw], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-vf", "scale=270:480", "-c:v", "libx264", "-preset",
                    "veryfast", "-crf", "20", os.path.join(OUT, "e04_motion_v5_270.mp4")], check=True)
    for fps, w, name in ((4, 360, "sheet_4fps.png"), (8, 270, "sheet_8fps.png")):
        tiles = []
        idx = [int(round(t)) for t in np.arange(0, len(frames), FPS / fps)]   # by time: FPS // fps gave 4.29 and 10 fps (audit 22 Dec)
        for n, i in enumerate([i for i in idx if i < len(frames)]):
            im = cv2.resize(frames[i], (w, int(w * 16 / 9)), interpolation=cv2.INTER_AREA)
            im = cv2.copyMakeBorder(im, 26, 4, 4, 4, cv2.BORDER_CONSTANT, value=(255, 255, 255))
            cv2.putText(im, "%d  %.2fs" % (n + 1, i / float(FPS)), (6, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1,
                        cv2.LINE_AA)
            tiles.append(im)
        while len(tiles) % 6:
            tiles.append(np.full_like(tiles[0], 255))
        cv2.imwrite(os.path.join(OUT, name), np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)]))
    print("frames", len(frames), "= %.2f s" % (len(frames) / float(FPS)))


if __name__ == "__main__":
    main()
