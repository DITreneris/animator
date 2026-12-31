"""Order 60: Zoe beside Father on flat magenta, sizes and places for the pour (Vote for Her, Tomas 30 Dec 19:40). Zoe: her walker sheet, first pose; Father: coffee_v1/hold_empty. 1920x1080; everything that matters fits a 1040 px wide strip.   UPTIMEZ_CANON=.. python3 frame_60_zoe_pours.py <out.png>"""
import sys, os; out = os.path.abspath(sys.argv[1]); H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, "../../episodes/inserts/word-of-mouth"); sys.path.insert(0, W); sys.argv = ["x", "/tmp", "/tmp", "/tmp"]
import wom_vote_stills_v1 as S, cv2, numpy as np
o = np.full((1080, 1920, 3), (255, 0, 255), np.float32)
def lay(p, cx, top, k):
    global o; p = p.astype(np.float32); a = p[..., 3:] / 255; M = np.float32([[k, 0, cx - p.shape[1] * k / 2], [0, k, top]]); q = cv2.warpAffine(np.dstack([p[..., :3] * a, a]), M, (1920, 1080), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC).clip(0, 255); a = q[..., 3:].clip(0, 1); o = o * (1 - a) + q[..., :3]
z = S.zoe(0); print(z.shape); lay(z, 660, 265, 1.22); lay(S.dad("hold_empty"), 1180, 30, .70); cv2.imwrite(out, np.uint8(o.clip(0, 255)))
