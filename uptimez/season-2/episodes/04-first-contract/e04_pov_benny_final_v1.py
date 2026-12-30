"""E04 last shot (Tomas 23 Dec, "A": only Zoe passes): Benny's POV take (order 38) with the pasted Zoe taken out of
the hall, the phone re-registered and redrawn in code at the same place as in Zoe's POV (frame 0), and Zoe walking
left to right through the hall (her cup walk), behind his hand and phone.
    python3 e04_pov_benny_final_v1.py <out dir>"""
import os, sys, cv2, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e04_pov_benny_v1 as B
import e04_phone_cu_v1 as PC

W, H = 1080, 1920
S2 = os.path.normpath(os.path.join(HERE, "..", ".."))
TAKE = os.path.join(HERE, "set", "set_gemini", "pov", "38_take1.jpg")
ZOE_BOX = (596, 836, 806, 1182)          # the pasted Zoe in the take (at 1080), taken out
FEET_Y, ZOE_H = 1181, 335                # her feet line and height in the hall, as Gemini placed her


EMPTY = os.path.join(HERE, "set", "set_gemini", "pov", "38b_empty_hall.jpg")     # order 38b: the hall emptied by Gemini


def plate():
    """The empty-hall take, registered on the work frame by the phone (ECC, affine) so the code phone fits the hand."""
    t = cv2.resize(cv2.imread(EMPTY), (W, H), interpolation=cv2.INTER_AREA)
    work = B.frame()
    a = cv2.GaussianBlur(cv2.cvtColor(work, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3)
    b = cv2.GaussianBlur(cv2.cvtColor(t, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 3)
    tl, tr, bl = B.CORNERS
    m = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(m, np.int32([tl, tr, tr + bl - tl, bl]), 255)
    m = cv2.dilate(m, np.ones((41, 41), np.uint8))
    M = np.eye(2, 3, dtype=np.float32)
    _, M = cv2.findTransformECC(a, b, M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6), m, 5)
    return cv2.warpAffine(t, M, (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)


def foreground(base):
    """What stands in front of the hall: the kiosk posts, the counter, the phone, his hand and sleeve."""
    hsv = cv2.cvtColor(base, cv2.COLOR_BGR2HSV)
    f = np.zeros((H, W), np.uint8)
    f[:, :72] = 1; f[:, 1008:] = 1; f[1470:] = 1; f[:175] = 1                       # posts, counter, awning
    tl, tr, bl = B.CORNERS
    cv2.fillConvexPoly(f, np.int32([tl - (12, 14), tr + (14, -14), tr + bl - tl + (14, 14), bl + (-14, 14)]), 1)
    skin = (hsv[..., 0] < 25) & (hsv[..., 1] > 50) & (hsv[..., 2] > 110)
    skin[:, 560:] = False; skin[:900] = False
    f[skin] = 1
    return cv2.morphologyEx(f, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))


def phone(base):
    """The code phone (bezel + screen) on Zoe's frame-0 corners, the same as every phone screen of the film."""
    PC.TARGET = np.float32(B.CORNERS)
    return PC.screen(base)


def frame(x, k, base=None, fg=None):
    base = plate() if base is None else base
    fg = foreground(base) if fg is None else fg
    z = np.array(Image.open(os.path.join(S2, "characters/npc_walkers/waitress", f"cup_walk_R_{k:02d}.png")).convert("RGBA"))
    s = ZOE_H / 566.0
    z = cv2.resize(z, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    zh, zw = z.shape[:2]; x0, y0 = int(x - zw / 2), FEET_Y - zh
    out = base.copy()
    xs, xe = max(0, x0), min(W, x0 + zw)
    if xe > xs:
        zz = z[:, xs - x0:xe - x0]
        a = zz[..., 3:4] / 255.
        roi = out[y0:y0 + zh, xs:xe]
        out[y0:y0 + zh, xs:xe] = (zz[..., 2::-1] * a + roi * (1 - a)).astype(np.uint8)
    out[fg > 0] = base[fg > 0]
    return phone(out)


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    base = plate(); fg = foreground(base)
    cv2.imwrite(os.path.join(od, "38_plate_nozoe.png"), base)
    xs = [40, 330, 620, 910, 1150]
    fr = [frame(x, i % 4 + 1, base, fg) for i, x in enumerate(xs)]
    cv2.imwrite(os.path.join(od, "38_benny_pov_final.png"), fr[2])
    strip = np.hstack([cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA) for f in fr])
    cv2.imwrite(os.path.join(od, "38_walk_strip.jpg"), strip)
