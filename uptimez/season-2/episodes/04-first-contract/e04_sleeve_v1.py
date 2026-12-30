"""5.1 and 7.2 (test of 30 Dec: "the sleeve looks patched"): the drawings stop at the frame's edge inside the writing arm's sleeve, and the
arm slides in while it writes. The missing half is the drawn half mirrored about the arm's own axis: his cuff, his folds, his outline.
    whole(wide, p)  -> the arm layer with one whole sleeve"""
import cv2, numpy as np
AX, DIR = (1030., 300.), (.30, -1.)                  # a point on the arm's middle at the cuff, and the way the arm runs up


def whole(wide, p, ax=AX, d=DIR):
    H, WW = wide.shape[:2]; W = p.shape[1]; hs = cv2.cvtColor(p, cv2.COLOR_BGR2HSV)
    cloth = ((hs[..., 1] < 62) & (hs[..., 2] > 120)).astype(np.uint8); cloth[330:] = 0; cloth[:, :860] = 0
    cloth = cv2.morphologyEx(cloth, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)); n, l, st, _ = cv2.connectedComponentsWithStats(cloth); cloth = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
    c, _ = cv2.findContours(cloth, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(cloth, c, -1, 1, -1)
    ink = (hs[..., 2] < 120).astype(np.uint8); a = cloth | (cv2.dilate(cloth, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))) & cv2.dilate(ink, np.ones((3, 3), np.uint8)))   # with its ink line
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.2); src = np.dstack([p.astype(np.float32) * a[..., None], a * 255])
    out = wide.copy(); top = np.zeros((H, WW), bool); top[:330] = True
    lim = np.full(WW, 0.); cols = np.nonzero(cloth.any(0))[0]
    for x in cols: lim[x] = np.nonzero(cloth[:, x])[0][-1] + 7
    kill = np.zeros((H, WW), bool)
    for x in range(860, W): kill[:int(lim[x]) if lim[x] else 300, x] = True
    kill[:445, W:] = kill[:445, W:] | (np.abs(out[:445, W:, :3] - (246, 248, 247)).max(2) < 6) | (np.abs(out[:445, W:, :3] - (24, 28, 42)).max(2) < 6)
    out[kill] = 0; q = out[325:380, 870:912]; q[(np.abs(q[..., :3] - p[60, 700]).max(2) < 60) & (hs[325:380, 870:912, 1] > 62) & (hs[325:380, 870:912, 2] > 120) & (np.arange(870, 912)[None] < 906 - .3 * np.arange(55)[:, None])] = 0
    u = np.float32(d) / np.hypot(*d); yy, xx = np.mgrid[0:H, 0:WW].astype(np.float32); vx, vy = xx - ax[0], yy - ax[1]; k = 2 * (vx * u[0] + vy * u[1]); mx, my = k * u[0] - vx + ax[0], k * u[1] - vy + ax[1]
    mir = cv2.remap(src, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); dr = np.zeros_like(out); dr[:, :W] = src
    side = vx * -u[1] + vy * u[0]                                                                       # px to the right of the axis
    s = np.clip(side / 5 + .5, 0, 1)[..., None]; L = dr * (1 - s) + mir * s; L[400:] = 0
    # the kite between the drawing's edge and its mirror, above the cuff: plain cloth
    white = np.float32(np.median(p[150:200, 960:1040].reshape(-1, 3), 0)); half = np.interp(yy, [0, 140], [48, 2]); kite = (np.abs(side - 2) < half + 3) & (yy < 150); L = L + np.dstack([np.broadcast_to(white, L.shape[:2] + (3,)), np.full(L.shape[:2], 255.)]) * kite[..., None] * (1 - L[..., 3:] / 255)
    skin = np.float32(p[330, 1068]); un = np.zeros((H, WW), np.uint8); cv2.fillPoly(un, [np.int32([(1050, 262), (1126, 300), (1122, 335), (1050, 335)])], 1, cv2.LINE_AA); g = un[..., None] * (1 - out[..., 3:] / 255); out = out + np.dstack([np.broadcast_to(skin, out.shape[:2] + (3,)), np.full(out.shape[:2], 255.)]) * g
    z = L + out * (1 - L[..., 3:] / 255)
    # the sleeve runs on out of the top of the frame; the cuff's line closes over the join; pin holes in the forearm are skin
    t = np.zeros((H, WW, 3), np.uint8); m = np.zeros((H, WW), np.uint8); cv2.fillPoly(m, [np.int32([(1140, 0), (1262, 0), (1238, 84), (1150, 34)])], 255, cv2.LINE_AA); a_ = m[..., None] / 255. * (1 - L[..., 3:] / 255); z = z * (1 - a_) + np.concatenate([np.broadcast_to(white, z.shape[:2] + (3,)), np.full(z.shape[:2] + (1,), 255.)], 2) * a_
    m[:] = 0; cv2.line(m, (1262, -4), (1241, 84), 255, 5, cv2.LINE_AA); cv2.line(m, (1074, 119), (1096, 126), 255, 6, cv2.LINE_AA); a_ = m[..., None] / 255.; z = z * (1 - a_) + np.float32([28, 24, 44, 255]) * a_
    z[:90][np.mgrid[0:90, 0:WW][1] > 1268 - .23 * np.mgrid[0:90, 0:WW][0]] = 0
    b = (z[:, :, 3] > 128).astype(np.uint8); b[:255] = 0; b[620:] = 0; f = cv2.morphologyEx(b, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))); h = ((f > 0) & (b == 0)); h[:, :940] = False; h[:400] = False; h = cv2.morphologyEx(h.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0; h &= np.mgrid[0:H, 0:WW][1] < 1192 - .62 * (np.mgrid[0:H, 0:WW][0] - 250)
    z8 = z[250:640, 850:1200].copy(); al = np.maximum(z8[..., 3:], 1) / 255; rgb = cv2.inpaint((z8[..., :3] / al).clip(0, 255).astype(np.uint8), cv2.dilate(h[250:640, 850:1200].astype(np.uint8), np.ones((7, 7), np.uint8)), 7, cv2.INPAINT_TELEA); hh = cv2.dilate(h[250:640, 850:1200].astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; z8[hh] = np.dstack([rgb, np.full(rgb.shape[:2], 255)])[hh]; z[250:640, 850:1200] = z8
    return z.astype(np.float32)
