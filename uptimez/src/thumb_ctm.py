"""Coming to the Meeting: cover versions A/B/C (1 Jan 2027, /cover). Drawn natively at 1080x1920 (rv_scale 2x) with the
film's own office shots through a cover camera (ctm_office_reframe's switches), never a cropped film frame.

A  CHECK FOR BOMBS.        Father's line; the bodyguard stands over Don asleep on his throne (3.2b, the cold viewers'
                           screenshot 3/3: "Mm... boom." with the guard beside the sleeping boss)
B  CLEAR.                  the guard's line; he stands proud beside the coffee machine he "checked": its light red, smoke
                           out of the top (the film's smoke22 drawn at the cover's scale)
C  MOVE TOMORROW TO FRIDAY. Don's last line, asleep under his REVIEW TOMORROW tag

python3 thumb_ctm.py <outdir> [A B C] [--checks]
"""
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
import cairo  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402

INK = (0.13, 0.11, 0.10)
GOLD = (0.98, 0.80, 0.22)

VERS = {
    "A": dict(sid="3.2b", cam=(486, 318, 1.85), env={"CTM_BARE": "1", "CTM_GUARD32": "556"}, title="CHECK FOR BOMBS.", ty=420),
    "B": dict(sid="3.3b", cam=(826, 262, 2.75), env={}, title="CLEAR.", ty=420, smoke=True),
    "C": dict(sid="3.2b", cam=(432, 330, 2.5), env={"CTM_BARE": "1", "CTM_GUARD32": "900"},
              title=["MOVE TOMORROW", "TO FRIDAY."], ty=400),
}

RENDER = r'''
import sys, os
HERE = %(here)r; sys.path.insert(0, HERE); os.chdir(HERE)
import rv_scale
rv_scale.S[0] = 2
import fs_set
fs_set.portrait = lambda *a, **k: None               # cover: a plain wall behind the title (rules-covers 1.6)
sys.argv = ["x", %(sid)r, "%(cx)s", "%(cy)s", "%(z)s", %(out)r]
exec(open("ctm_office_reframe.py").read())
'''


def shot(v, out):
    cx, cy, z = v["cam"]
    src = RENDER % dict(here=HERE, sid=v["sid"], cx=cx, cy=cy, z=z, out=out)
    p = "/tmp/_thumb_ctm_%d.py" % os.getpid()
    open(p, "w").write(src)
    env = dict(os.environ, CTM_NOBADGE="1", **v["env"])
    subprocess.run([sys.executable, p], check=True, env=env, stdout=subprocess.DEVNULL)
    return Image.open(out).convert("RGB")


def smoke(im):
    """the film's smoke22 look at the cover's scale: the machine's green light found and turned red, dark lumps above"""
    a = np.asarray(im).astype(int)
    import cv2
    g = ((a[..., 1] > 150) & (a[..., 0] < 120) & (a[..., 2] < 140)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(g)
    best = None                                       # the light: the roundest green blob of a light's size
    for i in range(1, n):
        w_, h_, ar = st[i, 2], st[i, 3], st[i, 4]
        if 150 < ar < 6000 and 0.7 < w_ / max(1, h_) < 1.4:
            fill = ar / float(w_ * h_)
            if best is None or fill > best[0]:
                best = (fill, i)
    i = best[1]; lx, ly = int(cen[i][0]), int(cen[i][1])
    k = st[i, 2] / 18.0
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, im.width, im.height); c = cairo.Context(s)
    gr = cairo.RadialGradient(lx, ly, 2 * k, lx, ly, 26 * k)
    gr.add_color_stop_rgba(0, 1, 0.25, 0.2, 0.75); gr.add_color_stop_rgba(1, 1, 0.1, 0.1, 0)
    c.set_source(gr); c.arc(lx, ly, 26 * k, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(0.9, 0.12, 0.1); c.arc(lx, ly, 9 * k, 0, 2 * math.pi); c.fill()
    tx, ty = lx - 4 * k, ly - 34 * k                   # the machine's top left, clear of the guard's face (he leans
    for dx, v in ((0, 1.0), (-18, 0.8), (10, 0.6), (-4, 0.35)):   # over its right side): the smoke drifts left and up
        x, y, r = tx + (dx - 30 * v) * k, ty - 90 * v * k, (12 + 24 * v) * k
        for ox, oy, rr in ((0, 0, 1.0), (-0.55, 0.25, 0.7), (0.55, 0.2, 0.75), (0.1, -0.45, 0.7)):
            cx_, cy_, R = x + ox * r, y + oy * r, rr * r
            gg = cairo.RadialGradient(cx_, cy_, R * 0.2, cx_, cy_, R)
            al = 0.85 - 0.35 * v
            gg.add_color_stop_rgba(0, 0.2, 0.19, 0.21, al); gg.add_color_stop_rgba(0.7, 0.26, 0.25, 0.27, al * 0.8)
            gg.add_color_stop_rgba(1, 0.3, 0.3, 0.32, 0)
            c.set_source(gg); c.arc(cx_, cy_, R, 0, 2 * math.pi); c.fill()
    tp = "/tmp/_smoke_%d.png" % os.getpid(); s.write_to_png(tp)
    t = Image.open(tp); im = im.copy(); im.paste(t, (0, 0), t)
    return im


def headline(im, lines, y, size=170):
    """the series' joke-cover title (thumb_rv16.headline): Lilita One, a fat ink outline, a soft drop, gold"""
    if isinstance(lines, str):
        lines = [lines]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
    c.select_font_face("Lilita One")
    sz = size
    while True:
        c.set_font_size(sz)
        if max(c.text_extents(t).x_advance for t in lines) <= 960:
            break
        sz -= 4
    for i, txt in enumerate(lines):
        e = c.text_extents(txt); x = 540 - e.x_advance / 2; yy = y + i * sz * 1.02
        c.move_to(x + 8, yy + 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
        c.move_to(x, yy); c.text_path(txt)
        c.set_source_rgb(*INK); c.set_line_width(24); c.set_line_join(1); c.stroke_preserve()
        c.set_source_rgb(*GOLD); c.fill()
    tp = "/tmp/_title_%d.png" % os.getpid(); s.write_to_png(tp)
    t = Image.open(tp); im = im.copy(); im.paste(t, (0, 0), t)
    return im


def build(key, outdir):
    v = VERS[key]
    base = os.path.join(outdir, "ctm_cover_%s_notitle.png" % key)
    im = shot(v, base)
    if v.get("smoke"):
        im = smoke(im)
    im.save(base)
    out = os.path.join(outdir, "ctm_cover_%s.png" % key)
    headline(im, v["title"], v["ty"]).save(out)
    return out


def checks(outdir, keys="ABC"):
    """rules-covers 2: full size, 120x213 (the feed), the profile-grid crop (y 240-1680), the picture without its words"""
    from PIL import ImageDraw, ImageFont
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
    W = 540 + 20 + 120 + 20 + 405 + 20 + 240 + 20
    sheet = Image.new("RGB", (W, len(keys) * 1010), (250, 246, 238)); d = ImageDraw.Draw(sheet)
    for i, k in enumerate(keys):
        im = Image.open(os.path.join(outdir, "ctm_cover_%s.png" % k)).convert("RGB")
        nt = Image.open(os.path.join(outdir, "ctm_cover_%s_notitle.png" % k)).convert("RGB")
        y = i * 1010; t = VERS[k]["title"]; t = " ".join(t) if isinstance(t, list) else t
        d.text((10, y + 8), "%s  %s   full / 120x213 / grid crop / no words 240" % (k, t), fill=(30, 20, 20), font=f)
        sheet.paste(im.resize((540, 960), Image.LANCZOS), (10, y + 40))
        sheet.paste(im.resize((120, 213), Image.LANCZOS), (570, y + 40))
        g = im.crop((0, 240, 1080, 1680)).resize((405, 540), Image.LANCZOS)
        sheet.paste(g, (710, y + 40)); d.rectangle((710, y + 40, 1115, y + 580), outline=(200, 40, 40), width=2)
        sheet.paste(nt.resize((240, 427), Image.LANCZOS), (1135, y + 40))
    p = os.path.join(outdir, "ctm_cover_checks.png"); sheet.save(p)
    return p


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
    keys = [a for a in sys.argv[2:] if a in VERS] or ["A", "B", "C"]
    for k in keys:
        print(build(k, out))
    if "--checks" in sys.argv:
        print(checks(out, "".join(keys)))
