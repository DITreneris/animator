"""Raises for Everyone v5: every Don face in the repo on the TG Don (Tomas 13 Dec: "turim gi ivairiu don israisku").
The approved rigs each wrap kit.face_draw with their own faces and pass the rest down; chained, the TG rig can draw
them all: don_tg (TG), don_mf (Mandatory Fun), don_bc (BC), don_on (Onboarding), don_on5 (Noir 5), don_ss (Secret Santa,
shades off). Nothing of the rigs is edited: FACE_BANK() builds the chain; tg_canon/tg_anim5 can use it per shot.
  python3 tg5_don_faces.py -> ../raises-for-everyone/regress/tg5_don_faces.png"""
import contextlib
import os

import cairo
import numpy as np

import kit
from kit import Ctx

FACES = [("TG", ("smug", "grin", "laugh", "freeze", "drop", "chew", "bite_freeze", "deflated", "collapse")),
         ("MF", ("hero", "wink", "pout", "indignant", "snap", "panic", "panic_o")),
         ("BC", ("beam", "flat", "mortified", "obey", "sheepish")),
         ("ON", ("almost", "cynic", "frozen", "squint")),
         ("ON5", ("annoyed", "blow", "lost")),
         ("SS", ("showman",))]
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raises-for-everyone", "regress")


def chain(f):
    """kit.face_draw wrapped by the other rigs' faces (they fall through to the next for names not theirs)"""
    import don_on
    import don_on5
    import don_mf
    import don_bc
    import don_ss
    f = don_on._faces(f)
    f = don_on5._faces(f)
    f = don_mf._mf_faces(f, None)
    f = don_bc._faces(f, None)
    ssw = don_ss._faces(f, None, None)                 # shades None: no shades
    below = f

    def face(k, x, y, name, look, glasses=False, seed=0):
        if name != "showman":                          # don_ss draws its earpiece on every face: only showman
            return below(k, x, y, name, look, glasses=glasses, seed=seed)   # goes through it, without the earpiece
        e0 = don_ss.earpiece
        don_ss.earpiece = lambda *a, **kw: None
        try:
            return ssw(k, x, y, name, look, glasses=glasses, seed=seed)
        finally:
            don_ss.earpiece = e0
    return face


@contextlib.contextmanager
def bank():
    f0 = kit.face_draw
    kit.face_draw = chain(f0)
    try:
        yield
    finally:
        kit.face_draw = f0


def main():
    import cv2
    import tg_v5
    import don_tg as dt
    tg_v5.enable()
    cells = []
    try:
        for rig, names in FACES:
            for name in names:
                s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 200, 210)
                c = cairo.Context(s); c.set_source_rgb(0.93, 0.89, 0.82); c.paint()
                c.translate(100, 120); c.scale(1.5, 1.5); c.translate(-100, -205)
                with bank():
                    try:
                        dt.don(Ctx(c, 0), 100, 205 + 300 * kit.PEOPLE["DON"]["h"] - 60, 1.0, "stand", name,
                               look=(0, 0), seed=98)
                    except Exception as e:                 # a face that needs its own rig: listed, not hidden
                        print("FAIL", rig, name, e)
                s.flush()
                im = np.frombuffer(s.get_data(), np.uint8).reshape(210, 200, 4)[:, :, :3].copy()
                cv2.putText(im, "%s %s" % (rig, name), (4, 16), 0, 0.45, (0, 0, 200), 1)
                cells.append(im)
    finally:
        tg_v5.disable()
    rows = [np.hstack(cells[i:i + 8] + [np.full_like(cells[0], 255)] * (8 - len(cells[i:i + 8])))
            for i in range(0, len(cells), 8)]
    cv2.imwrite(os.path.join(OUT, "tg5_don_faces.png"), np.vstack(rows))
    print(len(cells), "faces")


if __name__ == "__main__":
    main()
