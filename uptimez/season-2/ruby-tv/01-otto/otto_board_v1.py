"""Ruby TV 1, "Two Teeth": Ruby sells Dr. Otto on her show. Existing art only.   E02_CUT=... python3 otto_board_v1.py -> /tmp/Ruby_TV_1_Otto_v1.png"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import cv2, numpy as np, tv_kit as K
BD = os.path.join(K.S2, "characters", "new_faces_library", "bodies_v2")


def o(n):
    r = K.B1.cell(os.path.join(BD, "otto_01-08.jpg" if n < 9 else "otto_09-16_A.jpg"), 2, 4, (n - 1) % 8, 12); a = r[..., 3].copy(); c, _ = cv2.findContours((a > 40).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros_like(a); cv2.drawContours(m, [c[int(np.argmax([cv2.contourArea(q) for q in c]))]], -1, 255, -1); m[:, :] = np.where(m > 0, m, 0); g = r[..., :3].astype(int); hd = np.zeros_like(a); hd[:int(a.shape[0] * .33)] = 255; r[..., 3] = np.where((hd > 0) & (m > 0), np.maximum(a, m), a); ys, xs = np.nonzero(a > 40); return r[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def both(rn, on, cx=800, top=400, k=1.86):
    return K.strap(K.put(K.ruby(rn), o(on), k, cx, top), 'DR. OTTO', 'DENTIST')


def solo(on, cx=540, top=400, k=2.1):
    bg = K.SU.C.crop(K.SU.empty(K.SU.base()), 500, 330, 560); return K.strap(K.live(K.put(cv2.GaussianBlur(bg, (0, 0), 9), o(on), k, cx, top), y=190), 'DR. OTTO', 'DENTIST')


def ting(im, x, y, s=170):
    return K.sparkle.draw(im, x, y, s, .45)


def jar(im, n, x, base, k=.95):
    j = cv2.imread(os.path.join(K.S2, "location-pack", "dentist", "props", "jar_%s.png" % n), -1); return K.put(im, j, k, x, base - j.shape[0] * k)


def table(im, y=1260):
    def f(c):
        c.rectangle(-10, y, 1100, 700); c.set_source_rgb(.55, .05, .11); c.fill_preserve(); c.set_source_rgb(*K.C.INK); c.set_line_width(8); c.stroke(); c.rectangle(-10, y, 1100, 56); c.set_source_rgb(.93, .76, .40); c.fill_preserve(); c.set_source_rgb(*K.C.INK); c.stroke(); K.C.text(c, "TODAY'S SPONSOR", 540, 1600, 50, (.98, .85, .5), 8); K.C.text(c, 'DR. OTTO', 540, 1700, 104, line=12)
    return K.C.ink(im, f)


a = ting(K.ruby("R06", 1., 40, 250), 590, 812, 120)
S = [(a, "1. 0:00-0:01", "Šypsena: TING. Blykstelėja į ekraną."),
     (K.cap(both("R04", 4), "ruby", "This man changed my life!"), "2. Reklama", "Otto moja. Eilutė iš WoM #1."),
     (K.cap(solo(14), "otto", "Only two teeth."), "3. Otto sąžiningas", "Jis nemoka meluoti."),
     (K.cap(both("R02", 1, 850), "ruby", "Does it hurt?"), "4. Klausimas", "Ruby kiša mikrofoną."),
     (K.cap(solo(9), "otto", "Not me."), "5. Atsakymas", "Laimingas, nykštys aukštyn."),
     (K.cap(jar(table(both("R01", 1)), "full", 545, 1300, .8), "ruby", "And free candy!", 90), "6. Saldainiai", "Dantistas dalina saldainius."),
     (K.cap(jar(table(both("R25", 1)), "half", 545, 1300, .8), "otto", "They always come back.", 90), "7. KRAKŠT", "Ji paragavo. Burną užsidengia."),
     (K.cap(solo(4), "otto", "See you Friday!"), "8. Kilpa", "Kitas kadras vėl TING: dantis sutaisytas.")]
if __name__ == "__main__":
    K.sheet(S, "/tmp/Ruby_TV_1_Otto_v1.png", 4)
