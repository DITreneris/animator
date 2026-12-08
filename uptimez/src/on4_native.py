"""OFFICE NOIR 4 v25 drawn at 1080x1920 (on4_text.film's drawings, the words on them) (uptimez/CLAUDE.md: "Native 1080: render at 2x with set_device_scale(2,2), not an
upscale"), as on3_native.py does for Office Noir 3: before any of the film's modules is imported, every
cairo.ImageSurface is made S times as large with a device scale of S, so all drawing stays in the same 540x960 units;
the pixel passes take their size from the surface (on4_weather.post, on4_motion's corner probe, light_on3's grain
below). The sound is v25's own mix, copied from on4_film_v25.mp4. 24 drawings a second, encoded at 30 fps (Tomas,
24 Nov: "1080x1920 30 fps master, 24 drawings/s").
  python3 on4_native.py            -> ../office-noir-4/on4_film_v25_1080.mp4
  python3 on4_native.py frames     -> a few drawings at 1080, to compare with the 540 build"""
import os
import shutil
import subprocess
import sys
import cairo
import numpy as np

S = int(os.environ.get("ON4_SCALE", "2"))
_Real = cairo.ImageSurface


class _Scaled:
    def __new__(cls, fmt, w, h):
        s = _Real(fmt, int(w) * S, int(h) * S)
        s.set_device_scale(S, S)                                 # the film's own set_device_scale calls multiply by it
        return s
    create_from_png = staticmethod(_Real.create_from_png)
    create_for_data = staticmethod(_Real.create_for_data)
    format_stride_for_width = staticmethod(_Real.format_stride_for_width)


if S != 1:
    cairo.ImageSurface = _Scaled
os.environ["MUG_END"] = "1"; os.environ["TRIM"] = "1"            # v25
import light_on3 as li

_G = []


def _grain(surf, a=10.0, seed=0):
    """the same grain as at 540 (its four fields, each grain S pixels wide), on a surface of any size"""
    if not _G:
        rng = np.random.default_rng(3)
        _G.extend(np.repeat(np.repeat(rng.normal(0, 1, (li.H, li.W)).astype(np.float32), S, 0), S, 1) for _ in range(4))
    h, w = surf.get_height(), surf.get_width()
    buf = np.frombuffer(surf.get_data(), np.uint8).reshape(h, surf.get_stride() // 4, 4)
    n = (_G[seed % 4] * a)[:, :, None]
    lum = buf[:, :w, :3].astype(np.float32)
    red = (lum[:, :, 2:3] - lum[:, :, 1:2]) > 60
    buf[:, :w, :3] = np.clip(lum + np.where(red, 0, n), 0, 255).astype(np.uint8)
    surf.mark_dirty()


li._grain = _grain
import on4_cast as _oc
_oc.EARS_ON_MASK[0] = True                                       # (8 Dec) the mask's ears on its top edge, not on her brows
import on4_film as f                                             # (its settings; on4_text builds the film)

D = "../office-noir-4/"
if __name__ == "__main__":
    assert f.VER == "v25", f.VER
    tmp = "/tmp/on4_native"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    import on4_text as tx                                        # the film as on4_text.film builds it: the drawings with the words on them
    tm, d, n, cuts, faults = tx.film_frames(tmp)
    print("FAULTS", {k_: (len(v), v[0], v[-1]) for k_, v in faults.items()}, flush=True)
    total = n / float(f.DPS)
    print("drawings", n, "%.3f s" % total, flush=True)
    out = D + "on4_film_v25_1080.mp4"; part = out[:-4] + ".part.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(f.DPS), "-i", tmp + "/%05d.png",
                           "-i", D + "on4_film_v25.mp4", "-map", "0:v", "-map", "1:a",
                           "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
                           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                           "-c:a", "copy", "-movflags", "+faststart", "-t", "%.3f" % total, part])
    os.replace(part, out)
    shutil.rmtree(tmp, ignore_errors=True)
    print(out)
