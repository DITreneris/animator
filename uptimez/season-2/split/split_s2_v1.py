"""Season 2 split shot ("TV ant sienos"), concept stills v1 (grill 20 Dec: one room; the canon room extended upward,
route A; four fixed watcher marks with faces inside y 960-1440 at 1080; the broadcast as a picture on the screen;
bridges later). Three layouts to choose from:
  A  the big screen centred high, four watchers in one front row (Don, Pam, Sofia, the robot)
  B  the screen over the desk (right), Pam behind the desk, Don, the Client and Sofia in front on the left
  C  closer: the screen hung from the ceiling over the room, three watchers big in two overlapping rows
Concept only: the wall extension and the TV are drafts for the route A doc / prop sheet, not a lock.
  python3 split_s2_v1.py <ruby still png> <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "src"))
import cairo, cv2, numpy as np
import canon_enforce as CE
CE.setup()
import kit
from kit import Ctx
import bp_set as bs
import pt_room as R

STILL, OUT = sys.argv[1], sys.argv[2]
W, H = 1080, 1920
CEIL = (0.95, 0.92, 0.85)


def ruby_16x9():
    im = cv2.imread(STILL)                                   # a 1080x1920 frame of the show
    y0 = 470
    crop = im[y0:y0 + 608]                                   # 16:9, hair to waist: the anchor's own framing
    return crop


def wall_up(k, top=-700):
    """route A draft: the wall continued above the canon's -40 edge, a ceiling band and a cornice."""
    c = k.c
    x0, w = bs._span()
    c.set_source_rgb(*bs.WALL); c.rectangle(x0 - 400, top, w + 800, -40 - top + 2); c.fill()
    c.set_source_rgb(*CEIL); c.rectangle(x0 - 400, top - 400, w + 800, 400); c.fill()
    c.set_source_rgb(0.80, 0.74, 0.62); c.rectangle(x0 - 400, top, w + 800, 10); c.fill()
    c.set_source_rgb(0.30, 0.24, 0.20); c.set_line_width(2.5); c.move_to(x0 - 400, top + 10); c.line_to(x0 + w + 400, top + 10); c.stroke()


def tv(k, x, y, w, pic, hang=False):
    """the office TV: black bezel, a slim stand-off from the wall, the picture inside; hang: on two rods from the ceiling."""
    c = k.c
    h = w * 9 / 16
    if hang:
        c.set_source_rgb(0.20, 0.20, 0.22); c.set_line_width(4)
        for sx in (x + w * 0.25, x + w * 0.75):
            c.move_to(sx, y - 400); c.line_to(sx, y); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.18); c.rectangle(x + 6, y + 8, w, h); c.fill()                # its shadow on the wall
    kit.rect(k, x - 7, y - 7, w + 14, h + 14, (0.10, 0.10, 0.12), 4400, shadow=False, lw=2.5)
    ph, pw = pic.shape[:2]
    rgba = cv2.cvtColor(pic, cv2.COLOR_BGR2BGRA)
    surf = cairo.ImageSurface.create_for_data(np.ascontiguousarray(rgba), cairo.FORMAT_RGB24, pw, ph)
    c.save(); c.rectangle(x, y, w, h); c.clip(); c.translate(x, y); c.scale(w / pw, h / ph)
    c.set_source_surface(surf, 0, 0); c.paint(); c.restore()
    c.set_source_rgba(1, 1, 1, 0.06); c.move_to(x, y); c.line_to(x + w * 0.45, y); c.line_to(x + w * 0.2, y + h)
    c.line_to(x, y + h); c.close_path(); c.fill()                                               # a glass sheen
    c.set_source_rgb(0.85, 0.15, 0.15); c.arc(x + w - 10, y + h + 3, 2.2, 0, 6.3); c.fill()     # the power light


def don(k, x, f, s, face="smug", look=(0, -1)):
    import don_ps as dp, hands_lr
    hands_lr.figure(); R.contact(k, x, f, 40 * s / 0.6)
    dp.don(k, x, f, s, "stand", face, look)


def pam(k, x, f, s, face="stare", look=(0, -1)):
    import canon_hands, pam_mf as pm
    R.contact(k, x, f, 28 * s / 0.5)
    with canon_hands.people():
        pm.pam(k, x, f, s, "stand", face, look=look)


def sofia(k, x, f, s, face="knowing", look=(0, -1)):
    import sofia_ob as so
    so.CANON[0] = True
    R.contact(k, x, f, 28 * s / 0.47)
    so.sofia(k, x, f, s, "stand", face, look)


def robot(k, x, f, s, look=(0, -1)):
    import robot_ps as rp
    R.contact(k, x, f, 26 * s / 0.48)
    rp.robot(k, x, f, s, arms=((-8, 0), (22, 50)), look=look)


def client(k, x, f, s, look=(0, -1)):
    import client_ps as cp, hands_lr
    hands_lr.figure(); R.contact(k, x, f, 30 * s / 0.52)
    cp.client(k, x, f, s, "open", "bored", look=look)


def render(cam, tvspec, cast, behind=()):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s); k = Ctx(c, 0)
    c.set_source_rgb(1, 1, 1); c.paint()
    c.save(); c.scale(2, 2); R.view(c, *cam)
    wall_up(k)
    pic = ruby_16x9()
    keep = bs._logo

    def logo_then_tv(k_):
        keep(k_)
        tv(k_, *tvspec, pic=pic) if len(tvspec) == 3 else tv(k_, tvspec[0], tvspec[1], tvspec[2], pic, hang=tvspec[3])
    bs._logo = logo_then_tv
    try:
        R.room(k, behind=list(behind), front=[lambda k_, fn=fn: fn(k_) for fn in cast])
    finally:
        bs._logo = keep
    c.restore()
    buf = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3].copy()
    return buf


def checks(img):
    ov = img.copy()
    cv2.rectangle(ov, (0, 1440), (W, H), (0, 0, 255), -1); cv2.rectangle(ov, (940, 760), (W, 1720), (0, 140, 255), -1)
    cv2.rectangle(ov, (0, 0), (W, 240), (255, 0, 255), -1)
    o = cv2.addWeighted(ov, 0.3, img, 0.7, 0)
    cv2.line(o, (0, 960), (W, 960), (0, 200, 0), 3)
    return o


# Measured (20 Dec): rig heights at s=1: Don 380, Pam 327, Sofia 339, robot 307, the Client 451. Home scales and planes
# (bp_set: BACK 418, MID 458, FRONT 500) are kept; the camera is set so the heads land in y 1000-1440 at 1080 and the
# screen fills the top half on free wall: no canon wall item is covered and route A is not needed at these zooms.
LAYOUTS = {
    # A: the glass-door corner. The screen on the free wall over the door (the canon's screen spot, 148-284, enlarged);
    # four watchers: Sofia and the robot at its station (MID), Pam behind them, Don in front.
    "A": dict(cam=(165, 261, 1.75), tv=(50, 55, 228),
              cast=[lambda k: pam(k, 128, bs.BACK, 0.62, look=(0.2, -1)),
                    lambda k: sofia(k, 70, bs.MID, 0.47, look=(0.4, -1)),
                    lambda k: robot(k, 236, bs.MID, 0.48, look=(-0.4, -1)),
                    lambda k: don(k, 158, 500, 0.60, look=(0, -1))]),
    # B: the same corner, closer: three watchers big (Sofia, Don, the robot), the screen a little smaller.
    "B": dict(cam=(168, 283, 2.10), tv=(70, 108, 196),
              cast=[lambda k: sofia(k, 92, bs.MID, 0.47, look=(0.4, -1)),
                    lambda k: robot(k, 232, bs.MID, 0.48, look=(-0.4, -1)),
                    lambda k: don(k, 160, 500, 0.60, look=(0, -1))]),
    # C: the desk side. The screen on the free wall over Don's office glass; Pam at her place behind the desk, the
    # Client at the desk's front, Don in front, Sofia at the right.
    "C": dict(cam=(770, 245, 1.45), tv=(622, 2, 296),
              behind=[lambda k: pam(k, 694, bs.BACK, 0.62, look=(-0.2, -1))],
              cast=[lambda k: client(k, 650, bs.MID, 0.52, look=(0.4, -1)),
                    lambda k: sofia(k, 860, bs.MID, 0.47, look=(-0.4, -1)),
                    lambda k: don(k, 760, 500, 0.60, look=(-0.1, -1))]),
    # v1.1 (review, 20 Dec: "the TV should read as a physical object of the office, not a split-screen panel"):
    # D: A's office plan; the TV outer frame 74 % of the width, centred, top at 13 %, bottom ~38 %, wall on both sides,
    # its bottom edge above the glass door's head (186) so the whole frame is clear.
    "D": dict(cam=(165, 254.2, 1.75), tv=(57.7, 58.3, 214.6),
              cast=[lambda k: pam(k, 128, bs.BACK, 0.62, look=(0.2, -1)),
                    lambda k: sofia(k, 70, bs.MID, 0.47, look=(0.4, -1)),
                    lambda k: robot(k, 236, bs.MID, 0.48, look=(-0.4, -1)),
                    lambda k: don(k, 158, 500, 0.60, look=(0, -1))]),
    # E: the desk side at D's zoom and TV rules: the TV above Don's office glass (its head at 166), no blind over it;
    # Pam at her place, Sofia at the desk's front, Don in front, the Client right of him, clear of the rail.
    "E": dict(cam=(760, 228, 1.75), tv=(652.7, 32, 214.6),
              behind=[lambda k: pam(k, 694, bs.BACK, 0.62, look=(-0.2, -1))],
              cast=[lambda k: sofia(k, 645, bs.MID, 0.47, look=(0.4, -1)),     # v1.1b: Pam's face was behind the
                    lambda k: client(k, 838, bs.MID, 0.52, look=(-0.4, -1)),   # Client's head; he goes right of Don
                    lambda k: don(k, 750, 500, 0.60, look=(-0.1, -1))]),
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    tiles = []
    names = sys.argv[3].split(",") if len(sys.argv) > 3 else list(LAYOUTS)
    for name in names:
        L = LAYOUTS[name]
        img = render(L["cam"], L["tv"], L["cast"], L.get("behind", ()))
        cv2.imwrite(os.path.join(OUT, f"split_s2_{name}_v1.png"), img)
        tiles.append(cv2.resize(checks(img), (432, 768)))
    cv2.imwrite(os.path.join(OUT, "split_s2_%s_v1.png" % "".join(names)), np.hstack(tiles))
    print("wrote", OUT)
