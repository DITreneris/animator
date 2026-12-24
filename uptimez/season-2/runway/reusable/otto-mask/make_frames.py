"""Dr. Otto pulls his mask down: the grin, the thumb. First and last key for Runway (Seedance 2.6, 4 s), flat magenta behind, both from his own library cells (basic A 1 and 9), the eyes on the same pixels.
python3 make_frames.py <season-2> <uptimez repo> <work dir>"""
import os, sys
G_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(G_, '..', '..', '..', 'ruby-tv', '01-otto', 'film')]
from film import *
MAG = np.full((H, W, 3), (214, 28, 226), np.uint8); MASKC, LINEB = (.86, .94, .985), (.55, .76, .92)
def first():
    b, h_ = otto_hit(); h_ = h_.copy(); h_[1006:] = 0; im = over_(over_(MAG, b), h_)
    def f(c):                                                                              # the same mask, worn: over the nose and the chin, its loops round the ears
        for d in (-1, 1): c.save(); c.translate(541, 0); c.scale(d, 1); c.move_to(188, 900); c.curve_to(215, 880, 225, 850, 236, 812); c.move_to(172, 1010); c.curve_to(214, 985, 232, 940, 240, 880); c.restore(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        c.move_to(352, 893); c.curve_to(420, 862, 480, 850, 541, 848); c.curve_to(602, 850, 662, 862, 730, 893); c.line_to(720, 1008); c.curve_to(680, 1064, 640, 1096, 600, 1106); c.line_to(482, 1106); c.curve_to(442, 1096, 402, 1064, 362, 1008); c.close_path(); c.set_source_rgb(*MASKC); c.fill_preserve(); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
        for y, w, k in ((930, 158, 16), (980, 150, 18), (1030, 122, 14)): c.move_to(541 - w, y + k); c.curve_to(541 - w * .4, y, 541 + w * .4, y, 541 + w, y + k); c.set_source_rgb(*LINEB); c.set_line_width(6); c.stroke()
    return ink(im, f)[..., :3]
def last(): return over_(MAG, layer(otto(9), 2.38, 513, 110))
if __name__ == '__main__':
    a, b = first(), last(); cv2.imwrite(G_ + '/otto_mask_first.png', a); cv2.imwrite(G_ + '/otto_mask_last.png', b); cv2.imwrite(OUT + '/om.jpg', np.hstack([cv2.resize(q, (720, 1280), interpolation=cv2.INTER_AREA) for q in (a, b)]))
