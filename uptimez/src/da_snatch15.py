"""The Double Agent 15a part 2, 3.3 (30 Dec, Tomas: "PAM pagrobimas turi ivykti"): the Client's hand does not take her mug, it takes
HER. The door opens, his hand comes out (the canon's D8, ours), then Tomas's own clip plays: uptimez gag library `pam_snatch`, keyed,
at our Pam's place and size; she goes in behind the door's edge, both coffees with her, the door shuts, three drops stay on the floor.
Opt-in: ON[0] (with da_beat15, 15a2 only)."""
import math
import os
import sys

UP = os.environ.get("UPTIMEZ", "/home/claude/uptimez")
ON = [False]
LEN = 2.5
DOOR, REACH, T1, SHUT = (.30, .50), (.50, .72), .7333, (2.20, 2.33)
FIRST, LAST = 11, 49                                         # the clip's frames, 24 a second
TIP = (62, -104)                                             # his fingertips from her mark: where first.png has them
CUES = [(.30, "door", .7), (.70, "swishes", .5), (1.02, "thk", 1.0), (1.50, "swishes", .9), (2.24, "door", 1.0)]
PAM33 = 806.0                                                # her mark at the door in the film; 600 in the clip's key
ANG = {33: 14, 34: 12, 35: 8, 36: 4, 37: 0, 38: -3, 39: -4, 40: -5, 41: -4, 42: -3, 43: -3, 44: -3}   # her mug's tilt there, degrees
_T = {}


def rep():
    """s33_parts with this shot's clock: the door, the reach, no mug taken"""
    return (("        crack = ease(seg(td, 0.73, 1.0))", "        crack = ease(seg(td, %r, %r)) - ease(seg(td, %r, %r))" % (DOOR + SHUT)),
            ("        reach = ease(seg(td, 1.0, 1.27))", "        reach = ease(seg(td, %r, %r))" % REACH),
            ("        walk = seg(td, 0.0, 1.0)", "        walk = seg(td, 0.0, 0.4)"),
            ("        follow = ease(seg(td, 1.47, 2.13))", "        follow = 0.0"),
            ("        back = ease(seg(td, 1.33, 1.73))", "        back = 0.0"),
            ("        take = 1.26 <= td < 1.32", "        take = False"), ("        got = td >= 1.32", "        got = False"),
            ('"doubt" if td < 1.27 else "shock"', '"doubt"'),
            ("                    end = (B0[0] + 30, B0[1] + 3)", "                    end = (x1 - 40 + %d, f + %d)" % TIP),
            ("cx_ + 40 + (B0[0] + 30 - cx_ - 40) * reach   #", "cx_ + 40 + (x1 - 40 + %d - cx_ - 40) * reach   #" % TIP[0]),
            ("hy_ = B[1] - 12 if got else B0[1] + 3", "hy_ = B[1] - 12 if got else f + %d" % TIP[1]),
            ("sx_ = hx_ + SLEEVE33[0] * (cx_ - B0[0] - 30)", "sx_ = hx_ + 66"))


def _frame(i):
    """the clip's frame i keyed, her name put back on the mug where the video scribbled it: a cairo surface, and where her feet are"""
    import cairo
    import numpy as np
    if "take" not in _T:
        sys.path.insert(0, os.path.join(UP, "src"))
        import gags
        sys.path.pop(0); _T["take"] = gags.Take("pam_snatch")
    if i not in _T:
        q = _T["take"].key(i).astype(np.float32); a = np.clip((q[..., 3:] / 255 - .18) / .82, 0, 1); q[..., 3] = a[..., 0] * 255   # (the video's faint pink breath round her off)
        px = np.ascontiguousarray(np.dstack([q[..., :3] * a, q[..., 3]]).round().astype(np.uint8))
        su = cairo.ImageSurface.create_for_data(px, cairo.FORMAT_ARGB32, px.shape[1], px.shape[0])
        if i in ANG:
            _label(su, px, i)
        on = q[..., 3] > 128; low = np.nonzero(on[560:700].any(0))[0]
        _T[i] = su, px, ((low.min() + low.max()) / 2 if len(low) else None)
    return _T[i][0], _T[i][2]


def _label(su, px, i):
    import cairo
    import cv2
    import numpy as np
    B, G, R = (px[..., j].astype(int) for j in range(3))
    m = ((R > 175) & (G > 120) & (G < 195) & (B < 75)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)); n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    if n < 2:
        return
    j = 1 + int(np.argmax(st[1:, 4]))
    if st[j, 4] < 1500 or st[j, 0] + st[j, 2] > 1262:
        return
    rows = (lab == j); w = np.median(rows.sum(1)[rows.any(1)]); xs = np.nonzero(rows)[1]
    x0 = np.percentile(xs, 1); c = cairo.Context(su); a = math.radians(-ANG[i])
    c.translate(x0 + w * .50, cen[j][1] + 1); c.rotate(a)
    c.set_source_rgb(.855, .655, .16); c.rectangle(-w * .42, -12, w * .90, 25); c.fill()
    c.select_font_face("Inter", 0, 1); c.set_font_size(w * .36); e = c.text_extents("PAM")
    c.set_source_rgb(.30, .18, .06); c.move_to(-e.width / 2 - e.x_bearing, e.height / 2); c.show_text("PAM"); su.flush()


def cast33(t, base):
    """the shot's cast from T1 on: the door as ours, she and his arm from the clip"""
    import da_anim_s3 as S3
    import kit
    x1, f = S3.MARKS["pam_door"]; i = int(round(FIRST + (t - T1) * 24)); cx = 898; ease, seg = S3.ease, S3.seg
    crack = 1 - ease(seg(t, *SHUT))

    def cast(k_):
        import da_hand_gate as g
        c = k_.c; g.nohands()
        if crack > 0:
            kit.cut(k_, [(cx - 2, 470), (cx + 30 * crack, 470), (cx + 30 * crack, S3.F), (cx - 2, S3.F)], (0.12, 0.09, 0.08), shadow=False, lw=1.4)
        if i >= 40:                                              # what she spilt
            for dx, dy, r in ((-14, 5, 6.0), (4, 9, 3.6), (-27, 10, 2.6)):
                q = min(1, (i - 39) / 4.0); kit.ellipse(k_, cx + dx, f + dy, r * q, r * .36 * q, (0.36, 0.22, 0.12), 5310, shadow=False, lw=1.0)
        if FIRST <= i <= LAST:
            su, feet = _frame(i); X, Y, z = PAM33 - 210, f - 196, .3
            if feet is not None and X + feet * z < cx:
                S3.shadow(k_, X + feet * z, f + 2, 32)
            import cairo
            c.save(); c.rectangle(0, 0, cx + 30, 3000); c.clip(); c.translate(X, Y); c.scale(z, z)
            c.set_source_surface(su, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
        return {"pam": (PAM33, f - 150, 30), "mug": (PAM33, f - 80, 16)}
    return cast
