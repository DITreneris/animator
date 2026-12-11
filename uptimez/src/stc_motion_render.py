"""Render the Saved to Cloud motion test: 540x960, 30 fps, no sound. The sneeze and the page's flight
(f -32 .. +30, f 0 = ACHOO), then the laptop's eye-roll on its own (16 frames). Twice through, to see the timing.
Usage: python3 stc_motion_render.py OUT.mp4"""
import subprocess
import sys
import cairo
import kit
import stc_motion as m
import stc_canon as sc
import pt_canon_sheets as ls

W, H, FPS = 540, 960, 30
SNEEZE = list(range(-32, 31))
ROLL = list(range(-4, 20))


def roll_frame(k, d):
    c = k.c
    c.set_source_rgb(*kit.PAPER); c.paint()
    r = ls.laptop_body(k, 70, 300, 400)
    sc._status(k, *r, "Storage: full", "warn", look=m.roll_look(d))


def main(out):
    seq = [("s", f) for f in SNEEZE] + [("r", d) for d in ROLL]
    seq = seq * 2
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "%dx%d" % (W, H),
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i, (kind, f) in enumerate(seq):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(surf)
        k = kit.Ctx(c, int(i / FPS * 12) % 3)
        (m.frame if kind == "s" else roll_frame)(k, f)
        c.select_font_face("Inter"); c.set_font_size(14); c.set_source_rgba(0, 0, 0, 0.5)
        c.move_to(12, H - 14); c.show_text("f %+d" % f if kind == "s" else "eye-roll +%d" % f)
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()


if __name__ == "__main__":
    main(sys.argv[1])
