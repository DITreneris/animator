"""15b 7.3 / 8.x, the desk (13 Dec; hand jobs 15b v2): the Client's own two arms read as arms. v8: his pointing forearm
dropped straight down beside the plan, the rig's cuff block made "a flat wrist", and Pam's left pinch sat on his elbow
("three hands"). Try 1: he sits further from the plan (the arm opens, the forearm runs toward bay 7), the cuff blocks
off, as 6.6 C2. A still. Usage: python3 da_73_test.py OUT.png [dx]"""
import sys
sys.path.insert(0, ".")
import da_split as D
D.CANON15[0] = True
D._setup()
import da_s8 as s8
import da_layouts as dl
import da_hand_gate as g
import client_ps as cps
import client_on3 as co3
import client_of as cof
from da_layouts import ds

DX = [-30.0]
DY = [0.0]
LEFT = [(-190.0, 14.0)]              # his resting hand, from the plan's middle
ON = [False]
MODE = ["close"]
SEVEN = [6.0, -8.0, 16.0]                    # (28 Dec) the painted finger is shorter: its tip into the ring round 7
REST = [(-142.0, 24.0)]            # wide: his right hand at rest, from the plan's middle
CAM_DX = [-20.0]
CAM_Z = [1.50]                       # close: a little wider (1.6), so her face stays whole on the right                     # close: the camera goes left with him
cod0 = s8.client_over_desk


def _gem():
    CA = sys.modules.get("da_canon_arms"); return bool(CA and CA.gem())


def client_over_desk(k):
    if not ON[0]:
        return cod0(k)
    px, py, _ = s8.PLAN_AT; u_ = max(0.0, min(1.0, 1 - (226 - px) / 96.0))   # how far the plan has slid to her
    gl = cof.client.__globals__
    limb0, cut0 = gl["limb"], gl["cut"]
    st = {}

    def limb(k_, *a, **kw):
        st["cuff"] = True
        return limb0(k_, *a, **kw)

    def cut(k_, pts, col, *r, **kw):
        if st.get("cuff") and len(pts) == 4 and col == gl.get("SHIRT"):   # (the rig's cuff block: wider than the wrist)
            st["cuff"] = False
            return None
        return cut0(k_, pts, col, *r, **kw)
    gl["limb"], gl["cut"] = limb, cut
    try:
        if MODE[0] == "close":                                   # (Tomas 13 Dec, "A") close: he sits 40 px further from the
            o = cps.cast_client(k, 62 + DX[0] + (SEVEN[2] * u_ if _gem() else 0), 712 + DY[0] - co3.HIP * 0.70, 0.70, look=(1.0, 1.0),   # plan, the arm opens,
                                targets=[(px + LEFT[0][0] + DX[0], py + LEFT[0][1] - (14 if _gem() else 0)), ((px - 74 + 17 * u_ + SEVEN[0], py + 16 - 9 * u_ + SEVEN[1]) if _gem() else (px - 74, py + 20))],   # the finger on bay 7
                                clip_hip=True, hands={1: "point"}, aim=(px - 42, py + 14) if _gem() else (px - 50, py + 18))
        else:                                                    # wide: v21's place, no pointing: both hands at rest on the
            o = cps.cast_client(k, 62, 712 - co3.HIP * 0.70, 0.70, look=(1.0, 1.0),   # desk (`quiet`), clear of the plan
                                targets=[(px + LEFT[0][0] - (14 if _gem() else 0), py + LEFT[0][1] - (14 if _gem() else 0)), (px + REST[0][0] + (22 if _gem() else 0), py + REST[0][1] - (24 if _gem() else 0))],
                                clip_hip=True)
    finally:
        gl["limb"], gl["cut"] = limb0, cut0
    return {"client": o["head"]}


def still(t, on):
    ON[0] = on
    keep = D.CLIENT73
    D.CLIENT73 = False if on else keep
    s8.client_over_desk = client_over_desk
    import da_anim_s7 as S7
    S7._S73.clear(); D._S73N.clear()                            # (7.3 keeps its drawings by number)
    keepz = D.ZOOM73
    if on and MODE[0] == "close":
        D.ZOOM73 = (keepz[0] + CAM_DX[0], keepz[1], CAM_Z[0]) + tuple(keepz[3:])
    try:
        with ds.no_badges(), dl.don_legs(), dl.sofia_lib_hands(), dl.face_guard():
            g.reset()
            return D.s73_surface(t)
    finally:
        D.ZOOM73 = keepz
        s8.client_over_desk = cod0; D.CLIENT73 = keep; ON[0] = False
        S7._S73.clear(); D._S73N.clear()


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    DX[0] = -40.0
    tiles = []
    for name, t, on, mode in (("v8 close", 1.0, False, "close"), ("NEW close: he points at 7", 1.0, True, "close"),
                              ("v8 wide", 3.3, False, "wide"), ("NEW wide: hands at rest", 3.3, True, "wide")):
        MODE[0] = mode
        s = still(t, on); s.write_to_png("/tmp/po/_73.png"); tiles.append((name, Image.open("/tmp/po/_73.png").convert("RGB")))
    sh = Image.new("RGB", (550 * 4, 990 + 330), "white"); d = ImageDraw.Draw(sh)
    for i, (n, im) in enumerate(tiles):
        sh.paste(im, (i * 550, 30)); d.text((i * 550 + 6, 8), n, fill="black")
        sh.paste(im.crop((0, 560, 540, 860)).resize((540, 300), Image.LANCZOS), (i * 550, 1000))
    sh.save(sys.argv[1])
