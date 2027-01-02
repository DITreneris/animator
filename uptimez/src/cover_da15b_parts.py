"""Covers for the two parts of 15b "The Double Agent" (1080x1920; docs/rules-covers.md; the wall, the gold title and the checks sheet of 15a's,
cover_da15_parts). Every headline is a line of its film, drawn with the film's own shots on a plain wall.
  1   I'M NOT FINE.     part 1: Don alone shakes the broken gold armrest at us (outrage; the armrest)
  2   THREAT LOGGED.    part 2: Don on his dropped throne threatens with a finger; the HR robot smiles with its paperclip (person v robot; the clip)
cover(key) -> a picture, in a process where da_split is set up as for the film (the arms' canon on)."""
import cairo

import cover_da15_parts as A
import da_hd15
import kit


SLEEVE = (247 / 255., 249 / 255., 243 / 255.)


def one(D, face=(40, None, 0), td=1.93, z=2.4, at=(395, 370)):
    """who does what: he shakes the armrest he has torn off"""
    import da_s8r as R
    import da_throne15 as T15
    import da_gest15 as G15
    import dh_props as P
    keep = kit.WALL, kit.FLOOR, R.SKIRT, R.tape, R._robot_v2, P.ceo_chair, R.roll_on_floor, R.HZ, T15.CROP[0]; no = lambda *a, **kw: None
    kit.WALL, kit.FLOOR, R.SKIRT, R.tape, R._robot_v2, P.ceo_chair, R.roll_on_floor, T15.CROP[0] = A.WALL, A.WALL, A.WALL, no, no, no, no, None; R.HZ = 2000
    G15.set_("0.1", td, {-1: G15.club(td)}); rect = kit.rect
    kit.rect = lambda k, x, y, w, h, *a, **kw: None if w > 1300 else rect(k, x, y, w, h, *a, **kw)      # (the room's skirting)
    try:
        with da_hd15.on():
            return T15.armrest(D, face, throne=3000, lean=-.03, dx=0, cam=(z,) + tuple(at), club=G15.club(td))
    finally:
        kit.rect = rect
        kit.WALL, kit.FLOOR, R.SKIRT, R.tape, R._robot_v2, P.ceo_chair, R.roll_on_floor, R.HZ, T15.CROP[0] = keep; G15.set_("0.1", 0.0)


def _no_ticket(n):
    """the take's frame n without the ticket that hangs on the crown (1 Jan, review: too small to read on a cover, and it fights the headline):
    the throne's upper left is its upper right, turned over; our own ticket is not drawn"""
    import da_drop15 as DP
    DP._C.pop(n, None); [DP._C.pop(q) for q in [q for q in DP._C if isinstance(q, tuple) and q[:2] == ("arm", n)]]
    im = DP._take()[n]; keep, tag, card, head = im.copy(), DP._tag, DP._card, DP._head; cx, cy, a, w, h = DP._card(im.astype("float32")); low = int(cy + .62 * w); mid = int(2 * DP.BASE[0]) + 1
    hd = DP._head(im.astype("float32")); top = hd[1]; low = min(low, int(top) - 2); im[:low, :mid // 2] = im[:low, mid - mid // 2:mid][:, ::-1]; im[low:392, :198] = im[low:392, mid - 198:mid][:, ::-1]; DP._tag, DP._card, DP._head = (lambda *q: None), (lambda q: (cx, cy, a, w, h)), (lambda q: hd)
    import cv2
    import numpy as np
    x = im.astype(np.float32); pl = DP._C["pl"]; q = x / np.maximum(pl, 1); k = q.mean(2); wall = ((q.max(2) - q.min(2) < .13) & (k > .60) & (k < 1.12)).astype(np.uint8)      # the wall and the throne's shadow on it
    seed = (np.abs(x - pl).max(2) < 12).astype(np.uint8); nn, lab, st, _ = cv2.connectedComponentsWithStats(wall, connectivity=4); big = lab[620, 700]
    hit = np.bincount(lab[seed > 0], minlength=nn); ok = np.zeros(nn, bool); ok[big] = True; ok[0] = False; m = ok[lab]; m[:, 528:] = False; im[m] = np.broadcast_to(pl, im.shape)[m].clip(0, 255).astype(np.uint8)
    print("wall px", int(m.sum()), "ticket off: card %d %d, turned down to %d, his head from %d" % (cx, cy, low, top))

    def back():
        im[:] = keep; DP._tag, DP._card, DP._head = tag, card, head; DP._C.pop(n, None); [DP._C.pop(q) for q in [q for q in DP._C if isinstance(q, tuple) and q[:2] == ("arm", n)]]
    return back


def two(D, face=(40, 37), n=84, z=2.7, at=(41.6, -157.8), rx=-75, rise=22, hand=(37, -95), up=(0, -17), lean=1.45, big=1.45):
    """who does what: he shakes a finger at the robot that took one paperclip out of his throne; it is delighted. Close (1 Jan): no floor, no feet,
    so the robot can stand as high as his chin"""
    import da_anim_s1 as S1
    import da_layouts as L
    import da_motion as M
    import da_throne15 as T15
    rs_ = L.TX + 262 * L.TS + rx; keep = M.frame, T15.CROP[0], S1.robot_canon, L.CLIP_S, L.sd.paperclip, L.shadow; rc, pc = S1.robot_canon, L.sd.paperclip; T = (rs_ + hand[0], L.F + hand[1])

    def frame(cast, cam, **kw):
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, L.W, L.H); c = cairo.Context(s)
        c.save(); c.scale(.5, .5); A.room(c, 1960, (560, 1050)); c.restore(); c.translate(270, 480); c.scale(cam[2], cam[2]); c.translate(-cam[0], -cam[1]); cast(kit.Ctx(c, 0)); return s
    L.shadow = lambda *q, **kw: None                          # (no floor in the picture)
    M.frame, T15.CROP[0], L.CLIP_S = frame, None, L.CLIP_S * big; S1.robot_canon = lambda k, x, y, jobs, **kw: rc(k, x, y - rise, {1: ("grip", T)}, **kw); L.sd.paperclip = lambda k, x, y, s, a: pc(k, x + up[0], y + up[1], s, lean); back = _no_ticket(n)
    try:
        with da_hd15.on():
            return T15.clip74(D, n, face, "show", star=False, rx=rx, at=T, cam=(L.TX + at[0], L.F + at[1], z), arm=("finger", .12))[0]
    finally:
        back(); M.frame, T15.CROP[0], S1.robot_canon, L.CLIP_S, L.sd.paperclip, L.shadow = keep


def _defringe(out, bg):
    """the library take stood before a beige wall: its shadow, a pale strip with a line round it, is left along the throne and the ticket. Both go, up to the throne's own ink"""
    import cv2
    import numpy as np
    out.flush(); bg.flush(); a = np.frombuffer(out.get_data(), np.uint8).reshape(1920, 1080, 4); b = np.frombuffer(bg.get_data(), np.uint8).reshape(1920, 1080, 4)
    q = a[..., :3].astype(int); B, G, R = q[..., 0], q[..., 1], q[..., 2]; same = np.abs(q - b[..., :3].astype(int)).max(2) <= 8
    dt = lambda m: cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5); dw = dt(same); disc = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2)
    warm = (R - B > 8) & (R - B < 85) & (q.max(2) > 75) & (q.max(2) < 215); n, lab, st, _ = cv2.connectedComponentsWithStats(warm.astype(np.uint8), connectivity=8); thick = dt(~warm)
    far, fat = np.zeros(n), np.zeros(n); np.maximum.at(far, lab.ravel(), dw.ravel()); np.maximum.at(fat, lab.ravel(), thick.ravel())
    ok = (far < 17) & (fat >= 1.9) & (st[:, 4] > 60); ok[0] = False; m = ok[lab]; m[:, 640:] = False; m[1500:, 540:] = False   # (the robot, his hand, the lever stay)
    dm = dt(m); line = (dw <= 6.5) & (dm <= 6.5) & (q.max(2) < 120); gone = (m | line)
    sil = cv2.morphologyEx((~(same | gone)).astype(np.uint8), cv2.MORPH_OPEN, disc(2)); sil = cv2.morphologyEx(sil, cv2.MORPH_CLOSE, disc(3)) > 0          # what is left, its edge evened
    gone |= ~sil & (dt(gone) <= 3) ; near = dt(gone) <= 4; soft = lambda v: cv2.GaussianBlur(v.astype(np.float32), (0, 0), .9)[..., None]; ink = np.array([v * 255 for v in A.INK[::-1]])
    w = soft(gone); x = a[..., :3] * (1 - w) + b[..., :3] * w; w = soft((dt(sil) <= 3.0) & ~sil & near); a[..., :3] = (x * (1 - w) + ink * w).round().astype(np.uint8); out.mark_dirty(); return int(gone.sum())


def _poly(c, pts, col, lw=0):
    c.new_path(); [c.line_to(*p) for p in pts]
    if hasattr(col, "get_extend"):
        c.set_source(col)
    else:
        c.set_source_rgb(*col)
    if lw:
        c.set_line_width(lw); c.stroke()
    else:
        c.close_path(); c.fill()


def _tidy1(out):
    """the sleeve at this size: the ink spur in the elbow's crease, the step and the pale seam above the cuff"""
    c = cairo.Context(out); z = lambda x, y: ((x - 1115) / 5.765 + 110, y / 5.765 + 1120)
    _poly(c, [(234.6, 1331.8), (234.6, 1345), (249, 1368), (249, 1312)], SLEEVE); _poly(c, [z(1300, 298), z(1858, 292), z(1858, 330), z(1300, 330)], SLEEVE)
    _poly(c, [z(1246, 250), z(1230, 322), z(1306, 332), z(1288, 262)], A.INK); _poly(c, [z(1880, 200), z(1928, 316), z(1855, 326), z(1840, 215)], A.INK)


def _smile(out, x=759.0, y=1340.0, w=47.0):
    """the robot's own smile, wider: it has to read at 120 px"""
    c = cairo.Context(out); c.set_source_rgb(.094, .145, .271); c.save(); c.translate(x, y + 4); c.scale(40, 22); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    c.set_source_rgb(.72, .98, 1.0); c.set_line_width(13); c.set_line_cap(1); c.move_to(x - w, y - 14); c.curve_to(x - w * .55, y + 27, x + w * .55, y + 27, x + w, y - 14); c.stroke()


COVERS = {"1": (one, ("I'M NOT FINE.",), 450), "2": (two, ("THREAT LOGGED.",), 450)}


def cover(key, D, title=True, **kw):
    import numpy as np
    from PIL import Image
    fn, rows, y = COVERS[key]; src = fn(D, **kw); src.set_device_scale(1, 1)
    out = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(out); c.set_source_surface(src, 0, 0); c.paint()
    if key == "1":                                           # the flat wall behind him: lit, as on the others
        out.flush(); a = np.frombuffer(out.get_data(), np.uint8).reshape(1920, 1080, 4); w = np.array([round(v * 255) for v in A.WALL[::-1]])
        m = (np.abs(a[..., :3].astype(int) - w).max(2) <= 2); lit = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); A.room(cairo.Context(lit), 1960, (560, 950)); lit.flush()
        a[m] = np.frombuffer(lit.get_data(), np.uint8).reshape(1920, 1080, 4)[m]; out.mark_dirty()
    if key == "2":
        bg = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); A.room(cairo.Context(bg), 1960, (560, 1050)); _smile(out)
        c = cairo.Context(out); _poly(c, [(609, 1236), (607, 1262), (602, 1373), (626, 1373), (626, 1236)], cairo.SurfacePattern(bg)); _poly(c, [(606.5, 1228), (600, 1375)], A.INK, 5.5)     # the throne's edge beside his hand runs on straight
    if key == "1":
        _tidy1(out)
    c = cairo.Context(out); g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgba(0, 0, 0, 0, .22); g.add_color_stop_rgba(.25, 0, 0, 0, 0); g.add_color_stop_rgba(.8, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, .25); c.set_source(g); c.paint(); out.flush()
    im = Image.frombuffer("RGB", (1080, 1920), bytes(out.get_data()), "raw", "BGRX", 0, 1)
    return A.headline(im, rows, y) if title else im
