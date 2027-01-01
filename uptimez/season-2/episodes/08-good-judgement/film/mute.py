import sys; sys.argv = ["x"]
import film as M, cv2, numpy as np, os
M.STR.clear(); M.BAL.clear(); os.makedirs("/tmp/e08_mute", exist_ok=True); L = []
for n, i in enumerate(range(-M.N0, M.NF, 6)):
    x = cv2.resize(M.frame(i), (270, 480), interpolation=cv2.INTER_AREA)[40:410]; x = x.copy(); cv2.putText(x, "%d  %.2fs" % (n + 1, (i + M.N0) / 24), (4, 14), 0, .42, (0, 0, 255), 1); L.append(x)
k = 24
for s in range(0, len(L), k):
    b = L[s:s + k]; b += [b[0] * 0] * (k - len(b)); cv2.imwrite("/tmp/e08_mute/sheet_%d.jpg" % (s // k + 1), np.vstack([np.hstack(b[r:r + 6]) for r in range(0, k, 6)]))
print(len(L))
