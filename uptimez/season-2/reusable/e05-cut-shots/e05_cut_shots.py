"""Shots cut from E05 *Mentioned*, kept whole for another episode (Tomas, 24 Dec: "kitus kadrus perkeliam i reusable kitai serijai").
  import e05_cut_shots as X;  im = X.draw(shot, u, t)      1080x1920 BGR; u: seconds into the shot; t: film time (the lines start at X.SAY[...])
  python3 e05_cut_shots.py                                  writes keys.png, one tile per shot
The drawing uses E05's own stills module (rigs, Gemini hands, faces), so a change there shows here too."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); E05 = os.path.join(HERE, "../../episodes/05-mentioned"); sys.path.insert(0, E05); _a, sys.argv = sys.argv, ["x"]
import e05_rough_v1 as R
from e05_rough_v1 import S, SP, GA, TV, NOTV, H, W, TF, np, cv2, ease, bl, said, sf, LP
sys.argv = _a
# shot: its length in E05 draft v5 / v7; the lines' starts inside it
LEN = {"6c": 1.2, "9": .65, "10a": 1.1, "10b": 1.8, "10c": 1.6, "10d": 1.55, "11": 1.1}; AT = {}; _t = 0
for _n, _d in LEN.items(): AT[_n] = _t; _t += _d
SAY = {"10a_don": AT["10a"] + .18, "10c_don": AT["10c"] + .35, "10d_robot": AT["10d"] + .16}
V = {n: sf.read(os.path.join(E05, "voices", n + ".wav")) for n in SAY}; LP.SAID.update({"10a_don": ["Any more?"], "10c_don": ["Great lighting."]}); R.SAY.update(SAY); R.V.update(V); lips = R.lips


def draw(n, u, t=None):
    t = AT[n] + u if t is None else t
    if n == "11": return R.draw("11", u, t)                                   # Don's second blow, full frame (in E05 it plays on Dr. Otto's TV)
    if n == "6c":                                                            # the pause: the robot holds the page up, proud; Don sees the empty box; nobody says anything
        q = ease((u - .42) / .22); x, f, z, z0 = 268, 500, .62, S.CU.ROBOT[2]; return SP.render((209, 382, 2.6), NOTV, [S.don(96 if u < .42 else 91, x=146, mark=False), lambda k: GA.armless_only(k, "robot", x, f, z, None, (-.8 * q, .9 * q), head_rot=-.16 * q, head_dx=-6 * q), lambda k: S.contract(k.c, x - 37 * z / z0 - 58, f - 66 * z / z0 + 18, 58, 76, head=22), lambda k: GA.lay(k, "robot", "~sheet/rest", x, f, z)])
    if n == "9":
        q = ease((u - .15) / .3); x, f, s = S.CU.ROBOT; return SP.render((256, 366, 5.0), NOTV, [lambda k: GA.armless_only(k, "robot", x, f, s, None, (.8 * q, .95 * q), head_rot=.18 * q, head_dx=8 * q), lambda k: S.contract(k.c, x + 37, f - 49, 29, 35, head=11), lambda k: GA.lay(k, "robot", "rest/sheet", x, f, s)])
    if n in ("10a", "10c"):
        C = (199, 352, 3.55); v = n + "_don"; ro = S.robot(None, (-1, 0)) if n == "10a" else S.robot(1.5, (-1, 0), (372, 900), 1.0); lean = 7 * ease(u / .4) if n == "10c" else 0; dn = t > SAY[v] + len(V[v][0]) / V[v][1]; f = (114 if dn else 96) if n == "10a" else (98 if dn else 99); im = SP.render(C, TV, [ro, S.don(f, x=160 + lean, say=lips(v, t), wink=bl(u, .94) if n == "10a" else bl(u, .10))])
        return said(im, v, t, "Any more?" if n == "10a" else "Great lighting.", S.to540((160 + lean, 318.8 + .90 * 24.15), C))
    if n == "10b":
        im = cv2.resize(S.CC.cctv(min(u, 1.68), S.BS), (W, H), interpolation=cv2.INTER_LINEAR)
        if u < .17 or .98 < u < 1.08:                                        # the signal catches: rows slip, a pale bar
            g = np.random.default_rng(int(t * TF)); y = 0
            while y < H: h = int(g.integers(24, 170)); im[y:y + h] = np.roll(im[y:y + h], int(g.integers(-110, 110)), axis=1); y += h
        return im
    if n == "10d":
        C3 = (236, 356, 4.2); im = SP.render(C3, TV, [S.robot(1.6, at=S.AT, zoom=S.ZM, pose="shrug" if u > .16 else "rest")]); z = 1 + .10 * ease(u / 1.5); im = cv2.warpAffine(im, np.float32([[z, 0, (1 - z) * 540], [0, z, (1 - z) * 760]]), (W, H), flags=cv2.INTER_AREA); q = S.to540(S.HEAD["antenna"], C3); return said(im, "10d_robot", t, "Recipient: unknown.", ((q[0] - 270) * z + 270, (q[1] - 380) * z + 380), "antenna")


if __name__ == "__main__":
    P = [cv2.resize(draw(n, u), (300, 533), interpolation=cv2.INTER_AREA) for n, u in (("6c", .9), ("9", .5), ("10a", .4), ("10b", 1.4), ("10c", .7), ("10d", .8), ("11", .9))]; cv2.imwrite(os.path.join(HERE, "keys.png"), np.hstack(P))
