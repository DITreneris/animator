"""E17 The Big Bang: the cameras at the blast (16 Dec, Tomas: "padeliok kameras dabar sprogimo metu ... don turi
stoveti arciausiai aparato, nes ji uzmus"). A planning module: E16's canon room (rv_set_bp), Don's mark at the
machine, and the blast cameras. No film shot is drawn from it; the scene file (bb_scenes.py) will import these numbers.

  python3 bb_cams.py   -> ../the-big-bang/cameras/bb_cams_plan_v1.png, bb_cam_<name>_v1.png
"""
import os
"""E17 blast cameras: a planning sketch (not committed). Cast drawn as silhouettes, as the camera audit did."""
import cairo, numpy as np
import rv_set_bp as S, pt_room as R, kit
from rv_set_bp import Ctx, FRONT, MID, BACK, MARKS

DON_BLAST = (780, FRONT)        # Tomas 16 Dec: Don closest to the machine (800), it kills him

CAMS_BLAST = {                  # name: ((cx, cy, z), job)
    "B1": ((788, 395, 2.60), "the kill: Don at the machine, the dial over his shoulder"),
    "B2": ((802, 330, 3.40), "the burst: the machine alone, insert"),
    "W":  S.CAMS_V3["W"],       # reused: the throne, untouched, the flash raking it
    "E":  S.CAMS_V3["E"],       # reused: the others beyond the tape
    "BD": ((150, 330, 1.70), "the blown door (aftermath only)"),
}
CAST_BLAST = {
    "B1": [("Don", S._don(DON_BLAST[0], DON_BLAST[1], look=(-0.5, 0)))],
    "B2": [],
    "W":  [],
    "E":  [("Client", S._client(*MARKS["client"][:2], look=(1, 0))),
           ("Don", S._don(DON_BLAST[0], DON_BLAST[1], look=(-0.5, 0)))],
    "BD": [],
}

def still(name, out):
    cam, _ = CAMS_BLAST[name]
    base = S.still(cam)
    sil = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    for who, fn in CAST_BLAST[name]:
        one = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
        k = Ctx(cairo.Context(one), 0)
        k.c.save(); R.view(k.c, *cam)
        import canon_hands
        with canon_hands.people():
            fn(k)
        k.c.restore()
        c = cairo.Context(sil); c.set_source_surface(one, 0, 0); c.paint()
    a = np.ndarray((960, 540, 4), np.uint8, sil.get_data())[:, :, 3].copy()
    img = np.ndarray((960, 540, 4), np.uint8, base.get_data())
    m = a > 20
    img[m, 0], img[m, 1], img[m, 2] = 70, 52, 46
    base.mark_dirty(); base.write_to_png(out)

def plan(out):
    W, H = 1440, 900
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s); k = Ctx(c, 0)
    c.set_source_rgb(1, 1, 1); c.paint()
    c.save(); c.translate(W/2, 330); c.scale(1.4, 1.4); c.translate(-480, -270)
    P = S.props(k)
    import rv_board3 as b3
    with b3.look("TOMORROW"):
        R.room(k, behind=[S.pam], on_desk=P["on_desk"], front=P["front"] + P["floor"], chairs=(True, False))
    cols = {"B1": (0.85,0.10,0.10), "B2": (0.95,0.45,0.00), "W": (0.10,0.45,0.85),
            "E": (0.05,0.55,0.25), "BD": (0.55,0.10,0.65)}
    c.select_font_face(kit.FONT); c.set_font_size(16)
    for name, ((cx, cy, zz), _) in CAMS_BLAST.items():
        w, h = 540/zz, 960/zz
        c.set_source_rgb(*cols[name]); c.set_line_width(2.4)
        c.rectangle(cx-w/2, cy-h/2, w, h); c.stroke()
        c.move_to(cx-w/2+5, cy-h/2+18); c.show_text(name)
    # Don's blast mark
    c.set_source_rgb(0.85,0.10,0.10); c.set_line_width(3)
    c.new_sub_path()
    c.arc(DON_BLAST[0], DON_BLAST[1], 9, 0, 6.3); c.stroke()
    c.move_to(DON_BLAST[0]-52, DON_BLAST[1]+26); c.show_text("DON (blast)")
    c.restore()
    s.write_to_png(out)

if __name__ == "__main__":
    import sys
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the-big-bang", "cameras")
    plan(os.path.join(out, "bb_cams_plan_v1.png"))
    for n in CAMS_BLAST:
        still(n, os.path.join(out, "bb_cam_%s_v1.png" % n))
    print("ok")
