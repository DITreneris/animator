"""One still (audit 11:14, Tomas "A"): the first shove, he does not fit. The head's top is in the gap the bar gives, pressed thin; the rest bulges under the screen; Pam leans into it.   python3 ny_sheet_v15_nofit.py <out.png>"""
import sys; OUT = sys.argv[1]; sys.argv = ["x", "/dev/null", "1080"]
import ny_sheet_v15_shake as Q, cv2, numpy as np, math
M = Q.M; DENT = 50.; N = 5
def nofit(n=N, dent=DENT, up=-6., lean=.10, qb=1.22, dl=20, dr=24):
    d = M.D("R", n); x1 = 440 - dent; bx, wx = M.GX + M.G * 2 * x1, M.GX + M.G * 2 * 440; ye_f = M.GY + M.G * 2 * (M.V.TY + M.V.TH - 6)          # the bar's end, the wall, the track's lower edge (film px)
    hc = ((bx + wx) / 2, ye_f + up); T = M.pin(d.head, hc, 0.); ye = (ye_f - T[1][2]) / M.SS; qt = (wx - bx) / (2 * d.hw * M.SS); g = M.ap(T, d.grip); f = (g[0] / 2, g[1] / 2)
    lay = d.draw(T, dl, dr, q=d.wedge(qt, qb, ye)); print("gap %.0f px, head %.0f px, top pressed to %.2f; fist" % (wx - bx, 2 * d.hw * M.SS, qt), f)
    return Q.scene(f, lay, x1=x1, words="2027", look=(1, -.75), lean=lean)
if __name__ == "__main__":
    a = nofit(); z = cv2.resize(a[330:1290, 330:1080], (1500, 1920), interpolation=cv2.INTER_CUBIC); cv2.imwrite(OUT, np.hstack([a, np.full((1920, 20, 3), 245, np.uint8), z])); cv2.imwrite("/tmp/k7/z.png", cv2.resize(a[380:1200, 380:1080], None, fx=1.2, fy=1.2))
