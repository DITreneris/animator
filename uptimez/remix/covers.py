"""Covers for the remix films, 1080x1920, drawn with the brand marks.
  python3 covers.py outdir
"""
import csv, os, subprocess, sys, tempfile
import cairo
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import staff_frame as fr, staff_v2 as sv, remix  # noqa: E402
brand = fr.brand
W, H = 1080, 1920
T = tempfile.mkdtemp(prefix="cov_")
# face crop on a frame of each badge clip: (time, cx, cy, zoom). Times sit before the clip's bubble where one would be cut.
FACE = {"don": (0.5, 0.50, 0.36, 3.0), "robot": (14.35, 0.38, 0.47, 2.3), "sofia": (4.2, 0.50, 0.50, 1.7),
        "client": (30.3, 0.47, 0.57, 2.3), "pam": (25.9, 0.50, 0.42, 1.15), "mom": (38.15, 0.74, 0.36, 2.5)}


def frame(src, t):
    p = f"{T}/g.png"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t}", "-i", src, "-frames:v", "1",
                    "-vf", "scale=1080:1920:flags=lanczos", p], check=True)
    return Image.open(p).convert("RGB")


def crop(im, cx, cy, z, size):
    w, h = im.size
    ar = size[0] / size[1]
    ch = h / z; cw = ch * ar
    if cw > w:
        cw = w; ch = cw / ar
    l = min(max(cx * w - cw / 2, 0), w - cw); t = min(max(cy * h - ch / 2, 0), h - ch)
    return im.resize(size, Image.LANCZOS, box=(l, t, l + cw, t + ch))


def base():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    c.set_source_rgb(*fr.NAVY); c.paint()
    c.set_source_rgba(1, 1, 1, 0.025); c.set_line_width(2)
    for x in range(-H, W, 28):
        c.move_to(x, 0); c.line_to(x + H, H)
    c.stroke()
    return surf, c


def to_pil(surf):
    p = f"{T}/s.png"; surf.write_to_png(p)
    return Image.open(p).convert("RGBA")


def text(c, s, size, x, y, col, center=False):
    fr._font(c, size)
    if center:
        x -= c.text_extents(s).x_advance / 2
    c.move_to(x, y); c.set_source_rgb(*col); c.show_text(s)


def cells(c, n_cols, cw, ch, gap, y0, strip=0):
    x0 = (W - n_cols * cw - (n_cols - 1) * gap) / 2
    def box(i):
        return x0 + (i % n_cols) * (cw + gap), y0 + (i // n_cols) * (ch + strip + gap)
    return box


def staff(out):
    surf, c = base()
    brand.lockup(c, (W - 430) / 2, 200, 84, ink=(1, 1, 1), mark_bg=(0.17, 0.23, 0.38))
    fr._font(c, 118)
    w1 = c.text_extents("MEET THE ").x_advance; w2 = c.text_extents("STAFF").x_advance
    text(c, "MEET THE ", 118, (W - w1 - w2) / 2, 440, (1, 1, 1))
    text(c, "STAFF", 118, (W - w1 - w2) / 2 + w1, 440, fr.GREEN)
    cw, ch, gap, strip = 304, 470, 24, 70
    box = cells(c, 3, cw, ch, gap, 520, strip)
    order = ["don", "sofia", "pam", "robot", "client", "mom"]
    for i, k in enumerate(order):
        x, y = box(i)
        c.set_source_rgb(*fr.CREAM); brand._rrect(c, x - 8, y - 8, cw + 16, ch + strip + 16, 22); c.fill()
        c.set_source_rgb(*fr.NAVY); brand._rrect(c, x, y + ch + 6, cw, strip - 6, 10); c.fill()
        nm = sv.CAST[k][0]
        text(c, nm, fr._fit(c, nm, 48, cw - 30), x + cw / 2, y + ch + 54, (1, 1, 1), True)
    fr._font(c, 46)
    wa = c.text_extents("99.9% uptime. ").x_advance; wb = c.text_extents("0% findability.").x_advance
    text(c, "99.9% uptime. ", 46, (W - wa - wb) / 2, 1740, (1, 1, 1))
    text(c, "0% findability.", 46, (W - wa - wb) / 2 + wa, 1740, fr.GREEN)
    im = to_pil(surf)
    for i, k in enumerate(order):
        x, y = box(i)
        im.paste(crop(frame(sv.CAST[k][3], FACE[k][0]), *FACE[k][1:], (cw, ch)), (int(x), int(y)))
    im.convert("RGB").save(out); return out


def trailer(out):
    room = Image.open(sv.ROOM_HI).convert("RGB")
    rh = room.height; cx = 1285 / 1920 * rh; w = rh * 9 / 16
    im = room.resize((W, H), Image.LANCZOS, box=(cx - w / 2, 0, cx + w / 2, rh)).convert("RGBA")
    im = Image.alpha_composite(im, Image.open(fr.big_title(f"{T}/bt.png", 1.0, 1.0, cy=470)))
    im = Image.alpha_composite(im, Image.open(fr.sign_plate(f"{T}/sp.png", 1.0, y=1480)))
    im.convert("RGB").save(out); return out


# 0:01 cover: one frame per opening joke, picked for the face or the action, not the sign: (time, cx, cy, zoom)
PICK = {"ep01_brew": (2.05, 0.50, 0.45, 1.5), "ep03_slap": (0.47, 0.50, 0.22, 1.7), "ep04_hat": (1.5, 0.62, 0.66, 2.3),
        "ep05_stamp": (0.9, 0.50, 0.45, 1.4), "ep06_door": (1.5, 0.50, 0.47, 1.55), "ep07_heart": (0.9, 0.36, 0.76, 2.0),
        "ep08_calls": (1.0, 0.50, 0.55, 1.4), "ep09_catch": (1.3, 0.50, 0.63, 2.2), "ep10_bonk": (0.75, 0.45, 0.42, 1.8),
        "ep11_bounce": (0.4, 0.55, 0.40, 1.7), "noir3_punch": (1.5, 0.50, 0.42, 1.5)}


def zero_one(out, clips=os.path.join(HERE, "clips_v1.csv")):
    from PIL import ImageDraw
    rows = list(csv.DictReader(open(clips)))
    surf, c = base()
    brand.lockup(c, (W - 430) / 2, 200, 84, ink=(1, 1, 1), mark_bg=(0.17, 0.23, 0.38))
    fr._font(c, 250)
    w0 = c.text_extents("0").x_advance; wc = c.text_extents(":").x_advance; w1 = c.text_extents("01").x_advance
    x = (W - w0 - wc - w1) / 2
    text(c, "0", 250, x, 540, (1, 1, 1)); text(c, ":", 250, x + w0, 530, fr.GREEN); text(c, "01", 250, x + w0 + wc, 540, (1, 1, 1))
    text(c, "11 episodes. 11 opening jokes.", 46, W / 2, 630, fr.MUTED, True)
    im = to_pil(surf)
    cw, ch, gap = 300, 262, 26
    box = cells(c, 3, cw, ch, gap, 706)
    cream = tuple(int(v * 255) for v in fr.CREAM) + (255,)
    for i in range(12):
        cell = Image.new("RGBA", (cw + 16, ch + 16), (0, 0, 0, 0))
        d = ImageDraw.Draw(cell)
        d.rounded_rectangle([0, 0, cw + 15, ch + 15], 20, fill=cream)
        if i < len(rows):
            r = rows[i]; t, cx, cy, z = PICK[r["id"]]
            pic = crop(frame(remix.src_path(r["source"]), t), cx, cy, z, (cw, ch))
        else:
            ms = cairo.ImageSurface(cairo.FORMAT_ARGB32, cw, ch); mc = cairo.Context(ms)
            mc.set_source_rgb(0.17, 0.23, 0.38); mc.paint()
            brand.mark(mc, (cw - 170) / 2, (ch - 170) / 2, 170, bg=fr.NAVY)
            ms.write_to_png(f"{T}/m.png"); pic = Image.open(f"{T}/m.png").convert("RGB")
        mask = Image.new("L", (cw, ch), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, cw - 1, ch - 1], 14, fill=255)
        cell.paste(pic, (8, 8), mask)
        cell = cell.rotate([-2.6, 1.8, -1.4, 2.4][(i + i // 3) % 4], resample=Image.BICUBIC, expand=True)
        bx, by = box(i)
        im.alpha_composite(cell, (int(bx - 8 - (cell.width - cw - 16) / 2), int(by - 8 - (cell.height - ch - 16) / 2)))
    im.convert("RGB").save(out); return out


def approved(out):
    """APPROVED. cover: the robot asks, three answers, one giant stamp."""
    import approved as ap
    from PIL import ImageDraw
    surf, c = base()
    brand.lockup(c, (W - 430) / 2, 200, 84, ink=(1, 1, 1), mark_bg=(0.17, 0.23, 0.38))
    text(c, "Human approval required.", 52, W / 2, 400, fr.MUTED, True)
    im = to_pil(surf)
    picks = [("ep10", 23.9, 0.74, 0.36, 1.6), ("ep4", 26.1, 0.50, 0.50, 1.25), ("ep11a", 8.9, 0.62, 0.40, 1.9)]
    cw, ch = 300, 560
    x0 = (W - 3 * cw - 2 * 30) / 2
    cream = tuple(int(v * 255) for v in fr.CREAM) + (255,)
    P = {p[0]: p for p in ap.PAIRS}
    for i, (pid, t, cx, cy, z) in enumerate(picks):
        cell = Image.new("RGBA", (cw + 16, ch + 16), (0, 0, 0, 0))
        ImageDraw.Draw(cell).rounded_rectangle([0, 0, cw + 15, ch + 15], 20, fill=cream)
        cell.paste(crop(frame(P[pid][2], t), cx, cy, z, (cw, ch)), (8, 8))
        cell = cell.rotate([-3, 2, -2][i], resample=Image.BICUBIC, expand=True)
        im.alpha_composite(cell, (int(x0 + i * (cw + 30) - 8), 520))
    ss = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); sc = cairo.Context(ss)
    sc.translate(540, 1320); sc.scale(2.3, 2.3); sc.translate(-540, -1320)
    fr.stamp(sc, "APPROVED", 540, 1320, maxw=520, rot=-0.12)
    ss.write_to_png(f"{T}/st.png")
    im = Image.alpha_composite(im, Image.open(f"{T}/st.png"))
    s2, c2 = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H), None
    c2 = cairo.Context(s2)
    fr._font(c2, 46)
    wa = c2.text_extents("99.9% uptime. ").x_advance; wb = c2.text_extents("0% findability.").x_advance
    text(c2, "99.9% uptime. ", 46, (W - wa - wb) / 2, 1740, (1, 1, 1))
    text(c2, "0% findability.", 46, (W - wa - wb) / 2 + wa, 1740, fr.GREEN)
    s2.write_to_png(f"{T}/tl.png")
    im = Image.alpha_composite(im, Image.open(f"{T}/tl.png"))
    im.convert("RGB").save(out); return out


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    print(staff(f"{d}/uptimez_remix_meet_the_staff_cover.png"))
    print(trailer(f"{d}/uptimez_remix_meet_the_staff_trailer_cover.png"))
    print(zero_one(f"{d}/uptimez_remix_zero_one_cover.png"))
    print(approved(f"{d}/uptimez_remix_approved_cover.png"))
