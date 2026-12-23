"""Ruby on the phone, putting on lipstick with the other hand (Tomas, 23 Dec 19:09). Joined from her own approved pictures, no new paint: the phone side from #0's base, the lipstick arm from ruby_R16 (no mirror, no pendant).
    lipstick() -> 1080x1920; lipstick(smear=1.) -> the arm has jerked and drawn a line across her cheek.   python3 ruby_lipstick.py -> /tmp/rw/lip.png"""
import os, sys, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); S2 = os.path.abspath(os.path.join(H, "..", "..", "..")); F = 1080 / 644.; q = lambda P: np.int32([(x * F, y * F) for x, y in P])
BASE = cv2.imread(os.path.join(H, "board", "ruby", "base_X.png")); WIDE = cv2.imread(os.path.join(H, "board", "ruby", "onair_X.png")); R16 = cv2.imread(os.path.join(S2, "characters", "ruby_library", "ruby_R16.png"))
ARM = [(296, 340), (304, 330), (318, 340), (338, 372), (362, 378), (394, 400), (398, 450), (394, 490), (408, 520), (440, 562), (462, 596), (470, 640), (440, 652), (412, 640), (384, 590), (362, 530), (346, 486), (348, 462), (334, 456), (316, 412), (302, 372)]


def fill(P, blur=.8):
    m = np.zeros((1920, 1080), np.uint8); cv2.fillPoly(m, [q(P)], 255); return cv2.GaussianBlur(m, (0, 0), blur)[..., None] / 255.


def clean():
    """R16 without the pendant and its chain."""
    o = R16.copy(); m = fill([(247, 404), (319, 404), (322, 430), (318, 470), (302, 520), (286, 535), (274, 490), (260, 440)], .1)[..., 0] > .5; sk = np.median(o[int(405 * F):int(415 * F), int(270 * F):int(300 * F)].reshape(-1, 3), 0); d = np.abs(o.astype(int) - sk).max(2) > 26; b = cv2.dilate((d & m).astype(np.uint8), np.ones((7, 7), np.uint8)) & m.astype(np.uint8); o[b > 0] = sk; cr = np.median(o[int(600 * F):int(640 * F), int(220 * F):int(260 * F)].reshape(-1, 3), 0); cv2.fillPoly(o, [q([(180, 412), (205, 412), (207, 440), (214, 480), (221, 532), (180, 532)])], cr.tolist()); return o


R = clean(); mix = lambda a, b, m: (a * (1 - m) + b * m).astype(np.uint8)


def lipstick(smear=0.):
    o = mix(BASE, R, fill([(186, 410), (200, 392), (246, 392), (300, 392), (460, 392), (644, 392), (644, 1145), (158, 1145), (158, 640), (186, 560)])); tool = fill([(293, 334), (304, 326), (322, 336), (352, 366), (400, 386), (420, 410), (300, 410), (300, 372)]); lips = fill([(242, 310), (324, 310), (324, 362), (242, 362)], 3.)
    if not smear:
        return mix(mix(o, R, lips), R, tool)
    # the number makes her jerk: the head goes off to the left with the phone, the lipstick stays where it was
    h = mix(BASE, WIDE, fill([(160, 153), (392, 153), (392, 262), (160, 262)], 2.)); sys.path.insert(0, H); sys.argv = sys.argv[:1]; import wom_00_cut_v5 as C
    y, x = np.mgrid[0:1920, 0:1080].astype(np.float32); u = np.clip((790 - y) / 210, 0, 1); u = u * u * (3 - 2 * u); d = 96 * smear * u; a = np.deg2rad(5 * smear) * u; X = x + d + (y - 700) * -a; Y = y + (x - 480) * a; X, Y = X.astype(np.float32), Y.astype(np.float32); fg = cv2.remap(h, X, Y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); al = cv2.remap(C.FA, X, Y, cv2.INTER_LINEAR)[..., None]; bk = C.BACK.copy(); bk[:640, 640:795] = BASE[:640, 822:977][:, ::-1]; bk[:222, 640:795] = BASE[120:130, 566:620].reshape(-1, 3).mean(0) if 0 else (113, 170, 252); sk = np.median(R[int(405 * F):int(415 * F), int(270 * F):int(300 * F)].reshape(-1, 3), 0); cv2.fillPoly(bk, [q([(216, 366), (312, 366), (312, 410), (243, 410)])], sk.tolist()); up = bk * (1 - al) + fg * al
    left = np.clip((330 - x) / 40, 0, 1); k = np.clip((np.where(x < 330, 800, 676) - y) / 16, 0, 1)[..., None]; o = (up * k + o * (1 - k)).astype(np.uint8); m0 = np.array([316 * F - 90 * smear, 338 * F + 4]); t = np.array([302 * F, 336 * F])
    p0, p1 = np.array([300 * F - 78 * smear, 337 * F - 8]), np.array([306 * F, 338 * F]); P = [p0 + (p1 - p0) * v + np.array([0, -14 * np.sin(np.pi * v)]) for v in np.linspace(0, 1, 24)]
    for a0, a1 in zip(P, P[1:]):
        cv2.line(o, tuple(np.int32(a0 * 16)), tuple(np.int32(a1 * 16)), (72, 24, 190), 20, cv2.LINE_AA, 4)
    return mix(o, R, tool)


if __name__ == "__main__":
    cv2.imwrite("/tmp/rw/lip.png", np.hstack([cv2.resize(i[:1300], (800, 963), interpolation=cv2.INTER_AREA) for i in (lipstick(), lipstick(1.))]))
