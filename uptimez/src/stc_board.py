"""Saved to Cloud: board v1. One key drawing per bar, in the set (stc_set, Blueprint lock v3) with the canon rigs,
staged with Prompt Telephone's helpers (pt_loop.stage, ots_v9, _lap_insert). No bubbles yet: the lines are under
each panel. Beats are the plan (40 at 14 frames, 18.7 s) until the voices are measured.
Usage: python3 stc_board.py OUT.png"""
import math
import sys
import cairo
import da_layouts                                       # noqa: F401 (first: its arm set-up before any hands)
import kit
from kit import sfx
import canon_hands
import hands_lr
import don_v4 as dv
import rush_v3 as rv
import pam_mf as pm
import pt_room as R
import pt_loop as P
import pt_canon_sheets as ls
import stc_canon as sc
import stc_set as S

BARS = [  # (beats, title, picture, lines)
    (4, "ACHOO", "The Cloud sneezes; paper bursts in through the window, PAM / PRIVATE folded in the air (frame 0).", 'LAPTOP: "Bless you."'),
    (4, "Paper rain", "Sheets come down on the desk. Pam does not look up. The laptop: Shared: everyone.", 'PAM: "Nice. Shared."'),
    (4, "Don's desk", "The pink page drifts through his open door and lands face up by the gold photo. Insert: it is him.", ""),
    (4, "Too late", "Pam sees whose door. Her hand is already out. It stays out.", ""),
    (6, "Nice. Shared.", "He holds it up by his face, neutral. Looks at it; looks at Pam, her hand still out behind the glass. 0.5 s of nothing.", 'DON: "Nice. Shared."'),
    (4, "Backing up", "Don in his door. RUSH already running, a sheaf in his fist: the answer is the run.", 'DON: "Everything backed up?"'),
    (5, "BACK UP ALL", "RUSH hits it too hard. BACK UP ALL, readable. The paper is pulled out of the window, the pink page last; Pam's hand one frame late.", 'LAPTOP: "Saved to cloud."'),
    (5, "Full", "Outside: the Cloud 15 % fuller, corners of pages poking out, the pink page on its cheek.", 'LAPTOP: "Storage: full."  RUSH: "Don\'t sneeze."'),
    (4, "ah… ah…", "Through the window: the Cloud draws breath, the page's corner lifts. The laptop's one eye-roll. → frame 0.", ""),
]
def _idle(k, sx, sy, sw, sh):
    """LAPTOP v3 at rest: its face on the screen, deadpan (a blank white screen is not the canon laptop)."""
    ls.face3(k, sx + sw / 2, sy + sh * 0.48, sw / 466 * 1.5)


LAP_IDLE = P._laptop_world(_idle)
PAPERS = ((120, 300, 0.5), (380, 220, -0.4), (470, 470, 0.9), (450, 600, -0.2), (60, 700, 0.3), (330, 820, -0.7))


def papers(k, pts, s=0.55, seed=700, alpha=0.55):
    """The white pages: drawn at low contrast (review 10 Dec), so PAM / PRIVATE is the one thing to follow."""
    c = k.c
    c.push_group()
    for i, (x, y, r) in enumerate(pts):
        P.printout(k, x, y, r, s, seed=seed + i)
    c.pop_group_to_source(); c.paint_with_alpha(alpha)


def b1(k):
    S._cam(S.CAM_WIN, inside=lambda kk: S.sky_inside(kk, "sneeze", 1.55, squash=0.80))(k)
    papers(k, ((90, 330, 0.6), (430, 300, -0.5), (180, 560, 1.0), (470, 640, -0.3)), 0.9)
    c = k.c
    c.save(); c.translate(300, 470); c.rotate(-0.3)
    sc.private_file(k, 0, 0, 150, 71); c.restore()
    sfx(k, "ACHOO!", 150, 170, 76, rot=-0.10)


CAM_DESK = (720, 262, 2.2)


def b2(k):
    lap = P._laptop_world(lambda kk, *r: sc._status(kk, *r, "Shared: everyone", "ok"))
    P.stage(k, CAM_DESK, on_desk=[lambda kk: lap(kk)], pam_face="stare", pam_look=(0.9, 0.6))
    papers(k, PAPERS)


def b3b(k):
    """Insert: the page on the desk, close. At 270 px the drawing must read as Don: the scalp, the tufts, the tie."""
    c = k.c
    c.save(); c.translate(270, 480); c.scale(3.2, 3.2); c.translate(-160, -618)
    b3(k)
    c.restore()


def b3(k):
    S.don_office(k)
    c = k.c                                               # the moment it lands: one page, still tipped, a hand's width
    c.save(); c.translate(160, 618); c.scale(1.0, 0.75); c.rotate(-0.16)   # above the top, face up, left of the photo
    sc.page(k, 0, 0, s=0.29); c.restore()
    papers(k, ((420, 260, 0.5),), 0.6)                    # one more coming past the glass outside


CAM_DOOR = (791, 290, 1.86)                           # Pam whole and his door with its sign: both in


def b4(k):
    def pam(kk):
        hands_lr.figure()
        R.contact(kk, P.PAM_W[0], P.PAM_W[1], 28)
        with canon_hands.people(right="quiet"):
            pm.pam(kk, *P.PAM_W, "reach_r", "stare", look=(1, 0))
    P.stage(k, CAM_DOOR, behind=[pam], on_desk=[LAP_IDLE], pam=False)


def _b5(k, look):
    held = {}

    def don(kk):
        hands_lr.figure()
        with canon_hands.people(right="grab"):
            o = dv.don(kk, 300, 880, 1.6, "hold_up", "neutral", look=look)
        held["h"] = o["hands"][1]

    def pam(kk):                                          # Tomas 10 Dec: the gag behind his back. Pam, just outside
        kit.ARM_POSES["stc_reach_l"] = (-80, -10, 20, 0)  # the glass, turned in toward his door (on our left from in
        hands_lr.figure()                                 # here), her hand still out from bar 4. She does not move.
        with canon_hands.people(left="quiet"):
            pm.pam(kk, 150, 585, 0.80, "stc_reach_l", "stare", look=(0.8, 0.4))
    S.don_office(k, actor=don, far=pam)
    hx, hy = held["h"]
    sc.page(k, hx + 52, hy + 16, rot=0.05, s=0.28)


def b5(k):
    _b5(k, (0.9, -0.5))                                   # at the page


def b5b(k):
    _b5(k, (-1.0, 0.0))                                   # at Pam. Nothing else moves.


CAM_RUN = (850, 292, 2.2)                           # Pam out of this one: no half face at the edge


def b6(k):
    don_at = P.to_screen(CAM_RUN, *P.DON_DOOR)
    run_at = P.to_screen(CAM_RUN, 768, 452, 0.60)

    def don(kk):
        R.contact(kk, don_at[0], don_at[1] + 2, 34 * 2.2)
        with canon_hands.people():
            dv.don(kk, don_at[0], don_at[1], 0.60 * 2.2, "stand", "neutral", look=(-1, 0))

    def rush(kk):
        X, F_, S_ = run_at
        R.contact(kk, X, F_ + 2, 30 * S_ / 0.6)
        with canon_hands.people(right="fist"):
            o = rv.rush(kk, X, F_, S_, "stand", "neutral", look=(1, -0.2))
        hx, hy = o["hands"][1]                               # a sheaf in his fist, hanging: its top edge in the hand
        for i in range(5):                                    # (drawn after him, as DLX's FINAL at RUSH's fist)
            kk.c.save(); kk.c.translate(hx + 2 + i * 1.5, hy + 4); kk.c.rotate(math.pi / 2 + 0.06 * (i - 2))
            P.printout(kk, 46 * S_ / 1.3, 0, 0, 0.42 * S_ / 1.3, seed=760 + i); kk.c.restore()
    P.stage(k, CAM_RUN, on_desk=[LAP_IDLE], front=[don, rush], pam_face="stare", pam_look=(0.6, 0.6))


CAM_OTS = (752, 330, 3.2)                       # pt_loop.CAM_D (775) cut Pam's face at the left edge: 23 units left
RUSH_OTS = (820, 470, 0.66)                     # in FRONT of the desk (its feet at 448): at pt_loop's RUSH_W (418) he
                                                # stood on the line behind it while drawn over it, so he hung in the air


def ots(k, screen_fn, hand_fn, face="neutral"):
    """pt_loop.ots_v9 with this film's camera and RUSH's feet on the floor in front of the desk."""
    import rush_back
    got = {}

    def lap(kk):
        sx, sy, sw, sh = ls.laptop_body(kk, *P.LAP_W)
        s_ = sw / 466
        screen_fn(sx, sy, sw, sh)
        hx, hy, shape = hand_fn(sx, sy, sw, sh, s_)
        got["t"] = (kk.c.user_to_device(hx, hy), shape)

    def rush(kk):
        X, F_, S_ = P.to_screen(CAM_OTS, *RUSH_OTS)
        R.contact(kk, X, F_ + 2, 30 * S_ / 0.6)
        (DX, DY), shape = got["t"]
        rush_back.rush_back(kk, X, F_, S_, arms={-1: ("to", DX, DY, shape, "low"), 1: (8, 0)}, face=face, min_reach=1.3)
    P.stage(k, CAM_OTS, on_desk=[lap], front=[rush], pam_face="stare", pam_look=(0.8, 0))


def b7(k):
    def hand(sx, sy, sw, sh, s_):
        bx, by, bw, bh = sx + sc.CARD[0] * s_, sy + sh - sc.CARD[1] * s_ + 6 * s_, sw - 2 * sc.CARD[0] * s_, sc.CARD[2] * s_
        return bx + bw * 0.24, by + bh * 0.55 + 12, "point_t"          # the wrist under the button: the fingertip on it
    ots(k, lambda *r: sc.ui_button(k, *r, pressed=True, look=(0.6, 0.8)), hand, face="neutral")
    sfx(k, "CLICK.", 120, 560, 50, rot=-0.08)


def b8(k):
    def held(kk):                                         # pages it swallowed, corners out past its outline
        papers(kk, ((92, 360, -0.6), (452, 330, 0.7), (180, 520, 2.6), (400, 540, -2.4), (270, 250, 0.1)), 0.8, alpha=0.9)
    S.outside(k, "full", 1.36, page=True, inside=held)


def b9(k):
    S._cam(S.CAM_WIN, inside=lambda kk: S.sky_inside(kk, "tickle", 1.10, page=True, squash=1.22))(k)
    sfx(k, "ah…", 150, 250, 64, rot=-0.08)


def b9b(k):
    P._lap_insert(k, lambda *r: sc._status(k, *r, "Storage: full", "warn", look=(0, -1.25)))


def b7b(k):
    P._lap_insert(k, lambda *r: sc.ui_button(k, *r, pressed=True))


PANELS = [b1, b2, (b3, b3b), b4, (b5, b5b), b6, (b7, b7b), b8, (b9, b9b)]


def sheet(out):
    """Every drawing gets a full slot; a bar with two drawings takes two slots, labelled on the first."""
    old = ls.H
    ls.H = 1610
    try:
        surf, c, k = ls.base("SAVED TO CLOUD · BOARD v3", "40 beats, 18.7 s, 7 lines · beats from the measured voices (stc_timing) · no bubbles yet")
    finally:
        ls.H = old
    tw, gap, cols = 214, 16, 5
    th = tw * 960 / 540.0
    slots = []
    t0 = 0
    for (beats, title, pic, lines), fn in zip(BARS, PANELS):
        fns = fn if isinstance(fn, tuple) else (fn,)
        for j, f in enumerate(fns):
            slots.append((f, (beats, title, pic, lines, t0) if j == 0 else None, len(fns)))
        t0 += beats
    for i, (f, head, n) in enumerate(slots):
        col, row = i % cols, i // cols
        x, y = 20 + col * (tw + gap), 92 + row * (th + 120)
        _panel(c, x, y + 16, tw, f)
        if head:
            beats, title, pic, lines, ta = head
            ls.t(c, "%d · %s" % (BARS.index(next(b for b in BARS if b[1] == title)) + 1, title), x, y + 10, 11, bold=True)
            ls.t(c, "%d beats · %.1f–%.1f s" % (beats, ta * 14 / 30.0, (ta + beats) * 14 / 30.0), x + tw - 112, y + 10, 9)
            wdt = tw * n + gap * (n - 1)
            yy = ls.wrap(c, pic, x, y + 16 + th + 14, 8.6, wdt)
            if lines:
                ls.wrap(c, lines, x, yy + 3, 8.6, wdt, col=(0.10, 0.30, 0.55))
    surf.write_to_png(out)


def _panel(c, x, y, w, fn):
    s = w / 540.0
    c.save(); c.translate(x, y); c.rectangle(0, 0, w, 960 * s); c.clip(); c.scale(s, s)
    c.set_source_rgb(1, 1, 1); c.paint()
    hands_lr.reset_log()
    fn(kit.Ctx(c, 0))
    c.restore()
    c.set_source_rgb(0.6, 0.6, 0.6); c.set_line_width(1); c.rectangle(x + .5, y + .5, w - 1, 960 * s - 1); c.stroke()


if __name__ == "__main__":
    sheet(sys.argv[1])
