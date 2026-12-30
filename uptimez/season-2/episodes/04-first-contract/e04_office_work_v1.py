"""E04 6.2 work frame for Gemini (Tomas 23 Dec: "Gemini perpiešia"): the locked CEO office V1 (split/office_s2_v2.py,
blinds up, the TV hung in front of the glass), the Client in the CEO chair (mark 1), Don standing at the desk's right
(mark 3), no Father (board plan D7: he arrives for beat 9). Ruby on the TV teases Don's segment (tv_ruby_don.png).
Gemini repaints it in the kiosk style; Ruby's picture is laid back on the TV in code afterwards.
  python3 e04_office_work_v1.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SPLIT = os.path.join(HERE, "..", "..", "split")
OUT = os.path.join(HERE, "s2-e04")
sys.argv = [sys.argv[0], os.path.join(HERE, "..", "..", "location-pack/dentist/tv/tv_ruby_don.png"), "/tmp/office_work"]
sys.path.insert(0, SPLIT)
import office_s2_v2 as O
import cv2, numpy as np
import da_s8 as S8

DON = (402, 790, 0.70)          # mark 3, standing, its right edge left of the rail (frame units)


def render():
    keep = O.render
    s_img = None
    import cairo
    from kit import Ctx
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, O.W * 2, O.H * 2)
    c = cairo.Context(s); k = Ctx(c, 0); c.scale(2, 2)
    S8.office_wall(k)
    x, y, w, h = S8.G
    c.save(); c.rectangle(x, y, w, h); c.clip(); O.far_plane(k); c.restore()
    kp = O.soft_cords()
    try:
        S8.glass(k, "tidy8")
    finally:
        O.pss._cord = kp
    tx, ty, tw = O.TV_OUT
    O.SP.tv(k, tx + 7, ty + 7, tw - 14, O.SP.ruby_16x9(), hang=True)
    S8.chair(k, *O.CHAIR, "D")
    S8.seated(k, lambda: O.SP.client(k, O.MARKS["client"][0], O.MARKS["client"][1], 0.76, look=(0, -1)))
    S8.desk(k)
    O.SP.don(k, *DON, face="smug", look=(-1, 0))
    return np.ndarray((O.H * 2, O.W * 2, 4), np.uint8, s.get_data())[..., :3].copy()


if __name__ == "__main__":
    img = render()
    cv2.imwrite(os.path.join(OUT, "62_office_work.png"), img)
    print("wrote 62_office_work.png")
