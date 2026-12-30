"""C1-C4 (Ruby's hand on Mike's shoulder): his pictures are Gemini's top on our bottom, cut at y 900; the suit's lines are led to our own picture's lines above the cut (one flow, no painting) -> c/ok_C1-4.png"""
import cv2, numpy as np
b = cv2.resize(cv2.imread("art/base.png"), (1152, 2048), interpolation=cv2.INTER_AREA); H, W = 2048, 1152; X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
for i, y0 in ((1, 790), (2, 868), (3, 860), (4, 780)):
    c = cv2.imread(f"c/C{i}.png"); t = b.copy(); t[900:] = c[900:]                       # below the cut every C is the same picture
    g = lambda x: cv2.GaussianBlur(cv2.cvtColor(x[740:900], cv2.COLOR_BGR2GRAY), (0, 0), 1.2)
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0); f = d.calc(g(t), g(c), None)   # from our picture to his
    F = np.zeros((H, W, 2), np.float32); F[740:900] = cv2.GaussianBlur(f, (0, 0), 3)
    w = np.clip((Y - y0) / (892. - y0), 0, 1); w = w * w * (3 - 2 * w); w[900:] = 0
    q = cv2.remap(c, X + F[..., 0] * w, Y + F[..., 1] * w, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); k = np.clip((Y - 872) / 24., 0, 1)[..., None]; k[900:] = 1; o = (q * (1 - k) + t * k).astype(np.uint8); o[900:] = c[900:]; cv2.imwrite(f"c/ok_C{i}.png", o)
