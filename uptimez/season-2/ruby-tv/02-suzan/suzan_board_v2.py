"""Ruby TV 2, "How to Be a Politician's Wife": Suzan in Ruby's armchair, the LIVE lamp switches her face. Existing art only.
    E02_CUT=... python3 suzan_board_v2.py -> /tmp/Ruby_TV_2_Suzan_v2.png     v1: ../../episodes/inserts/word-of-mouth/wom_suzan_board_v1.py"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import cv2, numpy as np, tv_kit as K
SU, C = K.SU, K.C


def plaster(im):
    """a lump of ceiling and its dust: the house arc."""
    def f(c):
        for x, y, r in ((840, 420, 46), (905, 300, 26), (780, 250, 18), (880, 560, 20)):
            c.new_path(); [c.line_to(x + r * q * np.cos(a), y + r * q * np.sin(a)) for a, q in zip(np.linspace(0, 6.283, 8)[:-1], (1, .8, 1.05, .75, 1, .85, 1.1))]; c.close_path(); c.set_source_rgb(.93, .91, .87); c.fill_preserve(); c.set_source_rgb(*C.INK); c.set_line_width(7); c.stroke()
    return C.ink(im, f)


w = lambda who, s: K.cap(SU.wide(), who, s)
S = [(SU.close(3, False), "1. 0:00 LIVE nedega", "Pavargusi. Tyla."),
     (SU.close(0), "2. 0:01 LIVE užsidega", "Veidas šoka į šypseną."),
     (w("ruby", "How do you become a politician's wife?"), "3. Interviu", "Už jų: jo rinkimų plakatas."),
     (K.cap(SU.close(1), "suzan", "Slowly. Then it's too late."), "4. Atsakymas", "Vis dar šypsosi."),
     (K.cap(SU.close(0), "suzan", "Rule one. Smile."), "5. Pirma taisyklė", "LIVE dega."),
     (K.cap(SU.close(3, False), "suzan", "Until the red light goes off."), "6. LIVE užgęsta", "Šypsena nukrenta."),
     (K.cap(plaster(SU.close(2)), "suzan", "Rule two. Never look up."), "7. Antra taisyklė", "Krenta tinkas, ji nežiūri."),
     (K.cap(SU.close(4), "suzan", "Rule three. Pack a suitcase."), "8. Trečia taisyklė", "Šypsnys į šoną."),
     (w("ruby", "Does he help at home?"), "9. Klausimas", "Mike'as iš ekrano: „Yes.“"),
     (K.cap(SU.close(5, False), "suzan", "That's the ad."), "10. Kilpa", "LIVE užgęsta, tada vėl 1 kadras.")]
if __name__ == "__main__":
    K.sheet(S, "/tmp/Ruby_TV_2_Suzan_v2.png", 5)
