"""Sofía's season 2 faces, route B (Tomas 22 Dec "Sofía B"; the 22 Dec review: "80 % V1 graphics, 20 % V2 emotional
direction"): her rig's own code face (sofia_fs's eyes, lashes, brows, lips: the V1 construction, locked) driven by
parameters read off the Gemini library (set B, 300-371, 500-510), which stays the emotional reference only.

LOCKED (V1): eye centres (+-17), eye size, pupil construction, lash construction, brow stroke, lip red, mouth anchor.
FREE (from the Gemini face): lid openness L/R, gaze, brow inner/outer height and arch L/R, mouth width, curve,
corner lift L/R, open/closed, asymmetry.

  face(k, x, y, P, seed)   P = FACES[id]
  install(id): sofia_s2.sofia(..., face_kind=F(id)) draws it (opt-in; the shared module is not edited)"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import sofia_fs as sfs
from kit import INK, ellipse

RED = sfs.RED
# P: lids (L, R), pupil, look (x, y), closed (None/"happy"/"flat"), brows ((in, out, arch) L, (in, out, arch) R),
#    mouth: (kind, width, curve, lift L, lift R, open)  kind: "line" | "smile" | "open" | "o"
FACES = {
 300: {'name': 'SMILE', 'lids': (0.1, 0.1), 'pupil': 5.2, 'look': (0, 0), 'closed': None, 'brows': ((-22, -21, 5), (-22, -21, 5)), 'mouth': ('smile', 11, 3.0, 0, 2.5, 0)},
 301: {'name': 'SMIRK', 'lids': (0.4, 0.4), 'pupil': 5.0, 'look': (0, 0.8), 'closed': None, 'brows': ((-19, -21, 3), (-21, -24, 4)), 'mouth': ('smile', 8, 1.0, 0, 4.0, 0)},
 302: {'name': 'CHARM', 'lids': (0.1, 0.1), 'pupil': 5.4, 'look': (0, 0), 'closed': None, 'brows': ((-24, -22, 6), (-24, -22, 6)), 'mouth': ('smile', 12, 4.0, 0, 1.5, 0)},
 303: {'name': 'DEADPAN', 'lids': (0.5, 0.5), 'pupil': 5.0, 'look': (0, 0.05), 'closed': None, 'brows': ((-16, -16, 1), (-18, -17, 1)), 'mouth': ('line', 9, 0, 0, 0.8, 0)},
 304: {'name': 'SIDE-EYE', 'lids': (0.3, 0.3), 'pupil': 5.0, 'look': (-1.6, 0.1), 'closed': None, 'brows': ((-15, -17, 1), (-26, -24, 4)), 'mouth': ('line', 7, 0, 0, 1.2, 0), 'mouth_dx': -4},
 305: {'name': 'CONTEMPT', 'lids': (0.35, 0.5), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-24, -25, 4), (-14, -16, 1)), 'mouth': ('line', 9, 0, 0, 5.0, 0)},
 306: {'name': 'EW', 'lids': (0.25, 0.25), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-12, -20, -1), (-12, -20, -1)), 'mouth': ('smile', 10, -3.0, 0, 0, 0)},
 307: {'name': 'FREEZE', 'lids': (0.0, 0.0), 'pupil': 3.4, 'look': (0, 0), 'closed': None, 'brows': ((-29, -29, 1), (-29, -29, 1)), 'mouth': ('smile', 13, 3.5, 0, 0, 0)},
 308: {'name': 'DROP', 'lids': (0.0, 0.0), 'pupil': 4.0, 'look': (0, -1.0), 'closed': None, 'brows': ((-28, -24, 3), (-28, -24, 3)), 'mouth': ('o', 9, 0, 0, 0, 0)},
 309: {'name': 'RESIGNED', 'lids': (0.3, 0.3), 'pupil': 5.0, 'look': (0, -0.8), 'closed': None, 'brows': ((-26, -18, 2), (-26, -18, 2)), 'mouth': ('smile', 6, -0.6, 0, 0, 0)},
 310: {'name': 'FAKE SMILE', 'lids': (0.45, 0.45), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-18, -18, 0), (-18, -18, 0)), 'mouth': ('grin', 14, 0, 0, 0, 0)},
 311: {'name': 'BETTER', 'lids': (0.42, 0.38), 'pupil': 5.0, 'look': (0, 0.1), 'closed': None, 'brows': ((-20, -23, 3), (-23, -26, 4)), 'mouth': ('smile', 9, 1.5, 0, 3.5, 0)},
 312: {'name': 'TALK CLOSED', 'lids': (0.1, 0.1), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-21, -20, 4), (-21, -20, 4)), 'mouth': ('smile', 9, 1.0, 0, 0, 0)},
 313: {'name': 'TALK HALF', 'lids': (0.1, 0.1), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-21, -20, 4), (-21, -20, 4)), 'mouth': ('open', 9, 4, 0, 0, 0)},
 314: {'name': 'TALK OPEN', 'lids': (0.1, 0.1), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-21, -20, 4), (-21, -20, 4)), 'mouth': ('open', 9, 9, 0, 0, 0)},
 315: {'name': 'CEO CLOSED', 'lids': (0.45, 0.45), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-18, -18, 1), (-18, -18, 1)), 'mouth': ('smile', 8, 0.8, 0, 0, 0)},
 316: {'name': 'CEO HALF', 'lids': (0.45, 0.45), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-18, -18, 1), (-18, -18, 1)), 'mouth': ('open', 8, 4, 0, 0, 0)},
 317: {'name': 'CEO OPEN', 'lids': (0.45, 0.45), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-18, -18, 1), (-18, -18, 1)), 'mouth': ('open', 8, 8, 0, 0, 0)},
 318: {'name': 'SMILE BLINK', 'lids': (0, 0), 'pupil': 5.0, 'look': (0, 0), 'closed': ('happy', 'happy'), 'brows': ((-21, -20, 4), (-21, -20, 4)), 'mouth': ('smile', 10, 2.0, 0, 0, 0)},
 319: {'name': 'DEADPAN BLINK', 'lids': (0, 0), 'pupil': 5.0, 'look': (0, 0), 'closed': ('flat', 'flat'), 'brows': ((-17, -17, 1), (-17, -17, 1)), 'mouth': ('line', 9, 0, 0, 0, 0)},
 320: {'name': 'READING', 'lids': (0.2, 0.2), 'pupil': 5.0, 'look': (0, 0.9), 'closed': None, 'brows': ((-20, -20, 3), (-20, -20, 3)), 'mouth': ('line', 7, 0, 0, 0, 0)},
 321: {'name': 'GLANCE RIGHT', 'lids': (0.1, 0.1), 'pupil': 5.0, 'look': (1.4, 0), 'closed': None, 'brows': ((-21, -20, 4), (-21, -20, 4)), 'mouth': ('smile', 7, 0.5, 0, 0, 0)},
 322: {'name': 'KNOWING', 'lids': (0.5, 0.5), 'pupil': 5.0, 'look': (-1.0, 0.5), 'closed': None, 'brows': ((-16, -18, 1), (-24, -23, 4)), 'mouth': ('smile', 8, 1.0, 0, 3.0, 0)},
 323: {'name': 'SATISFIED', 'lids': (0, 0), 'pupil': 5.0, 'look': (0, 0), 'closed': ('happy', 'happy'), 'brows': ((-22, -20, 4), (-22, -20, 4)), 'mouth': ('grin', 11, 0, 0, 0, 0)},
 332: {'name': 'HOLDING LAUGHTER', 'lids': (0.1, 0.1), 'pupil': 5.0, 'look': (1.0, 0.2), 'closed': None, 'brows': ((-24, -22, 5), (-24, -22, 5)), 'mouth': ('smile', 7, 1.5, 0, 2.0, 0)},
 335: {'name': 'I KNEW IT', 'lids': (0.45, 0.45), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-24, -24, 4), (-17, -18, 1)), 'mouth': ('smile', 9, 1.0, 0, 5.0, 0)},
 337: {'name': 'RECHECK', 'lids': (0.5, 0.5), 'pupil': 5.0, 'look': (0.3, 0.8), 'closed': None, 'brows': ((-14, -15, 0), (-22, -22, 2)), 'mouth': ('smile', 7, -1.0, 0, 0, 0)},
 346: {'name': 'PLOTTING', 'lids': (0.5, 0.5), 'pupil': 5.0, 'look': (0.8, 0), 'closed': None, 'brows': ((-12, -22, 1), (-12, -22, 1)), 'mouth': ('smile', 9, 1.5, 0, 3.0, 0)},
 347: {'name': 'WINK', 'lids': (0.0, 0.0), 'pupil': 5.0, 'look': (0, 0), 'closed': (None, 'happy'), 'brows': ((-23, -21, 5), (-18, -17, 3)), 'mouth': ('grin', 12, 0, 0, 0, 0)},
 349: {'name': 'STRAINED', 'lids': (0.0, 0.0), 'pupil': 4.4, 'look': (0, 0), 'closed': None, 'brows': ((-28, -25, 4), (-28, -25, 4)), 'mouth': ('grin', 14, 0, 0, 0, 0)},
 356: {'name': 'AMUSED', 'lids': (0.05, 0.05), 'pupil': 5.0, 'look': (1.0, 0.1), 'closed': None, 'brows': ((-23, -22, 5), (-23, -22, 5)), 'mouth': ('smile', 7, 1.5, 0, 2.0, 0)},
 359: {'name': 'COMPOSED', 'lids': (0.05, 0.05), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-22, -21, 3), (-22, -21, 3)), 'mouth': ('o', 5, 0, 0, 0, 0)},
 360: {'name': 'BUSY', 'lids': (0.55, 0.55), 'pupil': 5.0, 'look': (0, 0.8), 'closed': None, 'brows': ((-17, -17, 1), (-17, -17, 1)), 'mouth': ('line', 7, 0, 0, 0, 0)},
 361: {'name': 'LISTENING', 'lids': (0.05, 0.05), 'pupil': 5.0, 'look': (1.2, 0), 'closed': None, 'brows': ((-23, -21, 5), (-21, -20, 3)), 'mouth': ('line', 7, 0, 0, 0, 0)},
 363: {'name': 'NOTED', 'lids': (0.4, 0.4), 'pupil': 5.0, 'look': (1.0, 0.1), 'closed': None, 'brows': ((-24, -24, 4), (-16, -18, 1)), 'mouth': ('smile', 7, 0.5, 0, 3.0, 0)},
 365: {'name': 'REALLY?', 'lids': (0.35, 0.35), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-16, -17, 1), (-29, -26, 5)), 'mouth': ('line', 8, 0, 0, 2.0, 0)},
 371: {'name': 'POKER FACE', 'lids': (0.1, 0.1), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-20, -20, 1), (-20, -20, 1)), 'mouth': ('line', 7, 0, 0, 0, 0)},
 500: {'name': 'ON DUTY', 'lids': (0.0, 0.0), 'pupil': 5.2, 'look': (0, 0), 'closed': None, 'brows': ((-25, -23, 6), (-25, -23, 6)), 'mouth': ('grin', 15, 0, 0, 0, 0)},
 501: {'name': 'STILL HERE', 'lids': (0.0, 0.0), 'pupil': 5.2, 'look': (1.0, 0), 'closed': None, 'brows': ((-25, -23, 6), (-25, -23, 6)), 'mouth': ('grin', 14, 0, 0, 0, 0)},
 502: {'name': 'SMILE SLIPS', 'lids': (0.05, 0.05), 'pupil': 5.0, 'look': (1.0, 0.1), 'closed': None, 'brows': ((-27, -19, 2), (-27, -19, 2)), 'mouth': ('smile', 9, 1.5, 0, 0, 0)},
 503: {'name': 'COAST CLEAR', 'lids': (0.45, 0.45), 'pupil': 5.0, 'look': (1.3, 0), 'closed': None, 'brows': ((-14, -15, 0), (-14, -15, 0)), 'mouth': ('line', 10, 0, 0, 0, 0)},
 504: {'name': 'DROP THE ACT', 'lids': (0.5, 0.5), 'pupil': 5.0, 'look': (0, 0), 'closed': None, 'brows': ((-13, -14, 0), (-13, -14, 0)), 'mouth': ('smile', 9, -3.0, 0, 0, 0)},
}


def face(k, x, y, P, seed=0):
    c = k.c
    cl = P["closed"] if isinstance(P["closed"], (tuple, list)) else (P["closed"], P["closed"])
    for i, (o, lid, b) in enumerate(((-1, P["lids"][0], P["brows"][0]), (1, P["lids"][1], P["brows"][1]))):
        sfs._eye(k, x + o * 17, y, o, lid, P["pupil"], P["look"], 11.5, seed + o, cl[i])
        sfs._brow(c, x, y, o, b[0], b[1], b[2])
    kind, w, curve, ll, lr, op = P["mouth"]
    mx, my = x + P.get("mouth_dx", 0), y + 29
    c.set_source_rgb(*RED); c.set_line_cap(1)
    if kind == "line":                                       # pressed; the lifts tilt it
        c.set_line_width(5.4)
        c.move_to(mx - w, my - ll); c.line_to(mx + w, my - lr); c.stroke()
    elif kind == "smile":                                    # closed; curve = how deep, lifts = the corners
        c.set_line_width(6.0)
        c.move_to(mx - w, my - ll - curve * 0.3)
        c.curve_to(mx - w * 0.4, my + curve, mx + w * 0.4, my + curve, mx + w, my - lr - curve * 0.3); c.stroke()
        if curve > 0.5:                                      # the small gloss (V1), on a smile only
            c.set_source_rgb(1, 1, 1); c.set_line_width(1.4)
            c.move_to(mx - 3, my + curve * 0.55 - 1); c.line_to(mx + 2, my + curve * 0.55 - 1); c.stroke()
    elif kind == "open":                                     # talking: a dark mouth inside red lips; curve = height
        c.save(); c.translate(mx, my + curve * 0.25); c.scale(1.0, max(curve, 1.5) / w)
        c.arc(0, 0, w, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(0.45, 0.06, 0.08); c.fill_preserve(); c.set_source_rgb(*RED); c.set_line_width(4.2); c.stroke()
    elif kind == "grin":                                     # wide, a band of teeth (V1's fake construction)
        c.save(); c.translate(mx, my - 2)
        c.move_to(-w, -3); c.curve_to(-w * 0.5, 10, w * 0.5, 10, w, -3); c.curve_to(w * 0.5, 1, -w * 0.5, 1, -w, -3)
        c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*RED); c.set_line_width(4.6)
        c.stroke(); c.set_source_rgb(*INK); c.set_line_width(1.0); c.move_to(-w * 0.75, 1.5); c.line_to(w * 0.75, 1.5)
        c.stroke(); c.restore()
    elif kind == "o":
        ellipse(k, mx, my, w * 0.55, w * 0.38, (0.45, 0.06, 0.08), seed + 5, shadow=False, lw=1.6)
        c.set_source_rgb(*RED); c.set_line_width(3.4); c.save(); c.translate(mx, my); c.scale(1.0, 0.62)
        c.arc(0, 0, w * 0.75, 0, 2 * math.pi); c.restore(); c.stroke()


def F(n):
    """A face_kind token for sofia_s2.sofia: 'b300' -> this module's FACES[300]."""
    return "b%d" % n


_orig = sfs.fs_face


def _fs_face(k, x, y, kind, look=(0, 0), seed=0):
    if isinstance(kind, str) and kind.startswith("b") and kind[1:].isdigit():
        return face(k, x, y, FACES[int(kind[1:])], seed)
    return _orig(k, x, y, kind, look, seed)


def install():
    """Opt-in: sofia_fs draws 'b<id>' kinds through this module (any FS kind still draws as before)."""
    sfs.fs_face = _fs_face
    sfs.FS_FACES = tuple(sfs.FS_FACES) + tuple(F(n) for n in FACES if F(n) not in sfs.FS_FACES)
