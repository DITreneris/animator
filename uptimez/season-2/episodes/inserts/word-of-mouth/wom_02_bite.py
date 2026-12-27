"""The bite (Tomas 27 Dec 12:25, A): the bagel holds, he pulls, CRACK, the bagel comes away with the tooth in it. From his Gemini set 39g/39b; only the bagel hand is a layer of its own.
    clench(pull) pull 0..1 stretches; crack(back) back 0..1: how far the bagel has sprung away; stare()."""
import os, cv2, numpy as np
S2 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); BACK = os.path.join(S2, "gemini-orders", "s2-wom01", "back"); INK = (12, 8, 26); W, HH = 1080, 1920; _c = {}
P = np.float32([[97, 1018], [104, 985], [95, 968], [70, 930], [52, 890], [46, 850], [50, 810], [66, 780], [95, 755], [130, 742], [150, 718], [180, 698], [215, 686], [250, 688], [252, 702], [262, 718], [263, 735], [275, 745], [290, 746], [300, 757], [325, 752], [333, 780], [334, 810], [325, 840], [300, 870], [270, 886], [243, 892], [238, 905], [222, 915], [210, 922], [224, 940], [228, 965], [226, 990], [226, 1035], [205, 1050], [160, 1058], [120, 1045], [97, 1025]])
TOOTH = np.float32([[262, 700], [265, 690], [274, 682], [284, 680], [294, 685], [302, 691], [314, 693], [323, 702], [325, 712], [320, 724], [310, 734], [301, 744], [295, 756], [288, 761], [277, 760], [279, 750], [280, 738], [275, 731], [267, 736], [262, 747], [255, 748], [250, 742], [253, 728], [260, 715]])


def pic(n): return _c.setdefault(n, cv2.resize(cv2.imread(os.path.join(BACK, n + ".jpg")), (W, HH), interpolation=cv2.INTER_AREA))
def poly(p, s=.8): m = np.zeros((HH, W), np.uint8); cv2.fillPoly(m, [np.int32(p * 16)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m, (0, 0), s).astype(np.float32)[..., None] / 255
def mix(a, b, m): return (a * (1 - m) + b * m).astype(np.uint8)


def layers():
    if "L" in _c: return _c["L"]
    i = pic("39g_3_pain").copy(); hand = mix(i, pic("39b_client_crack_B"), poly(TOOTH)); m = np.maximum(poly(P), poly(TOOTH)); hole = cv2.dilate((poly(P)[..., 0] > .02).astype(np.uint8), np.ones((9, 9), np.uint8)); cv2.ellipse(hole, (258, 902), (24, 16), -35, 0, 360, 1, -1); hole[1032:] = 0
    b = i.copy(); wall = np.full_like(i, 0); wall[:] = np.median(i[840:880, 335:350].reshape(-1, 3), 0); b[hole > 0] = wall[hole > 0]
    k = cv2.inpaint(i[640:1060, 0:400], hole[640:1060, 0:400], 7, cv2.INPAINT_TELEA); q = np.clip((np.arange(400) - 60) / 140., 0, 1)[None, :, None]; z = b[640:1060, 0:400]; h = hole[640:1060, 0:400, None] > 0; z[:] = np.where(h, (k * (1 - q) + z * q).astype(np.uint8), z)
    skin = np.median(i[770:780, 345:360].reshape(-1, 3), 0); ch = np.float32([[286, 735], [296, 752], [312, 772], [336, 789], [352, 789], [352, 735]]); b = mix(b, np.full_like(b, 0) + np.uint8(skin), poly(ch) * hole[..., None]); cv2.polylines(b, [np.int32([[287, 733], [294, 748], [304, 762], [320, 778], [340, 788]])], False, INK, 11, cv2.LINE_AA)
    green = np.uint8(np.median(i[1000:1030, 262:275].reshape(-1, 3), 0)); b = mix(b, np.full_like(b, 0) + green, poly(np.float32([[272, 925], [236, 975], [222, 1034], [262, 1034], [280, 960]])) * hole[..., None]); cv2.polylines(b, [np.int32([[268, 930], [250, 951], [235, 976], [226, 1004], [222, 1034]])], False, INK, 11, cv2.LINE_AA)
    for o in (b,):                                                                        # his mouth: the loose tooth is a sound one again, the gap is on the bagel's side
        white = tuple(int(v) for v in o[735, 460]); cv2.fillPoly(o, [np.int32([[498, 706], [535, 706], [536, 746], [505, 746], [498, 728]])], white, cv2.LINE_AA); cv2.line(o, (478, 720), (538, 719), INK, 5, cv2.LINE_AA); cv2.fillPoly(o, [np.int32([[421, 690], [451, 692], [452, 716], [446, 724], [428, 724], [422, 716]])], INK, cv2.LINE_AA)
    _c["L"] = (b, hand, m); return _c["L"]


def crack(back=1., eyes=False):
    b, hand, m = layers(); b = mix(b, stare(), poly(BROW, 5.)) if eyes else b; R = cv2.getRotationMatrix2D((160, 1048), 12 * back, 1); f = lambda x: cv2.warpAffine(x, R, (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); a = np.clip(cv2.warpAffine(m, R, (W, HH)), 0, 1)[..., None]; o = mix(b, f(hand), a)
    cuff = pic("39g_3_pain"); q = poly(np.float32([[84, 1018], [97, 1024], [120, 1045], [160, 1055], [205, 1047], [226, 1033], [240, 1030], [240, 1110], [70, 1110]])); return mix(o, cuff, q)
BROW = np.float32([[352, 425], [450, 408], [560, 400], [650, 470], [656, 560], [650, 628], [560, 634], [515, 606], [476, 600], [462, 598], [452, 598], [440, 610], [420, 636], [350, 644], [338, 600], [340, 520]])


def clench(pull=0., side=1.):
    i = pic("39g_2_clench")
    if pull <= 0: return i
    X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(HH, dtype=np.float32)); g = lambda x, y, s: np.exp(-((X - x) ** 2 + (Y - y) ** 2) / (2 * s * s)); a, h = g(190, 830, 130) * pull, g(440, 500, 190) * pull; return cv2.remap(i, X + 34 * a - 24 * h, Y - 16 * a + 14 * h, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def stare():
    o = pic("39b_client_crack_B").copy()
    for (x, y), (nx, ny) in (((422, 572), (398, 582)), ((516, 584), (511, 590))): cv2.circle(o, (x, y), 15, (255, 255, 255), -1, cv2.LINE_AA); cv2.circle(o, (nx, ny), 10, INK, -1, cv2.LINE_AA)
    return o
