"""Order 62: Mom, the robot and Pam seen from behind, watching the television (Vote for Her, the song; Tomas 30 Dec 20:19: "is nugaros ... pridek pavyzdzius tik paciu heroju").
On green, not magenta: Pam's cardigan and Mom's roller are purple; Mom's teal has as much blue as green, so a green key leaves it. Sizes: line-up v4 (Mom .83, Pam .72, the robot .65).
UPTIMEZ_CANON=.. python3 frame_62_three_backs.py <out.png> <the film's own arguments, as in wom_vote_film_v1.py>"""
import sys, os; out = os.path.abspath(sys.argv[1]); H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, "../../episodes/inserts/word-of-mouth"); sys.path.insert(0, W); sys.argv = ["x"] + sys.argv[2:]
import wom_vote_film_v1 as V, cv2, numpy as np
S = V.S; o = np.full((1080, 1920, 3), (0, 255, 0), np.float32)
def lay(p, cx, foot, h):
    global o; a = p[..., 3] > 128; ys, xs = np.nonzero(a.any(1))[0], np.nonzero(a.any(0))[0]; p = p[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1].astype(np.float32); k = h / p.shape[0]; a = p[..., 3:] / 255
    q = cv2.warpAffine(np.dstack([p[..., :3] * a, a]), np.float32([[k, 0, cx - p.shape[1] * k / 2], [0, k, foot - h]]), (1920, 1080), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); a = q[..., 3:].clip(0, 1); o = o * (1 - a) + q[..., :3].clip(0, 255) * a
P = S.C; mom = S.cell(P + "mom_gemini/library_v1/mom_library_E_basic.png", 0, 4, 2, rows=2); pam = S.cell(P + "pam_gemini/library_v2/pam_library_T_turn.png", 4, 4, eat=7)
def fill(p):                                                                                              # the sheet's cream ground is also the cream inside her roller and blouse
    n, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(p[..., 3] < 128)); e = {l[0, 0], l[0, -1], l[-1, 0], l[-1, -1]}; q = p.copy()
    for i in range(1, n):
        if i not in e and st[i, 4] > 30: m = cv2.dilate(np.uint8(l == i), np.ones((5, 5))) > 0; w = m & (p[..., 3] < 250); q[w] = (226, 243, 254, 255)
    return q
mom = fill(mom); rob = V.rig(lambda c: V.RM.robot(c, 800, 1700, 4.9, (0., 0, 0, (-22, -6), (22, 6)), "eager", (0, 0), 1, talk=0, badge=False, head_dx=0, head_rot=0., wobble=0.), w=1600)
FT = 1040; lay(mom, 420, FT, 985); lay(rob, 960, FT, 985 * .65 / .83); lay(pam, 1500, FT, 985 * .72 / .83); cv2.imwrite(out, np.uint8(o.clip(0, 255)))
