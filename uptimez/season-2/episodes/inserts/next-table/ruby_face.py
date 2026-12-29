"""Ruby's own head on Tomas's 32 pictures (27 Dec 21:30, "blogai istampytas ruby veidas": skin of mine covered her hair line; eyes and lips were small and off the middle).
His body, arm and diamond earring stay. The head is the one of ruby-mic, as in The Debate; the wide eyes are the library's R20; the lips are lips.py on the sounds' own times."""
import os, sys, json, math, types, cv2, numpy as np, soundfile as sf
H_ = os.path.dirname(os.path.abspath(__file__)); S2 = H_.split('season-2')[0] + 'season-2/'; sys.path[:0] = [H_, S2 + 'runway/reusable/ruby-mic']
sm = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1., max(0., u))); N = dict(np=np, math=math, json=json, sf=sf, VOX=H_ + '/voices/', sm=sm); exec(open(S2 + 'ruby-tv/01-otto/film/lips.py').read().split('from moves import *')[1], N); Say, POSE = N['Say'], N['POSE']; sys.modules['lips'] = types.SimpleNamespace(draw_ruby=N['draw_ruby'])
import ruby_mic as RM, work_t1 as T
HEAD = [(860, 46), (930, 48), (1002, 71), (1053, 112), (1086, 163), (1098, 210), (1097, 252), (1088, 292), (1087, 332), (1078, 380), (1080, 400), (1070, 418), (1068, 440), (1079, 460), (1076, 482), (1058, 489), (1040, 478), (1037, 452), (1047, 428), (1036, 416), (1012, 456), (987, 484), (947, 516), (906, 533), (865, 539), (824, 535), (788, 522), (755, 506), (727, 517), (702, 534), (688, 554), (682, 572), (682, 602), (668, 642), (660, 682), (660, 710), (673, 740), (685, 775), (680, 806), (650, 834), (625, 842), (600, 836), (579, 806), (578, 773), (587, 735), (594, 709), (573, 705), (541, 684), (528, 650), (530, 618), (547, 579), (550, 551), (540, 517), (523, 472), (522, 433), (533, 402), (550, 373), (555, 340), (553, 310), (560, 285), (555, 250), (557, 208), (575, 162), (606, 116), (647, 80), (698, 57), (760, 50)]      # as ruby-tv/06-debate/draft.py
FACE = [(634, 213), (1030, 209), (1052, 250), (1056, 300), (1048, 366), (1024, 424), (974, 494), (906, 533), (864, 539), (796, 522), (740, 486), (690, 424), (664, 366), (660, 330), (668, 290), (656, 262), (632, 250)]      # the face with its outline, up to the fringe
HM = np.zeros((1080, 1920), np.uint8); cv2.fillPoly(HM, [np.int32(FACE)], 255, cv2.LINE_AA); HM = cv2.GaussianBlur(HM, (5, 5), 0)
RIG, K, X0, Y0 = RM.Rig(), .61, -271., 535.2; PLATE = cv2.resize(T.terrace(), (1152, 2048), interpolation=cv2.INTER_AREA)
REST = dict(smile=(107, 17, 22, 33, 27, 60, 0, 0, 0), sly=(100, 13, 13, 9, 20, 60, 0, 0, 0), oh=(40, 26, 4, 34, 24, 0, 0, 0, 7), froze=(108, 18, 19, 26, 25, 60, 0, 0, 0))
def wide(dx, dy):
    a = cv2.imread(S2 + 'characters/ruby_library/ruby_R20.png').astype(np.float32); Y, X = np.mgrid[:a.shape[0], :a.shape[1]].astype(np.float32)
    for (ex, ey), d in (((384, 389), dx[0]), ((541, 389), dx[1])): w = np.exp(-((X - ex) / 36) ** 4 - ((Y - ey) / 26) ** 4); X, Y = X - d * w, Y - dy * w
    return cv2.remap(a, X, Y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
EYES = {}; SKIN = np.median(cv2.imread(H_ + '/rc/01.png')[1060:1100, 112:136].reshape(-1, 3), 0)
def head(eyes, p):
    """BGRA 1920x1080; eyes 'smile' (hers on air, looking to the left), 'left' and 'down' (wide)"""
    up = eyes == 'shut'; lids = dict(wink=(818,), shut=(818, 961), blink=(818, 961)).get(eyes, ()); eyes = "smile" if lids else eyes      # her lids are those of ruby-mic (the wink of Ruby TV 1)
    q = RIG.draw(math.radians(85), math.radians(95), math.radians(90), 1., np.array(p, float), 0.)[420:].copy(); sk = np.array([float(v) for v in RIG.sk])
    o = RIG.draw(math.radians(85), math.radians(95), math.radians(90), 1., None, 0.)[420:]; y = np.s_[386:408, 846:904]; f = np.abs(q[y][..., :3] - sk).max(2) < 26; q[y][..., :3][f] = o[y][..., :3][f]      # the foot of her nose
    hr = q[236, 642, :3].copy(); q[210:218, 692:1030, :3] = sk; q[206:219, 672:692, :3] = RM.INK; cv2.fillPoly(q, [np.int32([(630, 206), (674, 206), (665, 230), (630, 230)])], (*[int(v) for v in hr], 255))
    if eyes == 'smile':                                                                          # her eyes look right in the drawing; each takes the other's place, mirrored
        for y0, y1, w in ((266, 343, 139), (343, 372, 122)): l, r = q[y0:y1, 740:740 + w, :3].copy(), q[y0:y1, 1019 - w:1019, :3].copy(); q[y0:y1, 740:740 + w, :3], q[y0:y1, 1019 - w:1019, :3] = r[:, ::-1], l[:, ::-1]
    e = 'left' if eyes == 'smile' else eyes
    if e not in EYES:
        a = wide(*dict(left=((-9, -4), 0), down=((-8, -4), 3))[e]); s = .84; M = np.float32([[s, 0, 879 - 462 * s], [0, s, 326 - 389 * s]]); w = cv2.warpAffine(a, M, (1920, 1080), flags=cv2.INTER_AREA); l = np.median(a[440:470, 440:500].reshape(-1, 3), 0); m = np.zeros((1080, 1920), np.float32); m[214:372, 726:1034] = 1; m[345:, 846:906] = 0; b = m.copy(); b[266:] = 0; h = np.clip(1 - np.abs(w - l).max(2, keepdims=True) / 60, 0, 1); G = lambda x: cv2.GaussianBlur(x, (0, 0), 2)[..., None]; EYES[e] = np.clip(w + (sk - l) * h, 0, 255), G(m), G(b)
    w, m, b = EYES[e]
    if eyes == 'smile': q[211:264, 700:1034, :3] = sk; m = b                                     # whole eyebrows, as in the library; hers here are half under the fringe
    else: z = q[211:372, 724:1034, :3]; n = q[345:372, 862:896, :3].copy(); z[:] = sk; q[345:372, 862:896, :3] = n
    q[..., :3] = (q[..., :3] * (1 - m) + w * m).astype(np.uint8)
    if 961 in lids: cv2.circle(q, (912, 362), 13, (*[int(v) for v in sk], 255), -1, cv2.LINE_AA)      # the corner of her right eye
    for ex in lids:                                                                               # a wink: the lash line down; a laugh (library sheet B30, P17): both lines arch up
        cv2.ellipse(q, (ex + (-9 if ex < 890 else 9), 322), (74, 41), 0, 0, 360, (*[int(v) for v in sk], 255), -1, cv2.LINE_AA); cv2.ellipse(q, (ex, 332 if up else 312), (47, 24 if up else 21), 0, *((192, 348) if up else (12, 168)), (*RM.INK, 255), 8, cv2.LINE_AA)
    h = np.clip(1.6 - np.abs(q[..., :3] - sk).max(2, keepdims=True) / 24, 0, 1); q[..., :3] = np.clip(q[..., :3] + (SKIN - sk) * h, 0, 255)      # her skin as on her arms here
    cv2.polylines(q, [np.int32([(770, 507), (795, 517), (824, 525), (865, 529), (900, 525)])], False, (*RM.INK, 255), 12, cv2.LINE_AA); q[..., 3] = np.minimum(q[..., 3], HM); return q
LEAN = {}
def lean(i, o):
    """25-32: his computer slanted her whole head sideways. Her upright head of picture 1 goes there instead, moved by dx; -> (dx, picture)"""
    if i not in LEAN:
        o, f = o.copy(), cv2.imread(H_ + '/rc/01.png'); r = np.s_[846:860]; a = f[r][:, 60:300].astype(int); dx = min(range(-55, 5), key=lambda d: np.abs(o[r][:, max(0, 60 + d):300 + d].astype(int) - a[:, max(0, -60 - d):]).mean())
        m = (cv2.absdiff(f, PLATE).max(2) > 22).astype(np.uint8); m[:545] = 0; m[:, 412:] = 0; m[872:] = 0; m[860:, :345] = 0; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8)) | m * (np.mgrid[:2048, :1152][1] > 345) * (np.mgrid[:2048, :1152][0] > 762); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = cv2.drawContours(np.zeros_like(m), [x for x in c if cv2.contourArea(x) > 400], -1, 1, -1)
        o[545:860, :432] = PLATE[545:860, :432]
        M = np.float32([[1, 0, dx], [0, 1, 0]]); g = cv2.GaussianBlur(cv2.warpAffine(m.astype(np.float32), M, (1152, 2048)), (3, 3), 0)[..., None]; o = (o * (1 - g) + cv2.warpAffine(f, M, (1152, 2048)) * g).astype(np.uint8); LEAN[i] = dx, o
    return LEAN[i]
def ruby(i, src, p=None, eyes=None):
    """picture i with her own face; p a pose of lips.py, or None: the rest of that moment"""
    e, r = ('smile', 'smile') if i <= 17 else ('down', 'oh') if i <= 20 else ('smile', 'sly') if i <= 24 else ('smile', 'smile') if i <= 28 else ('left', 'froze'); e = eyes or e; r = 'smile' if eyes else r; q = head(e, REST[r] if p is None else p); im = src.copy(); dx = 0
    if i >= 25: dx, im = lean(i, src); im = im.copy()
    a = q[..., 3:].astype(np.float32) / 255; w = cv2.warpAffine(np.dstack([q[..., :3] * a, q[..., 3:]]).astype(np.float32), np.float32([[K, 0, X0 + dx], [0, K, Y0]]), (440, 1100), flags=cv2.INTER_AREA); a = (w[..., 3:] / 255).clip(0, 1); z = im[:1100, :440]; z[:] = (z * (1 - a) + w[..., :3]).clip(0, 255); return im
def align():
    """the drawing's place and size on his picture 1, by the hair"""
    q = RIG.draw(math.radians(85), math.radians(95), math.radians(90), 1., None, 0.)[420:]; g = lambda x: cv2.GaussianBlur(cv2.cvtColor(x[..., :3], cv2.COLOR_BGR2GRAY), (0, 0), 2); m = np.zeros((1080, 1920), np.uint8); cv2.fillPoly(m, [np.int32(HEAD)], 255); m = cv2.erode(m, np.ones((15, 15))); m[HM > 0] = 0; m[760:] = 0
    t = g(cv2.imread(H_ + '/rc/01.png')).astype(np.float32); a = g(q).astype(np.float32); best = None
    for k in np.arange(.56, .63, .005):
        for x in range(-290, -225, 3):
            for y in range(522, 556, 3):
                M = np.float32([[k, 0, x + (879 * (.594 - k))], [0, k, y + 300 * (.594 - k)]]); w = cv2.warpAffine(a, M, (440, 1100)); n = cv2.warpAffine(m, M, (440, 1100)) > 200; e = np.abs(w - t[:1100, :440])[n].mean()
                if best is None or e < best[0]: best = (e, k, M[0, 2], M[1, 2])
    return best
if __name__ == '__main__':
    if 'align' in sys.argv: print(align()); sys.exit()
    R = [cv2.resize(ruby(i, cv2.imread(H_ + "/rc/%02d.png" % i))[550:1000, 0:420], None, fx=1.7, fy=1.7, interpolation=3) for i in (1, 19, 24, 25, 26, 32)]; cv2.imwrite('/tmp/v.jpg', np.vstack([np.hstack(R[:3]), np.hstack(R[3:])]))
