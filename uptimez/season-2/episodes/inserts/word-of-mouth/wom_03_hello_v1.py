"""Benny says hello to everybody with his arm up (Tomas 27 Dec 18:15: "more emotion"). The body: his own waving pose, new_faces_library/bodies_v2/benny_09-16.jpg cell 9 (Tomas's Gemini), mirrored so the hand goes up in the free half of the picture; the head: the one he has in the studio, so that he speaks with the same mouth. The flour hand stays where the canon has it.
    body() -> (1024 cell, None hands, T), to be put under a name in P_"""
import os, cv2, numpy as np
import wom_03_props_v1 as K
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "characters", "new_faces_library", "bodies_v2", "benny_09-16.jpg"); Z = 1.06


def body():
    g = cv2.imread(S)[8:646, 8:638]; h, w = g.shape[:2]; g = cv2.resize(g, (int(w * 1.595 * Z), int(h * 1.595 * Z)), interpolation=cv2.INTER_LANCZOS4); g = cv2.addWeighted(g, 1.5, cv2.GaussianBlur(g, (0, 0), 2), -.5, 0); H, W = g.shape[:2]
    m = np.zeros((H + 2, W + 2), np.uint8)
    for q in ((W - 8, 8), (W - 8, H - 200), (300, 60), (8, H // 2)): cv2.floodFill(g.copy(), m, q, 0, (5,) * 3, (5,) * 3, cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    b = np.uint8(m[1:-1, 1:-1] > 0); light = np.uint8(g.min(2) > 95); lav = np.uint8((g[..., 0].astype(int) - g[..., 2] > 9) & (light > 0)); b |= cv2.morphologyEx(lav, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    for _ in range(7): b |= cv2.dilate(b, np.ones((3, 3), np.uint8)) & light                # the pale rim up to his dark outline is still the ground
    hy, hx = int(440 * Z), int(740 * Z); b[:hy, hx:] |= np.uint8((g[:hy, hx:, 2].astype(int) - g[:hy, hx:, 0] < 34) & (light[:hy, hx:] > 0))                # the ground between the fingers
    a = 1 - b; n, l, st, _ = cv2.connectedComponentsWithStats(a, connectivity=4); a = np.uint8(l == 1 + st[1:, 4].argmax()) * 255; a = cv2.GaussianBlur(a, (3, 3), 0)
    return g, a


def figure():
    G, hands, T = K.P.who("benny_glad"); g, a = body(); H, W = a.shape; cx, cy = int(485 * Z), int(568 * Z)                     # his chin in the cell
    x0, x1, y0, y1 = [int(v * Z) for v in (470, 575, 700, 815)]; pr = g[y0:y1, x0:x1].copy(); lo = np.median(pr.reshape(-1, 3), 0); mk = np.uint8(pr.min(2).astype(int) > lo.min() + 14) * 255; mk = cv2.dilate(mk, np.ones((5, 5), np.uint8)); clean = g.copy(); e = 14; M_ = np.zeros((H, W), np.uint8); M_[y0:y1, x0:x1] = cv2.dilate(mk, np.ones((e, e), np.uint8)); ap = cv2.GaussianBlur(cv2.inpaint(clean, M_, 5, cv2.INPAINT_TELEA), (0, 0), 5); w_ = cv2.GaussianBlur(M_, (0, 0), 3)[..., None] / 255.; clean = np.uint8(clean * (1 - w_) + ap * w_)
    f, af = clean[:, ::-1].copy(), a[:, ::-1].copy(); fx = W - cx; o = np.zeros((1024, 1024, 4), np.uint8); M = np.float32([[1, 0, 495 - fx], [0, 1, 578 - cy]])
    f = cv2.warpAffine(f, M, (1024, 1024), borderMode=cv2.BORDER_REPLICATE); af = cv2.warpAffine(af, M, (1024, 1024)); o[..., :3] = f; o[..., 3] = af
    X, Y = x0 - cx + 495, y0 - cy + 578; r = o[Y:Y + mk.shape[0], X:X + mk.shape[1], :3]; r[:] = np.where(mk[..., None] > 0, pr, r)
    o[:538, 318:672, 3] = 0; q = np.zeros((1024, 1024), np.uint8); cv2.fillPoly(q, [np.int32([(300, 150), (690, 150), (690, 470), (655, 500), (630, 545), (585, 572), (495, 584), (405, 572), (360, 545), (335, 500), (300, 470)])], 255); q = q[..., None] > 0      # the head of the studio on it
    A = (G[..., 3:] / 255.) * q; na = A + o[..., 3:] / 255. * (1 - A); c = (G[..., :3] * A + o[..., :3] * (o[..., 3:] / 255.) * (1 - A)) / np.maximum(na, 1e-3); o = np.dstack([np.clip(c, 0, 255), na * 255]).astype(np.uint8); return o, np.zeros_like(hands), T


PAD = 200; PV = np.float32([203 + PAD, 606]); AX = np.float32([-.49, -.872]); CUT = 306 + PAD      # the elbow in the rolled sleeve; the way to the wrist; left of CUT there is only his arm
def wave(o, ang):
    """the forearm bends at the elbow, + is outwards and down. No cut: the turn grows from nothing at the sleeve to the whole angle over 90 px, so the drawn line never opens (a cut-out forearm left notches at the sleeve)."""
    o = np.pad(o, ((0, 0), (PAD, PAD), (0, 0)))                                          # room for the hand when it swings out
    if abs(ang) < .2: return o
    q = np.dstack([o[..., :3].astype(np.float32) * (o[..., 3:] / 255.), o[..., 3].astype(np.float32)]); X, Y = np.meshgrid(np.arange(CUT, dtype=np.float32), np.arange(1024, dtype=np.float32)); dx, dy = X - PV[0], Y - PV[1]; sx, sy = dx.copy(), dy.copy()
    for _ in range(18): w = np.clip((sx * AX[0] + sy * AX[1] - 45) / 90, 0, 1); a = np.radians(ang) * w * w * (3 - 2 * w); c, d = np.cos(a), np.sin(a); sx, sy = sx + .7 * (c * dx - d * dy - sx), sy + .7 * (d * dx + c * dy - sy)
    A = cv2.remap(q[:, :CUT].copy(), np.float32(sx + PV[0]), np.float32(sy + PV[1]), cv2.INTER_LINEAR); low = np.zeros((1024, CUT), bool); low[500:, 270 + PAD:] = True; q[:, :CUT] = np.where(low[..., None], q[:, :CUT], A)
    return np.dstack([np.clip(q[..., :3] / np.maximum(q[..., 3:] / 255., 1e-3), 0, 255), np.clip(q[..., 3], 0, 255)]).astype(np.uint8)
