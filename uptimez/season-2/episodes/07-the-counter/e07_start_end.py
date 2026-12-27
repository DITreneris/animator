"""E07 shots 8a-8c: the start picture for Gemini, Pam and Father at one screen, two fingers. Father = his rig without arms + his own Gemini arms (library D, cell 2,2), drawn flat in the rig's colours.
His right hand points to his own right, so its palm side is to us, like Pam's left (Tomas, 27 Dec 15:13).
  python3 e07_start_end.py   -> gemini/3_end_start.png"""
import sys; sys.argv = ["x", "/tmp/e07"]
import e07_start_hands as HN, cv2, os, numpy as np, cairo, math
P, GA, SP, S, kit = HN.P, HN.GA, HN.SP, HN.S, HN.P.kit
import dh_cast as DC
F = SP.bs.BACK; CAM = (769, 292, 2.52); TV = HN.TV; PAM = 700; LAP = (768, S.DESK + 2, .92); DAD = dict(x=837, feet=F + 4, s=.58); DOWN = 35
ARM = {"point": ([(12, 446), (130, 444), (180, 434), (250, 466), (425, 471), (466, 486), (489, 525), (472, 566), (420, 588), (245, 592), (200, 622), (130, 630), (88, 585), (78, 512), (16, 512)], (445, 528)),
       "hang": ([(772, 520), (788, 482), (830, 468), (868, 488), (884, 560), (948, 925), (982, 1060), (966, 1135), (880, 1156), (842, 1112), (842, 1000), (852, 935), (790, 650)], (830, 520))}; U = 4.85; _C = {}


def arm(name):
    if name not in _C:
        q = cv2.imread(os.path.join(GA.PIC, "father_gemini/library_v1/father_library_D_basic.png"))[312:628, 312:628]; u = cv2.GaussianBlur(cv2.resize(q, None, fx=8, fy=8, interpolation=cv2.INTER_CUBIC), (0, 0), 2.4).astype(int); B, G, R = u[..., 0], u[..., 1], u[..., 2]
        m = np.zeros(u.shape[:2], np.uint8); cv2.fillPoly(m, [np.array(ARM[name][0]) * 2], 1); skin = (R > 190) & (R - B > 34) & (G > 120) & (m > 0); vel = (R > 84) & (R - G > 58) & (G < 60) & (m > 0); fill = (skin | vel).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(fill); fill = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 1500]).astype(np.uint8); E = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
        reg = cv2.dilate(cv2.morphologyEx(np.pad(fill, 60), cv2.MORPH_CLOSE, E(41)), E(37))[60:-60, 60:-60]; sm = lambda a, r: np.clip((cv2.GaussianBlur(a.astype(np.float32), (0, 0), r) - .5) * 2.2 + .5, 0, 1)
        A, f, sk = sm(reg, 2.2)[..., None], sm(fill, 1.6)[..., None], (cv2.dilate((skin & (fill > 0)).astype(np.uint8), E(5)) > 0)[..., None]; col = lambda t: np.array(t[::-1]) * 255
        _C[name] = np.ascontiguousarray((np.dstack([(col(kit.INK) * (1 - f) + (col(DC.SKIN_F) * sk + col(DC.VELVET) * (1 - sk)) * f) * A, A * 255])).clip(0, 255).astype(np.uint8))
    return _C[name]


def lay(k, head, name, turn=0.0):
    a = arm(name); s = DAD["s"]; px, py = ARM[name][1]; c = k.c; c.save(); c.translate(head[0] + (px - 632) / U * s, head[1] + (py - 262) / U * s); c.rotate(turn); z = s / U / 2; c.scale(z, z)
    c.set_source_surface(cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]), -px * 2, -py * 2); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint(); c.restore()


HEAD = {}
def dad(k, look=(-.7, .6)):
    with GA.armless():
        keep, DC.RING_ON[0] = DC.RING_ON[0], False
        try: HEAD["at"] = DC.father(k, DAD["x"], DAD["feet"], DAD["s"], look=look)["head"]
        finally: DC.RING_ON[0] = keep
    lay(k, HEAD["at"], "hang"); s = DAD["s"]; DC.ring(k, HEAD["at"][0] + (942 - 632) / U * s, HEAD["at"][1] + (1050 - 262) / U * s, .5 * s)


def picture():
    HN.left_points(); HN.LAP = LAP
    return SP.render(CAM, TV, [lambda k: S.laptop(k.c, *LAP, "", ""), lambda k: HN.mug(k, 722, S.DESK + 8), lambda k: GA.lay(k, "pam", "type/press", PAM, F, .62), lambda k: lay(k, HEAD["at"], "point", -math.radians(DOWN))],
                     behind=[lambda k: GA.armless_only(k, "pam", PAM, F, .62, "stare", (.7, .6)), dad])


if __name__ == "__main__": cv2.imwrite(os.path.join(P.HERE, "gemini/3_end_start.png"), picture())
