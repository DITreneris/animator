"""The canon's hand gate that reads the picture (hands migration step 2, Tomas 11 Dec: "darom").

Rules section 0, step 5: a check that measures the boxes a drawing function built does not count; the check reads the
picture. Animator's episode 16 had the only one (rv_layouts.picture_pass), wired to that episode's cameras, cast and
specs. This is the same method, for any frame:

  1 draw the frame with every canon hand function painted in a flag colour (magenta)
  2 sample each person's skin from his face (the given head centres and radii)
  3 fail every skin-coloured shape of a hand's size, near that person, that touches no flagged hand

  faults = canon_picture.check(draw, (W, H), heads, hand_px, allow=[])
     draw(k)   draws the frame on a kit.Ctx (canon_hands.setup() and people() are the caller's)
     heads     [(x, y, r), ...] device px, one per person (kit.person returns the centre; r = 50 x scale)
     hand_px   a hand's width in device px at this frame (17 x scale x zoom)
     allow     [((x, y), why), ...]: places looked at by a person and found not to be hands (set or clothes in a
               skin tone); each with its reason
  python3 canon_picture.py    the self-test: Pam with the canon's hands passes, Pam with kit's old ball hand
                              (kit.HAND off) and a skin ball drawn by hand (Mandatory Fun's cuff shots) must fail

What it does not see (said, not hidden): a hand drawn in another colour than the face (gloves), a hand inside 2 head
radii of a face (the face mask), and whether a canon hand is the right row: that is the job list (canon_hands.shot)."""
import contextlib

import numpy as np

FLAG = (1.0, 0.0, 1.0)
GAP_OK = 0.6                     # a skin shape within 0.6 hand widths of a flagged hand belongs to it (wrist, sleeve end)

# Every canon hand drawer that paints skin: (module, function, index of `skin` among positional args).
# hands_v9_pinch.draw(c, x, y, w, skin, d, arm, ...) — pose reach/grip/hold via canon_hands.pinch (not hands_ps.draw).
FLAGGED_HANDS = [("hands_ps", "draw", 5), ("of_cast", "clutch", 4), ("of_cast", "handle_grip", 5),
                 ("of_cast", "phone_grip", 6), ("hands_v6", "wrap_palm", 5), ("hands_v6", "clutch", 4),
                 ("hands_v4", "handle_grip_v5b", 5), ("hands_v10_insert", "tap_insert_v10", 5),
                 ("hands_v10_insert", "phone_v5", 5), ("hands_v9_pinch", "draw", 4),
                 ("hands_v14_sheet", "sheet_hold", 5),
                 ("hands_v13_handle", "handle_grip_v6", 5)]


@contextlib.contextmanager
def flagged():
    """Every canon hand function draws in FLAG."""
    import importlib
    saved = []
    for mod_name, fn, pos in FLAGGED_HANDS:
        try:
            mod = importlib.import_module(mod_name)
        except ImportError:
            continue
        f = getattr(mod, fn, None)
        if f is None:
            continue

        def g(*a, _f=f, _pos=pos, **kw):
            a = list(a)
            if "skin" in kw:
                kw["skin"] = FLAG
            elif len(a) > _pos:
                a[_pos] = FLAG
            else:
                kw["skin"] = FLAG
            return _f(*a, **kw)
        saved.append((mod, fn, f))
        setattr(mod, fn, g)
    try:
        yield
    finally:
        for mod, fn, f in reversed(saved):
            setattr(mod, fn, f)


def render(draw, size, flag=True, paper=(1, 1, 1)):
    import cairo
    import kit
    W, H = size
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); c.set_source_rgb(*paper); c.paint()
    k = kit.Ctx(c, 0)
    if flag:
        with flagged():
            draw(k)
    else:
        draw(k)
    s.flush()
    a = np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W, :3][:, :, ::-1] / 255.0
    return a, s


def check(draw, size, heads, hand_px, allow=(), save=None):
    from scipy import ndimage
    W, H = size
    a, s = render(draw, size)
    if save:
        s.write_to_png(save)
    flag = (a[:, :, 0] > 0.9) & (a[:, :, 1] < 0.15) & (a[:, :, 2] > 0.9)
    flag_dist = ndimage.distance_transform_edt(~flag)
    yy, xx = np.mgrid[0:H, 0:W]
    head_mask = np.zeros((H, W), bool)
    skins = []
    for bx, by, r in heads:
        head_mask |= (xx - bx) ** 2 + (yy - by) ** 2 < (2.0 * r) ** 2
        disc = (xx - bx) ** 2 + (yy - by) ** 2 < (0.7 * r) ** 2
        px_ = a[disc]
        px_ = px_[px_.sum(1) > 1.5]
        if len(px_):
            q = np.round(px_ * 20).astype(int)
            vals, cnt = np.unique(q, axis=0, return_counts=True)
            skins.append(((bx, by, r), px_[(q == vals[cnt.argmax()]).all(1)].mean(0)))
    out = []
    area_hand = hand_px ** 2
    for (bx, by, r), col in skins:
        m = (np.abs(a - col).max(2) < 0.045) & ~head_mask
        lab, n = ndimage.label(m)
        for i, sl in enumerate(ndimage.find_objects(lab), 1):
            comp = lab[sl] == i
            area = comp.sum()
            if area < 0.25 * area_hand or area > 6 * area_hand:
                continue
            if flag_dist[sl][comp].min() <= GAP_OK * hand_px:
                continue
            ys_, xs_ = np.nonzero(comp)                              # a bare forearm is long; a hand is not
            if len(xs_) > 5:
                ev = np.linalg.eigvalsh(np.cov(np.vstack([xs_, ys_])))
                if ev[0] > 0 and (ev[1] / ev[0]) ** 0.5 > 2.4:
                    continue
            cy, cx = ndimage.center_of_mass(comp)
            px, py = sl[1].start + cx, sl[0].start + cy
            if not (abs(px - bx) < 3.5 * r and by - 1.0 * r < py < by + 7.0 * r):   # within this person's reach
                continue
            if any(abs(px - ax) < 25 and abs(py - ay) < 25 for (ax, ay), _ in allow):
                continue
            out.append("PICTURE a skin shape at (%d, %d), %d px, that no canon hand function drew (rules-hands 5: one "
                       "hand for the cast)" % (px, py, area))
    return out


def selftest():
    import canon_hands as ch
    import kit
    import pam_mf
    ch.setup()
    size, s = (300, 420), 1.0
    heads = [(150, 380 + (108 - 380) * s, 50 * s)]

    def pam(k):
        with ch.people():
            pam_mf.pam(k, 150, 380, s, "stand", "neutral", badge=False)

    def pam_ball(k):                                                 # kit's old hand: no canon function at the wrist
        old = kit.HAND[0]
        kit.HAND[0] = None
        try:
            pam_mf.pam(k, 150, 380, s, "stand", "neutral", badge=False)
        finally:
            kit.HAND[0] = old

    def pam_extra(k):                                                # a skin ball drawn by hand beside her (MF's cuffs)
        pam(k)
        kit.ellipse(k, 240, 300, 10, 10, pam_mf.SKIN, 8, shadow=False, lw=2)

    res = {"canon": check(pam, size, heads, 17 * s), "plant: kit's ball hand": check(pam_ball, size, heads, 17 * s),
           "plant: a skin ball by hand": check(pam_extra, size, heads, 17 * s)}
    # pinch silhouettes often fail the forearm aspect filter alone; assert the wrap is wired instead
    import hands_v9_pinch as h9
    pinch_listed = ("hands_v9_pinch", "draw", 4) in FLAGGED_HANDS
    before = h9.draw
    with flagged():
        wrapped = h9.draw is not before
    res["flag: hands_v9_pinch.draw"] = [] if (pinch_listed and wrapped) else [
        "hands_v9_pinch.draw missing from FLAGGED_HANDS or not wrapped (pose pinch false-fails PICTURE)"]
    ok = (not res["canon"]) and bool(res["plant: kit's ball hand"]) and bool(res["plant: a skin ball by hand"]) and (
        not res["flag: hands_v9_pinch.draw"])
    for kk, v in res.items():
        print("picture %-28s %s" % (kk + ":", "PASS" if not v else "FAIL %d %s" % (len(v), v[0][:60])))
    print("picture self-test:", "pass" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    import sys
    sys.exit(0 if selftest() else 1)
