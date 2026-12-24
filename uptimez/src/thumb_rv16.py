"""E16 "Approved." covers (22 Dec; /cover, docs/rules-covers.md par. 0-2, lessons 45-48): three versions, each one
emotion / one conflict / one object / one headline. Drawn with the film's own shot renderer at device scale 2
(rv_scale) under a cover camera, Don's face picked from the Gemini library: no film frame is cropped.
  A  APPROVED.    the robot on the throne, APPROVER: CEO with Don's face on its screen; Don, hands on hips, smug.
  B  TOMORROW?    Father has the ticket on TODAY; Don, sly, asks for tomorrow (the picture contradicts the title).
  C  OVERTHROWN.  the robot peeks from behind the throne and tips it; Don flies off asleep.
python3 thumb_rv16.py [outdir] [A|B|C ...] [--face N]"""
import os, sys, json
import cairo
from PIL import Image

EP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-review")
INK = (0.13, 0.11, 0.10)
GOLD = (0.98, 0.80, 0.22)
VERS = {   # act, shot, t, cover cam (x, y, zoom at 540), Don's face, headline, title y (1080 px)
    "A": dict(act=6, sid="6.7", t=0.45, cam=(390, 318, 2.6), face=81, title="APPROVED.", ty=420),
    "B": dict(act=6, sid="6.7b", t=0.6, cam=(462, 292, 1.95), face=87, title="TOMORROW?", ty=420),
    # A2 (22 Dec, outside cover review + Tomas "daryk A Approved"): the camera ~18 % closer and lower (crown clear of
    # the title, wheels out), the robot's screen shows only Don's face, bigger (no APPROVER: CEO type: rules-covers 1.5)
    "A2": dict(act=6, sid="6.7", t=0.45, cam=(378, 290, 3.06), face=81, title="APPROVED.", ty=420, face_only=True),
    "C": dict(act=1, sid="1.1b1", t=0.15, cam=(505, 345, 1.75), face=54, title="OVERTHROWN.", ty=420),
}


def shot(v, face=None):
    import rv_scale, rv_v11_still as V, rv_cams, rv_don_faces as DF
    V.setup(v["act"])
    if v["act"] == 7:
        import rv_film4_act7 as M7
        for k_ in ("7.1a", "7.1b", "7.2"):
            M7.A1.SHOTS.setdefault(k_, M7.A1.SHOTS.get("7.1b0"))
    keep = rv_cams.apply

    def apply(sid, sp):
        sp = keep(sid, sp)
        if sid == v["sid"] and v["cam"] and isinstance(sp, dict):
            sp = dict(sp); sp["cam"] = v["cam"]
        return sp
    rv_cams.apply = apply
    import rv_film4_act1 as F
    F.L.shake = lambda sp, sid, t: sp                      # a still: no shake
    F.L.SIGN[v["sid"]] = 0                                 # no drift
    f = face if face is not None else v["face"]
    DF.SCHEDULE[v["sid"]] = [(0, 99, (f, f, f), "talk")]   # "talk": the rig's lip-sync mouth is never drawn over it
    import rv_props as pr
    keep_screen = pr.screen
    if v.get("face_only"):
        pr.screen = _face_only(keep_screen)
    DF.BLINKS.pop(v["sid"], None)
    import bp_set as bs
    keep_portrait = bs.fs.portrait
    bs.fs.portrait = lambda *a, **kw: None                 # rules-covers 1.6: nothing on the wall behind the title
    rv_scale.S[0] = 2                                      # (the portrait for the cover only; logo and ticket stay)
    try:
        r = V.frame(v["act"], v["sid"], v["t"])
    finally:
        rv_scale.S[0] = 1; rv_cams.apply = keep; bs.fs.portrait = keep_portrait; pr.screen = keep_screen
    return (r[0] if isinstance(r, tuple) else r).convert("RGB")


def _face_only(orig):
    """the cover's APPROVER: CEO: the robot's round screen with Don's face alone, filling it (cover only)."""
    import math
    import rv_props as pr

    def screen(k, x, y, r, kind, shape="round", face_fn=None, pad=1.55):
        if kind != "APPROVER: CEO" or shape != "round":
            return orig(k, x, y, r, kind, shape, face_fn, pad)
        c = k.c; c.save()
        c.set_source_rgb(*pr.SCREEN_BG); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(*pr.SCREEN_INK, 0.18); c.set_line_width(r * 0.10); c.arc(x, y, r * 0.92, 0, 2 * math.pi); c.stroke()
        fy, fr = y + r * 0.10, r * 0.70
        if face_fn:
            c.save(); c.arc(x, fy, fr, 0, 2 * math.pi); c.clip(); face_fn(k, x, fy, fr); c.restore()
        else:
            pr._don_face(c, x, fy, fr * 0.83)
        c.restore()
    return screen


def headline(im, txt, y, size=170):
    """the series' joke-cover title (thumb_da15a.headline): Lilita One, a fat ink outline, a soft drop, gold."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
    c.select_font_face("Lilita One"); c.set_font_size(size)
    e = c.text_extents(txt)
    while e.x_advance > 960:
        size -= 4; c.set_font_size(size); e = c.text_extents(txt)
    x = 540 - e.x_advance / 2
    c.move_to(x + 8, y + 10); c.text_path(txt); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
    c.move_to(x, y); c.text_path(txt)
    c.set_source_rgb(*INK); c.set_line_width(24); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*GOLD); c.fill()
    tp = "/tmp/_title_%d.png" % os.getpid(); s.write_to_png(tp)
    t = Image.open(tp)
    im = im.copy(); im.paste(t, (0, 0), t)
    return im


def build(key, out, face=None, title=True):
    v = VERS[key]
    im = shot(v, face)
    if title:
        im = headline(im, v["title"], v["ty"])
    im.save(out)
    return out


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else EP
    keys = [a for a in sys.argv[2:] if a in VERS] or ["A", "B", "C"]
    face = int(sys.argv[sys.argv.index("--face") + 1]) if "--face" in sys.argv else None
    for k in keys:
        print(build(k, os.path.join(out, "rv_16_cover_%s.png" % k), face))
    if "--checks" in sys.argv:
        print(checks(out))


def checks(outdir, keys="ABC"):
    """rules-covers par. 2: each version at full size, at 120x213 (the feed) and in the profile-grid crop (y 240-1680)."""
    from PIL import ImageDraw, ImageFont
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
    W = 540 + 20 + 120 + 20 + 405 + 20
    sheet = Image.new("RGB", (W, len(keys) * (960 + 50)), (250, 246, 238)); d = ImageDraw.Draw(sheet)
    for i, k in enumerate(keys):
        im = Image.open(os.path.join(outdir, "rv_16_cover_%s.png" % k)).convert("RGB"); y = i * 1010
        d.text((10, y + 8), "%s  %s   full / 120x213 / grid crop" % (k, VERS[k]["title"]), fill=(30, 20, 20), font=f)
        sheet.paste(im.resize((540, 960), Image.LANCZOS), (10, y + 40))
        sheet.paste(im.resize((120, 213), Image.LANCZOS), (570, y + 40))
        g = im.crop((0, 240, 1080, 1680)).resize((405, 540), Image.LANCZOS)
        sheet.paste(g, (710, y + 40)); d.rectangle((710, y + 40, 1115, y + 580), outline=(200, 40, 40), width=2)
    p = os.path.join(outdir, "rv_16_cover_checks.png"); sheet.save(p)
    return p
