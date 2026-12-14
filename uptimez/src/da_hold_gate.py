"""The hold gate (14 Dec, The Double Agent 15b): a sheet in a canon pinch runs on from the pads along the forearm.

Tomas, 6.1: "Pam's hand crosses the sheet, why?" hands_lr sees thumbs and hand counts, not where the held thing lies.
Measured on eight stills: the page's middle up to ~20 degrees off the forearm's line read as held (6.2, 6.4); from 90
degrees the hand lies along or on the page ("crosses it"); 180 is the page lying back over the whole hand.

install() once, AFTER the build's own setup (da_split._setup replaces hand_lib_v4.draw_lr: installed before it, this
gate saw no hand and passed everything); reset() before a frame; check() after it: a list of faults (empty = pass).
  ALONG  the page's middle more than MAX_ANG degrees off the forearm's direction, seen from the pads
  ON     more than MAX_ON of the wrist and palm (the hand's first 60 %) inside the page's rectangle
selftest(): a planted page lying back over the hand must fail both."""
import math

MAX_ANG = 45.0
MAX_ON = 0.20
REC = {"pinch": [], "page": []}
HOLD = []          # (da_minutes) the hands that hold a sheet, as declared by the drawer: checked instead of every pinch near a page
_ON = [False]


def install():
    if _ON[0]:
        return
    import hand_lib_v4 as hl
    import da_layouts as L
    k0, m0 = hl.draw_lr, L.dpr.minutes

    def dlr(k, pose, x, y, d, w, skin, arm, *a, **kw):
        if pose == "PINCH":
            REC["pinch"].append((x, y, d, w, arm))
        return k0(k, pose, x, y, d, w, skin, arm, *a, **kw)

    def mn(k, x, y, s=1.0, ang=0.0):
        REC["page"].append((x, y, s))
        return m0(k, x, y, s, ang)
    hl.draw_lr, L.dpr.minutes = dlr, mn
    _ON[0] = True


def reset():
    REC["pinch"].clear(); REC["page"].clear(); del HOLD[:]


def measure(pinch, page):
    x, y, d, w, arm = pinch
    cx, cy, s = page
    n = math.hypot(*d) or 1.0
    d = (d[0] / n, d[1] / n)
    P = (x + d[0] * 0.99 * w, y + d[1] * 0.99 * w)                      # the pads (hands_v9_pinch.RIM_X)
    v = (cx - P[0], cy - P[1]); dist = math.hypot(*v)
    if dist > 90 * s + 40:
        return None                                                    # a pinch on something else
    ang = math.degrees(math.acos(max(-1.0, min(1.0, (v[0] * d[0] + v[1] * d[1]) / (dist or 1.0)))))
    # the wrist and palm (the first 60 % of the hand): the pads and the index ARE on the page's front (cold test 14 Dec,
    # 2/2: pads only at the edge read "a fist butted against the edge, no fingers on it")
    on = sum(1 for q in range(7) if abs(x + d[0] * w * q / 10 - cx) <= 40 * s and abs(y + d[1] * w * q / 10 - cy) <= 60 * s) / 7.0
    return ang, on, arm


def check():
    out = []
    if HOLD:                                                           # declared holds: each against its own sheet
        seen = set()
        for x, y, d, w, arm, cx, cy, s in HOLD[::-1]:
            if arm in seen:
                continue
            seen.add(arm)
            m = measure((x, y, d, w, arm), (cx, cy, s))
            if m is None:
                out.append("AWAY arm %+d: the hand is not at its sheet" % arm); continue
            if m[0] > MAX_ANG:
                out.append("ALONG arm %+d: the page %d deg off the forearm (max %d)" % (arm, round(m[0]), MAX_ANG))
            if m[1] > MAX_ON:
                out.append("ON arm %+d: %d %% of the hand on the page (max %d)" % (arm, round(m[1] * 100), MAX_ON * 100))
        return out
    if not REC["page"]:
        return out
    page = REC["page"][-1]
    seen = set()
    for p in REC["pinch"][::-1]:
        if p[4] in seen:
            continue
        m = measure(p, page)
        if m is None:
            continue
        seen.add(p[4])
        ang, on, arm = m
        if ang > MAX_ANG:
            out.append("ALONG arm %+d: the page %d deg off the forearm (max %d)" % (arm, round(ang), MAX_ANG))
        if on > MAX_ON:
            out.append("ON arm %+d: %d %% of the hand on the page (max %d)" % (arm, round(on * 100), MAX_ON * 100))
    return out


def selftest():
    good = measure((100, 100, (-1, 0), 12, -1), (100 - 12 - 17, 100, 0.44))      # the page on from the pads
    bad = measure((100, 100, (-1, 0), 12, -1), (100 + 6, 100, 0.44))             # planted: the page back over the hand
    assert good[0] < MAX_ANG and good[1] <= MAX_ON, good
    assert bad[0] > MAX_ANG and bad[1] > MAX_ON, bad
    print("hold gate selftest: pass (good %d deg %d %%, plant %d deg %d %%)" % (good[0], good[1] * 100, bad[0], bad[1] * 100))


if __name__ == "__main__":
    selftest()
