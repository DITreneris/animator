"""Word of Mouth "Be My Guest" (Tomas, 23 Dec 18:20: how Mr. Vale met Don, asked him to his podcast, and what happened there). The board, from finished assets only: the lift's car (bld_rooms), Vale's boxes (his living room 1), the podcast plate, Vale's cells (order 31), Don's studio pictures (order 29, don_seat_cut). No credits.
    python3 wom_don_podcast_board_v1.py -> board/don_podcast_v1/*.png, /tmp/Don_podcast_lenta_v1.png     Bubbles: row `below`."""
import os, sys, cairo, cv2, numpy as np
sys.argv = sys.argv[:1]; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import wom_00_cut_v5 as C0, don_seat_cut as DS, bld_rooms as BR, kit
P, V, R, PH = C0.P, C0.V, C0.R, C0.PH; C = P.C; INK = (.12, .07, .06); W, HH = 1080, 1920; _who = P.who; T = 847
# Don's marks in his own cut (px): head centre x, y, half height, mouth x, y, fingertip
MARK = {"point": (505, 425, 236, 470, 566, (137, 462)), "calm": (532, 344, 236, 505, 480, None), "worry": (602, 352, 234, 560, 490, None), "shock": (606, 354, 232, 565, 486, None)}
SC = {"point": .86, "calm": .87, "worry": .87, "shock": .87}


def seat(name):
    """Don on the same 1024 cell as the others: the table line at T, his head at x 560."""
    d = DS.don(name); k = SC[name]; r = cv2.resize(d, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w = r.shape[:2]; o = np.zeros((C, C, 4), np.uint8); x0 = int(560 - MARK[name][0] * k); y0 = T - h; sx = max(0, -x0); ex = min(w, C - x0); sy = max(0, -y0); o[y0 + sy:T, x0 + sx:x0 + ex] = r[sy:, sx:ex]; o[T:T + 8] = o[T - 1]; return o, np.zeros((C, C, 4), np.uint8), T


def cell(name, x, y):
    """a point of Don's cut -> the 1024 cell."""
    k = SC[name]; return 560 + (x - MARK[name][0]) * k, T - (DS.don(name).shape[0] - y) * k


SMIRK = {"vale_smirk": ("vale", 3), "phone_smirk": ("vale_phone", 3)}


def who(n):
    if n.startswith("don_"):
        return seat(n[4:])
    if n == "vale_turned":                                          # he turns to the one who bids
        return C0.turned, C0.flat[1], C0.flat[2]
    if n in SMIRK:
        b, h, t = _who(SMIRK[n][0]); return PH.patch(b, C0.SMIRK[3], (440, 384, 592, 466)), h, t
    if n.startswith("press_"):
        b, h, t = _who("vale_press"); return PH.patch(b, _who("vale_" + n[6:])[0], PH.MOUTH), h, t
    if n.startswith("phone_"):
        b, h, t = _who("vale_phone"); return PH.patch(b, _who("vale_" + n[6:])[0], PH.MOUTH), h, t
    return _who(n)


P.who = who


def card(top, name, price=None, hot=False):
    """what his screen says: the guest becomes the sponsor, and the price climbs."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 608); c = cairo.Context(s); c.set_source_rgb(.98, .95, .87); c.paint()

    def t(x, y, z, col, m):
        c.select_font_face("Lilita One"); c.set_font_size(z); e = c.text_extents(m); c.move_to(x - e.width / 2 - e.x_bearing, y); c.set_source_rgb(*col); c.show_text(m)
    t(540, 118, 74, INK, top); t(540, 292 if price else 370, 168 if len(name) < 6 else 140, (.07, .42, .44), name)
    if price:
        V.rr(c, 200, 348, 680, 196, 26); V.fs(c, (.86, .11, .14) if hot else (.13, .10, .13), 10); t(540, 496, 150, (1, .93, .55), price)
    s.flush(); return np.ndarray((608, 1080, 4), np.uint8, s.get_data())[..., :3].copy()


XV, KV, XD, KD = 285, .84, 748, .84; EP, EL = R.EDGE["podcast"] + 1, R.EDGE["living"] + 1


DX = {"worry": 34}                                                 # his open palm stays off Vale's cheek


def pod(v, d, scr):
    """the podcast: Vale left, Don right, the screen over them."""
    ex = P.button(272, 1478) if "press" in v else None; return P.scene("podcast", [(v, XV, KV), ("don_" + d, XD + DX.get(d, 0), KD)], scr, props=[("mic", 1016, 1486, .56)], extra=ex)


def plate():
    """the lift's car, and across it the boxes and the plank that are his table upstairs: he is still moving in."""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, HH); c = cairo.Context(s); c.scale(2, 2); c.set_source_rgb(*BR.C["sky"]); c.paint(); BR.car(c, BR.Cam(.9, -.9, (0, 1)), back=True); BR.mood(c, *BR.CAR_M); kit.grain(kit.Ctx(c, 0), .06)
    c.identity_matrix(); x0, y0 = 392, 700; c.rectangle(x0, y0, 296, 66); c.set_source_rgb(.14, .15, .19); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(38)
    for i in range(6):
        x = x0 + 30 + i * 47
        if i == 1:
            c.rectangle(x - 17, y0 + 9, 36, 48); c.set_source_rgb(.98, .84, .50); c.fill()
        e = c.text_extents(str(i + 1)); c.move_to(x - e.width / 2 - e.x_bearing, y0 + 46); c.set_source_rgb(*((.12, .1, .1) if i == 1 else (.80, .80, .78))); c.show_text(str(i + 1))
    s.flush(); return np.ndarray((HH, W, 4), np.uint8, s.get_data())[..., :3].copy()


LIFT = plate(); L1 = R.load(("living", 1)); BOX = np.zeros((HH, W), np.uint8); cv2.fillPoly(BOX, [np.int32([(34, EL - 3), (974, EL - 3), (1066, 1524), (1066, 1558), (1047, 1560), (1047, 1802), (35, 1802), (35, 1560), (13, 1558), (13, 1524)])], 255)


def phones(img, tx, ty, k=1.5):
    """his headphones, hung on the raised finger."""
    b, s, c = V.surf(); c.translate(tx, ty); c.scale(k, k); V.headphones(c, 0, 62); s.flush(); return V.over(img, b)


XVL, XDL = 286, 712; KL, KDL = .80, .765


def lift(v, d, hung=True):
    img = LIFT.copy(); hands = []
    for n, x, KL_ in ((v, XVL, KL), ("don_" + d, XDL, KDL)):
        b, h, t = who(n); r = cv2.resize(b, None, fx=KL_, fy=KL_, interpolation=cv2.INTER_AREA); V.blit(img, r[: int(t * KL_) + 6], int(x - C / 2 * KL_), EL - int(round(t * KL_)))
        if x == XVL:
            hands.append((h, x, t))
    m = cv2.GaussianBlur(BOX, (3, 3), 0)[..., None] / 255.; sh = np.zeros((HH, W), np.float32); sh[1790:1840, 30:1060] = .35; sh = cv2.GaussianBlur(sh, (0, 0), 14)[..., None]; img = (img * (1 - sh)).astype(np.uint8); img = (img * (1 - m) + L1 * m).astype(np.uint8)
    for h, x, t in hands:
        V.blit(img, cv2.resize(h, None, fx=KL, fy=KL, interpolation=cv2.INTER_AREA), int(x - C / 2 * KL), EL - int(round(t * KL)))
    if hung and d == "point":
        fx, fy = cell("point", *MARK["point"][5]); img = phones(img, int(XDL + (fx - C / 2) * KDL), int(EL - (T - fy) * KDL) - 4)
    return img


def say(n, img, text, who_, cam, room):
    """crop to cam (x, y, w) and put the line under the speaker's face."""
    X, K, E = {("lift", "vale"): (XVL, KL, EL), ("lift", "don"): (XDL, KDL, EL), ("pod", "vale"): (XV, KV, EP), ("pod", "don"): (XD + DX.get(who_, 0), KD, EP)}[(room, "vale" if who_ == "vale" else "don")]; z = W / cam[2]; out = C0.crop(img, *cam)
    if not text:
        return out
    if who_ == "vale":
        f, m, ch, r = (518, 289), (518, 424), (518, 455), 175
    else:
        q = MARK[who_]; f, m, ch, r = cell(who_, q[0], q[1]), cell(who_, q[3], q[4]), cell(who_, q[0] - 25, q[1] + q[2] + 2), q[2] * SC[who_]
    S = lambda p: (((X + (p[0] - C / 2) * K) - cam[0]) * z / 2, ((E - (T - p[1]) * K) - cam[1]) * z / 2); return C0.bubble("dp" + n, out, text, S(f) + (r * K * z / 2,), S(m), S(ch))


FULL = (0, 0, 1080); LW = (76, 212, 960); LV, LD = (0, 780, 640), (392, 780, 640); PW = (0, 150, 1000); PV, PD = (0, 780, 660), (420, 780, 640)
P1 = [("1", say("1", lift("vale", "point"), None, "point", FULL, "lift")),
      ("2", say("2", lift("vale_mid", "point"), "The bald one.", "vale", LW, "lift")),
      ("3", say("3", lift("vale", "calm"), "You know me!", "calm", LD, "lift")),
      ("4", say("4", lift("vale_open", "calm"), "Be my guest.", "vale", LV, "lift")),
      ("5", say("5", lift("vale", "point", False), "For free?", "point", LW, "lift")),
      ("6", say("6", lift("vale_mid", "point", False), "Guests never pay.", "vale", LV, "lift")),
      ("7", say("7", pod("vale_press", "point", card("Today's guest:", "DON", "$1,000")), "It finds everyone!", "point", FULL, "pod")),
      ("8", say("8", pod("vale_mid", "calm", card("Today's guest:", "DON", "$1,000")), "Can it find me?", "vale", PV, "pod")),
      ("9", say("9", pod("vale_press", "point", card("Today's guest:", "DON", "$2,000")), "You're right there!", "point", FULL, "pod")),
      ("10", say("10", pod("vale_turned", "worry", card("Today's sponsor:", "UPTIMEZ", "$7,000", True)), "No, no, no!", "worry", FULL, "pod")),
      ("11", say("11", pod("press_mid", "shock", card("Today's sponsor:", "UPTIMEZ", "$12,000", True)), "My boss pays!", "shock", PD, "pod")),
      ("12", say("12", pod("phone_mid", "point", card("Today's sponsor:", "UPTIMEZ", "$13,000", True)), "Found him.", "vale", FULL, "pod"))]
if __name__ == "__main__":
    O = os.path.join(H, "board", "don_podcast_v1"); os.makedirs(O, exist_ok=True); G = []
    for n, i in P1:
        cv2.imwrite(os.path.join(O, n + ".png"), i); t = cv2.copyMakeBorder(cv2.resize(i, (400, 711), interpolation=cv2.INTER_AREA), 54, 10, 8, 8, cv2.BORDER_CONSTANT, value=(255, 255, 255)); cv2.putText(t, n, (12, 42), 0, 1.2, (20, 20, 20), 3, cv2.LINE_AA); G.append(t)
    cv2.imwrite("/tmp/Don_podcast_lenta_v1.png", np.vstack([np.hstack(G[:6]), np.hstack(G[6:])]))
    for s, (_, box, tip) in C0.BUB.items():
        if s.startswith("dp"):
            print(s, [round(v) for v in box], "tip", [round(v) for v in tip], "" if box[0] >= 18 and box[2] <= 522 and box[3] <= 720 else "OFF THE SAFE AREA")
