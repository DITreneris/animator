"""Render the Downloads Expedition loop: 30 fps, the 540x960 drawing scaled (drawn at full size), film grain, raw
frames to ffmpeg; then sound_dlx's mix muxed with loudness. NOT run without Tomas's "render".
Usage: python3 dlx_render.py OUT.mp4 [540|1080]"""
import os
import subprocess
import sys
import cairo
import kit
import canon_hands
canon_hands.setup(edition="2026-12-10")
import dlx_loop as L
import sound_dlx as S

FPS = 30


def main(out, w=540):
    h = w * 16 // 9
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    base = os.path.splitext(out)[0]
    video = base + "_video.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{w}x{h}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                          "-colorspace", "bt709", video], stdin=subprocess.PIPE)
    for f in range(L.N):
        c = cairo.Context(surf)
        c.set_source_rgb(1, 1, 1); c.paint()
        c.scale(w / 540.0, w / 540.0)
        k = kit.Ctx(c, int(f / FPS * 12) % 3)
        L.frame(k, f)
        kit.grain(k, 0.06)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    wav = base + "_mix.wav"
    S.main(wav)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", wav,
                    "-af", "alimiter=limit=0.35:attack=1:release=40:level=false,loudnorm=I=-15:TP=-3:LRA=9:linear=true,"
                           "alimiter=limit=0.7:attack=0.5:release=30:level=false",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", out], check=True)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dlx_loop.mp4", int(sys.argv[2]) if len(sys.argv) > 2 else 540)
