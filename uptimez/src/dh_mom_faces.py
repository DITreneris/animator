"""DADDY'S HOME: Mom's painted faces (22 Dec, Tomas's sheets M001-M080) on the film's own Mom, the way rv_don_faces lays
Don's. The rig keeps her head, curls, curler, nose, glasses, chain and tilt; brows, eyes and mouth are the paint's, each its
own layer (canon: uptimez pic_hands/mom_gemini/library_v1/faces, doc mom-faces-library-v1.md).
  FACE[0] = (brows, eyes, mouth) face numbers, or None = the film's drawn face
  TALK    the film's viseme -> a painted mouth, over FACE's mouth while she speaks
Opt-in: install() once; with FACE[0] None every drawing is as before."""
import os

import cairo

import dh_scenes as ds
import mom_bc as mb
import mom_on as mo

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "..", "daddys-home", "mom_faces")
U = 70.2 / 379.0                                            # the glasses' width: the rig's 70.2 units, the cell's 379 px
CX, CY = 383.5, 429.5                                       # the glasses' middle in the cell
HY = mo.HY
TALK = {"C": 67, "F": 71, "E": 68, "U": 77, "O": 76, "A": 79}   # a smiling "ah": she is sweet while she says it
FACE = [None]
BLUSH_ON = [True]
_S = {}


def _lay(c, no, layer):
    p = "M%03d_%s.png" % (no, layer)
    if p not in _S:
        _S[p] = cairo.ImageSurface.create_from_png(os.path.join(DIR, p))
    c.save(); c.translate(0, HY + 2); c.scale(U, U); c.translate(-CX, -CY)
    c.set_source_surface(_S[p], 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


def install():
    if getattr(mo._head, "_mf", False):
        return
    head0 = mo._head

    def head(k, face, look, mouth, seed, view):
        f = FACE[0]
        if f is None or view != "front":
            return head0(k, face, look, mouth, seed, view)
        keep = mo._eyes, mo._brows, mo._mouth
        eye = f[1] if f[1] != "up" else (7 if look[0] >= 0.6 else 4 if look[0] >= 0.3 else 6)   # 7.2b: after the flying filter

        def eyes(c, *a):
            import math
            if BLUSH_ON[0]:                                 # the film's own blush, under the glasses as in "sweet"
                for sx in (-1, 1):
                    c.save(); c.translate(sx * 36, HY + 17); c.scale(11, 7.5); c.new_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
                    c.set_source_rgba(*mb.BLUSH, 0.6); c.fill()

        def brows(c, *a):
            _lay(c, f[0], "brows")

        def mouth_(c, fc, m, turn=0.0):
            c.set_source_rgb(*mo.INK); c.set_line_width(2.4)     # the rig's nose
            c.new_path(); c.move_to(-2, HY + 4); c.curve_to(-7, HY + 16, 6, HY + 18, 5, HY + 14); c.stroke()
            _lay(c, TALK.get(m, f[2]), "mouth")
            c.save(); c.new_path()                              # the eyes last, inside the lenses: under them their tint greyed the whites
            for sx in (-1, 1):
                mo._rrect(c, sx * 20 - 11, HY + 2 - 6, 22, 12, 2)
                c.save(); c.clip(); _lay(c, eye, "eyes"); c.restore()
            c.restore()
        mo._eyes, mo._brows, mo._mouth = eyes, brows, mouth_
        try:
            return head0(k, face, look, mouth, seed, view)
        finally:
            mo._eyes, mo._brows, mo._mouth = keep
    head._mf = True
    mo._head = head
    mom0 = ds.sb.mfs.mom

    def mom(k, x, feet, s=1.0, pose="bag", face="sweet", *a, **kw):
        if FACE[0] is not None:                             # "sweet" tilts her head and "glare" slides the glasses down:
            if face == "glare":                             # the paint's eyes sit in the lenses, so the glasses stay up
                face = "proud"
        return mom0(k, x, feet, s, pose, face, *a, **kw)
    ds.sb.mfs.mom = mom


# shot -> (brows, eyes, mouth). The three glares (8.2, 8.2''', 11.3) stay the film's drawn face: stronger than the sheets' (22 Dec test)
SHOTS = {"4.1": (17, 9, 17), "4.1'": (17, 9, 17), "4.2": (17, 9, 17), "4.3": (34, 9, 17), "5.2": (17, 2, 17), "7.1a'": (51, 3, 51),
         "7.2b": (51, "up", 51), "8.2'": (17, 3, 17), "8.2''": (17, 7, 17), "8.3": (34, 7, 17), "8.4b": (17, 2, 17), "9.1r": (17, 2, 17)}
