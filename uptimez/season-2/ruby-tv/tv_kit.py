"""Ruby TV: what both films share: the show's frame, Ruby's library pictures as they are painted, the captions, the board sheet.
Needs E02_CUT=<E02 cut> (the studio with the two armchairs is E02's own frame)."""
import os, sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.dirname(H); WOM = os.path.join(S2, "episodes", "inserts", "word-of-mouth"); [sys.path.insert(0, p) for p in (os.path.join(S2, "fx"), WOM)]
import wom_suzan_board_v1 as SU, wom_board_v1 as B1, sparkle
C = SU.C; W, HH = 1080, 1920; HEAD = SU.base()[:240].copy(); RED = (.72, .02, .13)


def live(im, on=True, x=40, y=262):
    def f(c):
        c.rectangle(x, y, 176, 70); c.set_source_rgb(*((.83, .10, .14) if on else (.24, .21, .23))); c.fill_preserve(); c.set_source_rgb(*C.INK); c.set_line_width(6); c.stroke(); C.text(c, "LIVE", x + 88, y + 51, 46, (1, 1, 1) if on else (.48, .45, .46))
    return C.ink(im, f)


WALL = cv2.imread(os.path.join(S2, "characters", "ruby_library", "ruby_R11.png"))


def ruby(n, k=.76, x=-72, y=262, head=True):
    """her library picture with its own studio, moved left; the wall and the sofa go on to the right."""
    r = cv2.imread(os.path.join(S2, "characters", "ruby_library", "ruby_%s.png" % n)); r = cv2.copyMakeBorder(r, 0, 500, 0, 700, cv2.BORDER_REPLICATE); s = WALL[:1920, 780:1078]; r[:1920, 1080:1080 + 298] = s[:, ::-1]; r[:1920, 1378:1676] = s; r[1080:, 870:] = np.concatenate([WALL[1080:], np.repeat(WALL[-1:], len(r) - 1920, 0)])[:, 860:861]
    o = cv2.warpAffine(r, np.float32([[k, 0, x], [0, k, y]]), (W, HH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    if head:
        o[:240] = HEAD
    return live(o)


def put(im, r, k, cx, top):
    """an RGBA figure: scale, centre x, top y."""
    r = cv2.resize(r, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); x, y = int(cx - r.shape[1] / 2), int(top); o = im.copy(); x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + r.shape[1], W), min(y + r.shape[0], HH); q = r[y0 - y:y1 - y, x0 - x:x1 - x]; a = q[..., 3:] / 255.; o[y0:y1, x0:x1] = (o[y0:y1, x0:x1] * (1 - a) + q[..., :3] * a).astype(np.uint8); return o


def strap(im, name, job, y=1580):
    """the show's name strip; it also closes a figure that is painted to the knees."""
    def f(c):
        c.rectangle(-10, y, 1100, 400); c.set_source_rgb(.55, .05, .11); c.fill(); c.rectangle(-10, y, 1100, 12); c.set_source_rgb(.93, .76, .40); c.fill(); C.text(c, name, 540, y + 118, 96, line=12); C.text(c, job, 540, y + 184, 46, (.98, .85, .5), 7)
    return C.ink(im, f)


def cap(im, who, s, y=0):
    col = {"suzan": (.55, .95, .78), "otto": (.62, .86, 1.)}.get(who, (1, 1, 1))

    def f(c):
        c.select_font_face("Lilita One", 0, 0); z = 54; c.set_font_size(z); w = c.text_extents(s).width + 70; c.rectangle(540 - w / 2, 1310 + y, w, 92); c.set_source_rgba(.07, .05, .08, .82); c.fill(); C.text(c, s, 540, 1374 + y, z, col)
    return C.ink(im, f)


def sheet(S, out, cols):
    f = lambda z, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), z); rows = -(-len(S) // cols); G = Image.new("RGB", (cols * 486 + 26, rows * 948 + 20), "white"); d = ImageDraw.Draw(G)
    for i, (im, a, b) in enumerate(S):
        x, y = 26 + i % cols * 486, 20 + i // cols * 948; G.paste(Image.fromarray(cv2.resize(im, (460, 818), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); d.text((x, y + 830), a, font=f(24), fill=(20, 20, 20)); d.text((x, y + 866), b, font=f(18, False), fill=(90, 90, 90))
    G.save(out)
