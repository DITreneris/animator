"""E04 draft film v1, checks and sheets:  python3 e04_check_v1.py <film.mp4> <out dir>"""
import os, subprocess, sys, cv2, numpy as np
M, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True); cap = cv2.VideoCapture(M); F = []
while True:
    ok, f = cap.read()
    if not ok: break
    F.append(cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA))
CUT = [0, .5, 1.5, 3, 4.5, 7.5, 8.5, 10.5, 11.5, 12.5, 13.5, 14.5, 15, 17, 18, 19.5, 21, 22, 23, 24, 26]
def sheet(idx, cols, name):
    T = []
    for i in idx: q = F[i % len(F)].copy(); s = "%.2f" % (i % len(F) / 30.); [cv2.putText(q, s, (6, 22), 0, .65, c, w) for c, w in (((0, 0, 0), 4), ((255, 255, 255), 1))]; T.append(cv2.copyMakeBorder(q, 2, 2, 2, 2, cv2.BORDER_CONSTANT))
    while len(T) % cols: T.append(np.zeros_like(T[0]))
    cv2.imwrite(os.path.join(O, name), np.vstack([np.hstack(T[k:k + cols]) for k in range(0, len(T), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
idx = [round(k * 7.5) for k in range(112)]; sheet(idx[:56], 14, "lapas_4fps_1.jpg"); sheet(idx[56:], 14, "lapas_4fps_2.jpg")
R = [[round(c * 30) + 2 * k for k in range(-6, 6)] for c in CUT]
for n in range(3): sheet([i for r in R[n * 7:n * 7 + 7] for i in r], 12, "pjuviai_15fps_%d.jpg" % (n + 1))
for a, b, n in ((8.5, 10.5, "4.3_sutartis"), (13.5, 15, "5.2_iseina"), (19.5, 21, "7.1_tusinukas"), (24, 28, "10_pabaiga")): sheet(range(round(a * 30), round(b * 30), 2), 12, "juosta_%s.jpg" % n)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import e04_voices_v1 as V
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", M, "-ac", "1", "-ar", "24000", "-f", "f32le", "-"], capture_output=True, check=True).stdout; a = np.frombuffer(raw, np.float32)
for who, t0, t1 in (("don", 3.12, 4.24), ("passer", 15.36, 16.73)): print(who, [V.hear(a[int((t0 - x) * 24000):int((t1 + y) * 24000)]) for x, y in ((.05, .1), (.2, .25), (.4, .3))])
