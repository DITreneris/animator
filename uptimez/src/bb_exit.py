"""THE BIG BANG (episode 17): 9.4 + 9.4b, the pause at Don's shoes and the run from the cloud (script v6), for Runway.

Step 1, the work frame: BD (the blown glass door), the Client and Father side by side at the door (the Client moved to
the right of Father, so his hand on Father's arm can read; the board had him behind Father), drawn at 2x through the
canon (canon_enforce.setup(); the Client's hands through hands_ps). Gemini then paints the hold (the Client's hand on
Father's upper arm) and the haze of the room after the bang; that paint is Runway's first frame.

  python3 bb_exit.py work   ->  ../the-big-bang/runway/exit/work_9_4.png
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
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "exit")
MARKS = {"Father": ("bd_f", 165), "Client": ("bd_c", 245)}


def work():
    import canon_enforce as ch                               # no episode 15 modules: their kit.arm patch paints the
    ch.setup()                                               # Client's oily forearms in skin (bb_runway3, 19 Dec)
    import client_ps
    import rv_hands as rh
    client_ps.hand = rh.client_hand
    import canon_hands
    os.makedirs(OUT, exist_ok=True)
    cam = P.CAMS["BD"][0]
    # the people first, on their own layer: the room's drawing imports episode 16's rv_hands.setup() (rv_board3 ->
    # rv_layouts), whose episode 15 kit.arm patch paints the Client's oily forearms in skin
    cast = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(cast); c.scale(2, 2); k = kit.Ctx(c, 0)
    c.save(); R.view(c, *cam)
    import client_ps as cp
    import dh_cast as dc
    with canon_hands.people():
        cp.client(k, MARKS["Client"][1], S.MID, 0.52, look=(-1, 0))
        dc.father(k, MARKS["Father"][1], S.MID, 0.581672, "stand", "hard", (-1, 0))
    c.restore()
    import subprocess                                        # the room in its own process (its imports set up episode 16's
    rp = os.path.join(OUT, "_room_9_4.png")                  # hand wiring, which refuses to run after the canon's setup)
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rp], check=True)
    s = cairo.ImageSurface.create_from_png(rp)
    c = cairo.Context(s); c.set_source_surface(cast, 0, 0); c.paint()
    p = os.path.join(OUT, "work_9_4.png"); s.write_to_png(p); print("wrote", p)


def room(out):
    cam = P.CAMS["BD"][0]
    P.MACHINE["9.4"] = "destroyed"
    keep, kv2, kst, kstill = S.pam, S.PROPS_V2[0], dict(S.PROPS_STATE), S.still
    S.pam = lambda k: None
    S.PROPS_V2[0] = True; S.PROPS_STATE.update(chair="none", tag="TOMORROW", needle="red")
    S.still = bb_burst.still2x
    try:
        s = P._still_with_cord(cam, "9.4")
    finally:
        S.pam, S.PROPS_V2[0], S.still = keep, kv2, kstill
        S.PROPS_STATE.clear(); S.PROPS_STATE.update(kst)
    s.write_to_png(out)


if __name__ == "__main__":
    if sys.argv[1:] == ["work"]:
        work()
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
