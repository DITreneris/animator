"""Work frames for the surgery drawn anew (audit of board v5, Tomas 25 Dec 10:55 "proceed"): our own room 27c nearer, its small TV and its lamp, the canon heads in place. Gemini draws the bodies.
    RW=... E02_CUT=... python3 wom_01_surgery_key_v1.py -> gemini-orders/s2-wom01/40a_ruby_otto.png"""
import os
import cv2, numpy as np
import wom_01_board_v5 as E
A, W, HH = E.A, E.W, E.HH; X, Y, WW = 40, 226, 816                                  # the crop in the 1080 room


def room():
    b = cv2.imread(os.path.join(E.DENT, "gemini", "27c_surgery_patient.jpg")); e = cv2.imread(os.path.join(E.DENT, "gemini", "27d2_surgery_empty.jpg")); m = np.zeros(b.shape[:2], np.uint8); cv2.circle(m, (316, 1486), 86, 255, -1); b[m > 0] = e[m > 0]; return A.zoom(b, X, Y, WW)


def turned(r, deg, z=1):
    r = np.pad(r, ((160, 160), (160, 160), (0, 0))); h, w = r.shape[:2]; return cv2.warpAffine(r, cv2.getRotationMatrix2D((w / 2, h / 2), deg, z), (w, h))


def behind(im, fig):
    h = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); q = ((h[..., 0] > 98) & (h[..., 0] < 116) & (h[..., 1] > 120)).astype(np.uint8); q[:1080] = 0; q = cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)); q = np.maximum.accumulate(q, 0); n = cv2.dilate(q, np.ones((25, 7), np.uint8)); q[(n > 0) & (h[..., 2] < 110)] = 1; q[1330:] = 1; return np.where(q[..., None] > 0, im, fig)


if __name__ == "__main__":
    im = room(); o = turned(E.cell("39a_otto_2", 0), 9); im = behind(im, A.put(im, o, 1.28, o.shape[1] / 2 - 27, 160 + 250, (715, 905))); r = turned(E.ruby_head("R24"), 38); im = A.put(im, r, .54, r.shape[1] / 2, r.shape[0] / 2, (262, 1150))
    p = os.path.join(E.S2, "gemini-orders", "s2-wom01", "40a_ruby_otto.png"); cv2.imwrite(p, im)
