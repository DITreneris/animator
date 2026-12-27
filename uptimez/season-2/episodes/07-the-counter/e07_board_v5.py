"""E07, the new order (Tomas, 27 Dec 17:28): five beats, eight pictures, from what is already made. Don asks first, Father sees it through the glass, then "Who are all these people?" / "Pam." / "Move over."
  python3 e07_board_v5.py <out dir>      reads the film's own pictures: E07_ST stills of build.sh and gemini/clips/*.mp4"""
import sys, os; OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e07/b5"; sys.argv = ["x", "/tmp/e07/mid"]
import e07_mid as M, cv2, numpy as np, cairo, bp_set as bs
EN, S, SP, GA, HN, P = M.EN, M.S, M.SP, M.GA, M.HN, M.P; TV = M.TV; W, H = 1080, 1920; CL = os.path.join(P.HERE, "gemini/clips"); E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
END = os.environ.get("E07_END", "/tmp/e07/s8b")                          # E07_START=1025 e07_shot8_clip.py <clip> <out> <this folder>
WIDE = (727, 288, 1.94)                                                    # beat 4: the robot, Pam, her screen and Father in one picture


def clip(name, n): c = cv2.VideoCapture("%s/%s.mp4" % (CL, name)); c.set(cv2.CAP_PROP_POS_FRAMES, n - 1); return c.read()[1]
def over(im, line, tip, dx=0): return S.bubble(im, line, tip, "above", dx)


def beat1():
    """the cannon has fired; Ruby says how many PEOPLE: later the answer is one name"""
    import importlib; sys.argv = ["x", CL + "/cannon.mp4", "/dev/null"]; A = importlib.import_module("e07_shot1_clip"); out = []
    first = cv2.resize(clip("cannon", 1), (W, H), interpolation=cv2.INTER_LANCZOS4)
    for n, i, strap in ((40, 24, "1,000 PEOPLE!"), ):
        f = cv2.resize(clip("cannon", n), (W, H), interpolation=cv2.INTER_LANCZOS4); b = A.back(strap, i); o = f.copy(); d = (cv2.absdiff(cv2.GaussianBlur(f, (5, 5), 0), cv2.GaussianBlur(first, (5, 5), 0)).max(2) > 34).astype(np.uint8); a = cv2.GaussianBlur(cv2.dilate(d, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0)[A.TVB][..., None]; o[A.TVB] = (f[A.TVB] * a + b[A.TVB] * (1 - a)).astype(np.uint8)
        q = np.array([[890, 1300], [1080, 1300], [1080, 1505], [818, 1505], [818, 1428], [843, 1414]], np.int32); fm = np.zeros((H, W), np.uint8); cv2.fillPoly(fm, [q], 255); fm = cv2.GaussianBlur(fm, (5, 5), 0).astype(np.float32)[..., None] / 255; y = np.s_[1280:1510, 820:1080]; o[y] = (b[y] * fm[y] + o[y] * (1 - fm[y])).astype(np.uint8); out.append(o)
    return out[0]


def beat2(n="1,001", tap=0.0, word=None):
    """Pam alone, the office behind her empty. The camera and the desk of the hands clip, to the pixel: when Don is there, nothing else has moved (Tomas, 27 Dec 18:35)"""
    import e07_shot6_clip as Z; HN.left_points(); keep = bs.BLINDS[0], bs.INSIDE[0]; wall = lambda k: (k.c.set_source_rgb(.50, .54, .57), k.c.rectangle(*bs.OFFICE_GLASS), k.c.fill())
    try: bs.BLINDS[0], bs.INSIDE[0] = "raised", wall; im = SP.render(Z.CAM, TV, [lambda k: S.laptop(k.c, *HN.LAP, "", ""), lambda k: HN.mug(k, 719, S.DESK + 8), lambda k: GA.lay(k, "pam", "type/press", HN.PAM, HN.F, .62, turn=(0, tap))], behind=[lambda k: GA.armless_only(k, "pam", HN.PAM, HN.F, .62, "stare", (.7, .5))])
    finally: bs.BLINDS[0], bs.INSIDE[0] = keep
    return M.count(Z.no_pull(im), n, Z.CAM, HN.LAP)


def beat3(n=100, state="TO", line="A thousand people love me!", num="1,021"):
    """the hands clip; the blinds behind them are up, and Father looks at the two of them. What the clip has over the glass stays in front of him"""
    import importlib; sys.argv = ["x", CL + "/hands.mp4", "/dev/null"]; Z = importlib.import_module("e07_shot6_clip"); f = cv2.resize(clip("hands", n), (W, H), interpolation=cv2.INTER_LANCZOS4); im = Z.room(); K, YO = Z.K, Z.YO; im[YO:YO + round(H * K), :round(W * K)] = cv2.resize(f, (round(W * K), round(H * K)), interpolation=cv2.INTER_AREA)
    keep = bs.BLINDS[0], bs.INSIDE[0]; wall = lambda k: (k.c.set_source_rgb(.50, .54, .57), k.c.rectangle(*bs.OFFICE_GLASS), k.c.fill()); shut = SP.render(Z.CAM, TV, [])
    try: bs.BLINDS[0], bs.INSIDE[0] = "raised", wall; up0 = SP.render(Z.CAM, TV, []); up = SP.render(Z.CAM, TV, [], behind=[lambda k: M.in_window(k, state)])
    finally: bs.BLINDS[0], bs.INSIDE[0] = keep
    area = cv2.morphologyEx((cv2.absdiff(up, shut).max(2) > 3).astype(np.uint8), cv2.MORPH_CLOSE, E(15)); d = cv2.absdiff(cv2.GaussianBlur(im, (3, 3), 0), cv2.GaussianBlur(shut, (3, 3), 0)).max(2) > 26
    g = cv2.morphologyEx(d.astype(np.uint8), cv2.MORPH_OPEN, E(7)); g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, E(9)); k, L, st, _ = cv2.connectedComponentsWithStats(g); g = np.isin(L, [i for i in range(1, k) if st[i, 4] > 9000]).astype(np.uint8); c, _ = cv2.findContours(g, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(g, c, -1, 1, -1)
    a = cv2.GaussianBlur((area * (1 - g)).astype(np.float32), (3, 3), 0)[..., None]; im = (im * (1 - a) + up * a).astype(np.uint8); im = Z.count(im, num)
    f = cairo.ImageSurface.create_for_data(np.ascontiguousarray(np.dstack([im, np.full((H, W), 255, np.uint8)])), cairo.FORMAT_RGB24, W, H); c = cairo.Context(f); c.scale(2, 2); c.translate(270, 480); c.scale(Z.CAM[2], Z.CAM[2]); c.translate(-Z.CAM[0], -Z.CAM[1]); M.shoes(c, HN.DON["x"]); f.flush(); im = np.ndarray((H, W, 4), np.uint8, f.get_data())[..., :3].copy(); return Z.bubble(im, line) if line else im


def beat4(say=None, point=None, n="1,023", look=(-.9, .5), plook=(.7, .6), rlook=(1, .1), tap=0.0):
    """the four of them in one picture. say: "dad" or "robot"; point: the robot's arm at Pam (the sheet's pointing arm, turned to her)"""
    HN.left_points(); at = (617, EN.F - 5, .56); cam, EN.CAM = EN.CAM, WIDE
    def robot(k): GA.armless_only(k, "robot", *at, None, rlook); (None if point is not None else GA.lay(k, "robot", "none/rest", *at)); GA.lay(k, "robot", "rest/none", *at)
    def arm(k):
        if point is not None: c = k.c; c.save(); c.translate(2 * at[0], 0); c.scale(-1, 1); GA.lay(k, "robot", "point/none", *at, turn=(point, 0)); c.restore()
    def dad(k):
        with GA.armless():
            r, EN.DC.RING_ON[0] = EN.DC.RING_ON[0], False
            try: EN.HEAD["at"] = EN.DC.father(k, EN.DAD["x"], EN.DAD["feet"], EN.DAD["s"], look=look)["head"]
            finally: EN.DC.RING_ON[0] = r
        s = EN.DAD["s"]; hx, hy = EN.HEAD["at"]; EN.lay(k, (hx, hy), "hang"); EN.DC.ring(k, hx + 310 / EN.U * s, hy + 788 / EN.U * s, .5 * s); c = k.c; c.save(); c.translate(2 * hx, 0); c.scale(-1, 1); EN.lay(k, (hx, hy), "hang"); c.restore()
    try:
        im = SP.render(WIDE, TV, [lambda k: S.laptop(k.c, *EN.LAP, "", ""), lambda k: HN.mug(k, 722, S.DESK + 8), lambda k: GA.lay(k, "pam", "type/press", EN.PAM, M.F, .62, turn=(0, tap)), arm], behind=[robot, lambda k: M.pam(k, look=plook), dad]); im = M.count(im, n, WIDE, EN.LAP)
        if say == "dad": hx, hy = S.to540(EN.HEAD["at"], WIDE); return over(im, "Who are all these people?", (hx - 8, hy - 50 * EN.DAD["s"] * WIDE[2] - 2), -62)
        if say == "robot": return M.mono(im, "Pam.", S.to540((at[0], at[1] - 292 * at[2]), WIDE))
        return im
    finally: EN.CAM = cam


def beat4c(line="Move over."):
    """the end clip's first picture: his finger beside hers"""
    im = cv2.imread(END + "/001.png"); return im if not line else M.side(im, line, (375, 386), 359, 338)          # his cheek in the clip


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n, f in (("4c", beat4c), ("1", beat1), ("2", beat2), ("3", beat3), ("4a", lambda: beat4("dad", look=(-.9, .9))), ("4b", lambda: beat4("robot", .62, "1,024", look=(-1.2, .1))), ): cv2.imwrite("%s/%s.png" % (OUT, n), f())
