"""THE BIG BANG (episode 17): 9.1, smoke settles on the gold throne and the APPROVED page drifts onto its seat, for Runway (plan v1, priority 2).

Sofía's hands: row `sofia_hands` (both Gemini cut-outs at rest, red manicure; the rig's hands off). The work frame: W, Sofía at sofia_w drawn at 2x through the canon in her own pass, laid
over the room drawn in its own process (bb_after91's method). Gemini then adds the soot, the smoke and the page in the air.

  python3 bb_after91.py work   ->  ../the-big-bang/runway/after91/work_9_1.png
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
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "after91")
SID, CAM = "9.1", "W"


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
    import rv_props                      # first: it runs da_arms.setup(), which must come before the canon's hands
    import canon_enforce as ch
    ch.setup()
    import canon_hands
    os.makedirs(OUT, exist_ok=True)
    cam = P.CAMS[CAM][0]
    cast = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(cast); c.scale(2, 2); k = kit.Ctx(c, 0)
    c.save(); R.view(c, *cam)
    with canon_hands.people():
        x, f, sc = P.M["sofia_w"][0], P.M["sofia_w"][1], 0.47
        import hands_ps as hp                                # row sofia_hands (Gemini, 15 Dec): the rig's own hands off,
        import ctm_big_hands as bh                           # both cut-outs laid at the wrists (Tomas 19 Dec: "manikiūras")
        keep = hp.draw
        hp.draw = lambda *a, **kw: None
        try:
            rv_props.sofia_ceo(k, x, f, sc, "stand", "knowing", look=(0, 0))
        finally:
            hp.draw = keep
        bh._paste(k, "sofia", x, f, sc)
    c.restore()
    import subprocess
    rp = os.path.join(OUT, "_room_9_1.png")
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rp], check=True)
    s = cairo.ImageSurface.create_from_png(rp)
    c = cairo.Context(s); c.set_source_surface(cast, 0, 0); c.paint()
    p = os.path.join(OUT, "work_9_1.png"); s.write_to_png(p); print("wrote", p)


if __name__ == "__main__":
    if sys.argv[1:] == ["work"]:
        work()
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
