# 2.5 on the new set: Sofía's palm from Tomas's Gemini paint (palm_2_5n_gemini_a/b) laid on ctm_2.5n_plain, arm only
import cv2, numpy as np, sys
P = "gemini/received_17dec/palm/"
w = cv2.imread("gemini/palm_2_5n_work.png")
for k in "ab":
    g = cv2.resize(cv2.imread(P + "palm_2_5n_gemini_%s.jpg" % k), (1080, 1920), interpolation=cv2.INTER_AREA)
    o = cv2.ORB_create(6000); ka, da = o.detectAndCompute(cv2.cvtColor(w, 6), None); kb, db = o.detectAndCompute(cv2.cvtColor(g, 6), None)
    m = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, True).match(db, da), key=lambda x: x.distance)[:800]
    M, inl = cv2.estimateAffinePartial2D(np.float32([kb[x.queryIdx].pt for x in m]), np.float32([ka[x.trainIdx].pt for x in m]), method=cv2.RANSAC)
    a = cv2.warpAffine(g, M, (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    print(k, np.round(M, 4).tolist(), int(inl.sum()))
    d = cv2.absdiff(a, w).max(2); mk = (d > 30).astype(np.uint8) * 255
    box = np.zeros_like(mk); box[1130:1420, 150:600] = 255; box[1420:1470, 200:330] = 255; mk &= box       # her arm: shoulder to fingertips; head, bag and the Client from the render
    mk = cv2.morphologyEx(mk, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)); mk = cv2.dilate(mk, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(mk); keep = np.zeros_like(mk)
    for i in range(1, n):
        if st[i, 4] > 1200: keep[lab == i] = 255
    f = cv2.GaussianBlur(keep, (0, 0), 2).astype(np.float32)[..., None] / 255
    out = (a * f + w * (1 - f)).astype(np.uint8)
    cv2.imwrite(P + "palm_2_5n_aligned_%s.png" % k, a); cv2.imwrite(P + "palm_2_5n_mask_%s.png" % k, keep)
    cv2.imwrite("stills/ctm_2.5n_palm_%s.png" % k, out)
