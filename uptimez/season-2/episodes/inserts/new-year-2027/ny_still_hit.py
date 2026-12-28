"""The hit, from Tomas's own don_hit_gemini (one whole Don, head flattened by the bar): the bar runs almost to the end, 99.9% only now.   python3 ny_still_hit.py <n> <out.png>"""
import sys; A = sys.argv[1:]; sys.argv = ["x", "/dev/null"]
import ny_still_don09 as D, cv2, numpy as np, cairo, kit
S, V, F, CH = D.S, D.V, D.F, D.CH; SC = .92
def place(k, ax, ay, bx, by): M = np.float32([[SC, 0, bx - SC * ax], [0, SC, by - SC * ay]]); return cv2.warpAffine(k, M, (1080, 1920), flags=cv2.INTER_AREA)
def skin_right(n):
    """the head's right outline at brow height, before the eyes and the arm"""
    a = cv2.imread(f"don_hit_gemini/Don_{n:02d}.png").astype(int); r = np.abs(a[372:380, 670:900] - a[600, 675]).sum(2).min(0) < 70; return 670 + int(np.where(r)[0].max())
def scene(lay, x1, pc):
    b = S.room(V.CAM); c = cairo.Context(b); c.scale(2, 2); k = kit.Ctx(c, 0); S.soft(c, 400, 806 + CH, 104, .17); S.chair(k, 492, 782 + CH, V.s, "neutral", -1.50)
    S.text(c, "2027 LOADING", (V.X0 + V.X1) / 2, 147, 42, (.122, .165, .267), w=11, track_=.05, word=.12); V.track(c); F.bar(c, x1)
    if pc: F.F1.word(c, pc, 200, V.TY + V.TH / 2 + 27, 82, S.INK, 1, (1, .97, .88), 9, track_=.02)
    D.paint(c, lay, 0, 0); b.flush(); return S.arr(b)[..., :3].copy()
def hit(n, k=None):
    k = D.key(cv2.imread(f"don_hit_gemini/Don_{n:02d}.png")) if k is None else k; w = (skin_right(n) + 6 - 661) * SC; print(n, "head px", w, "fill", (892 - w - 68) / 824)
    return scene(place(k, 661, 345, 892 - w, 366), (892 - w) / 2 + 1, "99.9%")
if __name__ == "__main__": cv2.imwrite(A[1], np.hstack([hit(int(n)) for n in A[0].split(",")]))
