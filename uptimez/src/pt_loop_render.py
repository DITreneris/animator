"""Render the Prompt Telephone loop at 1080x1920, 30 fps: the 540x960 drawing scaled 2x (drawn at full size, not
upscaled), the film grain of engine_v, raw frames to ffmpeg; then the mix muxed with loudness.
Usage: python3 pt_loop_render.py OUT.mp4"""
import os
import subprocess
import sys
import cairo
import kit
import canon_hands
canon_hands.setup(edition="2026-12-10")
import pt_loop as P
import sound_pt_loop as S

FPS, W, H = 30, 1080, 1920


def frames():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    n = int(round(P.L * FPS))
    for f in range(n):
        c = cairo.Context(surf)
        c.set_source_rgb(1, 1, 1); c.paint()
        c.scale(2, 2)
        k = kit.Ctx(c, int(f / FPS * 12) % 3)
        P.frame(k, f / FPS)
        kit.grain(k, 0.06)
        surf.flush()
        yield bytes(surf.get_data())


def main(out):
    base = os.path.splitext(out)[0]
    video = base + "_video.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                          "-colorspace", "bt709", video], stdin=subprocess.PIPE)
    for b in frames():
        p.stdin.write(b)
    p.stdin.close(); p.wait()
    wav = base + "_mix.wav"
    S.main(wav)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav,
                    "-af", "loudnorm=I=-12.5:TP=-2.5:LRA=9,alimiter=limit=0.70:level=false",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", out], check=True)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "pt_loop.mp4")
