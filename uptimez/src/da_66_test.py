"""15b 6.6 (13 Dec; hand jobs 15b v2): the Client's rolled plan held in ONE hand of his own rig (row wrap_palm through
canon_hands.grip: the palm, the roll, then the fingers; "a stick held to the chest in one hand", the other arm down
behind the desk). v8: two skin ovals on the roll with no arms, his rig's real hands hanging under the desk. A still.
Usage: python3 da_66_test.py OUT.png"""
import sys
import math
sys.path.insert(0, ".")
import cairo
import kit
import da_split as D
D.CANON15[0] = True
D._setup()
import da_set as ds
import da_layouts as dl
import da_hand_gate as g
import client_ps as cps
import client_ob as co
import canon_hands as ch
import hands_v6 as h6

ON = [False]
TGT = [(90.0, co.BT + 97.0)]        # his screen-right hand, in his units: in front of his chest, under the shoulder
FLIP = [1]
MODE = ["fist"]
GRIP_AT = [0.80]                     # where along the roll his fist is (0: its left end)
client0, hand0, inside0 = cps.client, cps.hand, ds._inside_state
S_ = ds.S_IN * 0.92
BL = (0.22, 0.42, 0.72)
INFO = {}


def _roll_hands(k, x, feet, s, face, look, seed, turn):
    """(28 Dec) D16: the roll lies before him and both his hands lie on it, as on a desk"""
    a, b = co._ik(-1, *TWO[0]), co._ik(1, *TWO[1])
    import client_of as cof
    gl = cof.client.__globals__; limb0 = gl["limb"]; done = []

    def limb(k_, sx, sy, *r, **kw):
        if not done:
            done.append(1); roll(k_, ROLL_C[0][0], ROLL_C[0][1], 0.0, 0)
        return limb0(k_, sx, sy, *r, **kw)
    gl["limb"] = limb
    try:
        return client0(k, x, feet, s, tuple(a) + tuple(b), face, look=look, seed=seed, turn=turn, hands={1: "roll", -1: "roll"})
    finally:
        gl["limb"] = limb0


TWO = [(-104.0, co.BT + 86.0), (106.0, co.BT + 86.0)]
ROLL_C = [(90.0, co.BT + 108.0)]


def client(k, x, feet, s=1.0, pose="open", face="bored", look=(0, 0), seed=900, turn=0.0, hands=None):
    if not (ON[0] and pose == "open"):
        return client0(k, x, feet, s, pose, face, look=look, seed=seed, turn=turn, hands=hands)
    CA = sys.modules.get("da_canon_arms")
    if CA and CA.gem():
        return _roll_hands(k, x, feet, s, face, look, seed, turn)
    import client_of as cof
    import hands_ps as hp
    a = co._ik(1, *TGT[0])
    INFO["angles"] = tuple(round(v) for v in a)
    gl = cof.client.__globals__
    limb0, cut0 = gl["limb"], gl["cut"]
    st = {}

    def limb(k_, sx, sy, a1, a2, ln1, ln2, *r, **kw):
        if sx > 0:                                               # his screen-right arm: the roll first, behind the forearm
            d1 = (math.sin(math.radians(a1)), math.cos(math.radians(a1)))
            d2 = (math.sin(math.radians(a1 + a2)), math.cos(math.radians(a1 + a2)))
            hx, hy = sx + d1[0] * ln1 + d2[0] * ln2, sy + d1[1] * ln1 + d2[1] * ln2
            st["mid"] = (hx + d2[0] * FIST_MID[0], hy + d2[1] * FIST_MID[0])
            roll(k_, st["mid"][0], st["mid"][1], 0.0, 0)
            st["cuff"] = True
        return limb0(k_, sx, sy, a1, a2, ln1, ln2, *r, **kw)

    def cut(k_, pts, col, *r, **kw):
        if st.get("cuff") and len(pts) == 4 and col == gl.get("SHIRT"):   # (the rig's cuff block under the watch: in the
            st["cuff"] = False                                   # close-up a skin rectangle wider than the wrist; the
            return None                                          # watch stays, on the forearm)
        return cut0(k_, pts, col, *r, **kw)
    gl["limb"], gl["cut"] = limb, cut
    try:
        o = client0(k, x, feet, s, (-10, 5) + tuple(a), face, look=look, seed=seed, turn=turn, hands={1: "roll"})
    finally:
        gl["limb"], gl["cut"] = limb0, cut0
    if "hand" in HOOK:                                           # the hand last, over the wrist and the watch (the canon's
        m, hx, hy, w, skin, d, side = HOOK.pop("hand")           # one arm drawer): `fist`, the roll drawn before the arm
        c = k.c; c.save(); c.set_matrix(m)
        hp.draw(k, "fist", hx, hy, w * 1.25 * FIST_K[0], skin, d, side)
        c.restore()
        INFO["d"] = tuple(round(v, 2) for v in d)
    return o


HOOK = {}
FIST_K = [0.9]                       # (Tomas 13 Dec: the fist about 10 % smaller)
FIST_MID = [14.0]                    # the fist's middle past the wrist, in his units: where the roll passes


def roll(k, cx, cy, ang, w):
    c = k.c
    Ln, th = 86 / S_, 14 / S_
    lw = 1.6 / S_
    c.save(); c.translate(cx, cy); c.rotate(ang)
    x0 = -GRIP_AT[0] * Ln
    kit.rect(k, x0, -th / 2, Ln, th, BL, 5331, shadow=False, lw=lw)
    kit.ellipse(k, x0 + Ln, 0, 4.2 / S_, th / 2, (0.93, 0.95, 1.0), 5332, shadow=False, lw=lw)   # the rolled end: the roll's
    c.set_source_rgb(*BL); c.set_line_width(1.2 / S_); c.new_path(); c.arc(x0 + Ln, 0, 2.2 / S_, 0, 5.0); c.stroke()   # own height, one outline
    c.select_font_face("DejaVu Sans", 0, 1); c.set_font_size(6.6 * TITLE_K[0] / S_); c.set_source_rgb(1, 1, 1)
    ext = c.text_extents("MY GARAGES"); c.move_to(x0 + TITLE_AT[0] * Ln - ext.width / 2, 2.4 / S_); c.show_text("MY GARAGES")
    c.save(); c.rectangle(x0, -th / 2, Ln, th); c.clip()         # the contact shadow under his fist and forearm, on the roll
    c.set_source_rgba(0.05, 0.10, 0.25, 0.30)
    c.save(); c.translate(6 / S_ * 0 + 4, 5); c.scale(34, 16); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.restore()
    c.restore()


TITLE_AT = [0.455]
TITLE_K = [0.88]


def hand(k, hx, hy, w, skin, seed, d, side):
    CA = sys.modules.get("da_canon_arms")
    if CA and CA.gem():                                          # (28 Dec) D16: his hand lies on the roll
        return CA.chand(k, hx, hy, w, skin, seed, d, side)
    if ON[0] and cps._STYLE.get("now") == "roll":
        if skin == cps.OIL:
            skin = cps.HAND_OIL
        import hands_ps as hp                                    # the rig's own hand call, at the arm's end: the canon
        hp.draw(k, "fist", hx, hy, w * 1.25 * FIST_K[0], skin, d, side)   # `fist`; the rig then puts the watch on the wrist
        INFO["d"] = tuple(round(v, 2) for v in d)
        return
    return hand0(k, hx, hy, w, skin, seed, d, side)


def inside(k, st, x, y, w, h, cx, heads):
    if ON[0] and st.get("roll") == "held":
        r = inside0(k, dict(st, roll="rig"), x, y, w, h, cx, heads)
        hx, hy = heads.get("client", (x + 50, 480))[:2]
        heads["roll"] = (hx, hy + 50, 14)
        return r
    return inside0(k, st, x, y, w, h, cx, heads)


def still(t, on):
    global hand0
    ON[0] = on; hand0 = cps.hand                                 # (whoever draws his hands now, not at import)
    cps.client, cps.hand, ds._inside_state = client, hand, inside
    try:
        with ds.no_badges(), dl.don_legs(), dl.sofia_lib_hands(), dl.face_guard():
            g.reset()
            return D._draw_new("s6_shot:6.6", t)
    finally:
        cps.client, cps.hand, ds._inside_state = client0, hand0, inside0
        ON[0] = False


if __name__ == "__main__":
    from PIL import Image
    a = still(0.5, False); a.write_to_png("/tmp/po/_66a.png")
    b = still(0.5, True); b.write_to_png("/tmp/po/_66b.png"); print(INFO)
    A, B = Image.open("/tmp/po/_66a.png").convert("RGB"), Image.open("/tmp/po/_66b.png").convert("RGB")
    sh = Image.new("RGB", (540 * 2 + 270 + 20, 960), "white")
    sh.paste(A, (0, 0)); sh.paste(B, (550, 0)); sh.paste(B.resize((270, 480), Image.LANCZOS), (1100, 0))
    sh.save(sys.argv[1])
