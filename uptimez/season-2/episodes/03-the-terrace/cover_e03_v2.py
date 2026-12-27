"""S2 E03 The Terrace: the cover, C "PERFECT." (Tomas, 27 Dec 19:46), v1 with the last ends of rail and light trimmed off the hair.  python3 cover_e03_v2.py"""
import cover_e03_v1 as V
import cv2
Q = lambda *p: [((x * .4843 - 540) / 1.02857 + 545, (y * .4843 + 530 - 1100) / 1.02857 + 790) for x, y in p]          # read off a close-up of v1
V.CUT["C"] += [Q((676, 44), (700, 38), (785, 66), (780, 106), (757, 92), (720, 70), (690, 54)), Q((183, 998), (201, 998), (201, 1043), (183, 1043)), Q((1533, 306), (1640, 296), (1612, 317), (1560, 335), (1533, 344)), Q((2003, 356), (2072, 356), (2072, 432), (2050, 412), (2020, 380))]
if __name__ == "__main__": im = V.cover("C"); V.HC.OUT = V.OUT; cv2.imwrite(V.OUT + "/cover_e03_C_v2.png", im); V.HC.checks("e03_C_v2", im)
