"""E04 loop join (Tomas 23 Dec, after the A/B cold test): the film opens on DON's phone in close-up and ends on BENNY's
phone in close-up, the same screen at the same place, size and angle; only the hand changes. Work frames for Gemini
(order 36): each source plate is warped so its phone screen lands on one target rectangle, then the code screen
(find_screen) is drawn there, identical in both. After Gemini, the same warp re-registers the takes.
    python3 e04_phone_cu_v1.py <out dir>"""
import os, sys, math, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e04_frames_v1 as F
from e04_frames_v1 import surf, over, find_screen, U, local

W, H = 1080, 1920
import cairo
SOURCES = {   # the screens' inner corners TL, TR, BL on the plates, read on gridded crops (23 Dec)
    "don":   ("set/set_gemini/ic/30a4_ic_don_tilt.jpg",            [(472, 1060), (652, 1037), (517, 1432)]),
    "benny": ("set/set_gemini/benny_self/35_benny_self_fixed.png", [(560, 863), (787, 837), (623, 1337)]),
}
S, CEN = 2.43, (520.0, 860.0)      # Don's screen scaled into the close-up, its centre placed here: the shared target
_d = np.float32(SOURCES["don"][1]); _c = (_d[1] + _d[2]) / 2            # centre of Don's screen (TR-BL diagonal)
TARGET = np.float32([CEN + (p - _c) * S for p in _d])                  # TL, TR, BL in the close-up


def warp(name):
    path, pts = SOURCES[name]
    src = cv2.imread(os.path.join(HERE, path))
    M = cv2.getAffineTransform(np.float32(pts), TARGET)
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


BEZEL = 26          # the phone body round the screen, drawn in code too, so both hands hold the same phone


def screen(base):
    """The code phone on the target parallelogram: body (bezel) and screen mapped onto TL, TR, BL. Fingers that the
    take paints over the bezel are kept (skin pixels inside the bezel ring are restored from the take)."""
    tl, tr, bl = TARGET
    w = float(np.hypot(*(tr - tl))); h = float(np.hypot(*(bl - tl)))
    s, c = surf(W, H)
    c.save()
    c.transform(cairo.Matrix((tr[0] - tl[0]) / w, (tr[1] - tl[1]) / w, (bl[0] - tl[0]) / h, (bl[1] - tl[1]) / h, tl[0], tl[1]))
    U.rr(c, -BEZEL, -BEZEL, w + 2 * BEZEL, h + 2 * BEZEL, 22 + BEZEL); c.set_source_rgb(.10, .11, .14); c.fill_preserve()
    c.set_source_rgb(41 / 255, 28 / 255, 23 / 255); c.set_line_width(5); c.stroke()
    U.rr(c, 0, 0, w, h, 22); c.set_source_rgb(1, 1, 1); c.fill()
    U.full(c, 3, 3, w - 6, h - 6, find_screen)
    c.restore()
    out = over(base, s)
    ring = np.zeros(base.shape[:2], np.uint8)
    big = [tl + (tl - tr) / w * (BEZEL + 4) + (tl - bl) / h * (BEZEL + 4), tr + (tr - tl) / w * (BEZEL + 4) + (tl - bl) / h * (BEZEL + 4),
           tr + bl - tl + (tr - tl) / w * (BEZEL + 4) + (bl - tl) / h * (BEZEL + 4), bl + (tl - tr) / w * (BEZEL + 4) + (bl - tl) / h * (BEZEL + 4)]
    cv2.fillConvexPoly(ring, np.int32(big), 1)
    cv2.fillConvexPoly(ring, np.int32([tl, tr, tr + bl - tl, bl]), 0)
    hsv = cv2.cvtColor(base, cv2.COLOR_BGR2HSV)
    skin = ((hsv[..., 0] < 25) & (hsv[..., 1] > 60) & (hsv[..., 2] > 120)).astype(np.uint8)
    skin = cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    keep = cv2.dilate(skin & ring, np.ones((7, 7), np.uint8)) & ring
    out[keep > 0] = base[keep > 0]
    return out


def frame(name):
    return screen(warp(name))


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    ims = {n: frame(n) for n in SOURCES}
    for n, im in ims.items():
        cv2.imwrite(os.path.join(od, f"36_{n}_phone_cu_work.png"), im)
    pair = [cv2.resize(ims[n], (540, 960), interpolation=cv2.INTER_AREA) for n in ("benny", "don")]
    cv2.imwrite(os.path.join(od, "36_join_check.jpg"), np.hstack([pair[0], F.mock(pair[0].copy()), pair[1]]))


TAKES = {"don": "set/set_gemini/phone_cu/36a_take2.jpg",      # picked: ECC offset vs the work frame under 0.2 px
         "benny": "set/set_gemini/phone_cu/36b_take1.jpg"}     # the phone came back 1.7 % narrower, 5 px off: re-registered


def register(name, t):
    """ECC (affine) of the take onto its work frame, weighted to the phone, so the bezel sits under the code screen."""
    work = frame(name)
    a = cv2.GaussianBlur(cv2.cvtColor(work, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3)
    b = cv2.GaussianBlur(cv2.cvtColor(t, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3)
    tl, tr, bl = TARGET
    m = np.zeros(a.shape, np.uint8)
    cv2.fillConvexPoly(m, np.int32([tl, tr, tr + bl - tl, bl]), 255)
    m = cv2.dilate(m, np.ones((41, 41), np.uint8))
    M = np.eye(2, 3, dtype=np.float32)
    _, M = cv2.findTransformECC(a, b, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), m, 5)
    return cv2.warpAffine(t, M, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


def final(name):
    """The picked Gemini take at 1080, the code screen laid back on the target (Gemini redraws the screen's art)."""
    t = cv2.resize(cv2.imread(os.path.join(HERE, TAKES[name])), (W, H), interpolation=cv2.INTER_AREA)
    return screen(register(name, t))
