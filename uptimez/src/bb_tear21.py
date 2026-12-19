"""THE BIG BANG (episode 17): 2.1, Don tears up his own stretch of the yellow tape, for Runway (plan v1, priority 2).

The work frame: C (Father's camera), the room drawn in its own process at 2x; the cast in their own pass through the
canon: Don at "tear" standing (rest hands, `quiet`), Father at "chair1" unfolding his chair (E16 1.4b, canon).
Don's hands with the tape are a new job (no row, no library cell): Gemini paints them on this frame with Don's prompt
(don_gemini/don_sheet_D_edit_prompt.txt, his hands paragraph).

  python3 bb_tear21.py work   ->  ../the-big-bang/runway/tear21/work_2_1.png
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
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "tear21")
SID, CAM = "2.1", "C"


def room(out):
    cam = P.CAMS[CAM][0]
    P.MACHINE[SID] = "ok"
    keep, kv2, kst, kstill = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE), S.still
    S.pam = lambda k: None
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="green")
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
        if not os.environ.get("NO_FATHER"):                      # NO_FATHER=1: Don alone, for Gemini (19 Dec: it refused
            P._cast_fn("Father", "chair1", (1, 0))(k)           # the frame with Father); the back first
        import don_ps as dp                                     # Don with his canon front legs and shoes (rules-legs:
        import bp_leg_side as side                              # bp_leg_side.front, the still; the standing rig has none)
        side.front(k, P.M["tear"][0], P.M["tear"][1], 0.60, "don", "contact",
                   lambda k_, x_, f_, s_: dp.don(k_, x_, f_, s_, "stand", "neutral", (-1, 0)))   # don_ps: his headset
    c.restore()
    import subprocess
    rp = os.path.join(OUT, "_room_2_1.png")
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rp], check=True)
    s = cairo.ImageSurface.create_from_png(rp)
    c = cairo.Context(s); c.set_source_surface(cast, 0, 0); c.paint()
    p = os.path.join(OUT, "work_2_1_don.png" if os.environ.get("NO_FATHER") else "work_2_1.png"); s.write_to_png(p); print("wrote", p)


if __name__ == "__main__":
    if sys.argv[1:] == ["work"]:
        work()
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
