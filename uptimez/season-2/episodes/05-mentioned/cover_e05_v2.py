"""S2 E05 Mentioned: cover A v2, LIKE ME. (Don's line since 25 Dec; v1 said BE LIKE ME.). Don reels whole in the frame with MENTIONED on his forehead; Dr. Otto beside him wants the same.
Emotion: dazed against starstruck. Conflict: the client admires what just hurt the seller. Object: the stamped forehead.   python3 cover_e05_v2.py"""
import os
import cover_e05_v1 as V
import cv2, numpy as np
S, F, HC, H, W = V.S, V.F, V.HC, V.H, V.W; OUT = os.path.join(V.HERE, "covers")


def cover():
    im = V.ground(); o = S.act(S.dusty(*S.otto(49, cell=0, sticker=True)), 1, 1, .02); F.paste(im, o[0], o[1], 792, H + 6 - o[0].shape[0] * 1.72, 1.72)
    im = V.figure(im, (179.2, 312, 4.75), [S.don(57, x=158, pose="rest", big=1.18)]); return HC.title(im, "LIKE ME.", size=250, y=475)


if __name__ == "__main__":
    HC.OUT = OUT; im = cover(); cv2.imwrite(os.path.join(OUT, "cover_e05_A_v2.png"), im); a = HC.checks("e05_A_v2", im)
    old = [cv2.imread(os.path.join(OUT, "cover_e05_%s_v1.png" % n)) for n in "ABC"]; f = lambda q: np.pad(cv2.resize(cv2.resize(q, (120, 213), interpolation=cv2.INTER_AREA), (240, 426), interpolation=cv2.INTER_NEAREST), ((10, 10), (10, 10), (0, 0)), constant_values=255)
    cv2.imwrite(os.path.join(OUT, "cover_e05_A_v2_feed.png"), np.hstack([f(q) for q in [im] + old]))
