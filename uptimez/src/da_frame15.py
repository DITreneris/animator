"""The Double Agent 15a, closer framing (29 Dec, Tomas: the people are ~13 % of the frame, 99 % of the viewers are on a
phone). One table, no shot redrawn by hand: a crop of the approved frame (zoom, left, top in shares of the frame) goes into
the camera, so the lines are drawn anew at the new size. The office seen from the hall, and the hall from the office, stay
in the crop wherever they were (Tomas, 29 Dec).

REF[segment] = [(from this frame of the segment, zoom, left, top), ...]: a new row is a cut. OFF until ON[0] is set."""
import cairo

W, H = 540, 960
ON, NOW, HITS = [False], [None], [0]
AGAIN = [None]                                              # called before a second drawing: the hand gate counts one of them
AT = [None, 0]                                              # the segment and its frame being drawn (da_faces15 reads it)
REF = {
    "0.0": [(0, 1.35, .26, .16)],
    "1.1h": [(0, 1.1, .09, .13), (52, 1.9, 0, .36)],                         # Don says it; the robot answers
    "0.2": [(0, 1.2, .02, .08)],                                              # part 2: his toe on his own line
    "s1 1.1 from 0.6 s - 1.3": [(0, 1.5, .255, .235), (24, 1.5, .17, .02), (48, 1.25, .16, .11)],   # the tug; the tape; Father, the office in the glass
    "s1 1.3b-1.3b": [(0, 1.3, .23, .10)],
    "1.4": [(0, 1.0, 0, -.14), (41, 2.1, 0, .13), (87, 2.0, .48, .27)],       # the spill, the Client watching; "Forget them."; the robot
    "s1 1.5-1.5": [(0, 1.75, .20, .08)],
    "s2 2.1-2.1": [(0, 2.2, .13, .52)],                                      # (30 Dec: wide, he stood under the app's caption)
    "2.2": [(0, 1.165, .1415, .045)],  # (30 Dec: at 1.3 the photo and FATHER lay under the app's caption)
    #                                            # Don behind the glass over them, to the end (30 Dec)
    "2.4": [(0, 1.5, .04, .09), (14, 1.0, 0, 0), (29, 1.5, .04, .09), (79, 2.1, .42, .14), (109, 1.42, 0, .06)],
    "3.1": [(0, 1.55, .345, .30)],
    "s3 3.2-3.2": [(0, 1.4, .20, 0)],                                        # Pam pours, the Client and Father over her in the glass
    "3.2b": [(0, 1.2, .17, .15)],
    "3.3": [(0, 1.4, .07, .15)],
    "s3 3.3r-3.3r": [(0, 2.0, .41, .37)],
    "3.4": [(0, 1.2, .02, .08), (18, 1.6, -.06, .15), (64, 1.5, .38, .25)],
    "4.1": [(0, 1.45, .31, .12)],                                              # the Client in the glass, the saucer handed over
    "5.1": [(0, 1.35, .13, .10)],
    "s4 4.2-4.2": [(0, 1.75, .13, .185)],
    "s4 4.3-4.3": [(0, 1.3, .17, .03)],                                      # Father and Sofia in the glass over Mom and Pam
    "5.2": [(0, 1.3, .20, .12)],
}

# a named card's corner, as speech's SAFE: next to whoever speaks (cold test 2 of 2: they lay over somebody else)
CARDS = {}                                                  # (30 Dec: no named cards left; da_parts15.BUBBLES)
# a bubble kept off somebody's hands: its box given (speech.draw's pin)
PIN = {"L6": (285, 350, 470, 398), "L5": (196, 460, 371, 508)}
# a line shown on these frames of its segment only (30 Dec: L7 hung over the mug's close insert, its tail at nobody)
SPAN = {"L7": ("2.4", 29, 77), "L11": ("3.3", 18, 51), "L12": ("3.4", 32, 63)}     # L11, L12: before the head moves under it
# (line, which of the row: 6 head, 7 mouth, 8 above, "aim") -> where it was measured on the new frame
MOVED = {
    ("L5", 6): (419, 524, 57), ("L5", 7): (419, 564), ("L5", "aim"): (367, 495),       # (30 Dec: she is big in the frame now: a bubble, no name)
    ("L6", 6): (220, 356, 64), ("L6", 7): (220, 386), ("L6", "aim"): (270, 374),
    ("L8", 6): (150, 453, 112), ("L8", 7): (150, 490), ("L8", "aim"): (276, 470),
}


def crop(seg, i):
    rows = REF.get(seg)
    if not ON[0] or not rows:
        return None
    r = [q for q in rows if q[0] <= i][-1]
    return None if tuple(r[1:]) == (1.0, 0, 0) else r[1:]


def size(s):
    """a surface's size in film units (a 1080 one with a device scale of 2 is 540x960, da_hd15)"""
    z = s.get_device_scale()
    return int(round(s.get_width() / z[0])), int(round(s.get_height() / z[1]))


def matrix(cr):
    z, x, y = cr
    return cairo.Matrix(z, 0, 0, z, -x * W * z, -y * H * z)


def point(cr, p):
    """a point (or a head: x, y, r) of the approved frame in the new one"""
    if p is None or cr is None:
        return p
    z, x, y = cr
    return ((p[0] - x * W) * z, (p[1] - y * H) * z) + tuple(v * z for v in p[2:])


_real = [None]


def install(sbv):
    if _real[0]:
        return
    _real[0] = sbv.view

    def view(c, *cam):
        m = c.get_matrix()
        if NOW[0] and abs(m.xx - 1) < 1e-6 and abs(m.x0) < 1e-6 and abs(m.y0) < 1e-6:
            c.transform(matrix(NOW[0])); HITS[0] += 1
        return _real[0](c, *cam)
    sbv.view = view


def draw(seg, i, fn):
    """fn() with the segment's crop in the camera -> the surface; a drawing with no camera is drawn again through its context"""
    NOW[0] = crop(seg, i); HITS[0] = 0; AT[:] = [seg, i]
    if NOW[0] is None:
        return fn()
    try:
        su = fn()
        if HITS[0]:
            return su
        real = cairo.Context; done = []

        def Context(s):
            c = real(s)
            if not done and isinstance(s, cairo.ImageSurface) and size(s) == (W, H):
                done.append(1); c.transform(matrix(NOW[0]))
            return c
        import da_layouts as dl
        rec = dl.TextRec

        def TextRec(s):                                         # (the office drawn in frame units: L.render("2.2"))
            c = rec(s); done.append(1)
            if size(s) == (W, H):
                c.transform(matrix(NOW[0]))
            return c
        cairo.Context, dl.TextRec = Context, TextRec
        if AGAIN[0]:
            AGAIN[0]()
        try:
            return fn()
        finally:
            cairo.Context, dl.TextRec = real, rec
    finally:
        NOW[0] = None
