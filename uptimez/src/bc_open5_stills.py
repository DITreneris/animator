"""THE BEST CANDIDATE, opening v5 proposal (13 Dec): stills only, for review. Nothing is rendered or re-cut.
The gag: the door opens, the camera waits at an adult's head height on an empty doorway, then tilts down to the
small one, hugging his CV. Frame 0 (the loop's join) is v4's, untouched. Everything is drawn with the film's own
set, rig and pose ("hug" + cv, as in v4's s_small_out); no new prop, no new hand.
  python3 bc_open5_stills.py OUT   -> OUT/open5_*.png and a 270 px contact strip"""
import os
import sys
import cairo
import bc_anim4 as A4

A = A4.A
B, S = A.B, A.S
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
DX = S.POS["door"]
DOOR_FEET = S.FLOOR_Y + 52                    # where Mom stands in the doorway (a_mom_door), so the same mark
HEAD_CAM = (DX, S.FLOOR_Y - 345, 3.4)    # an adult face height on the doorway, framed tight; his hair stays below
LOW_CAM = (DX + 55, DOOR_FEET - 125, 2.2)     # the tilt's end: the small one, feet to the top of the CV


def cam_at(u):
    e = A.ease(u)
    return tuple(a + (b - a) * e for a, b in zip(HEAD_CAM, LOW_CAM))


def small_in_door(k, face="hopeful", look=(0.6, -0.5)):
    feet0 = S.FEET
    S.FEET = DOOR_FEET                        # B.small reads the floor mark at call time
    try:
        B.small(k, "hug", face, x=DX + 6, seated=False, cv=True, look=look)
    finally:
        S.FEET = feet0


def frame(name, cam, with_small, w=540):
    """Drawn the way bc_anim.draw() draws a drawing of the door shot (same base matrix, wall, boil 0, grain)."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, w * 16 // 9)
    c = cairo.Context(surf)
    A.CUR.update(t=0.5, tl=0.5, d=1.0, u=1.0, name="s_door", push=0.0, shake=(0, 0))
    c.save(); c.scale(w / 540.0, w / 540.0)
    c.rectangle(0, 0, 540, 960); c.clip()
    m = c.get_matrix(); m.invert(); B._BASE[0] = m
    B.HEADS.clear()
    for v in B.QA.values():
        v[:] = []
    c.set_source_rgb(*A.kit.WALL); c.paint()
    k = A.kit.Ctx(c, 0)

    def d():
        S.backdrop(k, 0.9, "idle")
        if with_small:
            small_in_door(k)
    B.world(k, cam, d)
    A.kit.grain(k, 0.05)
    c.restore(); surf.flush()
    path = os.path.join(OUT, "open5_%s.png" % name)
    surf.write_to_png(path)
    return path


if __name__ == "__main__":
    A.load_pushes()
    os.makedirs(OUT, exist_ok=True)
    A.still(0.0).write_to_png(os.path.join(OUT, "open5_a_frame0.png"))
    frame("b_empty_door", HEAD_CAM, True)        # he is there, below the frame: the doorway reads empty
    frame("c_tilt_mid", cam_at(0.5), True)
    frame("d_tilt_end", LOW_CAM, True)
    A.still(4.0).write_to_png(os.path.join(OUT, "open5_e_climb_v4.png"))
    print("ok")
