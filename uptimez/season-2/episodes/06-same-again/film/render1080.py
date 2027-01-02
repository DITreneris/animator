"""Split only between lines (a bubble's box is held from its line's first drawing): 0-300, 300-570, 570-867.
E06 1080 master: frames [a, b) at 1080x1920 into part_<a>.mp4 (no sound). Joined and given sound by join1080.sh."""
import sys, subprocess
sys.path.insert(0, '/home/claude/e06g')
import animatic_v16 as A
A.W, A.H = 1080, 1920
a, b = int(sys.argv[1]), int(sys.argv[2])
A.frame_img(1, 0.0)                                   # set up once (life plan etc.)
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-",
                      "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", f"/home/claude/e06g/m1080/part_{a:04d}.mp4"], stdin=subprocess.PIPE)
for f in range(a, b):
    p.stdin.write(A.film_frame(f).tobytes())          # 2 Jan: the FIND insert at frame 807
p.stdin.close(); p.wait()
print("done", a, b)
