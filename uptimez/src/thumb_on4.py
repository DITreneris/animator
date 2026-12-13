"""OFFICE NOIR 4, the two parts' covers (8 Dec, Tomas: the film cut in two loops of 45 s, "padaryk viršelius").
The house style of thumb_on.py / thumb_on2.py / on3_cover_v3.py (lessons 45-50): one small series label and one short
headline (props_sheet_on.caption, the same card and typeface), a key light on what the cover is about, a vignette;
the picture is a drawing of the 1080 master itself (on4_native: drawn at 1080, not enlarged), one with no words on it.
  part 1 (the teaser): 3.35 s, Pam-Cat in her hero pose in the night lane, filling the frame: "Seven Lives".
  part 2: 65.0 s, on stage, the envelope with the film's one red heart held up high in the spot: "Only for You".
  python3 thumb_on4.py   ->  ../office-noir-4/on4_cover_part1_v1.png, on4_cover_part2_v1.png (1080x1920)"""
import subprocess
import cairo
import on_set as ons
import props_sheet_on as psh

D = "../office-noir-4/"
MASTER = D + "on4_film_v25_1080.mp4"
COVERS = {                   # time in the master, the headline, the key light (540 units: x, y, r, amount)
    "part1": (3.35, "Seven Lives", (262, 360, 230, 0.16)),
    "part2": (65.0, "Only for You", (285, 300, 250, 0.20)),
}


def frame(t, out):
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-ss", "%.3f" % t, "-i", MASTER, "-frames:v", "1", out])
    return out


def cover(t, headline, key, out):
    src = cairo.ImageSurface.create_from_png(frame(t, "/tmp/on4_cover_src.png"))
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); s.set_device_scale(2, 2)
    c = cairo.Context(s)
    c.save(); c.scale(0.5, 0.5); c.set_source_surface(src, 0, 0); c.paint(); c.restore()
    ons.key_light(c, *key)
    ons.vignette(c, 0.42)
    psh.caption(c, "OFFICE NOIR 4", 24, 104, 22)                   # the series, small
    psh.caption(c, headline, 24, 150, 34)                          # the headline
    s.write_to_png(out)
    return out


if __name__ == "__main__":
    for k, (t, h, key) in COVERS.items():
        print(cover(t, h, key, D + "on4_cover_%s_v1.png" % k))
