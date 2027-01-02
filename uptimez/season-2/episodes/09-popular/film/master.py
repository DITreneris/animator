"""The 1080 master, shot by shot, python3 master.py [shot ...] -> m/<shot>.mp4 (1080x1920, 24 fps, nearly lossless). Then: E09_FULL=1 python3 mix.py"""
import where as WH
import sys, os, re; WHAT = sys.argv[1:]; sys.argv = ["x"]; sys.path.insert(0, WH.E)
import film as F, cv2, numpy as np, subprocess, time
E = WH.E; os.makedirs(E + "m", exist_ok=True); _old = {}
LEN = {"1a": 36, "1c": 43, "2a": 64, "2c": 48, "2b": 46, "3a": 59, "3q": 41, "3b": 32, "n1": 36, "n2": 20, "4a": 17, "n4": 18, "4b": 37, "5a": 84, "5b": 48, "6a": 26, "7a": 30, "7f": 61, "7c": 20, "8a": 17, "8b": 29, "9a": 14, "9b": 22, "10b": 38, "10g": 47, "10d": 25, "10c": 10}          # pictures in every shot, 968 in all
def draw(n):
    if n in ("3b", "5b"):
        if not _old: s = open(E + "move35.py").read(); exec(compile(s[:s.index("for n in WHAT")], "move35", "exec"), _old)
        return _old["f3" if n == "3b" else "f5"]
    if n == "5a": import client3 as C; return C.frame
    if n in ("n1", "n2", "4a", "n4", "4b"): import nightmove as M; return getattr(M, "s_" + n)
    return lambda t: F.shot(n, t)
if __name__ == "__main__":
    for n in WHAT or [k for k, _ in F.SH]:
        t0 = time.time(); N = LEN[n]; f = draw(n); so = sys.stdout; sys.stdout = open(os.devnull, "w"); p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -c:v libx264 -preset fast -crf 9 -pix_fmt yuv420p {E}m/{n}.mp4", shell=True, stdin=subprocess.PIPE)
        for i in range(N): q = f(i / 24); assert q.shape == (1920, 1080, 3), q.shape; p.stdin.write(np.ascontiguousarray(q).tobytes())
        p.stdin.close(); p.wait(); sys.stdout = so; print(n, N, "%.0f s" % (time.time() - t0), flush=True)
