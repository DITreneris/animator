"""One Star v32: an insert's hand repainted by Gemini (Tomas 22 Dec 10:44, "rankas ant insertų"), cut out and laid
on the insert's own frame. Gemini may reframe the picture, so it is registered back onto the work frame first
(ECC, affine, on everything but the hand's box), then the changed pixels inside the hand's box are kept.
  stitch(top_png, bottom_png, out)      the two 756-px tiles -> 1080x1920
  cut(pid, box)                         I-<pid>_work.png + I-<pid>_gemini_1.png -> I-<pid>_cut.png, I-<pid>_check.png"""
import os, sys
import numpy as np, cv2
from PIL import Image

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "customer-success", "gemini32", "inserts")


def stitch(top, bot, out):
    a = Image.open(top).convert("RGB"); b = Image.open(bot).convert("RGB")
    s = a.width / 756.0
    a = a.resize((756, round(a.height / s))); b = b.resize((756, round(b.height / s)))
    o = Image.new("RGB", (756, 1344)); o.paste(a.crop((0, 0, 756, 660)), (0, 0)); o.paste(b.crop((0, 0, 756, 684)), (0, 660))
    o = o.resize((1080, 1920), Image.LANCZOS)
    import numpy as np                                  # a tile taken at a scale under 1 can end in a white row
    a = np.array(o)
    if (a[-3:].min(axis=2) > 245).mean() > 0.3:
        a[-4:] = a[-5]
    Image.fromarray(a).save(out)


def register(work, gem, box):
    w = cv2.cvtColor(work, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    g = cv2.cvtColor(gem, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    m = np.full(w.shape, 255, np.uint8)
    x0, y0, x1, y1 = box
    m[max(0, y0 - 60):y1 + 60, max(0, x0 - 60):x1 + 60] = 0
    sm = 4                                                  # coarse first, then full size
    W = np.eye(2, 3, dtype=np.float32)
    ws, gs = cv2.resize(w, None, fx=1 / sm, fy=1 / sm), cv2.resize(g, None, fx=1 / sm, fy=1 / sm)
    ms = cv2.resize(m, (ws.shape[1], ws.shape[0]), interpolation=cv2.INTER_NEAREST)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-6)
    _, W = cv2.findTransformECC(ws, gs, W, cv2.MOTION_AFFINE, crit, ms, 5)
    W[:, 2] *= sm
    _, W = cv2.findTransformECC(w, g, W, cv2.MOTION_AFFINE, crit, m, 5)
    return cv2.warpAffine(gem, W, (work.shape[1], work.shape[0]), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP,
                          borderMode=cv2.BORDER_REPLICATE), W


def cut(pid, box, thr=40, min_area=1500, full_below=None, old_hand=False):
    work = np.array(Image.open(os.path.join(D, "I-%s_work.png" % pid)).convert("RGB"))
    gem = np.array(Image.open(os.path.join(D, "I-%s_gemini_1.png" % pid)).convert("RGB"))
    al, W = register(work, gem, box)
    x0, y0, x1, y1 = box
    d0 = np.abs(al.astype(int) - work.astype(int)).max(axis=2)
    same = d0 < 24                                     # tone-match the paint to the frame on what both share
    alf = al.astype(np.float32)
    for ch in range(3):
        gs, ws = alf[..., ch][same], work[..., ch][same].astype(np.float32)
        a_ = ws.std() / max(1e-3, gs.std()); b_ = ws.mean() - a_ * gs.mean()
        alf[..., ch] = np.clip(a_ * alf[..., ch] + b_, 0, 255)
    al = alf.astype(np.uint8)
    d = np.abs(al.astype(int) - work.astype(int)).max(axis=2)
    inbox = np.zeros(d.shape, bool); inbox[y0:y1, x0:x1] = True
    ch = (d > thr) & inbox
    ch = cv2.morphologyEx(ch.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(ch)
    keep = np.zeros(d.shape, np.uint8)
    for i in range(1, n):
        if st[i, 4] > min_area:
            keep[lab == i] = 1
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    cnts, _ = cv2.findContours(keep, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    full = np.zeros(d.shape, np.uint8); cv2.drawContours(full, cnts, -1, 1, -1)    # holes filled
    if old_hand:                                       # the old coded hand's whole silhouette goes too (its outline
        wi = work.astype(int)                            # left a stray stroke where the paint was close to it)
        sk = (wi[..., 0] > 200) & (wi[..., 1] > 150) & (wi[..., 2] > 110) & (wi[..., 0] - wi[..., 2] > 45)
        sk = cv2.morphologyEx(sk.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
        full |= cv2.dilate(sk, np.ones((19, 19), np.uint8)) & inbox.astype(np.uint8)
    if full_below:                                     # below this line the box is all Gemini's (only background
        full[full_below:y1, x0:x1] = 1                   # and the hand there: no stray bit of the old hand)
    full = cv2.dilate(full, np.ones((5, 5), np.uint8)) & inbox.astype(np.uint8)
    a = cv2.GaussianBlur(full.astype(np.float32), (5, 5), 0)
    cutrgba = np.dstack([al, (a * 255).astype(np.uint8)])
    Image.fromarray(cutrgba).save(os.path.join(D, "I-%s_cut.png" % pid))
    out = (work * (1 - a[..., None]) + al * a[..., None]).astype(np.uint8)
    Image.fromarray(out).save(os.path.join(D, "I-%s_check.png" % pid))
    return W


if __name__ == "__main__":
    print(cut(sys.argv[1], tuple(int(v) for v in sys.argv[2:6])))
