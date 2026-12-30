"""50c work frame: the pinching hand of 50b (cell 4) four times. Run from uptimez/season-2."""
import cv2, numpy as np
a = cv2.imread('gemini-orders/s2-wom04/results/50b_1_house_painter_only_cell4.jpg')
h, w = a.shape[:2]; e = w // 200
q = cv2.resize(a[h//2+e:h-e, w//2+e:w-e], (1024, 1024), interpolation=cv2.INTER_AREA)
cv2.rectangle(q, (0, 0), (1023, 1023), (30, 22, 20), 4)
cv2.imwrite('gemini-orders/s2-wom04/50c_artist_brush.png', np.vstack([np.hstack([q, q])] * 2))
