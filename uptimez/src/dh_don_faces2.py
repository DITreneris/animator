"""DADDY'S HOME loop 2: Don's faces (plan step 3; Tomas 23 Dec: "don uzdeti placia israisku ivairove"). dh_don_faces' own way of laying
them; loop 1's map and files stay as they are, this loop's faces live in don_faces_l2/. The line of it: caught -> sold -> proud ->
false cheer -> dead stare -> triumph -> Mom's little boy -> "me!" -> cold sweat -> relief -> sick -> whistling -> undone.
No brows down to the nose anywhere (E16: read as anger). Left and right are the screen's: Father, Mom and the door are on his left."""
import os

import dh_don_faces as DF

DIR = os.path.join(DF.HERE, "..", "daddys-home", "don_faces_l2")
LIB = os.path.join(DF.HERE, "..", "..", "..", "uptimez", "the-blueprint", "rough_work", "pic_hands", "don_gemini", "library_v2", "faces", "cut")
# new pairs: (its eyes, its mouth), closed / half / open
NEW = {221: (37, 69), 222: (37, 70), 223: (37, 71), 224: (49, 49), 225: (49, 45), 226: (49, 47), 227: (45, 111), 228: (45, 45), 229: (45, 107), 230: (52, 72), 231: (52, 73), 232: (52, 74),
       233: (90, 72), 234: (90, 70), 235: (90, 71)}
CAUGHT, SELL, PROUD, CHEER, WIN, BOY, HURT = (221, 222, 223), (87, 88, 89), (75, 76, 77), (224, 225, 226), (227, 228, 229), (230, 231, 232), (233, 234, 235)
SHOTS = {"2.2": [(0, 119, 0), (0.17, CAUGHT, 0)], "2.3a": [(0, SELL, 0)], "2.3b": [(0, PROUD, 0)], "2.5": [(0, 118, 1)], "2.5'": [(0, 118, 1), (0.25, 115, 0), (0.5, 93, 0)],
         "1.2": [(0, CHEER, 0)], "1.3b": [(0, 117, 0)], "1.3b'": [(0, 91, 0)], "3.5": [(0, WIN, 0)],
         "8.2'": [(0, BOY, 0)], "8.2''": [(0, HURT, 0)], "8.2'''": [(0, 60, 0)], "8.3": [(0, 92, 0), (0.75, 34, 0), (1.16, 48, 0)], "8.4b": [(0, 94, 0)], "9.1r": [(0, 99, 1)],
         "9.4": [(0, 101, 1), (0.25, 96, 1)], "9.5''": [(0, 116, 1)], "10.2": [(0, 50, 0), (1.25, 72, 1), (2.4, 42, 0)], "10.3": [(0, 114, 1), (0.25, 113, 0)],
         "10.4a": [(0, 97, 0)], "10.4a'": [(0, 97, 0), (0.42, 37, 1), (1.1, 59, 0)], "10.5b": [(0, 64, 0)], "10.6b": [(0, 95, 0)], "10.6d": [(0, 119, 1), (0.25, 41, 0)],
         "11.1": [(0, 53, 0)], "11.2": [(0, 43, 0)], "PUSH": [(0, 43, 0)]}
SKIN = (0.96, 0.78, 0.66)
LAST = [None]


def install(build=False):
    DF.SHOTS.clear(); DF.SHOTS.update(SHOTS); DF.BLINKS.clear(); DF.COMPOSED.update(NEW); DF.DIR = DIR
    if build:
        import json
        import shutil
        src = DF.E16; have = json.load(open(os.path.join(src, "faces.json"))); need = {x for v in SHOTS.values() for _, f, _m in v for n in (f if isinstance(f, tuple) else (f,)) for x in NEW.get(n, (n, n))}
        gone = sorted(x for x in need if str(x) not in have or not os.path.exists(os.path.join(src, "%d.png" % x)))
        assert not gone or os.path.isdir(LIB), "no canon library beside this repo: %s" % gone
        if gone:                                             # E16 cut only what it used: the rest straight from the canon library
            tmp = os.path.join("/tmp", "dh_l2_cut"); shutil.rmtree(tmp, ignore_errors=True); shutil.copytree(LIB, tmp); DF.E16 = tmp
        DF.build()
    DF._M.clear(); DF._S.clear(); p0 = getattr(DF._paste, "_real", DF._paste)

    def paste(c, x, y, no, mirror, parts=("eyes", "mouth")):
        LAST[0] = (c.get_matrix(), x, y, no, mirror); p0(c, x, y, no, mirror, parts)
    paste._real = p0; DF._paste = paste


def again(c, part="mouth"):
    """the last face's mouth once more, over what the film drew on it (8.3's own line at the collar)"""
    if LAST[0]:
        m, x, y, no, mir = LAST[0]; c.save(); c.set_matrix(m); c.set_source_rgb(*SKIN); c.rectangle(x - 22, y + 11, 44, 22); c.fill(); DF._paste._real(c, x, y, no, mir, (part,)); c.restore()


if __name__ == "__main__":
    install(True); print(len(DF._M or {}), "built in", DIR, len(os.listdir(DIR)))
