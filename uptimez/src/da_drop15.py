"""The Double Agent 15b, "the clip held the chair" (30 Dec, Tomas: the throne gags out of the library): the gag library's seat_drop
(Daddy's Home, 0:00) cut off its painted office, for any set: Don and the gold throne, see-through all round, 720x1280 take pixels.
  frame(n) -> premultiplied BGRA of the take's frame n (58 feet up .. 68 legs in the air .. 72-88 knees at his chin)
  draw(k, n, x, feet, s)   the throne's middle and floor, s = the throne's scale (its own units, as dh_props.ceo_chair)
Changed on the way: the phone and its rings off, our own ticket (REVIEW TOMORROW) over the price at the take's own swing, his curl and
the headset's boom put back (the take was made before both were in the film)."""
import math
import os

import cairo
import cv2
import numpy as np

import kit

LIB = os.path.join(os.environ.get("UPTIMEZ", "/home/claude/uptimez"), "the-blueprint", "rough_work", "gags", "library_v1", "seat_drop", "take.mp4")
_F, _C = [], {}
BASE, PX = (259.5, 750.0), 1.6625                             # the throne's middle on the floor, take px; px per throne unit
SEQ = (62, 64, 66, 68, 70, 74, 76, 78, 80, 84, 88)          # (72: his hands are the wall's colour there)


def _take():
    if not _F:
        v = cv2.VideoCapture(LIB)
        while True:
            ok, x = v.read()
            if not ok:
                break
            _F.append(x)
        med = np.median(np.array(_F[58:92:3]), 0).astype(np.float32); t = np.linspace(0, 1, 720)[None, :, None]
        _C["pl"] = np.median(med[:, 2:12], 1)[:, None] * (1 - t) + np.median(med[:, 515:535], 1)[:, None] * t
    return _F


def _mask(im, n_):
    d = np.abs(im - _C["pl"]).max(2); m = (d > 26).astype(np.uint8); m[:, 528:] = 0; m[770:] = 0
    hsv = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2HSV); skin = (hsv[..., 0] < 16) & (hsv[..., 1] > 55) & (im[..., 2] > 200)
    if n_ >= 74:
        skin |= (im[..., 2] > 200) & (im[..., 2] - im[..., 0] > 58)
    white = im.min(2) > 225
    ring = np.zeros(m.shape, np.uint8); ring[395:486, 444:486] = 1; ring[418:453, 392:446] = 1; ring[440:486, :62] = 1       # the phone, its rings, the room's skirting
    if n_ < 72:
        keep = (np.abs(im - np.float32((138, 178, 200))).max(2) < 20).astype(np.uint8); keep = cv2.dilate(cv2.morphologyEx(keep, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)), np.ones((9, 9), np.uint8))   # his trousers
    else:
        keep = cv2.morphologyEx((skin | white).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(keep)
        keep = cv2.dilate(np.isin(lab, [q for q in range(1, n) if st[q, 4] > 60]).astype(np.uint8), np.ones((9, 9), np.uint8))   # his hands
    m[(ring > 0) & (keep == 0)] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) | (m & cv2.dilate(cv2.erode(m, np.ones((5, 5), np.uint8)), np.ones((9, 9), np.uint8)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8); m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    out = 1 - m; n, lab, st, _ = cv2.connectedComponentsWithStats(out, connectivity=4); outer = lab[1270, 700]
    solid = (lab != outer).astype(np.uint8)
    for q in range(1, n):                                    # holes that are the room itself (between an arm and the throne)
        if q != outer and st[q, 4] > 40 and np.median(d[lab == q]) < 7 and skin[lab == q].mean() < .3:
            solid[lab == q] = 0
    return solid


def _tag(c, ang, x, y, s):
    """our ticket's face, upright size as the take's card (92x54 units), hung at x, y (its middle)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); W, H = 46.0, 27.0
    c.new_path()
    for i, p in enumerate(((-W, 8 - H), (10 - W, -H), (W - 10, -H), (W, 8 - H), (W, H), (-W, H))):
        (c.line_to if i else c.move_to)(*p)
    c.close_path(); c.set_source_rgb(.99, .97, .90); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(2.6); c.set_line_join(1); c.stroke()
    c.set_source_rgb(.55, .40, .10); c.set_line_width(1.6); c.rectangle(6 - W, 13 - H, 2 * W - 12, 2 * H - 19); c.stroke()
    c.arc(0, 8 - H, 5.5, 0, 7); c.set_source_rgb(.93, .76, .28); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(1.8); c.stroke()
    c.arc(0, 8 - H, 2.2, 0, 7); c.set_source_rgb(.2, .16, .1); c.fill()
    c.select_font_face(kit.FONT); c.set_source_rgb(.72, .08, .12); c.set_font_size(13)
    for t, yy in (("REVIEW", 4), ("TOMORROW", 17)):
        e = c.text_extents(t); c.move_to(-e.x_advance / 2, yy); c.show_text(t)
    c.restore()


def _card(im):
    """the take's card: its middle and swing"""
    hsv = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2HSV); m = ((hsv[..., 1] < 45) & (im[..., 2] > 235) & (im[..., 0] > 200)).astype(np.uint8); m[230:] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    p = np.argwhere(lab == 1 + int(np.argmax(st[1:, 4])))[:, ::-1].astype(np.float32); (cx, cy), (w, h), a = cv2.minAreaRect(p)
    if w < h:
        a -= 90
    a = (a + 180) % 180; a = min((a, a - 180), key=lambda q: math.cos(math.radians(q)) * (cy - 42) - math.sin(math.radians(q)) * (cx - 168) < 0)   # its eyelet toward the knot
    return cx, cy, math.radians(a), max(w, h), min(w, h)


def _head(im):
    """his skull's middle, from the skin in the throne's column"""
    hsv = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2HSV); m = ((hsv[..., 0] < 16) & (hsv[..., 1] > 55) & (im[..., 2] > 200)).astype(np.uint8); m[:, :170] = 0; m[:, 345:] = 0; m[430:] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); i = 1 + int(np.argmax(st[1:, 4]))
    return st[i, 0] + st[i, 2] / 2.0, st[i, 1], st[i, 2] / 2.0


def frame(n):
    if n in _C:
        return _C[n]
    im = _take()[n].astype(np.float32); a = _mask(im, n); U = 2
    if n >= 74:                                               # his near hand lay over the skirting: the other one, turned over; the phone's screen dark
        for q in (im, a):
            q[425:505, 3:70] = q[425:505, 449:516][:, ::-1]
        q = im[418:456, 385:450]; q[(q[..., 0] > q[..., 2] + 25) & (q[..., 0] > 90)] = (24, 20, 26)
    big = cv2.resize(im, None, fx=U, fy=U, interpolation=cv2.INTER_CUBIC); al = np.clip((cv2.GaussianBlur(cv2.resize(a.astype(np.float32), None, fx=U, fy=U, interpolation=cv2.INTER_LINEAR), (0, 0), 1.3) - .35) / .4, 0, 1)
    inn = cv2.GaussianBlur(cv2.erode((al > .95).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 1.0)[..., None]
    big = big.clip(0, 255) * inn + np.array(kit.INK[::-1]) * 255 * (1 - inn)
    px = np.ascontiguousarray(np.dstack([big * al[..., None], al * 255]).round().astype(np.uint8))
    s = cairo.ImageSurface.create_for_data(px, cairo.FORMAT_ARGB32, px.shape[1], px.shape[0]); c = cairo.Context(s); c.scale(U, U)
    cx, cy, ang, w, h = _card(im); _tag(c, ang, cx, cy, w / 90.0)
    hx, hy, r = _head(im); q = r / 50.0
    if n >= 70 or n < 66:                                     # (his feet are before his skull while the legs are up)
        c.set_source_rgb(*kit.INK); c.set_line_width(4.6 * q); c.set_line_cap(1); c.new_path(); y = hy + 2
        c.move_to(hx + 2 * q, y); c.curve_to(hx, y - 24 * q, hx + 24 * q, y - 34 * q, hx + 20 * q, y - 17 * q); c.curve_to(hx + 17 * q, y - 7 * q, hx + 7 * q, y - 13 * q, hx + 14 * q, y - 20 * q); c.stroke()
    y = hy + 50 * q + (4 if n > 66 else 0); c.set_line_cap(1)
    for wd, col in ((6 * q, kit.INK), (3.2 * q, (.45, .45, .5))):
        c.set_source_rgb(*col); c.set_line_width(wd); c.new_path(); c.move_to(hx + 49 * q, y + 8 * q); c.curve_to(hx + 60 * q, y - 6 * q, hx + 60 * q, y - 28 * q, hx + 54 * q, y - 42 * q); c.stroke()
    c.save(); c.translate(hx + 54 * q, y - 42 * q); c.scale(6.5 * q, 5 * q); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.12, .12, .14); c.fill()
    s.flush(); _C[n] = s, px, U, (hx, hy, r)
    return _C[n]


ARM = dict(sh=(331.0, 432.0), w=1.27, knee=(314.0, 450.0, 25.0))   # his screen-right arm, take px: the shoulder, take px a sheet px, the knee before it


def armed(n, cell, turn):
    """the landed frame with his screen-right arm taken off and a sheet arm in its place (da_gest15: he points at the robot)"""
    if ("arm", n, cell, turn) in _C:
        return _C["arm", n, cell, turn]
    import da_canon_arms as CA
    su, px, U, h = frame(n); q = np.array(px); ys, xs = np.mgrid[:q.shape[0], :q.shape[1]] / float(U)
    s = cairo.ImageSurface.create_for_data(q, cairo.FORMAT_ARGB32, q.shape[1], q.shape[0]); c = cairo.Context(s); c.scale(U, U)
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.new_path()                                                                       # what stands free of the throne
    for i, p in enumerate(ARM_FREE):
        (c.line_to if i else c.move_to)(*p)
    c.close_path(); c.fill(); c.restore()
    for pts, col, lw in ARM_BACK:                             # the throne behind it, drawn again
        c.new_path()
        for i, p in enumerate(pts):
            (c.line_to if i else c.move_to)(*p)
        if col:
            c.close_path(); c.set_source_rgb(*col); c.fill()
        else:
            c.set_source_rgb(*kit.INK); c.set_line_width(lw); c.set_line_cap(1); c.stroke()
    c.save(); c.translate(*ARM["sh"]); z = ARM["w"] * CA.S["don"]; c.scale(z, z); CA.lay_side(kit.Ctx(c, 0), "don", cell, 1, 0, 0, (.96, .96, .94), kit.PEOPLE["DON"]["skin"], turn); c.restore()
    c.save(); c.new_path(); c.arc(*ARM["knee"], 0, 7); c.clip(); c.scale(1.0 / U, 1.0 / U); c.set_source_surface(su, 0, 0); c.paint(); c.restore()
    s.flush(); _C["arm", n, cell, turn] = s, q, U, h
    return _C["arm", n, cell, turn]


ARM_FREE = [(411, 395), (530, 395), (530, 500), (446, 500), (446, 453), (411, 453)]
_G, _K = (.875, .69, .24), (.118, .098, .094)
ARM_BACK = [([(334, 402), (388, 402), (384, 448), (334, 448)], _K, 0), ([(388, 396), (413, 396), (407, 452), (382, 452)], _G, 0), ([(388, 394), (382, 452)], None, 3.4), ([(413, 394), (407, 452)], None, 3.4)]


def draw(k, n, x, feet, s, arm=None):
    su, _, U, _h = armed(n, *arm) if arm else frame(n); c = k.c; z = s / PX
    c.save(); c.translate(x, feet); c.scale(z / U, z / U); c.set_source_surface(su, -BASE[0] * U, -BASE[1] * U); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()


HUG = dict(sh=(203.0, 424.0), el=(141.0, 503.0), hd=(207.0, 548.0), hand="don_flat_L", w=1.42, rot=0.0)   # take px, his screen-left arm


def settled(k, x, feet, s, **kw):
    """(31 Dec, both reviews: "rankos išskėstos nenatūraliai") the fall is over and he sulks in it: the arms down, the elbows by the pads,
    a hand on each shin. The take's frame 88 with its thrown-out arms taken off (the throne under them is frame 64's left side, both ways)"""
    import da_canon_arms as CA
    if "set" not in _C:
        A, B = frame(88), frame(64); U = A[2]; px = A[1].copy(); b = B[1]; M = int(2 * BASE[0] * U)
        for y0, y1, x1 in ((398, 498, 180), (398, 432, 204)):
            Y = slice(y0 * U, y1 * U); n = x1 * U; px[Y, :n] = b[Y, :n]; px[Y, M - n:M] = b[Y, :n][:, ::-1]
        px[398 * U:498 * U, :70 * U] = 0; px[398 * U:498 * U, M - 70 * U:] = 0            # (scraps of the room past the pads)
        su = cairo.ImageSurface.create_for_data(px, cairo.FORMAT_ARGB32, px.shape[1], px.shape[0]); _C["set"] = su, px, U
    su, _, U = _C["set"]; c = k.c; z = s / PX; H = dict(HUG, **kw)
    c.save(); c.translate(x, feet); c.scale(z, z); c.translate(-BASE[0], -BASE[1])
    c.save(); c.scale(1 / U, 1 / U); c.set_source_surface(su, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
    for sd in (-1, 1):
        q = lambda p: ((p[0] - BASE[0]) / H["w"], p[1] / H["w"])
        c.save(); c.translate(BASE[0], 0); c.scale(H["w"], H["w"])
        if sd > 0:
            q = lambda p: ((BASE[0] - p[0]) / H["w"], p[1] / H["w"])
        fl = (sd < 0) == H["hand"].endswith("R"); S_ = q(H["sh"])
        CA.lay_to(k, H["hand"], fl, S_[0], S_[1], q(H["el"]), q(H["hd"]), (.97, .97, .95), kit.PEOPLE["DON"]["skin"], rot=H["rot"] * -sd); c.restore()
    c.restore()
