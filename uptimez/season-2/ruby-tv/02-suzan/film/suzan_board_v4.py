"""Ruby TV 2, board with Tomas's Gemini takes of 24 Dec 07:01 (44a sofa, 44c dress) and the rally cleaned in code."""
import ruby_tv_1_2_boards_v5 as X
from ruby_tv_1_2_boards_v5 import *
from paths import *
U = GEM
sofa = cv2.resize(cv2.imread(U + '44a_sofa.jpg'), (W, H), interpolation=cv2.INTER_AREA); body = cv2.resize(cv2.imread(U + '44c_dress.jpg'), (W, H), interpolation=cv2.INTER_AREA)
m = np.zeros((H, W), np.uint8); cv2.ellipse(m, (166, 1084), (17, 26), 0, 0, 360, 255, -1); hs = cv2.cvtColor(sofa, cv2.COLOR_BGR2HSV); m[(hs[..., 1] > 90)] = 0; sofa = cv2.inpaint(sofa, cv2.dilate(m, np.ones((5, 5), np.uint8)), 5, cv2.INPAINT_TELEA); cv2.imwrite(WORK + 'picks/44a_sofa_final.png', sofa)


def face(n):
    """face n of her sheet on the new body: same place, same size as the order's work frame."""
    x = 30 + 418 * n; f = key(FACE[945:1416, x:x + 418], 14); im = np.full((H, W, 3), (214, 205, 236), np.uint8); return put(im, f, 2.6, 540, 150)


def shift():
    a, b = [cv2.cvtColor(q[560:1010, 330:750], cv2.COLOR_BGR2GRAY).astype(np.float32) for q in (face(3), body)]; w = np.eye(2, 3, dtype=np.float32); cc, w = cv2.findTransformECC(a, b, w, cv2.MOTION_AFFINE, (3, 80, 1e-5)); return cc, w


CC, WARP = shift(); print('44c against the work frame: match %.3f' % CC, 'scale %.3f' % WARP[0, 0], 'move', WARP[:, 2].round(1))
body = cv2.warpAffine(body, np.float32(WARP), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
BODY = key(body, 14)
bm = np.zeros((H, W), np.uint8); h, w_ = body.shape[:2]; g = np.zeros((h + 2, w_ + 2), np.uint8); t = body.copy()
for p in [(x, 2) for x in range(2, w_, 11)] + [(x, y) for y in range(2, 1500, 11) for x in (2, w_ - 3)]:
    if g[p[1] + 1, p[0] + 1] == 0: cv2.floodFill(t, g, p, 0, (16,) * 3, (16,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
alpha = 255 - g[1:-1, 1:-1]; d = np.abs(body.astype(int) - body[40, 40].astype(int)).max(2); alpha[(d < 18)] = 0; alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); alpha = cv2.erode(alpha, np.ones((5, 5), np.uint8)); FULL = np.dstack([body, cv2.GaussianBlur(alpha, (3, 3), 0)])
CUT = 1085                                                   # above: her face cell; below: the new dress


def suz6(n, on=True):
    x = 30 + 418 * n; f = key(FACE[945:1416, x:x + 418], 14); f = f.copy(); f[..., 3] = cv2.erode(f[..., 3], np.ones((3, 3), np.uint8)); k = 3.15 / 2.6; M = lambda dy=0: np.float32([[k, 0, 540 * (1 - k)], [0, k, 250 - 150 * k]]); im = BG.copy()
    lay = FULL.copy(); lay[:CUT, :, 3] = 0 if n != 3 else lay[:CUT, :, 3]
    if n != 3:
        c = np.zeros((H, W, 4), np.uint8); c = np.zeros((H, W, 4), np.uint8); z = cv2.resize(f, None, fx=2.6, fy=2.6, interpolation=cv2.INTER_CUBIC); x0 = int(540 - z.shape[1] / 2); c[150:150 + z.shape[0], x0:x0 + z.shape[1]] = z; hair = c.copy(); hair[CUT + 1:, :, 3] = 0
        a = lay[..., 3:] / 255.; lay2 = np.dstack([(hair[..., :3] * (1 - a) + lay[..., :3] * a).astype(np.uint8), np.maximum(hair[..., 3], lay[..., 3])]); lay = lay2
    q = cv2.warpAffine(lay, M(), (W, H), flags=cv2.INTER_CUBIC); a = q[..., 3:] / 255.; return lampb(head((im * (1 - a) + q[..., :3] * a).astype(np.uint8)), on)


def rally6():
    """His take 44b (07:02). The crop leaves out the man on the stage, who looks like a second Mike Cain."""
    r = cv2.imread(U + '44b_rally.jpg'); q = r.shape[1] / 1449.; x0, y0, w = 250, 1000, 880; h = w * (H - 238) / W
    c = cv2.resize(r[int(y0 * q):int((y0 + h) * q), int(x0 * q):int((x0 + w) * q)], (W, H - 238), interpolation=cv2.INTER_AREA); im = np.zeros((H, W, 3), np.uint8); im[238:] = c; cv2.imwrite(WORK + 'picks/44b_rally_final.png', im)
    return head(ink(im, lambda c: (box(c, 230, 1146, 620, 178, (.08, .08, .12), 9), text(c, "WORLD RECORD", 540, 1190, 38, (.98, .85, .5)), text(c, "4,812", 540, 1302, 112, (.35, .95, .5)))))


if __name__ == "__main__":
    X.suz5 = suz6; X.sofa5 = lambda: lampb(head(sofa)); X.rally5 = rally6; F = X.suzan5()
    F[2] = (F[2][0], "3. The sofa", "His take 44a: C (88 %), the slim chair."); F[10] = (F[10][0], "11. The record", "No national flags in the frame."); B.sheet(F, "Ruby_TV_2_Suzan_v4", "Ruby TV 2: How to Be a Politician's Wife, v4", 6); print(B.FAULTS or 'caption faults: none')
