#!/usr/bin/env python3
"""Put one redrawn shot (or none: a cut) into a finished film without encoding the rest again (lesson 336, E04, 31 Dec).

  python3 tools/splice_shot.py FILM.mp4 OUT.mp4 --from F0 --to F1 [--shot NEW.mp4] [--audio MIX]

F0, F1: the first frame of the shot and the first frame after it. Both must be keyframes: x264 sets one at a hard cut, and the tool
stops if there is none. NEW.mp4 must be encoded like the film (build_v2.sh's line). Without --shot the frames F0..F1 are cut out, and then
the sound must be built again (--audio). It proves its work: every frame outside the shot is identical, and no frame is lost or doubled
(a plain concat put two frames on one time stamp, and players and ffprobe's frame count did not show it)."""
import argparse, os, subprocess as sp, sys, tempfile

def run(*a): return sp.run([str(x) for x in a], check=True, capture_output=True, text=True, stdin=sp.DEVNULL).stdout
def times(p, key=False):
    o = run("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "packet=pts_time,flags", "-of", "csv=p=0", p).split()
    return sorted(float(l.split(",")[0]) for l in o if not key or "K" in l.split(",")[1])
def md5(p): return [l.split(",")[-1].strip() for l in run("ffmpeg", "-v", "error", "-i", p, "-map", "0:v", "-fps_mode", "passthrough", "-f", "framemd5", "-").splitlines() if l[:1] != "#"]
def main():
    a = argparse.ArgumentParser(); a.add_argument("film"); a.add_argument("out"); a.add_argument("--from", dest="f0", type=int, required=True); a.add_argument("--to", dest="f1", type=int, required=True); a.add_argument("--shot"); a.add_argument("--audio"); q = a.parse_args()
    if os.path.abspath(q.film) == os.path.abspath(q.out): sys.exit("write to a new file, then replace the old one")
    r = run("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", q.film).strip().split("/"); fps = int(r[0]) / int(r[1]); keys = {round(t * fps) for t in times(q.film, True)}; n = len(times(q.film))
    for f in (q.f0, q.f1):
        if f not in keys and f != n: sys.exit("frame %d is no keyframe; near it: %s" % (f, sorted(keys, key=lambda k: abs(k - f))[:4]))
    if not q.shot and not q.audio: sys.exit("a cut changes the length: build the sound again and give it with --audio")
    old = md5(q.film); mid = md5(q.shot) if q.shot else []
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(q.out))) as d:
        P = []
        if q.f0: run("ffmpeg", "-v", "error", "-i", q.film, "-map", "0:v", "-c", "copy", "-frames:v", q.f0, d + "/a.mp4"); P.append((d + "/a.mp4", q.f0))
        if q.shot: P.append((os.path.abspath(q.shot), len(mid)))
        if q.f1 < n: run("ffmpeg", "-v", "error", "-ss", "%.4f" % (q.f1 / fps + .0001), "-i", q.film, "-map", "0:v", "-c", "copy", d + "/c.mp4"); P.append((d + "/c.mp4", n - q.f1))
        total = sum(k for _, k in P)
        for extra in (0, 1):                                     # the last part can start one frame early (its edit list): one frame more before it
            with open(d + "/l.txt", "w") as f: [f.write("file '%s'\nduration %.7f\n" % (p, (k + (extra if i == len(P) - 2 else 0)) / fps)) for i, (p, k) in enumerate(P)]
            run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", d + "/l.txt", "-i", q.audio or q.film, "-map", "0:v", "-map", "1:a", "-c:v", "copy", *(("-c:a", "aac", "-b:a", "224k") if q.audio else ("-c:a", "copy")), "-movflags", "+faststart", q.out)
            t = times(q.out); ok = len(t) == total and all(abs((y - x) * fps - 1) < .03 for x, y in zip(t, t[1:]))
            if ok: break
    new = md5(q.out); same = new[:q.f0] == old[:q.f0] and new[q.f0 + len(mid):] == old[q.f1:] and new[q.f0:q.f0 + len(mid)] == mid
    print("frames %d (was %d), even times %s, all other frames identical %s" % (len(new), n, ok, same)); sys.exit(0 if ok and same else 1)
if __name__ == "__main__": main()
