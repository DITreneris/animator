# 2.5 on the new set: Sofía's palm (Gemini) laid on ctm_2.5n_plain; old-set pixels under the cut come from the new render
import cv2, numpy as np
P = "gemini/received_17dec/palm/"
a = cv2.imread(P + "palm_2_5_aligned.png"); m = cv2.imread(P + "palm_2_5_mask.png", 0)
old = cv2.imread("stills/ctm_2.5_plain.png"); old = cv2.resize(old, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
new = cv2.resize(cv2.imread("stills/ctm_2.5n_plain.png"), (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
b, g, r = [c.astype(int) for c in cv2.split(a)]
leaf = ((g > r + 15) & (g > b + 5)).astype(np.uint8) * 255          # the old set's plant, behind her arm
leaf = cv2.dilate(leaf, np.ones((9, 9), np.uint8))
mm = cv2.bitwise_and(m, cv2.bitwise_not(leaf))
f = cv2.GaussianBlur(mm, (0, 0), 1.5).astype(np.float32)[..., None] / 255
o = (a * f + new * (1 - f)).astype(np.uint8)
cv2.imwrite("stills/ctm_2.5n_palm.png", o); cv2.imwrite(P + "palm_2_5_mask_new.png", mm)
