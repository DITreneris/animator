"""How big is it on a phone (31 Dec, Tomas: "ar ismatuoti zmogeliukai, kokio dydzio ekrane")? No gate asked before: hands, motion, bubbles and
loudness were measured, never the size. Read off the finished picture, by skin colour: the widest run of the biggest patch of that person's skin
that is a face (wide and tall alike). A phone's picture is about 68 mm wide: 1 % of the width is 0.68 mm.
  FACE   the speaker's face under 30 % of the width (20 mm)
  FLOOR  the bottom of the picture (y 62-75 %, above the app's caption) is floor and legs, nobody's body"""
import numpy as np, cv2
SKIN = dict(don=(246, 199, 171), pam=(255, 220, 168), mom=(226, 178, 150), client=(231, 175, 139), father=(238, 196, 170))
MM = 68.0; FACE = 30.0


def face(path, who, tol=16):
    im = cv2.imread(path)[..., ::-1]; im = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA); m = (np.abs(im.astype(int) - SKIN[who]).max(2) < tol).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); best = 0
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if .5 < w / h < 1.9 and a > .45 * w * h:
            best = max(best, w)
    return 100.0 * best / 540


def check(path, who):
    f = face(path, who); return f, ([] if f >= FACE else ["FACE %s %.0f %% of the width, %.0f mm on a phone (needs %.0f mm)" % (who, f, f * MM / 100, FACE * MM / 100)])
