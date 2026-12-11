"""Saved to Cloud board v4 (grill 10 Dec): the chain in order, the seam on Don's question.

CLICK -> "Saved to cloud." -> the pages out of the window -> the Cloud fills ("Storage: full.", "Don't sneeze.")
-> ah... ah... -> ACHOO ("Bless you.") -> the rain on Pam ("Nice. Shared.", her hand too late) -> the page lands on
Don's desk -> Don with the doodle ("Nice. Shared.") -> "Everything backed up?" -> RUSH's finger over the button -> CLICK.
Faces bigger: the shots of people are pushed in (a camera move on the film's own frame), sizes measured per panel.
Usage: python3 stc_board4.py OUT.png [OUT_270.png]"""
import math
import sys
import cairo
import kit
import stc_loop as L                                     # first: its hands set-up
import stc_motion as MO
import stc_canon as sc
from kit import sfx
import hands_lr
import stc_board as B

B.CAM_OTS = (735, 330, 3.0)                           # board v4: Pam whole in the over-the-shoulder
B.CAM_RUN = (790, 290, 1.9)                           # board v4: Pam, the laptop, RUSH and Don all whole (none cut)

T0 = [0.0]


def push(f, cx, cy, z, src=None, keep_words=True):
    """The film's frame f pushed in z times on frame point (cx, cy), which stays where it is. Speech bubbles are not
    pushed: they are taken from the frame and drawn at their own size, on the pushed heads."""
    def d(k):
        c = k.c
        calls = []
        orig = L.say

        def rec(k_, words, head=None, others=(), name=None, above=None, avoid=(), key=None):
            calls.append((words, head, others, name, above, avoid))
            return (0, 0, 0, 0), (0, 0)
        L.say = rec
        fx = []
        osfx = (L.sfx, kit.sfx)
        L.sfx = kit.sfx = lambda k_, *a, **kw: fx.append((a, kw))   # sound words, like bubbles: not pushed
        try:
            c.save(); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)
            (src or (lambda kk: L.frame(kk, f)))(k)
            c.restore()
        finally:
            L.say = orig
            L.sfx, kit.sfx = osfx
        for a, kw in (fx if keep_words else ()):
            osfx[0](k, *a, **kw)
        m = lambda x, y: (cx + (x - cx) * z, cy + (y - cy) * z)
        for words, head, others, name, above, avoid in calls:
            h = (*m(head[0], head[1]), head[2] * z) if head else None
            o = [(*m(a, b), r * z) for a, b, r in others]
            ab = m(*above) if above else None
            av = [(*m(a[0], a[1]), *m(a[2], a[3])) for a in avoid]
            orig(k, words, h, o, name, ab, av, key="b4:%d:%s" % (f, words))
    return d


def frame(f):
    return lambda k: L.frame(k, f)


def out_window(k):
    """The pages leave the office: from the right (the desk) into the window, smaller as they go out."""
    L.window_shot(k, "full", 1.18, 1.0, page=False)
    pts = [(520, 640, 0.5, 0.75), (430, 560, -0.4, 0.62), (350, 470, 0.8, 0.48), (300, 410, -0.2, 0.38),
           (250, 370, 0.3, 0.30), (205, 345, -0.6, 0.24)]
    c = k.c
    for x, y, r, s in pts:
        c.save(); c.translate(x, y); c.rotate(r)
        L.papers(k, [(0, 0, 0)], s, alpha=0.95)
        c.restore()


def saved_out(k):
    """'Saved to cloud': the pages go up out of the laptop, toward the window (our left)."""
    push(L.PRESS + 14, 300, 560, 1.0)(k)
    c = k.c
    for x, y, r, s_ in ((420, 440, 0.4, 0.55), (390, 320, -0.5, 0.55), (330, 200, 0.9, 0.5), (250, 90, -0.2, 0.45)):
        c.save(); c.translate(x, y); c.rotate(r); L.papers(k, [(0, 0, 0)], s_, alpha=0.95); c.restore()


def cloud_close(f, z=1.9):
    """The motion test's Cloud (approved 10 Dec), pushed in so it fills the frame."""
    return push(f, MO.CX, MO.CY, z, src=lambda k: MO.frame(k, f))


def bless(k):
    push(4, MO.CX, MO.CY, 1.0, src=lambda kk: (MO.frame(kk, 4), L.say(kk, "Bless you.", None, name="LAPTOP")),
         keep_words=False)(k)                                  # the ACHOO is the panel before


def pam_late(k):
    L.frame(k, 200)
    c = k.c                                               # the pink page past her hand, on to his door
    c.save(); c.translate(372, 470); c.rotate(0.6)
    sc.private_file(k, 0, 0, 40, 71); c.restore()


ST = L.ST
PANELS = [  # (time, title, line, draw)
    ("0:00", "CLICK", "", push(L.PRESS + 1, 300, 560, 1.0)),
    ("0:01", "Saved to cloud", "LAPTOP: Saved to cloud.", saved_out),
    ("0:02", "the pages leave by the window", "", out_window),
    ("0:04", "the Cloud fills", "LAPTOP: Storage: full.", frame(ST[7] + 8)),
    ("0:05", "the warning", "RUSH: Don't sneeze.", frame(ST[7] + 50)),
    ("0:06", "ah... ah...", "", cloud_close(-8, 1.3)),
    ("0:08", "ACHOO", "", cloud_close(0, 1.0)),
    ("0:08", "the page torn off", "LAPTOP: Bless you.", bless),
    ("0:09", "the rain on Pam", "PAM: Nice. Shared.", push(74, 220, 450, 1.7)),
    ("0:10", "her hand: too late", "", push(0, 40, 500, 1.5, src=pam_late)),
    ("0:11", "the page lands on his desk", "", frame(146)),
    ("0:12", "it is him", "", frame(155)),
    ("0:13", "Don and the doodle", "DON: Nice. Shared.", push(272, 14, 470, 1.2)),
    ("0:15", "the question", "DON: Everything backed up?", frame(330)),
    ("0:17", "the finger over the button", "", push(ST[6] + 18, 300, 560, 1.0)),
]


def draw_panel(c, x, y, w, fn):
    s = w / 540.0
    c.save(); c.translate(x, y); c.rectangle(0, 0, w, 960 * s); c.clip(); c.scale(s, s)
    c.set_source_rgb(1, 1, 1); c.paint()
    hands_lr.frame(cut=True)
    fn(kit.Ctx(c, 0))
    c.restore()
    c.set_source_rgb(0.6, 0.6, 0.6); c.set_line_width(1); c.rectangle(x + .5, y + .5, w - 1, 960 * s - 1); c.stroke()


def sheet(out, w=270, cols=5):
    rows = (len(PANELS) + cols - 1) // cols
    pw, ph = w + 20, int(960 * w / 540) + 70
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * pw + 20, rows * ph + 20)
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
    for n, (tm, title, line, fn) in enumerate(PANELS):
        x, y = 20 + (n % cols) * pw, 20 + (n // cols) * ph
        c.set_source_rgb(0, 0, 0); c.select_font_face("Inter", 0, 1); c.set_font_size(13 * w / 270)
        c.move_to(x, y + 16 * w / 270); c.show_text("%d  %s  %s" % (n + 1, tm, title))
        c.select_font_face("Inter", 0, 0); c.set_font_size(11 * w / 270)
        c.move_to(x, y + 32 * w / 270); c.show_text(line)
        draw_panel(c, x, y + 40 * w / 270, w, fn)
    surf.write_to_png(out)


def stills(prefix):
    for n, (_, _, _, fn) in enumerate(PANELS):
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 540, 960)
        c = cairo.Context(s); c.set_source_rgb(1, 1, 1); c.paint()
        hands_lr.frame(cut=True)
        fn(kit.Ctx(c, 0))
        s.write_to_png("%s%02d.png" % (prefix, n + 1))


if __name__ == "__main__":
    sheet(sys.argv[1], 270)
    if len(sys.argv) > 2:
        stills(sys.argv[2])
