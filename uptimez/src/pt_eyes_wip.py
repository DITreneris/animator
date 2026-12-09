"""WORK IN PROGRESS, not imported by the film: the v12 eyes bar (RUSH sprays Don in the eyes). Waits for the
spray hold's canon row (props/av_4 silhouettes, av_5 phases); its hold is the review's REDO."""
from pt_loop import *  # noqa

# ================================================================ v12 (Tomas 9 Dec): ANTI-VIRAL, and into Don's eyes
# "ant buteliuko ANTI-VIRAL", then "įpurkšti turi į DON akis, antrą kartą, kai jis įeis" (pick: bar 3, Don steps out
# of his own door right behind RUSH). The prop is pt_antiviral (its own sheets: props/av_1..3). Its nozzle points
# along the forearm (the bottle crosses the fist), so RUSH aims by his arm. The loop grows one bar: 10 x 1.875 s.
# The payoff: Don's tear in bar 9 ("...Finally.") is the spray's; he thinks he is moved.
import pt_antiviral as av

L = 10 * BAR
RUSH_SKIN = kit.PEOPLE["RUSH"]["skin"]


def _rush_spray(k, X, F_, S_, pose, face, look, press, aim_out=None):
    """RUSH, his screen-right arm holding ANTI-VIRAL (the canon fist, thumb to the pump); returns the nozzle (x, y)
    and its direction."""
    c = k.c
    with canon_hands.people(right=_HELD):
        rv.rush(k, X, F_, S_, pose, face, look=look, seed=639)
        rec = last_hand(1)
    cx, cy, ang, w, side = grip(k, rec, None, flip=1)
    ns = 1
    nx, ny = av.nozzle_world(cx, cy, w, ang, press, ns)
    if nx < cx:                                                      # the nozzle away from him (to the screen-right)
        ns = -1
        nx, ny = av.nozzle_world(cx, cy, w, ang, press, ns)
    av.hold(k, cx, cy, w, ang, RUSH_SKIN, side, press, ns)
    d = (nx - cx, ny - cy)
    if aim_out is not None:
        aim_out["n"] = (nx, ny); aim_out["d"] = d; aim_out["w"] = w
    return (nx, ny), d


def b3_rush_v12(k, u):
    mist_t = clamp((u - 0.10) / 0.30) if u < 0.62 else 0.0
    f = clamp((u - 0.62) / 0.33)
    X, F_, S_ = to_screen(CAM_C, *RUSH_W)
    kit.ARM_POSES["pt_spray"] = SPRAY
    press = 1.0 if 0.10 < u < 0.45 else 0.0
    out = {}

    def rush(k):
        c = k.c
        c.save(); c.set_matrix(_BASE[0])
        _rush_spray(k, X, F_, S_, "pt_spray", "ew", (0.7, -0.8), press, out)
        c.restore()

    def shadow(k):
        R.contact(k, RUSH_W[0], RUSH_W[1], 26)
    stage2(k, CAM_C, behind=[shadow, rush])
    bt = -300 * kit.PEOPLE["RUSH"]["h"] + 78
    head = (X, F_ + (bt - 44) * S_)
    r = 50 * S_
    cheek = (X + r * 0.95, head[1] + r * 0.35)
    slots = {}

    def extra(k, sl):
        slots.update(sl)
        sx, sy = sl["VIRAL!"]
        if f <= 0:
            pt4.big_tile(k, "VIRAL!", sx, sy, 422, mist=mist_t)
        else:
            x, y = pt4.fall(f, sx, sy, 470, 900)
            pt4.big_tile(k, "VIRAL!", x, y, 422, rot=f * 1.2)
    side_tiles(k, ["BOLD!", "VIRAL!"], cheek[0] + 16, cheek[1] - 90, cheek, 420, hide=("VIRAL!",), extra=extra)
    if 0.10 < u < 0.62 and "n" in out:                               # the puff from the nozzle up to the tile
        nx, ny = out["n"]
        tx, ty = cheek[0] + 16 + BOX_W * 0.5, cheek[1] - 90 + 140 * BOX_W / 410.0
        av.mist(k, nx, ny, tx - nx, ty - ny, clamp((u - 0.10) / 0.50), math.hypot(tx - nx, ty - ny) * 1.05)
    if 0.10 < u < 0.50:
        sfx(k, "PSSHT", 330, 640, 42, rot=-0.08, fill=(1, 1, 1))


EYES_DOOR = 904.0                                                 # Don's door's centre (world x)


CAM_EYES = (852, 300, 2.2)                                        # both in, a gap between them for the puff


def b3b_eyes(k, u):
    """Don steps out of his door behind RUSH; RUSH, frantic, turns ANTI-VIRAL on him: straight into his eyes."""
    X, F_, S_ = to_screen(CAM_EYES, *RUSH_W)
    step = ease(clamp(u / 0.28))
    dx_w = lerp(EYES_DOOR + 28, EYES_DOOR, step)                     # out of his own doorway, not at the desk
    DX, DF, DS = to_screen(CAM_EYES, dx_w, _bs.BACK - 6, DON_DOOR[2])   # in his doorway: the back wall, behind RUSH
    dbt = -300 * kit.PEOPLE["DON"]["h"] + 78
    eyes = (DX, DF + (dbt - 50) * DS)                                # his eye line (the rig's face centre, up a little)
    aim = ease(clamp((u - 0.22) / 0.16))                             # RUSH swings the bottle round to him
    rbt = -300 * kit.PEOPLE["RUSH"]["h"] + 78
    rest_t = (X + 70 * S_, F_ + (rbt + 40) * S_)
    tgt = (lerp(rest_t[0], eyes[0], aim), lerp(rest_t[1], eyes[1], aim))
    ang, _hand = kit_ik(kit.PEOPLE["RUSH"], S_, 1, tgt[0], tgt[1], X, F_, max_reach=84.0, low=False)   # stops short of his face
    kit.ARM_POSES["pt_aim"] = (-8, 0) + ang
    hit = u >= 0.42
    press = 1.0 if 0.40 < u < 0.70 else 0.0
    out = {}

    def rush(k):
        c = k.c
        c.save(); c.set_matrix(_BASE[0])
        _rush_spray(k, X, F_, S_, "pt_aim", "frantic", (0.9, -0.4), press, out)
        c.restore()

    def shadow(k):
        R.contact(k, RUSH_W[0], RUSH_W[1], 26)

    def don(k):
        R.contact(k, DX, DF + 2, 34 * DS / 0.6)
        old = kit.MOUTH[0]
        if hit:
            kit.MOUTH[0] = 0.8                                        # "Ow!": the mouth open under shut eyes
        try:
            with canon_hands.people():
                dv.don(k, DX, DF, DS, "stand", "squint" if hit else "shock", look=(-0.8, 0.1))
        finally:
            kit.MOUTH[0] = old
        if hit:                                                       # the sting: tears out of both eyes
            for sx in (-17, 17):
                tx_, ty_ = DX + sx * DS, eyes[1] + 10 * DS + 14 * clamp((u - 0.45) / 0.4) * DS
                kit.cut(k, [(tx_, ty_ - 9), (tx_ + 5, ty_ + 1), (tx_, ty_ + 6), (tx_ - 5, ty_ + 1)],
                        (0.45, 0.8, 1.0), shadow=False, lw=1.4)
    stage2(k, CAM_EYES, behind=[_scr(don), shadow, rush])
    if "n" in out and 0.40 < u:
        nx, ny = out["n"]
        av.mist(k, nx, ny, eyes[0] - nx, eyes[1] - ny, clamp((u - 0.40) / 0.55), math.hypot(eyes[0] - nx, eyes[1] - ny) * 1.15)
    if 0.40 < u < 0.75 and "n" in out:
        nx, ny = out["n"]
        sfx(k, "PSSHT", (nx + eyes[0]) / 2, min(ny, eyes[1]) - 70, 44, rot=0.08, fill=(1, 1, 1))
    if hit:
        kit.bubble(k, "Ow!", DX, eyes[1] - 64 * DS, y=150, size=48)   # overhead: his bare scalp


BARS = [b1_don, b2_pam_v9, b3_rush_v12, b3b_eyes, b4_type_v9, b5_ask_v9, b5_no_v9, b6_post_v9, b7_don_v10, b8_roll_v9]
SPLIT = {4: 0.30, 6: 0.45}
