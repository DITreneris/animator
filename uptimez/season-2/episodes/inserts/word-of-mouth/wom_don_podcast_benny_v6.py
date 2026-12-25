"""Be My Guest: the opening with Benny (Tomas, 23 Dec 19:36: Benny has already bought from Don, now Vale wants to sell to him too).
    RW=/tmp/rw E02_CUT=... python3 wom_don_podcast_benny_v6.py -> /tmp/Don_podcast_Benny_v6.png"""
import cv2, numpy as np, wom_don_podcast_audit_v5 as A
from PIL import Image, ImageDraw
B3, B1, C0, V, INK, txt, paint = A.B3, A.B1, A.C0, A.V, A.INK, A.txt, A.paint
S2 = "/home/claude/animator/uptimez/season-2/"; SET = S2 + "episodes/04-first-contract/set/set_gemini/"; Q = 1449 / 1080
CAM, BK, BX = (85, 330, 830), 1.42, 650                       # camera on E04's plate; Benny stands closer to us: his scale, his centre x (1080 px)
HY, FY = 730 - 1112, 1112                                      # the head cell's top over the counter's edge, the edge


STK = [0.]                                                      # the sticker's wobble
def put(p, r, x, y):
    """an RGBA layer on a picture of any size (V.blit stops at 1080 px)."""
    h, w = r.shape[:2]; a = r[..., 3:] / 255.; p[y:y + h, x:x + w] = (p[y:y + h, x:x + w] * (1 - a) + r[..., :3] * a).astype(np.uint8)


def benny(face):
    """E04's own Benny behind his counter (the picked still, without Don's phone), his face from the library, the FIND sticker on his sign."""
    p = cv2.resize(cv2.imread(SET + "bagel_kiosk_gemini_picked.jpg"), (1449, 2576), interpolation=cv2.INTER_CUBIC); b = cv2.imread(SET + "ic/30a4_ic_don_upright.jpg")
    x0, x1, y0, y1 = [int(v * Q) for v in (537, 826, 941, FY)]; r = b[y0:y1, x0:x1]; hs = cv2.cvtColor(r, cv2.COLOR_BGR2HSV); wall = ((hs[..., 1] > 95) & (hs[..., 0] > 14) & (hs[..., 0] < 30) & (hs[..., 2] > 190)).astype(np.uint8)
    n, lb = cv2.connectedComponents(wall); bad = np.isin(lb, [i for i in set(np.r_[lb[:, 0], lb[:, -1], lb[0]]) if i]).astype(np.uint8); m = 1 - cv2.dilate(bad, np.ones((3, 3), np.uint8)); n, lb, stt, _ = cv2.connectedComponentsWithStats(m); m = (lb == 1 + stt[1:, 4].argmax()).astype(np.uint8)
    L = np.dstack([r, cv2.GaussianBlur(m * 255, (0, 0), .8)]); L = cv2.resize(L, None, fx=BK, fy=BK, interpolation=cv2.INTER_CUBIC); put(p, L, int(BX * Q - (681 - 537) * Q * BK), int(FY * Q) - L.shape[0])
    h = cv2.imread(S2 + "characters/new_faces_library/benny/%02d.png" % face, -1); k = .725 * Q * BK; put(p, cv2.resize(h, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC), int(BX * Q - 160 * k), int((FY + HY * BK) * Q))
    o = C0.crop(p, *[int(v * Q) for v in CAM])

    def st(c):
        c.save(); c.translate(505, 236); c.rotate(-.13 + STK[0]); V.rr(c, -122, -52, 244, 104, 52); V.fs(c, (.16, .62, .60), 8); txt(c, "FIND", 0, 24, 68, (1, 1, 1)); c.restore()
    return paint(o, st)


def bsay(n, im, text):
    z = 1080 / CAM[2] / 2; at = lambda x, y: ((x - CAM[0]) * z, (y - CAM[1]) * z); return C0.bubble("b6" + n, im, text, at(BX, FY + (HY + 130) * BK) + (100 * BK * z,), at(BX, FY + (HY + 180) * BK), at(BX, FY + (HY + 214) * BK))


hook = A.finger_bagel(B3.kiosk("vale_turned", "point"), A.X, A.Y)
ask = B3.ksay("61", A.finger_bagel(B3.kiosk("vale_open", "point"), A.X, A.Y), "You need an ad.", "vale")
ben = bsay("2", benny(11), "He already found me.")
inv = B3.ksay("63", A.finger_bagel(B3.kiosk("vale_turned", "point"), A.X, A.Y), "Be my guest.", "vale")
S = [(hook, "1. 0:00–0:01", "Donas pakelia pirštą. Vale'as užmauna beigelį."), (ask, "2. Vale'as Benny'iui", "Kamera žiūri Benny'io akimis."), (ben, "3. Benny jau pirko iš Dono", "Lipdukas FIND ant jo iškabos (E04)."), (inv, "4. Vale'as pasisuka į Doną", "Konkurentą kviečia į podcast'ą.")]
if __name__ == "__main__":
    G = Image.new("RGB", (4 * 586 + 26, 996 + 140 + 26), "white"); d = ImageDraw.Draw(G)
    for i, (im, a, b) in enumerate(S):
        x = 26 + i * 586; G.paste(Image.fromarray(cv2.resize(im, (560, 996), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, 26)); d.text((x, 1036), a, font=A.f(26), fill=(20, 20, 20)); d.text((x, 1076), b, font=A.f(21, False), fill=(90, 90, 90))
    G.save("/tmp/Don_podcast_Benny_v6.png"); cv2.imwrite("/tmp/rw/ben.png", ben)
