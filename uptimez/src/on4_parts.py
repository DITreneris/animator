"""OFFICE NOIR 4 in two loops of about 45 s (Tomas, 8 Dec: "cut it in half, two of 45 s, each a loop; the first a
teaser that leads into the second"; his picks: the cut at the club door, not at 0:41, which splits "There you are.";
part 2 opens with a stretch of part 1; no part labels). Cut from a finished film (v25), nothing redrawn:
  part 1 (teaser): 0 -> 45.64 s. It ends on the white of the tunnel as she goes through the club's door; the loop's
      next drawing is frame 0 (the night lane, the cat leaping at the lens).
  part 2: 9.01 -> 15.56 s (2.1-2.3: she watches from the fire escape, "I know where to see / what others do not
      see.", the envelope handed over, "Mine until it's done.") then 40.0 -> 78.93 s (the marquee, "There you are.",
      the club, the act, the CV, the mug, the dark with the cat's eyes, cut before the lane comes up); the loop's
      next drawing is 2.1 again: her eyes in the dark, then her on the fire escape.
Times are drawings at 24 a second. The sound is the film's own, the same stretches, with 30 ms fades at each cut.
  python3 on4_parts.py IN.mp4 OUT_PREFIX     -> OUT_PREFIX_part1.mp4, OUT_PREFIX_part2.mp4"""
import subprocess
import sys

DPS = 24
PARTS = {"part1": [(0, 1095)],                             # drawings [a, b)
         "part2": [(216, 373), (960, 1894)]}
LEAD2 = (1866, 1894)                                       # v2 (Tomas: "part 2 has no seamless loop"): the last 1.17 s of the dark with
XF = 0.6                                                   # the cat's eyes goes to the front and the fire escape rises out of it (0.6 s), as
                                                           # the whole film's end rises into its lane: the last drawing and the first are
                                                           # neighbours in the film, so picture and sound run on through the seam
FADE = 0.03


def _enc(hi):
    return ["-c:v", "libx264", "-crf", "17" if hi else "18", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-r", "30" if hi else str(DPS),
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart"]


def _inputs(src, spans):
    """one input per stretch, read from its own start (one input trimmed several ways holds every drawing before the
    latest stretch in memory: killed at 1080)"""
    args = []
    for a, b in spans:
        args += ["-ss", "%.5f" % (a / float(DPS)), "-t", "%.5f" % ((b - a) / float(DPS)), "-i", src]
    return args


def _run(src, spans, fc, out):
    import os
    part = out[:-4] + ".part.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + _inputs(src, spans) + ["-filter_complex", ";".join(fc),
                           "-map", "[v]", "-map", "[a]"] + _enc("1080" in src) + [part])
    os.replace(part, out)


def cut(src, out, spans, hi=None):
    fc, n = [], len(spans)
    for i, (a, b) in enumerate(spans):
        d = (b - a) / float(DPS)
        fc.append("[%d:v]setpts=PTS-STARTPTS[v%d]" % (i, i))
        fc.append("[%d:a]asetpts=PTS-STARTPTS,afade=t=in:d=%.3f,afade=t=out:st=%.5f:d=%.3f[a%d]" % (i, FADE, d - FADE, FADE, i))
    fc.append("".join("[v%d][a%d]" % (i, i) for i in range(n)) + "concat=n=%d:v=1:a=1[v][a]" % n)
    _run(src, spans, fc, out)


def cut2(src, out, hi=None):
    """part 2, v2: [the dark's last 1.17 s, dissolving into 2.1-2.3] + 4.1 .. the dark's start"""
    (la, lb), (ia, ib), (ma, _mb) = LEAD2, PARTS["part2"][0], PARTS["part2"][1]
    spans = [(la, lb), (ia, ib), (ma, la)]
    ld, di = (lb - la) / float(DPS), (ib - ia) / float(DPS)
    fc = ["[0:v]setpts=PTS-STARTPTS[vl]", "[1:v]setpts=PTS-STARTPTS[vi]", "[2:v]setpts=PTS-STARTPTS[vm]",
          "[vl][vi]xfade=transition=fade:duration=%.3f:offset=%.5f[vx]" % (XF, ld - XF),
          "[0:a]asetpts=PTS-STARTPTS[al]",
          "[1:a]asetpts=PTS-STARTPTS,afade=t=out:st=%.5f:d=%.3f[ai]" % (di - FADE, FADE),
          "[2:a]asetpts=PTS-STARTPTS,afade=t=in:d=%.3f[am]" % FADE,
          "[al][ai]acrossfade=d=%.3f[ax]" % XF,
          "[vx][ax][vm][am]concat=n=2:v=1:a=1[v][a]"]
    _run(src, spans, fc, out)


if __name__ == "__main__":
    src, pre = sys.argv[1], sys.argv[2]
    hi = "1080" in src
    cut(src, "%s_part1.mp4" % pre, PARTS["part1"], hi)
    cut2(src, "%s_part2.mp4" % pre, hi)
    print(pre, "part1, part2")
