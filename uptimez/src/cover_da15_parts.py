"""Covers for the two parts of 15a "The Double Agent" (1080x1920; docs/rules-covers.md 0-2, 1.14 two parts, two pictures; the wall and
the gold title of episode 16's cover). Every headline is a line of its film. Drawn with the film's own shots on a plain wall.
  1   I PAY YOU!                  part 1: Don, furious, pulls his $49,999 throne from the smiling HR robot (outrage; person v robot; the throne)
  2A  NOBODY CROSSES THIS LINE.   (not used: at 120 px the roll reads as a pacifier) part 2: Don has stepped on his own tape and its roll hits him on the chin (the picture contradicts him)
  2B  PAM. WE NEED YOU.           part 2: a fist from off the frame drags Pam away, both coffees with her (shock; person v hand)
Usage, in a process where da_split is set up as for build(): cover(key) -> a picture; checks(paths, out)."""
import math
import os

import cairo

import da_hd15
import kit

WALL, FLOOR, INK, GOLD = (.285, .345, .455), (.200, .245, .335), (.13, .11, .10), (.98, .80, .22)
FONT = os.path.join(os.environ.get("UPTIMEZ", "/home/claude/uptimez"), "src", "title_data", "LilitaOne-Regular.ttf")
# read from its file, never installed: with it in the system the film's own bubbles and signs (kit.FONT asks for it first) change type


def headline(im, rows, y, size=190, step=.98):
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(FONT, size)
    while max(f.getlength(r) for r in rows) > 940:
        size -= 2; f = ImageFont.truetype(FONT, size)
    rgb = lambda q: tuple(int(round(v * 255)) for v in q)
    top = Image.new("RGBA", im.size); d = ImageDraw.Draw(top)
    for i, txt in enumerate(rows):
        d.text((548, y + 10 + i * size * step), txt, font=f, fill=(0, 0, 0, 90), anchor="ms", stroke_width=12, stroke_fill=(0, 0, 0, 90))
    for i, txt in enumerate(rows):
        d.text((540, y + i * size * step), txt, font=f, fill=rgb(GOLD) + (255,), anchor="ms", stroke_width=13, stroke_fill=rgb(INK) + (255,))
    return Image.alpha_composite(im.convert("RGBA"), top).convert("RGB")


def room(c, hz, lit=(560, 1050)):
    """a plain lit wall and a floor, in the cover's pixels"""
    c.set_source_rgb(*WALL); c.paint()
    g = cairo.RadialGradient(*lit, 60, *lit, 760); g.add_color_stop_rgba(0, 1, 1, 1, .20); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.paint()
    c.set_source_rgb(*FLOOR); c.rectangle(0, hz, 1080, 1920 - hz); c.fill()
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(0, hz); c.line_to(1080, hz); c.stroke()


def _shot(D, sid, seg, i, fn, face):
    """one drawing of the film with build()'s guards on, with the cover's own face for Don"""
    import da_canon15 as C15
    import da_faces15 as F5
    import da_frame15 as FR
    import da_gem_hands as GH
    import da_hand_gate as g
    import da_layouts as dl
    from da_layouts import ds
    keep = F5.DON.get(seg); F5.DON[seg] = [(0,) + tuple(face)]; dl.ELBOW_OUT[0] = sid[:2] in ("2.", "3.")
    try:
        with ds.no_badges(), dl.don_legs(), dl.sofia_lib_hands(), dl.face_guard(), C15.shot(sid):
            def again():
                g.reset(); del C15.FUNC[:]; C15.cut(sid, i); GH.frame(sid)
            again(); FR.AGAIN[0] = again
            return FR.draw(seg, i, fn)
    finally:
        F5.DON[seg] = keep
        del C15.FUNC[:]


def one(D, face=(40, None, 0), cam=(1.08, -.009, .012), i=24, robot=0, don=-14, tag=1.45):
    """(v2, 30 Dec, after a review) Don stands closer to the throne than in the film (the robot not: its elbow folds onto its own body), the camera nearer;
    the price ticket hangs nearer to us from the same ring (tag: its size here), or its number is lost at 120 px"""
    import dh_props as P
    import da_frame15 as FR
    import da_s8r as R
    D._closer("15a1"); keep, ref, pan = R.room, FR.REF["1.1h"], D.cam11h
    HZ = 560

    def plain(k):
        c = k.c; c.save(); c.scale(.5, .5); room(c, HZ * 2, (560, 760)); c.restore()
        c.set_source_rgb(*WALL); c.rectangle(-900, -900, 2400, 900); c.fill(); R.tape(k)
    lay = R.LAYOUTS["v4"]; old = dict(lay); rx, ry, rs = lay["ROBOT"]; price = P._price_tag
    lay.update(ROBOT=(rx + robot, ry, rs), DON_X=old["DON_X"] + don); R._SOLVED.clear()

    def big(k, style, seed):
        k.c.save(); k.c.translate(-52, -404); k.c.scale(tag, tag); k.c.translate(52, 404); price(k, style, seed); k.c.restore()
    P._price_tag = big; roll = R.roll_on_floor; R.roll_on_floor = lambda k: None                  # (the tape roll says nothing here)
    R.room, FR.REF["1.1h"], D.cam11h = plain, [(0,) + tuple(cam)], lambda t: (270, 480, 1.0)      # the whole tug, without the shot's own push
    try:
        with da_hd15.on():
            s = _shot(D, "1.1h", "1.1h", i, lambda: D._draw_new("s11_hold", i / 30.0), face)
        w = int(math.ceil(-cam[1] * 540 * cam[0] * 2)) + 2           # left of the set's own canvas: its edge column goes on
        s.set_device_scale(1, 1); col = cairo.ImageSurface(cairo.FORMAT_RGB24, 1, 1920); q = cairo.Context(col); q.set_source_surface(s, -w, 0); q.paint()
        c = cairo.Context(s); c.rectangle(0, 0, w, 1920); c.clip(); c.scale(w, 1); c.set_source_surface(col, 0, 0); c.get_source().set_filter(cairo.FILTER_NEAREST); c.paint()
        return s
    finally:
        R.room, FR.REF["1.1h"], D.cam11h = keep, ref, pan
        P._price_tag = price; R.roll_on_floor = roll; lay.update(old); R._SOLVED.clear()


def two_a(D, face=(60, 37, 0), cam=(1.275, -.207, -.0946), n=2):
    import da_frame15 as FR
    import da_layouts as L
    import da_rake15 as RK
    import ps_set as pss
    D._closer("15a2"); ref = FR.REF["0.1t"]; FR.REF["0.1t"] = [(0, 1.0, 0, 0)]

    def fn():
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960); c = cairo.Context(s); k = kit.Ctx(c, 0)
        c.save(); c.transform(FR.matrix(cam)); L.sbv.view(c, *D._CAM["3.4"][0]); hz = c.user_to_device(0, L.F)[1]; c.restore()
        c.save(); c.scale(.5, .5); room(c, hz * 2); c.restore()
        c.save(); c.transform(FR.matrix(cam)); L.sbv.view(c, *D._CAM["3.4"][0])
        at = lambda y: (pss.LINE_X + 34 * (y - L.F) / 160, 8.5 + 11.5 * (y - L.F) / 160)
        (a, p), (b, q) = at(L.F), at(1600)
        c.new_path(); c.move_to(a - p, L.F); c.line_to(a + p, L.F); c.line_to(b + q, 1600); c.line_to(b - q, 1600); c.close_path()
        c.set_source_rgb(*pss.TAPE); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2.4); c.stroke()
        RK.cast(n / 15.0)(k); c.restore()
        return s
    try:
        with da_hd15.on():
            return _shot(D, "3.4", "0.1t", n * 2, fn, face)
    finally:
        FR.REF["0.1t"] = ref


def two_b(D, frame=29, at=(-612, 512), z=1.80):
    import cv2
    import numpy as np
    import da_snatch15 as SN
    su, _ = SN._frame(frame); px = SN._T[frame][1].astype(np.float32); U = 3
    big = cv2.resize(px, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC); big = cv2.GaussianBlur(big, (0, 0), 1.7)
    big = np.clip(big + 1.6 * (big - cv2.GaussianBlur(big, (0, 0), 3.2)), 0, 255); big[..., :3] = np.minimum(big[..., :3], big[..., 3:])
    yy, xx = np.mgrid[:big.shape[0], :big.shape[1]] / float(U); lum = big[..., :3].mean(2)                      # the coffee in the air, lighter: it must read on blue
    air = (big[..., 2] > big[..., 0] + 6) & (lum > 14) & (lum < 120) & (big[..., 3] > 120) & (yy > 268) & (yy < 361) & ((xx < 455) | ((xx < 517) & (yy < 345)))
    air = cv2.GaussianBlur(air.astype(np.float32), (0, 0), 1.2)[..., None]; big[..., :3] = big[..., :3] * (1 - air) + np.array((44, 92, 150.)) * air
    al = big[..., 3:] / 255; inner = cv2.erode((al[..., 0] > .97).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32)
    k_ = cv2.GaussianBlur(inner, (0, 0), 1.5)[..., None]; ink = np.array(INK[::-1]) * 255                     # the key's olive rim -> the film's ink
    a2 = np.clip((al - .35) / .45, 0, 1); big = np.dstack([(big[..., :3] / np.maximum(al, .02) * k_ + ink * (1 - k_)).clip(0, 255) * a2, a2 * 255])
    big[..., :3] = np.minimum(big[..., :3], big[..., 3:])
    b = np.ascontiguousarray(big.round().astype(np.uint8)); pic = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, b.shape[1], b.shape[0])
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); room(c, 1640, (560, 950))
    c.save(); c.translate(at[0] + 690 * z, at[1] + 652 * z); c.scale(1, .16); c.set_source_rgba(0, 0, 0, .28); c.arc(0, 0, 120 * z, 0, 2 * math.pi); c.fill(); c.restore()
    c.save(); c.translate(*at); c.scale(z / U, z / U); c.set_source_surface(pic, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    cloth = [float(v) / 255 for v in np.median(px[272:285, 578:590, :3].reshape(-1, 3), 0)[::-1]]             # what the video smeared on her cardigan
    for x, y, a, b_ in ((536, 303, 13, 11), (536, 338, 11, 7), (577, 316, 28, 17)):
        c.save(); c.translate(at[0] + x * z, at[1] + y * z); c.scale(a * z, b_ * z); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*cloth); c.fill()
    c.save(); c.translate(at[0] + 577 * z, at[1] + 316 * z); c.rotate(-.14); c.scale(z, z)       # her flower, as in the film
    for q in range(5):
        a = q * 2 * math.pi / 5 - math.pi / 2; c.arc(7.5 * math.cos(a), 7.5 * math.sin(a), 6.2, 0, 2 * math.pi); c.set_source_rgb(.72, .60, .90); c.fill_preserve()
        c.set_source_rgb(.45, .33, .66); c.set_line_width(1.1); c.stroke()
    c.arc(0, 0, 4.2, 0, 2 * math.pi); c.set_source_rgb(.89, .67, .15); c.fill(); c.restore()
    c.set_source_rgb(*INK); c.set_line_width(11); c.set_line_cap(1)                                    # where he has her
    for x0, y0, x1, y1 in ((722, 258, 714, 236), (757, 252, 760, 226), (792, 262, 806, 241)):
        c.new_path(); c.move_to(at[0] + x0 * z, at[1] + y0 * z); c.line_to(at[0] + x1 * z, at[1] + y1 * z); c.stroke()
    s.flush(); cover._keep = b
    return s


COVERS = {"1": (one, ("I PAY YOU!",), 450), "2A": (two_a, ("NOBODY CROSSES", "THIS LINE."), 370), "2B": (two_b, ("PAM.", "WE NEED YOU."), 385)}


def cover(key, D, title=True, **kw):
    fn, rows, y = COVERS[key]; src = fn(D, **kw)
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(out); src.set_device_scale(1, 1)
    c.set_source_surface(src, 0, 0); c.paint()
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgba(0, 0, 0, 0, .22); g.add_color_stop_rgba(.25, 0, 0, 0, 0); g.add_color_stop_rgba(.8, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, .25); c.set_source(g); c.paint()
    out.flush()
    from PIL import Image
    im = Image.frombuffer("RGB", (1080, 1920), bytes(out.get_data()), "raw", "BGRX", 0, 1)
    return headline(im, rows, y) if title else im


def checks(paths, out):
    """each cover whole, without its title, 120x213 (the feed), the 1080x1440 grid crop"""
    from PIL import Image
    S = Image.new("RGB", (len(paths) * 900, 760), "white")
    for i, (p, bare) in enumerate(paths):
        im = Image.open(p).convert("RGB"); x = i * 900 + 10
        S.paste(im.resize((405, 720)), (x, 20)); S.paste(im.resize((120, 213)), (x + 420, 20))
        S.paste(Image.open(bare).convert("RGB").resize((240, 427)), (x + 420, 250)); S.paste(im.crop((0, 240, 1080, 1680)).resize((210, 280)), (x + 670, 20))
    S.save(out)
