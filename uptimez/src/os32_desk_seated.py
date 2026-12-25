"""One Star v32, 6.3 (Tomas 22 Dec 11:11, option 3): Pam sits behind her desk and turns her phone face down, as v31's
6.3 at 61.0 s, but with v32's Pam (her rig, her cardigan and brooch). Work frame in code: v31's flat wall and desk
(colours and lines measured on its frame), Pam's rig above the desk's top edge; Gemini paints her forearms, hands
and the phone (I-6.3v_*), then the paint is cut back onto this frame.
  python3 os32_desk_seated.py   -> customer-success/gemini32/inserts/I-6.3v_work.png"""
import os
import cairo
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "customer-success", "gemini32", "inserts")
WALL, TOP, FRONT, INK = (232, 218, 192), (206, 177, 136), (182, 153, 114), (43, 27, 24)
DESK_Y, FRONT_Y = 561.0, 644.0          # the desk's top edge and its front edge (540 space, v31's frame)
HEAD = (268.0, 300.0)                    # where v31 had her head centre (540 space)
S = 2.0                                  # her rig's scale: v31's head size
POSE = (-8, 0, 8, 0)                     # arms down to the desk (Gemini brings the forearms onto it)


def _rgb(c, col):
    c.set_source_rgb(*[v / 255.0 for v in col])


def work():
    import canon_enforce as ch
    ch.setup()
    import kit, pam_mf
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); s.set_device_scale(2, 2)
    c = cairo.Context(s)
    _rgb(c, WALL); c.paint()
    scratch = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))
    o = pam_mf.pam(kit.Ctx(scratch, 0), 0, 0, S, pose=POSE, face="quiet", badge=False)
    hx, hy = o["head"]
    c.save(); c.rectangle(0, 0, 540, DESK_Y); c.clip()
    pam_mf.pam(kit.Ctx(c, 0), HEAD[0] - hx, HEAD[1] - hy, S, pose=POSE, face="quiet", badge=False)
    c.restore()
    _rgb(c, TOP); c.rectangle(0, DESK_Y, 540, FRONT_Y - DESK_Y); c.fill()
    _rgb(c, FRONT); c.rectangle(0, FRONT_Y, 540, 960 - FRONT_Y); c.fill()
    _rgb(c, INK); c.set_line_width(3)
    for y in (DESK_Y, FRONT_Y):
        c.move_to(0, y); c.line_to(540, y); c.stroke()
    c.save(); c.translate(395, 600); c.rotate(-0.12)                    # the phone, face up, where her hand will be
    _rgb(c, (24, 24, 28)); c.rectangle(-48, -22, 96, 44); c.fill()
    c.restore()
    im = Image.frombuffer("RGBA", (1080, 1920), bytes(s.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
    p = os.path.join(OUT, "I-6.3v_work.png"); im.save(p)
    return p


if __name__ == "__main__":
    print(work())
