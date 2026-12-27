"""E07 shot 6a: the start picture for Gemini, Don beside Pam's desk, every hand drawn already (process page, order 1). The screen is empty: the count is ours.
  python3 e07_start_hands.py   -> gemini/2_hands_start.png"""
import sys; sys.argv = ["x", "/tmp/e07"]
import e07_props_v2 as P, cv2, os, da_cups, numpy as np
S, GA, SP = P.S, P.GA, P.SP; F = SP.bs.BACK; CAM = (678, 292, 2.82); TV = (P.TV[0], P.TV[1] - 200, P.TV[2]); LAP = (771, S.DESK + 2, .92); PAM = 696; DON = dict(x=618, feet=F + 4, s=.60)
_face = S.face_on


def left_points():
    """Pam's left hand at the screen (Tomas, 27 Dec 15:13): pointing to her own left, its palm side is to us, so the thumb and the curled fingers show.
    The sheet's `press` cell shows a back of a hand there (a right hand turned round). This is the sheet's own pointing right hand (cell 2,2), mirrored, in the same sleeve."""
    o = GA.arms("pam", "press")[0]; a = o[1]
    if a.flags.writeable is False or getattr(left_points, "done", False): return
    left_points.done = True; z = GA.UP; q = cv2.imread(os.path.join(GA.PIC, GA.SHEET["pam"]))[428:492, 317:384][:, ::-1]
    u = cv2.GaussianBlur(cv2.resize(q, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC), (0, 0), z * .33).astype(int); B, G, R = u[..., 0], u[..., 1], u[..., 2]; L = (B + 2 * G + R) // 4
    skin = np.pad(((R > 205) & (R - B > 30) & (G > 145)).astype(np.uint8), 40); n, lab, st, _ = cv2.connectedComponentsWithStats(skin); skin = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 150]).astype(np.uint8)
    E = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r)); reg = cv2.dilate(cv2.morphologyEx(np.pad(skin, 60), cv2.MORPH_CLOSE, E(45)), E(41))[60:-60, 60:-60]          # one even outline round the hand
    sm = lambda m, r: np.clip((cv2.GaussianBlur(m.astype(np.float32), (0, 0), r) - .5) * 2.2 + .5, 0, 1); A = sm(reg, 2.2)[..., None]; F = sm(skin, 1.6)[..., None]
    h = np.dstack([(np.array(P.kit.INK[::-1]) * 255 * (1 - F) + np.array([170, 220, 255]) * F) * A, A * 255]).astype(np.float32)
    M = cv2.getRotationMatrix2D(WRIST_IN, TILT, GROW); M[:, 2] += np.array(WRIST_AT) - WRIST_IN; H_ = cv2.warpAffine(h, M, (a.shape[1], a.shape[0]), flags=cv2.INTER_AREA)
    Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]]; (x0, y0), (x1, y1) = CUFF; side = (x1 - x0) * (Y - y0) - (y1 - y0) * (X - x0)          # > 0: the sleeve's side of the cuff
    sleeve = a.astype(np.float32) * np.clip(side / 170 / 2 + .5, 0, 1)[..., None] * 1.0; old = X < 1790; sleeve[old] = a[old]
    al = sleeve[..., 3:] / 255; a[:] = (sleeve + H_ * (1 - al)).clip(0, 255).astype(np.uint8)
    cv2.line(a, (1845, 1498), (1899, 1641), (*[int(v * 255) for v in P.kit.INK[::-1]], 255), 17, cv2.LINE_AA)


WRIST_IN = (208.0, 302.0); WRIST_AT = (1872.0, 1572.0); TILT = 14; GROW = 1.0; CUFF = ((1838, 1480), (1908, 1665))


def to_her(c, hx, hy, r, n):
    """78 looks to our left; she is on our right"""
    c.save(); c.translate(hx, 0); c.scale(-1, 1); c.translate(-hx, 0); _face(c, hx, hy, r, n); c.restore()


def don(k, pose="clasp", face=78):
    S.face_on = to_her
    try: S.don(face, pose=pose, mark=False, **DON)(k)
    finally: S.face_on = _face


def picture(pam="type/press", pose="clasp", say=("", ""), col=(.10, .62, .38), look=(.7, .5)):
    left_points()
    return SP.render(CAM, TV, [lambda k: S.laptop(k.c, *LAP, *say, col), lambda k: mug(k, 719, S.DESK + 8), lambda k: GA.lay(k, "pam", pam, PAM, F, .62)], behind=[lambda k: GA.armless_only(k, "pam", PAM, F, .62, "stare", look), lambda k: don(k, pose)])


def mug(k, x, y): c = k.c; c.save(); c.translate(x, y); da_cups.mug(k, 0, 0, .74, kind="mustard"); c.restore()


if __name__ == "__main__": cv2.imwrite(os.path.join(P.HERE, "gemini/2_hands_start.png"), picture())
