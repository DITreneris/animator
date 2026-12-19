"""THE BIG BANG (episode 17): 9.2, Don's smoking shoes on his mark and the burnt wad, for Runway (plan v1, priority 2).

The work frame: B1 (the same camera as Don's last shot, 8.2), the room drawn in its own process at 2x, and Don drawn
through the canon in his own pass with only his shoes kept (the flash took the rest of him). Gemini then adds the
smoke from the shoes, the burnt wad, the soot and the destroyed machine.

  python3 bb_after92.py work   ->  ../the-big-bang/runway/after92/work_9_2.png
"""
import os
import sys
import cairo
import subprocess
import kit
import pt_room as R
import bb_shots as P
import rv_set_bp as S
import bb_burst

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "the-big-bang", "runway", "after92")
SID, CAM = "9.2", "B1"
CAM_TILT = (788, 430, 2.60)          # B1 tilted down to his mark: the same camera, the shoes in frame
SHOE_PX = int(os.environ.get("SHOE_PX", 38))                         # the shoes' height in this frame, px at 1080 (checked by eye on the PNG)


def room(out):
    cam = CAM_TILT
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
    os.makedirs(OUT, exist_ok=True)
    cam = CAM_TILT
    cast = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    c = cairo.Context(cast); c.scale(2, 2); k = kit.Ctx(c, 0)
    c.save(); R.view(c, *cam)
    with canon_hands.people():
        import don_v4 as dv                          # his canon front legs (rules-legs: bp_leg_side.front, the still
        import bp_leg_side as side                   # "contact", Don's brown shoes on the floor); only the shoes are kept
        side.front(k, P.M["don"][0], P.M["don"][1], 0.60, "don", "contact",
                   lambda k_, x_, f_, s_: dv.don(k_, x_, f_, s_, "stand", "neutral", look=(0, 0), seed=500, legs="cuffs"))
    c.restore()
    import numpy as np
    cast.flush()
    a = np.ndarray((1920, 1080, 4), np.uint8, cast.get_data())
    rows = np.where(a[:, :, 3].max(axis=1) > 20)[0]
    cut = rows.max() - SHOE_PX                                        # keep only the shoes: the lowest part of him
    a[:cut] = 0
    cast.mark_dirty()
    import subprocess
    rp = os.path.join(OUT, "_room_9_2.png")
    subprocess.run([sys.executable, os.path.abspath(__file__), "room", rp], check=True)
    s = cairo.ImageSurface.create_from_png(rp)
    c = cairo.Context(s); c.set_source_surface(cast, 0, 0); c.paint()
    p = os.path.join(OUT, "work_9_2.png"); s.write_to_png(p); print("wrote", p)


# Tomas 19 Dec, option A: no Runway for 9.2; the smoke is drawn here over the Gemini key, 1.0 s.
WISPS = [(437, 1290, 150, 0.0), (590, 1290, 150, 0.45), (812, 1392, 110, 0.2)]     # base x, base y, height, phase (1080 px)
ERASE = [(400, 1120, 650, 1282), (780, 1300, 850, 1385)]                           # Gemini's still wisps (shoes, wad)


def scene(dur=1.0, fps=30):
    import math
    import cv2
    import numpy as np
    key = cv2.imread(os.path.join(OUT, "key_9_2.png"))
    m = np.zeros(key.shape[:2], np.uint8)
    for x0, y0, x1, y1 in ERASE:
        m[y0:y1, x0:x1] = 255
    lum = cv2.cvtColor(key, cv2.COLOR_BGR2GRAY)
    m &= ((lum > 195).astype(np.uint8) * 255)                    # only the light wisp pixels, not the floor or the shoes
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    base = cv2.inpaint(key, m, 7, cv2.INPAINT_TELEA)
    fr = os.path.join(OUT, "_frames"); os.makedirs(fr, exist_ok=True)
    n = int(dur * fps)
    for i in range(n):
        t = i / fps
        sm = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        c = cairo.Context(sm); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        for bx, by, h, ph in WISPS:
            for strand in range(2):
                off = strand * 0.5
                rise = ((t * 0.9 + ph + off) % 1.0)              # each strand rises and fades, then starts again
                pts = []
                for j in range(24):
                    u = j / 23.0
                    y = by - u * h * (0.55 + 0.45 * rise) - rise * 18
                    x = bx + (6 + 16 * u) * math.sin(u * 5.2 + t * 6.0 + ph * 7 + strand * 2.1)
                    pts.append((x, y))
                a = 0.55 * math.sin(math.pi * min(1.0, rise * 1.1))
                for w, al in ((14, 0.18), (6, 1.0)):
                    c.set_line_width(w); c.set_source_rgba(0.93, 0.92, 0.90, a * al)
                    c.move_to(*pts[0])
                    for q in pts[1:]:
                        c.line_to(*q)
                    c.stroke()
        sm.flush()
        lay = np.ndarray((1920, 1080, 4), np.uint8, sm.get_data()).astype(np.float32) / 255.0
        lay[..., :3] = cv2.GaussianBlur(lay[..., :3], (0, 0), 1.2); lay[..., 3] = cv2.GaussianBlur(lay[..., 3], (0, 0), 1.2)
        a = lay[..., 3:4]
        rgb = lay[..., :3] / np.maximum(a, 1e-4)                  # cairo is premultiplied
        out = base.astype(np.float32) * (1 - a) + rgb * 255 * a
        cv2.imwrite(os.path.join(fr, "f%03d.png" % i), out.astype(np.uint8))
    mp = os.path.join(OUT, "bb_9_2_v1.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(fr, "f%03d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", mp], check=True)
    print("wrote", mp)


if __name__ == "__main__":
    if sys.argv[1:] == ["scene"]:
        scene()
    if sys.argv[1:] == ["work"]:
        work()
    if sys.argv[1:2] == ["room"]:
        room(sys.argv[2])
