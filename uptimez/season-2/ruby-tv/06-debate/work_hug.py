"""Gemini order 1: Cain holds the bag to his chest with both arms. The work frame: our front drawing, his own two sleeves and hands from the walk laid across the bag; magenta ground.
python3 work_hug.py -> gemini/1_hug_work.png, gemini/1_hug_hands.png"""
import os, math, cv2, numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); C_ = H_ + '/../../characters/politician/'; W, H, K = 1080, 1920, 2.9
rd = lambda p: cv2.imread(p, -1); P = lambda x, y: (540 + (x - 320) * K, 150 + (y - 40) * K)
def lay(im, q, m): a = q[..., 3:].astype(np.float32) / 255; p = cv2.warpAffine(np.dstack([q[..., :3] * a, q[..., 3:]]).astype(np.float32), np.float32(m), (W, H), flags=cv2.INTER_CUBIC); w = (p[..., 3:] / 255).clip(0, 1); return (im * (1 - w) + p[..., :3]).clip(0, 255).astype(np.uint8)
def cut(q, pts, keep=True): m = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(pts)], 255, cv2.LINE_AA); q = q.copy(); q[..., 3] = np.minimum(q[..., 3], m if keep else 255 - m); return q
ARM = [(255, 312), (268, 303), (286, 302), (300, 312), (322, 350), (340, 382), (402, 418), (420, 430), (440, 432), (464, 458), (462, 486), (425, 487), (416, 466), (394, 460), (382, 460), (310, 422), (256, 350)]; PIV, TIP = np.array([275., 322.]), np.array([430., 452.])
def arm(q, sh, hand, mirror=False):
    """shoulder on sh, fingertips on hand (body coordinates)."""
    pts = [(640 - x, y) for x, y in ARM] if mirror else ARM; piv, tip = (np.array([640 - PIV[0], PIV[1]]), np.array([640 - TIP[0], TIP[1]])) if mirror else (PIV, TIP)
    a, b = np.array(P(*sh)), np.array(P(*hand)); u, v = tip - piv, b - a; k = np.linalg.norm(v) / np.linalg.norm(u); t = math.atan2(v[1], v[0]) - math.atan2(u[1], u[0]); R = k * np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]); return cut(q, pts), np.hstack([R, (a - R @ piv)[:, None]])
if __name__ == '__main__':
    im = np.full((H, W, 3), (255, 0, 255), np.uint8); b = rd(C_ + 'turn_04.png')
    for pts in ([(190, 335), (236, 335), (243, 365), (249, 400), (247, 480), (246, 600), (190, 600)], [(450, 335), (404, 335), (397, 365), (391, 400), (393, 480), (396, 600), (450, 600)]): b = cut(b, pts, False)
    im = lay(im, b, [[K, 0, P(0, 0)[0]], [0, K, P(0, 0)[1]]]); g = rd(H_ + '/art/bag_jammed.png'); k = 1.22 * K / 4.6; x, y = P(320, 486); im = lay(im, g, [[k, 0, x - 600 * k], [0, k, y - 800 * k]])
    im = lay(im, *arm(rd(C_ + 'smile_L_04.png'), (408, 322), (276, 402), True)); im = lay(im, *arm(rd(C_ + 'smile_R_04.png'), (232, 322), (352, 384)))
    cv2.imwrite(H_ + '/gemini/1_hug_work.png', im); o = []
    for n, (x0, y0) in (('smile_R_04', (370, 400)), ('smile_L_04', (170, 400))):
        q = rd(C_ + n + '.png')[y0:y0 + 100, x0:x0 + 130]; a = q[..., 3:] / 255.; o.append(cv2.resize((q[..., :3] * a + 255 * (1 - a)).astype(np.uint8), None, fx=5, fy=5, interpolation=cv2.INTER_CUBIC))
    cv2.imwrite(H_ + '/gemini/1_hug_hands.png', cv2.hconcat(o))
