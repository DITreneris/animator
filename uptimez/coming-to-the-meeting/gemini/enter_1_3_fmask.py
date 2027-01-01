import cv2, numpy as np, os
G = "/home/claude/ditreneris/animator/uptimez/coming-to-the-meeting/gemini"
ks = [cv2.imread(f"{G}/enter_1_3_k{i}.png") for i in range(4)]
ngf = cv2.imread(f"{G}/enter_1_3_base540_noGF.png")
nk = cv2.resize(ngf[300:860, 60:540], (1200, 1400), interpolation=cv2.INTER_CUBIC)
# Sofia: identical in every key (from render): pixels equal across all 4 keys and != noGF-none? use: equal in all keys AND right side
eq = np.all([np.abs(ks[0].astype(int)-k.astype(int)).sum(2) < 6 for k in ks[1:]], axis=0)
sof = np.zeros((1400,1200), bool); sof[:, 700:] = eq[:, 700:]
sof = cv2.morphologyEx(sof.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5,5),np.uint8)) > 0
out = []
for i, k in enumerate(ks):
    hsv = cv2.cvtColor(k, cv2.COLOR_BGR2HSV)
    red = ((hsv[...,0] < 8) | (hsv[...,0] > 170)) & (hsv[...,1] > 110) & (hsv[...,2] > 60) & (hsv[...,2] < 200)
    red &= ~sof; red[:, 900:] = False
    red = cv2.morphologyEx(red.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7,7),np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(red)
    j = 1 + np.argmax(st[1:, 4]); x, y, w, h = st[j, :4]
    # rect: coat bbox grown up (head) and down (legs)
    rx0, rx1 = max(0, x - 60), min(1199, x + w + 60)
    ry0, ry1 = max(0, y - int(0.9*h)), min(1399, y + int(1.6*h))
    mask = np.full((1400,1200), cv2.GC_BGD, np.uint8)
    mask[ry0:ry1, rx0:rx1] = cv2.GC_PR_BGD
    d = np.abs(k.astype(int) - nk.astype(int)).sum(2) > 60
    mask[ry0:ry1, rx0:rx1][d[ry0:ry1, rx0:rx1]] = cv2.GC_PR_FGD
    mask[lab == j] = cv2.GC_FGD
    mask[sof] = cv2.GC_BGD
    bg = np.zeros((1,65)); fg = np.zeros((1,65))
    cv2.grabCut(k, mask, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
    m = ((mask == 1) | (mask == 3)).astype(np.uint8)
    n, lab2, st2, _ = cv2.connectedComponentsWithStats(m)
    ls=[l for l in np.unique(lab2[lab == j]) if l>0]; keep = np.isin(lab2, ls)
    keep = keep.astype(np.uint8)
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((9,9),np.uint8))
    cv2.imwrite(f"/home/claude/ditreneris/animator/uptimez/coming-to-the-meeting/gemini/enter_1_3_fm{i}.png", keep*255)
    vis = k.copy(); vis[keep == 0] = (vis[keep == 0] * 0.25).astype(np.uint8)
    out.append(cv2.resize(vis, (400, 466)))
    ys, xs = np.nonzero(keep); print(i, "bbox", xs.min(), ys.min(), xs.max(), ys.max(), "area", keep.sum())
cv2.imwrite("/tmp/s3/fmasks.png", np.hstack(out))
cv2.imwrite("/tmp/s3/sof.png", sof.astype(np.uint8)*255)
# hair pass: grey low-sat pixels over the coat's top, joined to the mask, for keys 1 and 2
for i in (1, 2):
    k = ks[i]; m = cv2.imread(f"/home/claude/ditreneris/animator/uptimez/coming-to-the-meeting/gemini/enter_1_3_fm{i}.png", 0) > 0
    hsv = cv2.cvtColor(k, cv2.COLOR_BGR2HSV)
    ys, xs = np.nonzero(m)
    top = ys.min()
    # head box: from 230 px above the mask top of the coat... use columns of mask in its top 120 rows
    cols = xs[ys < top + 120]
    x0, x1 = cols.min() - 90, cols.max() + 60
    y0, y1 = max(0, top - 60), top + 260
    box = np.zeros_like(m); box[y0:y1, x0:x1] = True
    ref = nk
    dref = np.abs(k.astype(int) - ref.astype(int)).sum(2) > (50 if i == 1 else 28)
    hair = box & dref & (hsv[..., 1] < 45) & (hsv[..., 2] > 100) & (hsv[..., 2] < 225) & ~sof
    hair = cv2.morphologyEx(hair.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3,3),np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(hair)
    # keep components big enough and touching/near the mask
    near = cv2.dilate(m.astype(np.uint8), np.ones((25,25),np.uint8)) > 0
    h2 = np.zeros_like(m)
    for j in range(1, n):
        if st[j, 4] > 800 and np.any(near[lab == j]): h2 |= lab == j
    mm = (m | h2).astype(np.uint8)
    mm = cv2.morphologyEx(mm, cv2.MORPH_CLOSE, np.ones((15,15),np.uint8))
    # fill holes
    ff = mm.copy(); cv2.floodFill(ff, None, (0,0), 1); mm = mm | (1 - ff)
    cv2.imwrite(f"/home/claude/ditreneris/animator/uptimez/coming-to-the-meeting/gemini/enter_1_3_fm{i}.png", mm*255)
    v = k.copy(); v[mm == 0] = (v[mm == 0]*0.3).astype(np.uint8)
    cv2.imwrite(f"/tmp/s3/fmz{i}.png", v[250:1250, 0:700])
a=cv2.imread('/tmp/s3/fmz1.png');b=cv2.imread('/tmp/s3/fmz2.png');cv2.imwrite('/tmp/s3/fmz.png',cv2.resize(np.hstack([a,b]),(700,500)))
# clean k1: the wall wedge left of his neck (plate-coloured, low saturation)
k = ks[1]; m = (cv2.imread("/home/claude/ditreneris/animator/uptimez/coming-to-the-meeting/gemini/enter_1_3_fm1.png", 0) > 0).astype(np.uint8)
d = np.abs(k.astype(int) - nk.astype(int)).sum(2); hsv = cv2.cvtColor(k, cv2.COLOR_BGR2HSV)
w0 = ((m > 0) & (hsv[..., 1] < 45) & (hsv[..., 2] > 130)).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(w0); w = np.zeros(m.shape, bool)
for j in range(1, n):
    x, y, ww, hh, a = st[j]
    if x + ww < 150 and a < 8000 and y > 470: w |= lab == j
print("wedge px", w.sum())
m[w] = 0; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5,5),np.uint8))
cv2.imwrite("/home/claude/ditreneris/animator/uptimez/coming-to-the-meeting/gemini/enter_1_3_fm1.png", m*255)
v = k.copy(); v[m == 0] = (v[m == 0]*0.3).astype(np.uint8); cv2.imwrite("/tmp/s3/fmz1.png", v[250:1250, 0:700])
a=cv2.imread('/tmp/s3/fmz1.png');b=cv2.imread('/tmp/s3/fmz2.png');cv2.imwrite('/tmp/s3/fmz.png',cv2.resize(np.hstack([a,b]),(700,500)))
# k2 completion (1 Jan): the left of his hair dome and the rear shoe were missed: a circle over the head left of the
# jamb, and the black shoe pixels under his feet, joined to the mask
k = ks[2]; P = "/home/claude/ditreneris/animator/uptimez/coming-to-the-meeting/gemini/enter_1_3_fm2.png"
m = (cv2.imread(P, 0) > 0).astype(np.uint8)
yy, xx = np.mgrid[:1400, :1200]
head = ((xx - 312) ** 2 + (yy - 503) ** 2 < 98 ** 2) & (xx < 332)
hsv = cv2.cvtColor(k, cv2.COLOR_BGR2HSV)
shoe = np.zeros_like(head); shoe[1030:1225, 180:430] = True; shoe &= hsv[..., 2] < 95
m = (m | head | shoe).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))
ff = m.copy(); cv2.floodFill(ff, None, (0, 0), 1); m = m | (1 - ff)
cv2.imwrite(P, m * 255)
