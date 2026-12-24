"""Vote for Cain: the cover, F (Tomas, 24 Dec 06:37: "we take the poster, but take the woman out of it"): D without Suzan, the candidate alone, in the middle and bigger.
    RW=/tmp/rw E02_CUT=... python3 cover_cain_v3.py -> covers/cover_cain_F_v3.png + checks"""
import os, cv2, numpy as np
import cover_cain_v2 as C2, wom_cain_ad_v7 as Y7
C1, A, HC = C2.C1, C2.A, C2.HC;


def mike():
    """his bust from the sheet: the frayed tip of the wave gets one smooth line, the suit goes on down in flat colours."""
    s = C1.SOT.copy(); bg = s[1000, 460].astype(int); Y = np.arange(1036, 1152); xr = np.float32([np.nonzero(np.abs(s[y, 380:460].astype(int) - bg).max(1) > 60)[0].max() + 380 for y in Y]); q = np.poly1d(np.polyfit(Y - 1094., xr, 5))(Y - 1094.) - 3.2
    for y, x in zip(Y, q):
        r = s[y, 400:int(x) + 1]; d = np.nonzero(r.max(1) < 120)[0]; d = d[d > len(r) - 14]
        if len(d):
            r[d[0] - 1:] = r[max(0, d[0] - 3)]                                      # hair up to the new line
        s[y, int(x) + 1:462] = bg

    def f(c):
        c.move_to(q[0], Y[0]); [c.line_to(x, y) for x, y in zip(q[1:], Y[1:])]; c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(.20, .13, .13); c.set_line_width(6.2); c.stroke()
    s = A.ink(s, f) if s.shape[:2] == (1920, 1080) else Y7.ink_any(s, f); c = C1.SU.trim(C1.SU.PT.cut(s, 20, 985, 470, 1498, 9))[:-12]; t = c[-1:].copy(); t[0, :, :3] = np.dstack([cv2.medianBlur(t[..., i], 1).reshape(1, -1) for i in range(3)])[0]; w = t.shape[1]; u = np.repeat(t, 5, 0); u = cv2.bilateralFilter(np.ascontiguousarray(np.repeat(u[..., :3], 5, 0)), 21, 28, 9)[12:13]; t[..., :3] = u; return np.vstack([c, np.repeat(t, 700, 0)])


C2.mike = mike
suzan, C1.suzan = C1.suzan, None; _put = C1.put


def poster():
    st = C2.sticker; seen = []

    def put(im, c, z, cx, top):
        seen.append(1); return _put(im, c, 1.95, 569, 738) if len(seen) == 1 else im
    C1.put, C1.suzan = put, lambda n: suzan(n)
    try:
        return C2.poster(False)
    finally:
        C1.put, C1.suzan = _put, suzan


if __name__ == "__main__":
    im = poster(); cv2.imwrite(os.path.join(C2.OUT, "cover_cain_F_v3.png"), im); HC.checks("cain_F", im); cv2.imwrite("/tmp/Vote_for_Cain_virselis_F.png", im)
