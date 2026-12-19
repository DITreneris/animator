"""THE BIG BANG (episode 17): 2.2 + 3.1, the machine puffs steam at the Client, he leans out of its line without looking;
then it shudders (plan v1, priority 2: one Runway take, two cuts).

The work frame: E (desk end: the tape's back end, the Client, the machine), the cast drawn at 2x through the canon in
their own pass (bb_exit's method: the Client client_ps with rv_hands.client_hand; Don with his canon front legs), the
room in its own process.

  python3 bb_steam22.py work   ->  ../the-big-bang/runway/steam22/work_2_2.png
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
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "steam22")
SID, CAM = "2.2", "E"


def work():
    import canon_enforce as ch                               # no episode 15 modules: their kit.arm patch paints the
    ch.setup()                                               # Client's oily forearms in skin (bb_runway3, 19 Dec)
    import client_ps
    import rv_hands as rh
    client_ps.hand = rh.client_hand
    import canon_hands
    os.makedirs(OUT, exist_ok=True)
    cam = P.CAMS[CAM][0]
    # the people first, on their own layer: the room's drawing imports episode 16's rv_hands.setup() (rv_board3 ->
    # rv_layouts), whose episode 15 kit.arm patch paints the Client's oily forearms in skin
    cast = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(cast); c.scale(2, 2); k = kit.Ctx(c, 0)
    c.save(); R.view(c, *cam)
    import client_ps as cp
    import dh_cast as dc
    with canon_hands.people():
        cp.client(k, P.M["client"][0], P.M["client"][1], 0.52, look=(1, 0))      # the back first (MID)
        import don_ps as dp                                  # Don at the machine with his canon front legs and shoes
        import bp_leg_side as side                           # (rules-legs: bp_leg_side.front, the still)
        side.front(k, P.M["don"][0], P.M["don"][1], 0.60, "don", "contact",
                   lambda k_, x_, f_, s_: dp.don(k_, x_, f_, s_, "stand", "neutral", (0, 0.4)))
    c.restore()
    import subprocess                                        # the room in its own process (its imports set up episode 16's
    rp = os.path.join(OUT, "_room_2_2.png")                  # hand wiring, which refuses to run after the canon's setup)
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rp], check=True)
    s = cairo.ImageSurface.create_from_png(rp)
    c = cairo.Context(s); c.set_source_surface(cast, 0, 0); c.paint()
    p = os.path.join(OUT, "work_2_2.png"); s.write_to_png(p); print("wrote", p)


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


if __name__ == "__main__":
    if sys.argv[1:] == ["work"]:
        work()
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
