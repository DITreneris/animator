"""Coming to the Meeting: the animatic of the whole film (v2, 15 Dec; Tomas: "pradžioj padarom ir žiūrėsim, kur
daugiausiai pauzių ir neaišku").

Board v6.1's checked stills (ctm_scenes writes them to /tmp/ctm_scenes), cut at ctm_timing.json's times; a shot with
lines shows its plain still until the first line starts, then the still with its bubbles; the picked takes laid at
their times, dry. The shot id small in the top-left corner, so a pause can be named. 540 x 960, 30 fps.

  python3 ctm_scenes.py all      (the stills)
  python3 ctm_animatic.py        -> ../coming-to-the-meeting/animatic/ctm_animatic_v2.mp4 (not committed)
                                    ../series/ctm_animatic_v2_strip.png (one frame a second)
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ST = "/tmp/ctm_scenes"
VOX = os.path.join(HERE, "ctm_voices")
OUT = os.path.join(HERE, "..", "coming-to-the-meeting", "animatic")
FPS = 30
W, H = 540, 960
TAG = ImageFont.truetype("DejaVuSans.ttf", 15)


def frame(png, sid, t_film):
    im = Image.open(png).convert("RGB").resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    lab = "%s  %05.2f" % (sid, t_film)
    d.rectangle((6, 6, 12 + d.textlength(lab, font=TAG), 28), fill=(0, 0, 0))
    d.text((9, 8), lab, fill=(230, 230, 230), font=TAG)
    return im


def main():
    tm = json.load(open(os.path.join(HERE, "ctm_timing.json")))
    os.makedirs(OUT, exist_ok=True)
    fdir = "/tmp/ctm_animatic_frames_v2"                 # 1320 PNGs: kept out of the repo
    os.makedirs(fdir, exist_ok=True)
    n = 0
    total = round(tm["total"] * FPS)
    for sh in tm["shots"]:
        sid = sh["id"] if "id" in sh else sh["shot"]
        plain = os.path.join(ST, sid + "_plain.png")
        talk = os.path.join(ST, sid + ".png")
        t_on = sh["start"] + min(l["at"] for l in sh["lines"]) if sh["lines"] and os.path.exists(talk) else None
        cache = {}
        f0, f1 = round(sh["start"] * FPS), round((sh["start"] + sh["len"]) * FPS)
        for f in range(f0, f1):
            t = f / FPS
            src = talk if (t_on is not None and t >= t_on) else plain
            frame(src, sid, t).save(os.path.join(fdir, "f%05d.png" % f))
            n += 1
    assert n == total, (n, total)
    # the voices: one track, each take delayed to its start
    ins, flt = [], []
    lines = [l for sh in tm["shots"] for l in sh["lines"]]
    for i, l in enumerate(lines):
        ins += ["-i", os.path.join(VOX, "%s_%s.wav" % (l["key"], l["take"]))]
        ms = int(round(l["start"] * 1000))
        flt.append("[%d:a]aresample=48000,adelay=%d|%d[a%d]" % (i + 1, ms, ms, i))
    mix = "".join("[a%d]" % i for i in range(len(lines))) + "amix=inputs=%d:normalize=0,apad,atrim=0:%.3f[aout]" % (
        len(lines), tm["total"])
    mp4 = os.path.join(OUT, "ctm_animatic_v2.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%05d.png")] + ins + [
        "-filter_complex", ";".join(flt) + ";" + mix, "-map", "0:v", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
        "-shortest", mp4]
    subprocess.run(cmd, check=True)
    # a strip: one frame a second, at 135 px
    secs = int(tm["total"])
    cols = 11
    rows = (secs + cols) // cols
    strip = Image.new("RGB", (cols * 137, rows * 242), "white")
    for s in range(secs + 1):
        f = min(round(s * FPS), total - 1)
        im = Image.open(os.path.join(fdir, "f%05d.png" % f)).resize((135, 240))
        strip.paste(im, ((s % cols) * 137, (s // cols) * 242))
    strip.save(os.path.join(HERE, "..", "series", "ctm_animatic_v2_strip.png"))
    print("wrote", mp4, n, "frames")


if __name__ == "__main__":
    sys.exit(main())
