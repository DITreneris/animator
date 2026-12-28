"""Tomas's own 16 frames "Pam holds Don" (don_curl_gemini/PamDon_NN, drawn at film size on our work frame): only Don is taken. Pam, her arm and fist are cut away (ours are drawn in their place), the microphone is off. FIST = where her fist's grip point is in those frames (film pixels)."""
import cv2, numpy as np
FIST = (466.7, 1050.4); PAM = (140., 856.); MASK = [None]; YY, XX = np.mgrid[0:1920, 0:1080]; _c = {}                 # their Pam is our rig at px 140, feet 856, the grip arm at its own turn; her fist's centre
def don(n):
    if n in _c: return _c[n]
    a = cv2.imread(f"don_curl_gemini/PamDon_{n:02d}.png"); f = a.astype(np.float32); g = np.clip(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), 0, 255)
    # the microphone: its black cap at the far right and the boom from it down to the ear cup
    skin = np.abs(f - [168, 197, 246]).sum(2) < 60; cap = (f.max(2) < 75) & (XX > 760) & (YY < 1130) & (g < 30)
    n_, l, st, ce = cv2.connectedComponentsWithStats(cv2.morphologyEx(cap.astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))); j = 1 + int(np.argmax(st[1:, 4])); cx_, cy = int(ce[j][0]), int(ce[j][1])
    mic = np.zeros(a.shape[:2], np.uint8); cv2.circle(mic, (cx_, cy), 34, 1, -1); cv2.polylines(mic, [np.int32([(cx_, cy), (cx_ - 30, cy + 52), (cx_ - 80, cy + 92), (cx_ - 122, cy + 108)])], False, 1, 40)
    pam = MASK[0]                                                                # our own Pam drawn at their place: exactly what is hers
    q = 1 - np.clip(g / 200, 0, 1); q = np.clip(q * 1.4 - .4, 0, 1); hr = int(np.where(skin[cy:cy + 130].any(0))[0].max()); neutral = (f.max(2) - f.min(2) < 34) & (f.mean(2) < 135); q[(mic > 0) & ~skin & (XX > hr + 8) & (neutral | (g > 0))] = 0; q[(mic > 0) & (XX > hr + 30)] = 0; q[pam] = 0
    f[..., 1] = np.where(g > 0, np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2])), f[..., 1]); k = np.dstack([f * q[..., None], 255 * q]).clip(0, 255).astype(np.uint8)
    al = (k[..., 3] > 90).astype(np.uint8); m, lb, s2, _ = cv2.connectedComponentsWithStats(al); k[np.isin(lb, [i for i in range(1, m) if s2[i, 4] < 1200])] = 0
    _c[n] = k; return k
don.fist = {}
def place(n, fist, deg=0., sx=1., sy=1., s=1., pivot=None):
    """his layer with the frame's fist point on `fist` (film px), turned about it; sx, sy: squash and stretch about the fist"""
    c, si = np.cos(np.radians(deg)), np.sin(np.radians(deg)); A = np.array([[c, -si], [si, c]]) @ np.diag([sx * s, sy * s]); k = don(n); P = np.array(pivot or FIST); M = np.float32(np.hstack([A, [[fist[0] - A[0] @ P], [fist[1] - A[1] @ P]]]))
    return cv2.warpAffine(k, M, (1080, 1920), flags=cv2.INTER_LINEAR)
