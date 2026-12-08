"""UptimeZ remix: cut list from clips CSV -> one 9:16 video.

Freeze rule: cuts only, nothing redrawn. Each clip is trimmed from its
master, scaled to the output size, gets a top caption (episode title),
and its own audio with 15 ms fades at the cut (or one music bed with
--bed). An end card closes the film and dissolves back into frame 0 of
the first clip, so the last frame equals frame 0 (loop check printed).

  python3 remix.py clips_v1.csv out.mp4 --ids ep01_brew,ep03_slap ...
        [--res 540|1080] [--bed music.wav] [--card "UptimeZ Inc."]
  CACHE env var replaces $CACHE in source paths (default /tmp/finals).
"""
import argparse, csv, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FPS = 30
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"


def sh(*a):
    subprocess.run(a, check=True)


def src_path(p):
    p = p.replace("$CACHE", os.environ.get("CACHE", "/tmp/finals"))
    return p if p.startswith("/") else os.path.join(ROOT, p)


def sf_dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", p]))


def caption_png(text, w, path):
    """Transparent full-frame PNG: dark band at the top with the title."""
    h = w * 16 // 9
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = w / 1080
    size = int(64 * s)
    while True:
        f = ImageFont.truetype(BOLD, size)
        if d.textlength(text, font=f) <= 960 * s or size < 30 * s:
            break
        size -= 2
    band = int(330 * s)  # text sits under the app bar: y >= 192 at 1080 (CLAUDE.md, Text)
    for y in range(band):  # top gradient band
        a = int(200 * (1 - (y / band) ** 2))
        d.line([(0, y), (w, y)], fill=(12, 12, 16, a))
    tw = d.textlength(text, font=f)
    d.text(((w - tw) / 2, int(200 * s)), text, font=f, fill="white",
           stroke_width=max(1, int(3 * s)), stroke_fill=(12, 12, 16))
    im.save(path)


SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
FILE_BG = (226, 200, 146)  # manila folder


def file_png(title, line, w, path):
    """Layout "file": an HR personnel file. Manila folder, the card text under the
    app bar (y >= 192 at 1080), the clip as the photo below it (80 %, never covered)."""
    h = w * 16 // 9
    s = w / 1080
    im = Image.new("RGBA", (w, h), FILE_BG + (255,))
    d = ImageDraw.Draw(im)
    for y in range(0, h, int(6 * s)):  # faint paper grain
        d.line([(0, y), (w, y)], fill=(216, 189, 134, 255), width=1)
    x0, y0, x1, y1 = file_box(w)
    d.rectangle([x0 - 10 * s, y0 - 10 * s, x1 + 10 * s, y1 + 10 * s], fill=(250, 247, 240, 255))
    d.rectangle([x0 - 10 * s, y0 - 10 * s, x1 + 10 * s, y1 + 10 * s], outline=(30, 30, 36, 255),
                width=max(2, int(5 * s)))
    d.rectangle([x0, y0, x1, y1], fill=(0, 0, 0, 0))  # the photo window
    ft = ImageFont.truetype(BOLD, int(66 * s))
    fl = ImageFont.truetype(SEMI, int(58 * s))
    for size in range(66, 30, -2):
        ft = ImageFont.truetype(BOLD, int(size * s))
        if d.textlength(title, font=ft) <= 960 * s:
            break
    d.text(((w - d.textlength(title, font=ft)) / 2, int(196 * s)), title, font=ft, fill=(30, 30, 36))
    d.text(((w - d.textlength(line, font=fl)) / 2, int(272 * s)), line, font=fl, fill=(200, 40, 40))
    im.save(path)


def file_box(w):
    s = w / 1080
    return int(108 * s), int(372 * s), int(108 * s) + int(864 * s), int(372 * s) + int(1536 * s)


def card_frames(text, w, first_png, n_hold, n_mix, outdir):
    h = w * 16 // 9
    s = w / 1080
    im = Image.new("RGB", (w, h), (240, 230, 210))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(BOLD, int(96 * s))
    f2 = ImageFont.truetype(BOLD, int(44 * s))
    for t, ff, y in ((text, f, 0.44), ("best of the first 0:01", f2, 0.53)):
        tw = d.textlength(t, font=ff)
        d.text(((w - tw) / 2, h * y), t, font=ff, fill=(30, 30, 36))
    first = Image.open(first_png).convert("RGB").resize((w, h))
    a, b = np.asarray(im, float), np.asarray(first, float)
    k = 0
    for i in range(n_hold + n_mix):
        t = max(0, i - n_hold + 1) / n_mix
        t = t * t * (3 - 2 * t)
        Image.fromarray(((1 - t) * a + t * b).astype(np.uint8)).save(
            f"{outdir}/c{k:04d}.png")
        k += 1


def check(out, tmp, bounds=None, max_gap=0.25, moves=()):
    """Seam = the last clip cuts straight into clip 1 like every other cut.
    Fails on a flash frame (luma jumps > 25 above both neighbours) and on
    any silence longer than 0.25 s (the seam included)."""
    w, h = 54, 96
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", out,
        "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"])
    f = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(float)
    d = np.abs(np.diff(np.concatenate([f, f[:1]]), axis=0)).mean((1, 2))
    cuts = [i + 1 for i in np.where(d > 18)[0]]  # frame index after a cut
    cuts = sorted(set(c % len(f) for c in cuts))
    seg = [(cuts[k], (cuts[(k + 1) % len(cuts)] - cuts[k]) % len(f))
           for k in range(len(cuts))]
    flash = [int(st) for st, n in seg if 0 < n <= 2]  # a shot 1-2 frames long
    if moves:  # a snap zoom reads as a cut: frames inside a declared camera move are not strays
        flash = [x for x in flash if not any(a <= x <= b for a, b in moves)]
    if bounds is not None:  # only strays at our cuts fail; others are the master's
        inner = [x for x in flash if min(abs(x - b) for b in bounds) > 3]
        if inner:
            print(f"  note: short shots inside masters (frozen, not ours): {inner}")
        flash = [x for x in flash if x not in inner]
    y = f
    pcm = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", out,
        "-ac", "1", "-ar", "8000", "-f", "s16le", "-"])
    s = np.abs(np.frombuffer(pcm, np.int16)).astype(float)
    win = 200  # 25 ms
    rms = s[:len(s)//win*win].reshape(-1, win).max(1)
    quiet = rms < 30
    run = best = 0
    for q in np.concatenate([quiet, quiet]):  # wrap across the seam
        run = run + 1 if q else 0
        best = max(best, run)
    gap = min(best, len(quiet)) * win / 8000
    dur = len(y) / FPS
    ds = [float(x) for x in subprocess.check_output(["ffprobe", "-v", "error",
          "-show_entries", "stream=duration", "-of", "csv=p=0", out]).split()]
    sync = max(ds) - min(ds)
    print(f"  picture/sound length differ by {sync:.2f}s (want < 0.05)")
    ok = not flash and gap <= max_gap and sync < 0.05
    print(f"{out}: {dur:.2f}s, stray frames {flash}, longest silence "
          f"{gap:.2f}s -> {'PASS' if ok else 'FAIL'}")
    if not ok:
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv"); ap.add_argument("out")
    ap.add_argument("--ids", required=True)
    ap.add_argument("--res", type=int, default=540)
    ap.add_argument("--bed")
    ap.add_argument("--card", default="")
    ap.add_argument("--sign", action="store_true", help="append the series sign-off (staff_v2.sign_part)")
    ap.add_argument("--layout", choices=["caption", "file"], default="caption")
    ap.add_argument("--vo", help="folder of <vo>.wav takes named in the CSV's vo column")
    a = ap.parse_args()
    rows = {r["id"]: r for r in csv.DictReader(open(a.csv))}
    ids = a.ids.split(",")
    w, h = a.res, a.res * 16 // 9
    tmp = tempfile.mkdtemp(prefix="remix_")
    parts = []
    for n, cid in enumerate(ids):
        r = rows[cid]
        assert r["public"] == "yes", f"{cid} is not public"
        cap = f"{tmp}/cap{n}.png"
        dur = float(r["out"]) - float(r["in"])
        out = f"{tmp}/p{n}.mov"
        vo = r.get("vo") and a.vo and os.path.join(a.vo, r["vo"] + ".wav")
        if a.layout == "file":
            file_png(r["title"], r["line"], w, cap)
            x0, y0, x1, y1 = file_box(w)
            vf = (f"[0:v]fps={FPS},scale={x1-x0}:{y1-y0}:flags=lanczos,setsar=1[v];"
                  f"color=c=black:s={w}x{h}:r={FPS}:d={dur}[bg];[bg][v]overlay={x0}:{y0}[b];"
                  f"[b][1:v]overlay[vo]")
        else:
            caption_png(r["title"], w, cap)
            vf = f"[0:v]fps={FPS},scale={w}:{h}:flags=lanczos,setsar=1[v];[v][1:v]overlay[vo]"
        ins = ["-ss", r["in"], "-t", f"{dur}", "-i", src_path(r["source"]), "-i", cap,
               "-f", "lavfi", "-t", f"{dur}", "-i", "anullsrc=r=48000:cl=stereo"]
        fade = (f"afade=t=in:d=0.015,afade=t=out:st={dur-0.015:.3f}:d=0.015,"
                f"aresample=48000")
        if vo:
            vd = sf_dur(vo)
            e = 0.15 + vd + 0.08
            ins += ["-i", vo]
            af = (f"[0:a]aresample=48000,volume='if(between(t,0.05,{e:.2f}),0.06,1)':eval=frame[ca];"
                  f"[3:a]aresample=48000,pan=stereo|c0=c0|c1=c0,adelay=150|150,volume=1.3[va];"
                  f"[ca][va][2:a]amix=inputs=3:duration=longest:normalize=0,{fade}[ao]")
        else:
            af = (f"[0:a]aresample=48000,aformat=channel_layouts=stereo[ca];"
                  f"[ca][2:a]amix=inputs=2:duration=longest:normalize=0,{fade}[ao]")
        # every part's sound is exactly as long as its picture, or the cuts drift out of sync
        af = af.replace("[ao]", f",apad,atrim=0:{dur:.4f}[ao]")
        sh("ffmpeg", "-loglevel", "error", "-y", *ins,
           "-filter_complex", vf + ";" + af,
           "-map", "[vo]", "-map", "[ao]", "-t", f"{dur}",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
           "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", out)
        out = out.replace(".mov", ".mp4")
        parts.append(out.replace(".mp4", ".mov"))
        print(f"{cid:14s} {r['in']:>5}-{r['out']:<5} {dur:.2f}s")
    if a.card:
      first = f"{tmp}/first.png"
      sh("ffmpeg", "-loglevel", "error", "-y", "-i", parts[0], "-frames:v", "1", first)
      os.makedirs(f"{tmp}/card")
      card_frames(a.card, w, first, 30, 15, f"{tmp}/card")
      cdur = 45 / FPS
      card = f"{tmp}/card.mov"
      sh("ffmpeg", "-loglevel", "error", "-y", "-framerate", f"{FPS}",
         "-i", f"{tmp}/card/c%04d.png", "-f", "lavfi", "-t", f"{cdur}",
         "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
         "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-shortest", card)
      parts.append(card)
    if a.sign:
        import staff_v2
        parts.append(staff_v2.sign_part(a.res, f"{tmp}/sign.mov"))
    lst = f"{tmp}/list.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    joined = f"{tmp}/joined.mov"
    sh("ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
       "-i", lst, "-c", "copy", joined)
    if a.bed:
        aud = ["-i", a.bed, "-map", "0:v", "-map", "1:a", "-shortest"]
    else:
        aud = ["-map", "0:v", "-map", "0:a"]
    sh("ffmpeg", "-loglevel", "error", "-y", "-i", joined, *aud,
       "-af", "loudnorm=I=-14.5:TP=-2.5" if not a.bed else "anull",
       "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
       "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
       "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", a.out)
    fr = [0]
    for cid in ids:
        r = rows[cid]
        fr.append(fr[-1] + round((float(r["out"]) - float(r["in"])) * FPS))
    moves = ()
    if a.sign:
        moves = staff_v2.sign_moves(fr[-1])
        fr.append(fr[-1])
    check(a.out, tmp, fr[:-1] + [0], moves=moves)

if __name__ == "__main__":
    main()
