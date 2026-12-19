"""THE BIG BANG (episode 17): the burst (8.1 + 8.3) for Runway, step by step (Tomas 19 Dec: "darom pirmą prioritetą iš
eilės, žingsnis po žingsnio"; plan: the-big-bang-runway-plan-v1.md).

  8.1  B2, the machine alone on Pam's desk, the dial in the red: no person, no hand. The key is our set at 2x
       (1080x1920, the board draws it at 540): Runway makes it burst from this first frame.
  8.3  CAM 1 of the CCTV: the 16:9 work frame of the room (shots/gemini/work_cctv_16x9_work.png); Runway blows the room
       from it; the CCTV layout (two feeds, labels) stays ours and takes the take as CAM 1.

  python3 bb_burst.py keys   ->  ../the-big-bang/runway/burst/key_8_1.png, key_8_3_cam1.png
"""
import os
import sys
import shutil
import cairo
import kit
import bb_shots as P
import rv_set_bp as S

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "burst")


def still2x(cam, out=None):
    """S.still at 2x: the same scene drawn into a 1080x1920 surface"""
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920)
    c = cairo.Context(s); c.scale(2, 2)
    k = kit.Ctx(c, 0)
    c.set_source_rgb(1, 1, 1); c.paint()
    S.scene(k, cam)
    return s


def key_8_1():
    cam = P.CAMS["B2"][0]
    P.MACHINE["8.1"] = "red"
    keep, kv2, kst, kstill = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE), S.still
    S.pam = lambda k: None
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="red")
    S.still = still2x
    try:
        s = P._still_with_cord(cam, "8.1")
    finally:
        S.pam, S.PROPS_V2[0], S.still = keep, kv2, kstill
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    s.write_to_png(os.path.join(OUT, "key_8_1.png"))


def keys():
    os.makedirs(OUT, exist_ok=True)
    key_8_1()
    shutil.copyfile(os.path.join(P.GEM, "work_cctv_16x9_work.png"), os.path.join(OUT, "key_8_3_cam1.png"))
    print("wrote", OUT)


if __name__ == "__main__":
    if sys.argv[1:] == ["keys"]:
        keys()
