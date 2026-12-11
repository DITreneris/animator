"""Saved to Cloud, cut 2: render. Usage: python3 stc_render2.py OUT.mp4 AUDIO.wav [width]  (540 draft or 1080 final)."""
import subprocess
import sys
import cairo
import kit
import stc_cut2 as C


def main(out, audio, w=1080):
    h = w * 16 // 9
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "%dx%d" % (w, h),
                           "-r", "30", "-i", "-", "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                           "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
                           "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k",
                           "-t", "%.4f" % (C.N / 30.0), out], stdin=subprocess.PIPE)
    for f in range(C.N):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
        c = cairo.Context(s); c.scale(w / 540.0, w / 540.0)
        C.frame(kit.Ctx(c, (f // 4) % 3), f)
        s.flush(); ff.stdin.write(bytes(s.get_data()))
    ff.stdin.close(); ff.wait()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1080)
