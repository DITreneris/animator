import cv2, numpy as np
P = cv2.imread('/home/claude/e06g/e06_shop_empty_v1.png')
INK = np.array([16, 26, 41], np.float32)
def ink(B, people_only=False):
    m = (np.abs(cv2.GaussianBlur(B,(3,3),0).astype(int) - cv2.GaussianBlur(P,(3,3),0).astype(int)).max(2) > 28).astype(np.uint8)
    r = B.astype(np.float32) / np.maximum(P.astype(np.float32), 1)
    shadow = (r.max(2) - r.min(2) < 0.07) & (r.mean(2) > 0.4) & (r.mean(2) < 0.98)
    m[shadow] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3,3),np.uint8))
    n,l,st,_ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    S = cv2.cvtColor(B, cv2.COLOR_BGR2HSV)[..., 1]
    for i in range(1,n):
        if st[i,4] > 400:
            c = l == i
            if people_only and S[c].mean() < 60:
                continue
            keep[c] = 1
    keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((5,5),np.uint8))
    g = cv2.cvtColor(B, cv2.COLOR_BGR2GRAY)
    bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))).astype(np.float32)
    a = np.clip((bh - 18) / 30, 0, 1) * keep
    ring = (cv2.dilate(keep, np.ones((5,5),np.uint8)) - cv2.erode(keep, np.ones((3,3),np.uint8))).astype(np.float32)
    ring = cv2.GaussianBlur(ring, (3,3), 0)
    a = np.maximum(a, ring * 0.9)[..., None]
    return (B.astype(np.float32) * (1 - a) + INK * a).astype(np.uint8)
if __name__ == '__main__':
    B = cv2.imread('/home/claude/e06g/tarpiniai/B_plate/B_04.png'); o = ink(B)
    c = np.hstack([B[640:1170,90:420], o[640:1170,90:420]])
    cv2.imwrite('/tmp/ink.png', c)
    A = cv2.imread('/home/claude/e06g/tarpiniai/A_plate/A_15.png'); oa = ink(A)
    cv2.imwrite('/tmp/inkA.png', np.hstack([A[640:1170,90:440], oa[640:1170,90:440]]))
