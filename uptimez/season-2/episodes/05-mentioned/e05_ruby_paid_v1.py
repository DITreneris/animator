"""E05 shot R, the paid mention (Tomas, 24 Dec, grill): the club's bundle drops into Ruby's open hand, the arm dips under it, the fingers shut, then "We mentioned Don." ... "And now, the weather."
Pictures in src_img/ruby_paid: empty.png (library R04 on the studio plate), plate.png, bundle.png (props/bag_sheet_v3 with the full lion), grip_0..3 (his Gemini paints on our frame: squeezed, settled, rigid, crushed),
mouth_*/lid_* (the rig's own, redrawn at this framing), band and captions. Built by e05_ruby_paid_layers_v1.py.   draw(u, code, cap): 1080x1920"""
import os, math, cv2, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src_img/ruby_paid/"); H, W = 1920, 1080; rd = lambda n, f=1: cv2.imread(D + n, f)
PIV = (579, 1320); INK = (22, 28, 40); C = {}
POLY = np.int32([(524, 1282), (609, 1228), (626, 1190), (640, 1150), (660, 690), (1080, 690), (1080, 1420), (519, 1420)]); SLV = np.int32([(495, 1070), (597, 1064), (618, 1222), (524, 1281), (495, 1296)])
FALL, HIT = .17, .34                                                        # the bundle leaves the band, touches the palm


def fill(p): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [p], 1); return m


def cut(g):
    """the arm, the hand and the money off the studio plate"""
    d = (np.abs(cv2.GaussianBlur(g, (3, 3), 0).astype(int) - cv2.GaussianBlur(C["plate"], (3, 3), 0)).max(2) > 30).astype(np.uint8); q = g.astype(int); d |= ((q[..., 2] > 236) & (q[..., 2] - q[..., 0] > 78) & (q[..., 1] > 140) & (q[..., 1] < 212)).astype(np.uint8)
    d = cv2.morphologyEx(d & fill(POLY), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(d); m = cv2.morphologyEx((lb == 1 + np.argmax(st[1:, 4])).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(m, cs, -1, 1, -1); return m


def setup():
    if C: return
    C["plate"] = rd("plate.png"); C["empty"] = rd("empty.png"); C["bundle"] = rd("bundle.png", -1); P = {"e": C["empty"], **{i: rd("grip_%d.jpg" % i) for i in range(4)}}; C["arm"] = {k: (g, cut(g)) for k, g in P.items()}
    k = cv2.GaussianBlur((cv2.dilate(C["arm"]["e"][1], np.ones((9, 9), np.uint8)) & fill(POLY)).astype(np.float32), (0, 0), 1)[..., None]; C["body"] = (C["empty"] * (1 - k) + C["plate"] * k).astype(np.uint8); C["slv"] = cv2.GaussianBlur(fill(SLV).astype(np.float32), (0, 0), .8)[..., None]
    C["lay"] = {n: rd(n + ".png", -1) for n in ["mouth_" + v for v in "MAEOUFCL"] + ["lid_half", "lid_shut", "band", "cap_mentioned", "cap_weather"]}


def lay(im, n): q = C["lay"][n]; a = q[..., 3:] / 255.; return (im * (1 - a) + q[..., :3] * a).astype(np.uint8)


def arm(im, who, deg):
    g, m = C["arm"][who]; R = cv2.getRotationMatrix2D(PIV, -deg, 1); a = cv2.warpAffine(cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8), R, (W, H))[..., None]; im = im * (1 - a) + cv2.warpAffine(g, R, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) * a
    im = (im * (1 - C["slv"]) + C["empty"] * C["slv"]).astype(np.uint8)
    for p, q in (((523, 1281), (610, 1226)), ((610, 1226), (606, 1196))): cv2.line(im, p, q, INK, 9, cv2.LINE_AA)          # the sleeve's hem, whole again over the turned arm
    return im


def money(im, dy, rot, sy=1.0, dx=0):
    c = (850, 940); R = np.vstack([cv2.getRotationMatrix2D(c, -rot, 1), [0, 0, 1]]) @ np.float32([[1, 0, 0], [0, sy, c[1] * (1 - sy)], [0, 0, 1]]); R[0, 2] += dx; R[1, 2] += dy; b = cv2.warpAffine(C["bundle"], R[:2].astype(np.float32), (W, H)); a = b[..., 3:] / 255.; return (im * (1 - a) + b[..., :3] * a).astype(np.uint8)


def draw(u, code="", cap=None, blink=(1.62,)):
    setup(); b = C["body"].copy(); v = u - HIT
    if u < FALL: b = arm(b, "e", 0)
    elif v < -.01: q = (u - FALL) / (HIT - FALL); b = arm(money(b, -760 + 700 * q * (.5 + .5 * q), -14 + 12 * q, 1.06), "e", -2)          # it falls, faster and faster; the hand goes up to meet it
    elif v < .06: b = arm(money(b, 22, 5, .95, 6), "e", 5)                  # touch
    elif v < .13: b = arm(b, 2, 13)                                        # the weight takes the arm down
    elif v < .20: b = arm(b, 3, 10)                                        # the fist shuts, the paper gives
    elif v < .27: b = arm(b, 3, 3)
    else: s = v - .27; b = arm(b, 0 if s < .14 else 1, 1.5 - 4.5 * math.exp(-s * 9) * math.cos(s * 17))          # up a little too far, and rest
    dip = 7 * math.exp(-max(0, v) * 9) * math.cos(v * 20) if 0 <= v < .5 else 0          # the body takes it too
    if code: b = lay(b, "mouth_" + code)
    for t in blink:
        if t <= u < t + .20: b = lay(b, "lid_shut" if t + .06 <= u < t + .13 else "lid_half")
    if dip: b = cv2.warpAffine(b, np.float32([[1, 0, 0], [0, 1, dip]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    return lay(b, cap or "band")
