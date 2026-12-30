"""One Ruby in colour (Tomas, 30 Dec, 07:28): her hair and lips as in the canon library (ruby_R09) on every sofa drawing, whatever tint its Gemini sheet gave them."""
import cv2, numpy as np
from functools import lru_cache
import face_v1 as FC
HAIR, LIPS = np.float32([45, 71, 157]), np.float32([72, 34, 150]); X = 524
def big(m, least, ok=lambda x, y: True):
    """only whole areas of the colour: not a line of shade under the nose, not the outline of a finger"""
    k, L, S, C = cv2.connectedComponentsWithStats(np.uint8(m)); return np.isin(L, [q for q in range(1, k) if S[q][4] >= least and ok(*C[q])])
def masks(a, n):
    h = cv2.cvtColor(a, 40).astype(int); H, S, V = h[..., 0], h[..., 1], h[..., 2]
    hair = (((H <= 13) & (S > 138)) | ((H >= 177) & (S > 150))) & (V > 92); hair[:, :X] = 0; hair[1530:] = 0; x, y, w, hh, _ = FC.nose(n); x = 850 if n in ("q6", "q7", "q8") else x     # turned heads: the nose finder reads her cheek there
    hair = big(hair, 40, lambda cx, cy: cy < y - 75 or (cx < x - 95 and cy < 1040)) | big(hair, 700, lambda cx, cy: not (abs(cx - x - 20) < 120 and y - 75 <= cy < y + 60)); bot = y + hh; lips = (H >= 158) & (H <= 178) & (S > 85) & (V > 118); lips[:bot] = 0; lips[bot + 135:] = 0; lips[:, :x - 60] = 0; lips[:, x + 210:] = 0
    return hair, big(lips, 25, lambda cx, cy: cx > x - 12)                                 # never the wine in her glass
def tint(a, m, to):
    if m.sum() < 60: return a
    k = cv2.GaussianBlur(np.float32(m), (0, 0), .8)[..., None]; return (a * (1 - k) + np.clip(a * (to / np.maximum(np.median(a[m], 0), 1)), 0, 255) * k).astype(np.uint8)
BEFORE = FC.frame
@lru_cache(None)
def frame(n): a = BEFORE(n); hair, lips = masks(a, n); return tint(tint(a, hair, HAIR), lips, LIPS)
