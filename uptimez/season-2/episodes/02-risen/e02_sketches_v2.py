"""E02 Risen, script v4: every shot as one sketch (v2: Mom from Tomas's Gemini library, characters/mom_s2.py), on the season's own sets, cameras and rigs (stage 4, planning).
The studio shots are the made keys (runway/e02-gags); every TV shows key 29-2 with the halo. Hands on the office and hall
figures are the code hands of the rigs: placeholders until the Gemini paints. Nothing shared is edited.
  python3 e02_sketches_v2.py <out dir>"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.join(HERE, "..", ".."); G = os.path.join(S2, "runway", "e02-gags")
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/e02_sketches"; os.makedirs(OUT, exist_ok=True)
import cv2, numpy as np
W, H = 1080, 1920
rd = lambda n: cv2.imread(os.path.join(G, n), cv2.IMREAD_UNCHANGED)
C0 = (915.5, 651.0)                                        # the halo's one place


def ell(m, x, y, a, b): cv2.ellipse(m, (int(x * 8), int(y * 8)), (int(a * 8), int(b * 8)), 0, 0, 360, 255, -1, cv2.LINE_AA, 3)


def don_mask(cx, cy, dx=0.0):
    """Don's head and headset, upright (as code/seq.py, in 1080 units)"""
    m = np.zeros((H, W), np.uint8); ell(m, cx, cy, 108, 115.5); ell(m, cx - 109, cy + 4, 15.7, 34.5)
    p = np.float32([(957, 640), (975, 646), (985, 661), (990, 688), (997, 705), (999, 735), (996, 757), (987, 772), (975, 778), (963, 777), (943, 765)])
    cv2.fillPoly(m, [np.int32(p + [dx, 0])], 255, cv2.LINE_AA); m[819:] = 255
    return m


def curl(im, x0, y0, w, h):
    g = im[..., :3].max(2).astype(int); m = np.zeros((H, W), np.uint8); m[y0:y0 + h, x0:x0 + w] = np.clip((110 - g[y0:y0 + h, x0:x0 + w]) * 4, 0, 255)
    n, l, st, _ = cv2.connectedComponentsWithStats((m > 90).astype(np.uint8)); k = 1 + np.argmax(st[1:, 4])
    m[cv2.dilate((l == k).astype(np.uint8), np.ones((3, 3), np.uint8)) == 0] = 0
    return m


def halo(im, front, layer="halo_A_clean.png", dx=0, dy=0, ang=0, s=1.0):
    l = rd(layer); M = cv2.getRotationMatrix2D(C0, ang, s); M[0, 2] += dx; M[1, 2] += dy
    l = cv2.warpAffine(l, M, (W, H), flags=cv2.INTER_AREA)
    a = (l[..., 3].astype(np.float32) / 255 * (1 - front.astype(np.float32) / 255))[..., None]
    c = l[..., :3].astype(np.float32) / np.maximum(l[..., 3:].astype(np.float32) / 255, 1e-3)
    return (im[..., :3] * (1 - a) + np.clip(c, 0, 255) * a).astype(np.uint8)


def ruby_mask(im):
    """Ruby's head and hair on the city window (grabCut inside a rough shape; sketch quality)"""
    p = np.int32([(66, 900), (70, 760), (88, 640), (120, 580), (170, 555), (260, 552), (330, 580), (368, 640), (366, 720), (358, 800), (330, 830), (300, 870), (290, 900)])
    r = np.zeros((H, W), np.uint8); cv2.fillPoly(r, [p], 1); g = np.full((H, W), 0, np.uint8)
    g[cv2.dilate(r, np.ones((31, 31), np.uint8)) > 0] = 2; g[r > 0] = 3; g[cv2.erode(r, np.ones((31, 31), np.uint8)) > 0] = 1
    y0, y1, x0, x1 = 520, 900, 20, 420; q = g[y0:y1, x0:x1].copy()
    cv2.grabCut(im[y0:y1, x0:x1, :3].copy(), q, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    m = np.zeros((H, W), np.uint8); m[y0:y1, x0:x1] = np.where((q == 1) | (q == 3), 255, 0); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    m[860:] = 255; m[860:896, 310:] = 0          # the halo ends round, not cut at the window's ledge
    return cv2.GaussianBlur(m, (3, 3), 0)


def crop(im, cx, cy, z):
    w, h = W / z, H / z; x, y = min(max(cx - w / 2, 0), W - w), min(max(cy - h / 2, 0), H - h)
    return cv2.warpAffine(im, np.float32([[z, 0, -x * z], [0, z, -y * z]]), (W, H), flags=cv2.INTER_CUBIC)


K = {n: rd("29-%d_kept.png" % n) for n in range(1, 6)}
import e02_head_v1 as HD
_c2 = curl(K[2], 846, 545, 54, 56); K[2] = HD.clean(K[2][..., :3], *HD.UP)          # his head line whole (23 Dec)
calm = halo(K[2], np.maximum(HD.mask(*HD.UP), _c2))
calm_lens = calm.copy(); y0, y1, x0, x1 = 640, 800, 175, 352   # her face to the lens (from 29-5)
fm = np.zeros((H, W), np.uint8); cv2.ellipse(fm, (262, 722), (80, 66), 0, 0, 360, 255, -1); fm = cv2.GaussianBlur(fm, (9, 9), 0)[..., None] / 255.
calm_lens = (calm * (1 - fm) + K[5] * fm).astype(np.uint8)
squeal = np.zeros((H, W), np.uint8); cv2.fillPoly(squeal, [np.int32([(735, 663), (752, 670), (765, 700), (774, 734), (774, 768), (762, 798), (747, 811), (700, 811), (700, 670)])], 255); squeal[819:] = 255
# 3b: the halo gone from his chair, behind her head
nohalo = (K[2] * (1 - fm) + K[5] * fm).astype(np.uint8)
saint = halo(nohalo, ruby_mask(K[2]), dx=228 - C0[0], dy=690 - C0[1], ang=9, s=1.28)
# 7a: the last frame, the taped halo on its stick
f5 = np.maximum(don_mask(891, 716), curl(K[5], 878, 548, 60, 60)); f5[:1100, :600] = np.maximum(f5[:1100, :600], 0)
hand = np.zeros((H, W), np.uint8); cv2.fillPoly(hand, [np.int32([(588, 880), (610, 855), (650, 860), (682, 888), (690, 915), (745, 930), (800, 850), (812, 1010), (745, 1000), (690, 960), (660, 945), (600, 920)])], 255)
pole = halo(K[5], np.maximum(f5 * (np.mgrid[0:H, 0:W][0] < 819), np.maximum(hand, np.where(np.mgrid[0:H, 0:W][1] > 806, f5, 0))), "halo_pole.png")
wreck = halo(pole, f5, "halo_B_tape.png")

TV = np.zeros((H, W, 3), np.uint8); TV[470:470 + 608] = calm[452:452 + 608]           # split_s2_v1 reads y 470-1078
STILL = os.path.join(OUT, "tv.png"); cv2.imwrite(STILL, TV)
sys.argv = [sys.argv[0], STILL, OUT]
for p in (os.path.join(S2, "..", "src"), os.path.join(S2, "split"), os.path.join(S2, "props"), os.path.join(S2, "characters")): sys.path.insert(0, p)
import office_s2_v2 as OF
import split_s2_v1 as SP
import s2_cams as CM
import s2_closeups_v1 as CU
import bp_set as bs
import dh_cast as dc
import client_ps as cps
import mom_fs as mfs
for M_ in (CM, CU): M_.STILL = STILL
SP.STILL = STILL
import office_hands_s2 as OH
import mom_s2 as MS


def office(face="bored", look=(0, -1), flook=(0.4, -1)):
    """the locked V1, the Client and Father alone, hands from order O3"""
    ks, kc, kf = SP.sofia, cps.client, dc.father
    SP.sofia = lambda *a, **q: None
    cps.client = lambda k, x, f, s, pose="open", fc="bored", look=(0, 0), **q: kc(k, x, f, s, pose, face, look=LOOK[0], **q)
    dc.father = lambda k, x, f, s=1.0, pose="stand", face="hard", look=(0, 0), seed=1500: kf(k, x, f, s, pose, face, LOOK[1], seed)
    LOOK[:] = [look, flook]; keep = dict(OH.O3_BOXES); OH.O3_BOXES.pop("sofia"); OH.NO_SOFIA[0] = True
    try: return OH.render_gemini("V1")
    finally: SP.sofia, cps.client, dc.father = ks, kc, kf; OH.O3_BOXES.clear(); OH.O3_BOXES.update(keep); OH.NO_SOFIA[0] = False


LOOK = [(0, -1), (0.4, -1)]
K_ = lambda im, n: CM.frame_units_crop(im, *CM.SETUPS[n][1])[0]


def hall(cam, mom=None, state=None, rlook=(-0.6, -0.4), mug=None, **q):
    """the hall with the robot; Mom: a state of mom_s2 (library figure and face); mug: (x, y, angle) in the air"""
    def under(k):
        if mom: SP.R.contact(k, CU.MOM[0], CU.MOM[1], 28)
    im = SP.render(cam, SP.LAYOUTS["D"]["tv"], [CU.robot(state, rlook), under])
    if mom: im = MS.place(im, cam, mom, **q)
    if mug:
        import cairo
        from kit import Ctx
        a = np.dstack([im, np.full((H, W), 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, W, H); c = cairo.Context(f)
        c.scale(2, 2); SP.R.view(c, *cam); c.translate(mug[0], mug[1]); c.rotate(mug[2]); mfs.mug(Ctx(c, 0), 0, 0, 0.42); f.flush(); im = a[..., :3].copy()
    return im


def bag_shot():
    import bag_sheet_v3 as BG
    kb = BG.bag
    BG.bag = lambda k, x, y, s=1.0, state="open", col="green", **q: kb(k, x, y, s, "jammed", col, **q)
    try: return BG.glass("green")
    finally: BG.bag = kb


if __name__ == "__main__":
    A = office(); soft = office(face="warm", look=(0, -1))
    HD, H6D = CM.SETUPS["H-D"][1], (190, 366, 3.0)          # 6d: closer than H-B, so that RECORDING reads on a phone
    shots = [
        ("1a", "0.0", halo(K[4], squeal)), ("1b", "2.0", calm), ("2a", "3.6", K_(A, "K1")), ("2b", "5.2", K_(A, "K4")),
        ("3a", "6.6", crop(calm, 800, 830, 1.62)), ("3b", "9.0", crop(saint, 235, 860, 1.75)), ("4a", "11.2", K_(soft, "K5")), ("4b", "13.4", K_(soft, "K2")),
        ("5a", "16.0", hall(HD, "donnie", feet=503, mug=(92, 372, -0.8))), ("5b", "18.0", hall(CU.CAMS["H-RCU"], state="RESTORED")),
        ("6a", "19.0", hall(CU.CAMS["H-PCU"], "notice")), ("6b", "20.0", bag_shot()), ("6c", "21.8", hall(CU.CAMS["H-PCU"], "judge")),
        ("6d", "23.2", hall(H6D, "smug", state="RECORDING", feet=503)),
        ("7a", "24.6", wreck), ("8", "28.6", calm)]
    from PIL import Image, ImageDraw, ImageFont
    F = lambda z: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", z)
    LINE = {"1a": "SQUEAL (made)", "1b": "RUBY: Don, was it a miracle?", "2a": "CLIENT: Keep him?", "2b": "FATHER: He sells.", "3a": "DON: The robot restored\nme from backup—",
            "3b": "RUBY: Risen.", "4a": "FATHER: You'll be the CEO.\nCLIENT: Fine.", "4b": "FATHER: I run the business.\nCLIENT: Fine.", "5a": "MOM: DONNIE!",
            "5b": "—", "6a": "she notices", "6b": "the bag, set down", "6c": "she judges, nods", "6d": "the robot records", "7a": "THE SET FALLS (made)", "8": "back to the start"}
    S = Image.new("RGB", (8 * 372 + 12, 2 * 760 + 12), "white"); d = ImageDraw.Draw(S)
    for i, (n, at, im) in enumerate(shots):
        cv2.imwrite(os.path.join(OUT, "e02_%s.png" % n), im)
        x, y = 12 + (i % 8) * 372, 12 + (i // 8) * 760
        d.text((x, y), "%s   %s s" % (n, at), font=F(22), fill="black")
        S.paste(Image.fromarray(cv2.resize(im[..., :3], (360, 640), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y + 32))
        d.text((x, y + 680), LINE[n], font=F(20), fill=(150, 20, 40))
    S.save(os.path.join(OUT, "e02_sketches_v2.png"))
    print("wrote", OUT)
