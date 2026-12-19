"""THE BIG BANG (episode 17): 9.3, Pam walks through the smoke spraying the extinguisher, for Runway (plan v1, priority 1).

Her hands: the library cell P-G10 (DITreneris/uptimez pic_hands/pam_gemini/library_v1/pam_library_G_moods.png: the
extinguisher held in two hands, one on the handle and lever on top, the other under the cylinder). A cell is a reference,
not a row: the hold is painted by Gemini on this shot's own work frame (the canon's way for a pose not cut out yet).

Step 1, the work frame: W, Pam at her mark pam_w (515), facing left (the spray goes left), drawn at 2x through the canon
in her own pass, laid over the room drawn in its own process (bb_exit's method).

  python3 bb_pam93.py work   ->  ../the-big-bang/runway/pam93/work_9_3.png
"""
import os
import sys
import cairo
import kit
import pt_room as R
import bb_shots as P
import rv_set_bp as S
import bb_burst

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "pam93")
SID, CAM = "9.3", "W"


def room(out):
    cam = P.CAMS[CAM][0]
    P.MACHINE[SID] = "destroyed"
    keep, kv2, kst, kstill = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE), S.still
    S.pam = lambda k: None
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="red")
    S.still = bb_burst.still2x
    try:
        s = P._still_with_cord(cam, SID)
    finally:
        S.pam, S.PROPS_V2[0], S.still = keep, kv2, kstill
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    s.write_to_png(out)


def work():
    import canon_enforce as ch
    ch.setup()
    import canon_hands
    import pam_mf
    os.makedirs(OUT, exist_ok=True)
    cam = P.CAMS[CAM][0]
    cast = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(cast); c.scale(2, 2); k = kit.Ctx(c, 0)
    c.save(); R.view(c, *cam)
    with canon_hands.people():
        pam_mf.pam(k, P.M["pam_w"][0], P.M["pam_w"][1], 0.62, "stand", "stare", (-1, 0))
    c.restore()
    import subprocess
    rp = os.path.join(OUT, "_room_9_3.png")
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rp], check=True)
    s = cairo.ImageSurface.create_from_png(rp)
    c = cairo.Context(s); c.set_source_surface(cast, 0, 0); c.paint()
    p = os.path.join(OUT, "work_9_3.png"); s.write_to_png(p); print("wrote", p)


if __name__ == "__main__":
    if sys.argv[1:] == ["work"]:
        work()
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
