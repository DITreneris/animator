"""Follow the Money, club beats 5-6 as one Dad report (running gag A -> TV -> B, dad_report_tv): a frame strip.
TV = the Vote for Cain ad from 14.0 s (the handshake). Stills only; no video until Tomas says so."""
import os, sys, subprocess, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "running-gags"))
import dad_report_tv as DR
A = cv2.imread(os.path.join(HERE, "05_report_picked.png")); B = cv2.imread(os.path.join(HERE, "06_good_glass_picked.png"))
AD = os.path.join(HERE, "..", "cain", "vote_for_cain_final_1080x1920.mp4")
T0, N = 14.0, int(round((DR.TIMING["zin"] + DR.TIMING["tv"] + DR.TIMING["zout"]) * DR.FPS))            # the club plate shows the ad at 14 s: the zoom starts on that frame
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(T0), "-i", AD, "-frames:v", str(N), "-f", "rawvideo",
                      "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
tv = list(np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3))
PLATE = cv2.imread(os.path.join(HERE, "..", "office", "ad_14s.png"))          # what the club plate's TV shows
rect = DR.find_screen(A, PLATE); print("screen", [round(v, 1) for v in rect])
fr = DR.report(A, B, tv, rect, PLATE)
print("frames", len(fr))
out = os.environ.get("OUT", "/tmp/ftm_report"); os.makedirs(out, exist_ok=True)
n = {k: int(round(v * 30)) for k, v in DR.TIMING.items()}; z1 = n["a"]; t1 = z1 + n["zin"]; z2 = t1 + n["tv"]; b1 = z2 + n["zout"]
pick = [0, z1 - 1] + [z1 + k * n["zin"] // 6 for k in range(1, 7)] + [t1 + n["tv"] // 2, z2] + [z2 + k * n["zout"] // 6 for k in range(1, 7)] + [b1, len(fr) - 1]
tiles = []
for i in pick:
    t = cv2.resize(fr[i], (216, 384), interpolation=cv2.INTER_AREA)
    cv2.putText(t, "%d  %.2fs" % (i, i / 30), (6, 376), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
    tiles.append(t)
rows = [np.hstack(tiles[k:k + 9]) for k in range(0, 18, 9)]
cv2.imwrite(os.path.join(out, "ftm_report_strip.png"), np.vstack(rows))
for i in (): cv2.imwrite(os.path.join(out, "f%03d.png" % i), fr[i])
if os.environ.get("RENDER"):                                  # draft video, silent (Tomas 24 Dec: "renderink")
    mp4 = os.environ["RENDER"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30",
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", mp4], stdin=subprocess.PIPE)
    for f in fr:
        p.stdin.write(cv2.cvtColor(f, cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); p.wait(); print("wrote", mp4)
