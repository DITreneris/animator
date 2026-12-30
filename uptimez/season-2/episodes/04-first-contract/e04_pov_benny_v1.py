"""E04 last frame (Tomas 23 Dec: "good"): BENNY'S POV from behind his counter, the mirror of Zoe's POV in frame 0.
His own hand holds his phone at the same place on screen as hers (e04_pov_screens_v1.CORNERS scaled to 1080):
FIND, the bagel icon, 0 RESULTS. Beyond the counter the hall; Zoe walks away with her cup. Work frame for Gemini
(order 38): the hall, the counter top and his hand are stand-ins to be repainted; the screen is code.
    python3 e04_pov_benny_v1.py <out dir>"""
import os, sys, cv2, numpy as np, cairo
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import e04_frames_v1 as F
import e04_pov_screens_v1 as P
from e04_frames_v1 import surf, over, find_screen, U, path, line

W, H = 1080, 1920
S2 = os.path.normpath(os.path.join(HERE, "..", ".."))
CORNERS = P.CORNERS * (W / 1449.0)          # the same phone place as Zoe's POV, at 1080
SKIN, CREAM, RED = "e9b08c", "f2dcb4", "a8323a"


def frame():
    q = cv2.imread(os.path.join(HERE, "set/set_gemini/queue/queue_plate_picked.jpg"))
    hall = q[:, : int(q.shape[1] * 0.62)]                        # the hall without the kiosk
    base = cv2.resize(hall, (W, H), interpolation=cv2.INTER_CUBIC)
    # Zoe walking away down the hall, small, cup in hand (her cup walk, frame 2)
    z = np.array(Image.open(os.path.join(S2, "characters/npc_walkers/waitress/cup_walk_R_02.png")).convert("RGBA"))
    z = cv2.resize(z, None, fx=0.62, fy=0.62, interpolation=cv2.INTER_AREA)
    zh, zw = z.shape[:2]; x0, y0 = 600, 1180 - zh
    a = z[..., 3:4] / 255.; roi = base[y0:y0 + zh, x0:x0 + zw]
    base[y0:y0 + zh, x0:x0 + zw] = (z[..., 2::-1] * a + roi * (1 - a)).astype(np.uint8)
    s, c = surf()
    # inside of the kiosk: the awning's scallops along the top, the two red posts at the sides, the counter top below
    for i in range(7):
        c.arc(i * 170 + 85, 90, 85, 0, 3.1416); c.set_source_rgb(*[v / 255 for v in bytes.fromhex(RED if i % 2 else CREAM)]); c.fill()
    c.set_source_rgb(*[v / 255 for v in bytes.fromhex(RED)]); c.rectangle(0, 0, W, 90); c.fill()
    for x in (0, W - 70):
        c.rectangle(x, 0, 70, H); c.fill()
    path(c, [(0, 1480), (W, 1480), (W, H), (0, H)], CREAM, F.INK, 6)
    line(c, [(0, 1560), (W, 1560)], "d9c09a", 4)
    # his forearm from the bottom edge (the chef's short sleeve, a hairy forearm) up into the hand under the phone
    path(c, [(230, 1920), (250, 1600), (300, 1390), (470, 1370), (520, 1600), (560, 1920)], SKIN, F.INK, 5)
    tl, tr, bl = CORNERS
    w = float(np.hypot(*(tr - tl))); h = float(np.hypot(*(bl - tl)))
    c.save()
    c.transform(cairo.Matrix((tr[0] - tl[0]) / w, (tr[1] - tl[1]) / w, (bl[0] - tl[0]) / h, (bl[1] - tl[1]) / h, tl[0], tl[1]))
    U.rr(c, -16, -16, w + 32, h + 32, 30); c.set_source_rgb(.10, .11, .14); c.fill()
    U.rr(c, 0, 0, w, h, 16); c.clip(); U.full(c, 0, 0, w, h, find_screen)
    c.restore()
    return over(base, s)


if __name__ == "__main__":
    od = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e04f"
    im = frame()
    cv2.imwrite(os.path.join(od, "38_benny_pov_work.png"), im)
    zoe = cv2.resize(cv2.imread(os.path.join(HERE, "set/set_gemini/pov/pov_1_2_result.png")), (540, 960), interpolation=cv2.INTER_AREA)
    t5 = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(od, "38_check.jpg"), np.hstack([t5, F.mock(t5.copy()), zoe]))
