"""Season 2 prop sheet v3: Father's bag of club money (E02 Risen, E2-22, E2-30; ledger S13). Tomas 22 Dec: Mom stands
under the hall TV, then sees the bag being received; the bag shots need props. Props only: no hand and no cast is drawn
(the hands are Gemini paints on the shots' own work frames, HANDS.md step 0).
Reused, not invented: the hundred of Office Noir 2 (noir2_cast_v16.money v3: grey-green, a frame, an oval, 100), the
lion of Father's club (Noir 5) redrawn as one simple gold mark, his velvet and gold (dh_cast.VELVET, GOLD).
  bundle(k, x, y, s, ang)      a brick of hundreds under the club's paper band
  bag(k, x, y, s, state, col)  (x, y) = the middle of its bottom; state: "closed" | "open" | "jammed"; col: "green" | "velvet"
In the shot: the CEO office as built in E01 (e01_office_don.composite, Don's box empty) and the hall's view through the
office glass (s2_hdoor_v1.CAM). Nothing shared is edited.
v2 (22 Dec, outside review of v1; Tomas: "liutas butu gerai, veliau padarys DON rebranding ir pakeis i PAM-CAT"): green;
the body 15 % longer, short handles (v1 read as a handbag); five bundles at uneven heights and tilts; one club mark,
club_mark(), on the bag and the bands: the lion until Don's rebranding (E12), then the Pam-Cat cat goes into MARKS;
the bag darker behind the glass (the notes were as light as in the office, the body was washed out). The base and the
sides are the same drawing closed and open.
  python3 bag_sheet_v3.py <out dir>
v3 (22 Dec, second review, Tomas: "tobulinam ir judam toliau"): the money is one overfull pile (bundles cover each other,
one high, one lying); the bottom bulges, the same in every state; a micro lion on the bands (mane, eyes, nose); the state
"jammed": zipped in a hurry, one note caught in the zip (BAG-05, in place of the stuck-blind gag); Mom's view pushed in
(GLASS_CAM: the bag's own size is unchanged), the desk chair clear of the bag, the blinds' lines paler in this shot only."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(HERE, "..")
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else "/tmp/bag"
STILL = os.path.join(S2, "runway", "p5_key_gemini_v1.png")
sys.argv = ["x", STILL, OUT]
for p in (os.path.join(S2, "..", "src"), os.path.join(S2, "split"), os.path.join(S2, "episodes", "01-breaking")):
    sys.path.insert(0, p)
import cairo, cv2, numpy as np
import rv_poses                                              # import order of e01_hall
import office_s2_v2 as OF
import split_s2_v1 as SP
import bp_set as bs
import kit
from kit import Ctx, cut, rect, ellipse, INK
from dh_cast import VELVET, VELVET_D, GOLD

NOTE, NOTE_DK, NOTE_LT = (0.66, 0.74, 0.62), (0.30, 0.38, 0.30), (0.84, 0.88, 0.80)
COLS = {"green": ((0.12, 0.32, 0.20), (0.07, 0.21, 0.13)), "velvet": (VELVET, VELVET_D)}
STRAP = (0.16, 0.15, 0.16)
Wb, Hb = 202, 86                                              # the bag's body, units


def lion_mark(c):
    """the lion's head as one simple mark: a dark-gold mane of thirteen points, a pale gold face with a long broad nose"""
    dark = (0.20, 0.11, 0.05)
    pts = []
    for i in range(26):
        a = math.pi * i / 13 - math.pi / 2; rr = 25 if i % 2 == 0 else 18.5
        pts.append((rr * math.cos(a), rr * math.sin(a) * 1.04))
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.close_path(); c.set_source_rgb(*GOLD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
    c.move_to(-8, -13); c.line_to(8, -13); c.curve_to(14, -8, 12, 2, 8, 6); c.curve_to(9, 13, 4, 16, 0, 16)
    c.curve_to(-4, 16, -9, 13, -8, 6); c.curve_to(-12, 2, -14, -8, -8, -13); c.close_path()
    c.set_source_rgb(1.0, 0.91, 0.62); c.fill_preserve(); c.set_source_rgb(*dark); c.set_line_width(1.8); c.stroke()
    c.set_source_rgb(*dark)
    for sx in (-1, 1):                                          # heavy slanted eyes
        c.move_to(sx * 10, -6.5); c.line_to(sx * 3.4, -3.2); c.line_to(sx * 8.6, -2); c.close_path(); c.fill()
        c.set_line_width(1.5); c.move_to(sx * 2.8, -3); c.line_to(sx * 3.6, 4); c.stroke()             # the bridge
        c.move_to(0, 9.5); c.curve_to(sx * 1, 12.5, sx * 5, 12.5, sx * 6, 10.5); c.stroke()             # the muzzle
    c.move_to(-5.4, 3.6); c.line_to(5.4, 3.6); c.line_to(0, 9.8); c.close_path(); c.fill()             # the nose


def lion_micro(c):
    """for the bands and small props: the mane, two eyes, the nose"""
    c.new_path()
    for i in range(18):
        a = math.pi * i / 9 - math.pi / 2; rr = 25 if i % 2 == 0 else 17
        c.line_to(rr * math.cos(a), rr * math.sin(a))
    c.close_path(); c.set_source_rgb(*GOLD); c.fill()
    c.set_source_rgb(0.20, 0.11, 0.05)
    for sx in (-1, 1):
        c.move_to(sx * 12, -7); c.line_to(sx * 3, -2.5); c.line_to(sx * 10, 0); c.close_path(); c.fill()
    c.move_to(-7, 4); c.line_to(7, 4); c.line_to(0, 13); c.close_path(); c.fill()


MARKS = {"lion": (lion_mark, lion_micro)}                                   # "pamcat": the cat, when Don rebrands the club (E12)
CLUB = ["lion"]


def club_mark(k, x, y, s=1.0, micro=False):
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s); MARKS[CLUB[0]][micro](c); c.restore()


def bundle(k, x, y, s=1.0, ang=0.0, lit=1.0):
    """standing on its short side: the face of the top note, the stack's thickness at the right, the band across"""
    c = k.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    cut(k, [(13, -56), (20, -52), (20, -2), (13, -4)], NOTE_LT, shadow=False, lw=1.6)           # the edge of the stack
    c.set_source_rgb(*NOTE_DK); c.set_line_width(0.7)
    for dx in (15, 17):
        c.move_to(dx, -53); c.line_to(dx, -4); c.stroke()
    cut(k, [(-13, -56), (13, -56), (13, -4), (-13, -4)], tuple(min(1, v * lit) for v in NOTE), shadow=False, lw=1.8)
    c.set_source_rgb(*NOTE_DK); c.set_line_width(1.2); c.rectangle(-9.5, -52.5, 19, 45); c.stroke()
    kit.text(k, "100", 0, -44.5, 9, (0.16, 0.22, 0.16), bold=True)
    cut(k, [(-14, -35), (13.5, -35), (21, -32), (21, -18), (13.5, -21), (-14, -21)], VELVET, shadow=False, lw=1.6)
    club_mark(k, 0, -28, 0.27, micro=True)
    c.restore()


def bag(k, x, y, s=1.0, state="open", col="green", deep=1.0, lit=1.0):
    body, dark = [tuple(v * deep for v in t) for t in COLS[col]]
    c = k.c
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    w, h = Wb / 2, Hb

    def handle(lift, wide, lw=7):
        for col_, l in ((INK, lw + 4), (STRAP, lw)):
            c.set_source_rgb(*col_); c.set_line_width(l)
            c.move_to(-wide, -h * 0.45); c.line_to(-wide, -h); c.curve_to(-wide, -h - lift, wide, -h - lift, wide, -h)
            c.line_to(wide, -h * 0.45); c.stroke()
    if state == "open":                                        # the far lip, then the money, then the near side
        cut(k, [(-w + 6, -h + 14), (-w + 14, -h - 14), (w - 14, -h - 14), (w - 6, -h + 14)], tuple(v * 0.45 for v in dark), shadow=False, lw=2.4)
        for bx, by, sz, a in ((-34, 6, 1.18, -0.13), (30, -13, 1.22, 0.09), (-68, 16, 1.14, -0.52), (66, 15, 1.16, 0.47), (-45, 2, 1.24, 1.40)):
            bundle(k, bx, -h + by, sz, a, lit)                 # far to near; the last one lies across the front
        for sg in (-1, 1):                                     # the zip's two ends, folded out
            cut(k, [(sg * w, -h + 14), (sg * (w + 12), -h - 6), (sg * (w - 14), -h - 14), (sg * (w - 20), -h + 8)], body, shadow=False, lw=2.2)
    else:
        handle(17, 40)
        if state == "jammed":                                  # one hundred caught in the zip
            c.save(); c.translate(68, -h + 10); c.rotate(0.24); c.scale(1.5, 1.5)
            c.move_to(-13, 6); c.curve_to(-15, -10, -10, -22, -14, -38); c.line_to(12, -41); c.curve_to(15, -24, 10, -12, 13, 6); c.close_path()
            c.set_source_rgb(*[min(1, v * lit) for v in NOTE]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(2); c.stroke()
            c.set_source_rgb(*NOTE_DK); c.set_line_width(1.2)
            c.move_to(-10, 4); c.curve_to(-11, -10, -6.5, -21, -10, -34); c.line_to(8.5, -36.5); c.curve_to(11, -23, 6.5, -11, 9.5, 4); c.stroke()
            kit.text(k, "100", -0.5, -27, 10, (0.16, 0.22, 0.16), bold=True, rot=-0.10); c.restore()
    top = -h + (8 if state == "open" else 0)
    for shade in (True, False):                                # the body: slack, heavy at the bottom (one drawing for every state)
        c.save()
        if shade:
            c.translate(3, 4)
        c.move_to(-w + 12, top); c.line_to(w - 12, top); c.curve_to(w - 2, -h * 0.72, w + 11, -h * 0.42, w + 8, -h * 0.16)
        c.curve_to(w + 7, -2, w - 4, 0, w - 16, 0); c.curve_to(w * 0.4, 3, -w * 0.4, 3, -w + 16, 0)
        c.curve_to(-w + 4, 0, -w - 7, -2, -w - 8, -h * 0.16); c.curve_to(-w - 11, -h * 0.42, -w + 2, -h * 0.72, -w + 12, top); c.close_path()
        if shade:
            c.set_source_rgba(0, 0, 0, 0.22); c.fill()
        else:
            c.set_source_rgb(*body); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
        c.restore()
    for sg in (-1, 1):                                         # the end panels
        c.set_source_rgb(*dark); c.set_line_width(2.4)
        c.move_to(sg * (w - 20), top + 4); c.curve_to(sg * (w - 12), -h * 0.6, sg * (w - 12), -h * 0.3, sg * (w - 20), -4); c.stroke()
    c.set_source_rgb(*GOLD); c.set_line_width(2.6); c.set_dash([4, 3])
    c.move_to(-w + 16, top + 5); c.line_to(w - 16, top + 5); c.stroke(); c.set_dash([])          # the zip
    if state == "open":                                        # the near handle falls over the front
        for col_, l in ((INK, 10), (STRAP, 6.5)):
            c.set_source_rgb(*col_); c.set_line_width(l)
            c.move_to(-46, top + 8); c.curve_to(-50, h * 0.02, 50, h * 0.02, 46, top + 8); c.stroke()
        club_mark(k, 0, -h * 0.47, 1.12)
    else:
        handle(12, 44); club_mark(k, 0, -h * 0.42, 1.12)
    c.restore()


def paper(w, h, fn, sil=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    fn(Ctx(c, 0)); s.flush()
    a = np.ndarray((h, w, 4), np.uint8, s.get_data()).astype(np.float32)
    al = a[..., 3:] / 255
    rgb = np.zeros_like(a[..., :3]) if sil else a[..., :3]
    if sil:
        al = (al > 0.6).astype(np.float32)
    return (rgb + np.float32([226, 238, 245]) * (1 - al)).clip(0, 255).astype(np.uint8)


def office(col, x=106, y=690, s=0.86, state="open"):
    """E01's room as built: the Client centre, Father right; Don's mark is empty and the bag stands there on the desk"""
    import e01_office_don as D
    D.DON_HIDE[0] = True
    try:
        img = D.composite("stand")
    finally:
        D.DON_HIDE[0] = False
    return over(img, lambda k: (k.c.scale(2, 2), bag(k, x, y, s, state, col)))


def over(img, fn):
    a = np.dstack([img, np.full(img.shape[:2], 255, np.uint8)]).copy()
    s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, img.shape[1], img.shape[0])
    fn(Ctx(cairo.Context(s), 0)); s.flush()
    return a[..., :3].copy()


GLASS_CAM = (754, 311, 3.65)                                  # from H-DOOR (748, 284, 3.10): pushed in, the blinds cropped


def glass(col):
    """Mom's eyeline: the bag at the height of the window, before it goes down (stand-ins without hands, planning)"""
    import s2_hdoor_v1 as HD
    gx, gy, gw, gh = bs.OFFICE_GLASS

    def inside(k):
        c = k.c
        c.set_source_rgb(*[v * 0.70 for v in bs.WALL]); c.rectangle(gx, gy, gw, gh); c.fill()
        c.set_source_rgb(0.42, 0.08, 0.12)                     # Father, the chair and the Client, the guard: as s2_hdoor_v1
        c.move_to(gx + 14, gy + gh); c.curve_to(gx + 18, gy + 72, gx + 62, gy + 72, gx + 64, gy + gh); c.fill()
        c.set_source_rgb(0.62, 0.62, 0.64); HD._ell(c, gx + 40, gy + 66, 15, 17); c.fill()
        c.set_source_rgb(0.20, 0.14, 0.10); HD._ell(c, gx + 98, gy + 58, 16, 18); c.fill()
        c.set_source_rgb(0.30, 0.19, 0.12); c.move_to(gx + 72, gy + gh); c.line_to(gx + 74, gy + 76)
        c.curve_to(gx + 84, gy + 62, gx + 112, gy + 62, gx + 122, gy + 76); c.line_to(gx + 124, gy + gh); c.close_path(); c.fill()
        c.set_source_rgb(0.10, 0.10, 0.12); c.move_to(gx + 150, gy + gh); c.curve_to(gx + 146, gy + 84, gx + 200, gy + 84, gx + 204, gy + gh); c.fill()
        HD._ell(c, gx + 176, gy + 70, 14, 16); c.fill()
        bag(k, gx + 109, gy + gh + 1, 0.34, "open", col, deep=0.5, lit=1.12)
    keep = bs.BLINDS[0], bs.INSIDE[0]
    bs.BLINDS[0], bs.INSIDE[0] = "raised", inside
    try:
        def her(k):
            k.c.save(); k.c.translate(30, 22); HD.mom_shoulder(k); k.c.restore()
        img = SP.render(GLASS_CAM, SP.LAYOUTS["D"]["tv"], [her])
    finally:
        bs.BLINDS[0], bs.INSIDE[0] = keep
    y1 = int(960 + (203 - GLASS_CAM[1]) * GLASS_CAM[2] * 2)     # the raised blinds' lower edge
    top = img[:y1].astype(np.float32); fill = np.median(top.reshape(-1, 3), 0)
    img[:y1] = (top * 0.55 + fill * 0.45).astype(np.uint8)      # their lines paler
    return img


def sheet():
    from PIL import Image, ImageDraw, ImageFont
    import glob
    ft = lambda z: ImageFont.truetype(glob.glob("/usr/share/fonts/**/DejaVuSans-Bold.ttf", recursive=True)[0], z)
    os.makedirs(OUT, exist_ok=True)
    S = Image.new("RGB", (1700, 1900), "white"); d = ImageDraw.Draw(S)
    put = lambda im, x, y: S.paste(Image.fromarray(im[..., ::-1]), (x, y))
    d.text((20, 14), "S2 rekvizitas v3: klubo pinigų krepšys. Rankos dar nepieštos", font=ft(26), fill="black")
    P = [("Liūtas: pilnas / mažas", lambda k: (club_mark(k, 100, 100, 3.0), club_mark(k, 205, 205, 1.5, True))), ("Pluoštas", lambda k: bundle(k, 130, 250, 3.7)),
         ("1 UŽDARYTAS", lambda k: bag(k, 130, 215, 1.0, "closed")), ("2 PERPILDYTAS", lambda k: bag(k, 130, 225, 1.0, "open")),
         ("3 ĮSTRIGĘS BANKNOTAS", lambda k: bag(k, 130, 225, 1.0, "jammed"))]
    for i, (n, f) in enumerate(P):
        x = 20 + i * 335
        put(paper(260, 270, f), x, 60); d.text((x, 336), n, font=ft(16), fill="black")
        if i > 1:
            put(cv2.resize(paper(260, 270, f, True), (62, 65), interpolation=cv2.INTER_AREA), x + 264, 60)
    for i, (fn, kw, n) in enumerate(((office, {}, "Biure"), (glass, {}, "Mom akimis"), (office, dict(state="jammed"), "Biure, po to"))):
        im = fn("green", **kw); cv2.imwrite(os.path.join(OUT, "bag_v3_%d.png" % i), im)
        x = 20 + i * 560
        d.text((x, 375), n, font=ft(20), fill="black")
        put(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA), x, 405)
        put(cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA), x + 135, 1385)
    S.crop((0, 0, 1700, 1885)).save(os.path.join(OUT, "bag_sheet_v3.png"))


if __name__ == "__main__":
    sheet(); print("wrote", OUT)
