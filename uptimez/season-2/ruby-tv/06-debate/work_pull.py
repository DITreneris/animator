"""Gemini order 2: Ruby's free hand on the bag's handle, pulling; Cain doesn't let go. Everything is ours: his hug (order 1), Ruby with the mic (ruby_palm), the straight arm from LOST COUNT (ruby_note_take, the watch left out), her fist from R02 round the handle.
python3 work_pull.py -> art/cain_hug.png, gemini/2_pull_work.png"""
import os, math, cv2, numpy as np
H_ = os.path.dirname(os.path.abspath(__file__)); S2 = H_ + '/../..'; Q = 2048; Z = Q / 1080; TOP = 400          # the picture = the film's frame from y 400, 1080 wide
def key(p):
    """magenta out, edge colours unmixed."""
    f = cv2.imread(p).astype(np.float32); m = np.minimum(f[..., 0], f[..., 2]) - f[..., 1]; a = (1 - (m - 105) / 125).clip(0, 1)[..., None]; c = ((f - (1 - a) * np.float32([255, 0, 255])) / np.maximum(a, .05)).clip(0, 255); return np.dstack([c, a * 255]).astype(np.uint8)
def cut(q, pts, keep=True): m = np.zeros(q.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(pts)], 255, cv2.LINE_AA); q = q.copy(); q[..., 3] = np.minimum(q[..., 3], m if keep else 255 - m); return q
def lay(im, q, k, deg, src, dst):
    """q's point src on the frame's point dst, scale k (frame px), turned deg clockwise."""
    k *= Z; t = math.radians(deg); R = k * np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]); d = np.array([dst[0], dst[1] - TOP]) * Z; m = np.hstack([R, (d - R @ np.array(src, float))[:, None]])
    a = q[..., 3:].astype(np.float32) / 255; p = cv2.warpAffine(np.dstack([q[..., :3] * a, q[..., 3:]]).astype(np.float32), np.float32(m), (Q, Q), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR); w = (p[..., 3:] / 255).clip(0, 1); return (im * (1 - w) + p[..., :3]).clip(0, 255).astype(np.uint8)
CAIN_K, CAIN_AT = .501, (753, 440)                                                                         # hug drawing: (724.5, 201) -> CAIN_AT
RK, GRIP = .70, (CAIN_AT[0] + (640 - 724.5) * .501, CAIN_AT[1] + (1352 - 201) * .501); WRIST = (GRIP[0] - 50, GRIP[1] - 20); AK = .85 * RK
SH = (WRIST[0] - 555 * AK, WRIST[1] - 127 * AK)
FIST = [(701, 849), (722, 826), (740, 811), (757, 805), (770, 806), (842, 818), (858, 829), (868, 850), (864, 870), (856, 880), (855, 893), (843, 902), (843, 917), (831, 927), (828, 944), (815, 955), (795, 957), (740, 951), (716, 944), (703, 936)]
if __name__ == '__main__':
    hug = key(H_ + '/gemini/1_hug_take.jpg'); cv2.imwrite(H_ + '/art/cain_hug.png', hug); im = np.full((Q, Q, 3), (255, 0, 255), np.uint8); im = lay(im, hug, CAIN_K, 0, (724.5, 201), CAIN_AT)
    ruby = cut(cv2.imread(S2 + '/runway/reusable/ruby-otto-hero/ruby_palm.png', -1), [(462, 1095), (800, 1095), (800, 1500), (450, 1500), (443, 1420), (452, 1380), (462, 1330), (450, 1270), (436, 1225), (462, 1180)], False); im = lay(im, ruby, RK, 0, (470, 1165), SH)
    arm = key(H_ + '/../03-dad/gemini/ruby_note_take.jpg'); sk = (np.abs(arm[..., :3].astype(int) - (142, 182, 234)).sum(-1) < 70); arm[sk, :3] = (arm[sk, :3] * np.float32([137 / 142, 183 / 182, 253 / 234])).clip(0, 255)
    arm = cut(arm, [(1268, 765), (1300, 730), (1400, 745), (1675, 855), (1700, 862), (1912, 872), (1912, 985), (1650, 990), (1348, 885), (1332, 916), (1336, 935), (1285, 935)]); im = lay(im, arm, AK, 0, (1345, 800), SH)
    r = cv2.imread(S2 + '/characters/ruby_library/ruby_R02.png'); im = lay(im, cut(np.dstack([r, np.full(r.shape[:2], 255, np.uint8)]), FIST), AK * 1.02, 30, (795, 885), GRIP)
    cv2.imwrite(H_ + '/gemini/2_pull_work.png', im)
