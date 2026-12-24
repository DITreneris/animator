"""THE BIG BANG (episode 17): 3.1, continuity (Tomas 20 Dec: "užtikrinam tęstinumą"): Don holds the $80 page.

3.1 is the Runway take's shudder (steam22/bb_2_2_3_1_v5.mp4 1.6-2.6). Don got the page in 2.3 and holds it to 7.1, but
the take draws him with his arms hanging. Here his take pixels are put back to the room (camera E's plate, where they
differ from it inside his box), and he is laid again from code: his canon front legs, DON_HOLD, and 2.4's Gemini cut of
his hands on the page (bb_board_hands.don_page_cut, moved to camera E). The machine's shudder behind him stays the take.

  python3 bb_shot31.py layer   ->  runway/shot31/_layer_don.png (own process: the canon's setup)
  python3 bb_shot31.py         ->  runway/shot31/bb_3_1_v1.mp4 (1.0 s at 30 fps); STILLS=0.5 for one frame only
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, "..", "the-big-bang")
SRC = os.path.join(EP, "runway", "steam22", "bb_2_2_3_1_v5.mp4")
ROOM = os.path.join(EP, "runway", "steam22", "_room_2_2.png")
OUT = os.path.join(EP, "runway", "shot31")
IN, LEN = 1.6, 1.0
BOX = (330, 330, 560, 820)        # 540 px: Don in the take (x0, y0, x1, y1), checked on its first and last frames
TH = 34                           # take vs plate, per channel max: his pixels
V = 2                             # v2 (20 Dec): the Client's black forearms: he is laid again too, from 2.2 v2's code
CLIENT_LAYER = os.path.join(EP, "runway", "steam22", "_layer_client.png")   # layer (skin forearms, upright: 2.2's end)
CLIENT_BOX = (0, 150, 330, 860)   # 540 px: the Client in the take


def layer():
    import cairo
    import numpy as np
    from PIL import Image
    import kit
    import pt_room as R
    import bb_shots as P
    import canon_enforce as ch
    ch.setup()
    import canon_hands
    import don_ps as dp
    import bp_leg_side as side
    import bb_board_hands as BH
    import bb_talkboard3 as T3
    BH._ready()
    cam = P.CAMS["E"][0]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(s); c.scale(2, 2); k = kit.Ctx(c, 0)
    c.save(); R.view(c, *cam)
    with canon_hands.people():
        side.front(k, P.M["don"][0], P.M["don"][1], 0.60, "don", "contact",
                   lambda k_, x_, f_, s_: dp.don(k_, x_, f_, s_, BH.DON_HOLD, "neutral", (0, 0.4), hands=False))
    c.restore(); s.flush()
    im = BH._moved(BH.don_page_cut(), T3.CAMS["2.4"], cam).resize((1080, 1920), Image.LANCZOS)
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    d = np.ndarray((1920, 1080, 4), np.uint8, s.get_data())
    al = a[..., 3:4] / 255.0
    d[..., :3] = (d[..., :3] * (1 - al) + a[..., [2, 1, 0]] * al).astype(np.uint8)
    d[..., 3] = np.maximum(d[..., 3], a[..., 3].astype(np.uint8))
    s.mark_dirty()
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, "_layer_don.png"); s.write_to_png(p); print("wrote", p)


def scene(stills=()):
    import cv2
    import numpy as np
    lay = os.path.join(OUT, "_layer_don.png")
    if not os.path.exists(lay):
        subprocess.run([sys.executable, os.path.abspath(__file__), "layer"], check=True)
    dn = cv2.imread(lay, cv2.IMREAD_UNCHANGED)
    dn = cv2.resize(dn, (540, 960), interpolation=cv2.INTER_AREA)
    da = dn[..., 3:4].astype(np.float32) / 255.0
    cl = cv2.resize(cv2.imread(CLIENT_LAYER, cv2.IMREAD_UNCHANGED), (540, 960), interpolation=cv2.INTER_AREA)
    ca = cl[..., 3:4].astype(np.float32) / 255.0
    plate = cv2.resize(cv2.imread(ROOM)[..., :3], (540, 960), interpolation=cv2.INTER_AREA)
    fr = os.path.join(OUT, "_frames"); os.makedirs(fr, exist_ok=True)
    for f in os.listdir(fr):
        os.remove(os.path.join(fr, f))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(IN), "-t", str(LEN), "-i", SRC, "-vf",
                    "fps=30,scale=540:960", os.path.join(fr, "t%03d.png")], check=True)
    x0, y0, x1, y1 = BOX
    names = sorted(f for f in os.listdir(fr) if f.startswith("t"))
    for i, n in enumerate(names):
        if stills and not any(abs(i / 30 - v) < 0.5 / 30 for v in stills):
            continue
        img = cv2.imread(os.path.join(fr, n))

        diff = np.abs(img.astype(np.int16) - plate.astype(np.int16)).max(-1) > TH
        m = np.zeros(diff.shape, np.uint8); m[y0:y1, x0:x1] = diff[y0:y1, x0:x1]
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        m = cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(bool)
        if V >= 2:
            cx0, cy0, cx1, cy1 = CLIENT_BOX
            m[cy0:cy1, cx0:cx1] = diff[cy0:cy1, cx0:cx1]
            m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
            m = cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(bool)
        img[m] = plate[m]                                  # their take pixels back to the room
        if V >= 2:
            img = (img * (1 - ca) + cl[..., :3] * ca).astype(np.uint8)
        out = (img * (1 - da) + dn[..., :3] * da).astype(np.uint8)
        cv2.imwrite(os.path.join(fr, "f%03d.png" % i), out)
    if stills:
        return
    mp = os.path.join(OUT, "bb_3_1_v%d.mp4" % V)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
    print("wrote", mp)


if __name__ == "__main__":
    if sys.argv[1:] == ["layer"]:
        layer()
    else:
        st = [float(v) for v in os.environ.get("STILLS", "").split(",") if v]
        scene(st)
