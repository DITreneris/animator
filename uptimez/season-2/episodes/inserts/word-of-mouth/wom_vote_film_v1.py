"""VOTE FOR HER, the moving draft (30 Dec, after the voice-over's version B). 24 a second, drawn at 1080x1920.
./build_vote.sh does all of it (it makes every folder named here).   python3 wom_vote_film_v1.py <parts> <work> <sofia clip> <Sofia: gag frames> <out.mp4> <Zoe's clip frames zw, beside them zp dv vv> <Sofia: talk frames dt, beside them dx dl> <fan.wav>      env ONLY_F=1,2  SOUND=1 (sound alone)  SIZE=540"""
import sys, os, json, math, subprocess; AR = sys.argv[1:]
import wom_vote_fan_test as F, cv2, numpy as np, cairo, soundfile as sf, scipy.signal as sg, multiprocessing as mp
S = F.S; put, on, unmul, W, HH, VP, ez = S.put, S.on, S.unmul, S.W, S.HH, S.VP, F.ez; cv2.setNumThreads(0); H = S.H; VD = H + "/voices_vote/"; R = 48000; WK, OUT, TALK = AR[1], AR[4], AR[6]; SONG = os.path.join(os.path.dirname(AR[6]), "dx"); F.DV = AR[3]; SIZE = int(os.environ.get("SIZE", 540))
sys.path.insert(0, os.path.join(S.S2, "episodes/inserts/follow-the-money")); import ftm_bubbles_v1 as FB, studio_downtime_s2 as DT; from kit import Ctx; MUG = 3.2; sys.path[:0] = [S.S2 + "/characters"]; import robot_mf as RM, pam_mf as PM
LIPS = json.load(open(VD + "lips.json")); DUR = {n: len(sf.read(VD + n + ".wav")[0]) / R for n in LIPS}
# ---- time, in frames; 31 Dec 09:03 (Tomas: long, too many pauses): only heads and tails of shots are cut, 44.4 s to 39
at = lambda n: LINE[n]; end = lambda n: LINE[n] + int(math.ceil(DUR[n] * 24)); LINE = {}
HIT = 7; LINE["dad_star"] = 16; XL = 21; X0 = end("dad_star") + 4; LINE["vale_sofia"] = X0 + XL + 9; B0 = end("vale_sofia") + 7
LINE["sofia_coffee"] = B0 + 6; C0 = end("sofia_coffee") + 8; LINE["zoe_selfie"] = C0 + 7; FLASH = end("zoe_selfie") + 3; D0 = FLASH + 12
LINE["vale_vote"] = D0 + 7; E0 = end("vale_vote") + 5; F0 = E0 + 29; LINE["dad_vote"] = F0 + 9; YL = 18; Y0 = end("dad_vote") + 5; LINE["pam_which"] = Y0 + YL + 6
G0 = end("pam_which") + 5; LINE["dad_free"] = G0 + 17; H0 = end("dad_free") + 7; TAP = H0 + 13; I0 = TAP + 19; VT = 10; RV = I0 + 4 * VT; R0 = RV + 36; HUM = R0 + 4; HL = int(len(sf.read(VD + "robot_hum.wav")[0]) / R * 24); J0 = HUM + HL + 3                  # the robot hums her song (wom_vote_robot.py, take 1 a little slower: Tomas, 30 Dec 17:37)
LINE["robot_hum"] = HUM; DUR["robot_hum"] = HL / 24
JG = 8; LINE["vale_and"] = J0 + 26 - JG; LINE["vale_zoe"] = J0 + 66 - JG; K0 = end("vale_zoe") + 15; LINE["zoe_coffee"] = K0 + 15; KL = 58; Q0 = K0 + KL; L0 = Q0 + 26; LINE["dad_other"] = L0 + 5; Z0 = end("dad_other") + 11; N = Z0 + 22
def lip(n, f):
    t = (f - LINE[n]) / 24; return next((c for a, b, c in LIPS[n] if a <= t < b), "") if -.1 < t < DUR[n] else ""
def loud(n, f):
    if n not in F.S._c.setdefault("env", {}): a = sf.read(VD + n + ".wav")[0]; F.S._c["env"][n] = [float(np.sqrt((a[int(i / 24 * R):int((i + 1) / 24 * R)] ** 2).mean() + 1e-9)) for i in range(int(DUR[n] * 24) + 1)]
    e = F.S._c["env"][n]; i = f - LINE[n]; return min(1., e[i] / .16) if 0 <= i < len(e) else 0.
# ---- mouths in the figure's own ink, the painted one covered with his own skin
JAW = [1.]                                                                                             # how far this frame's voice opens it
def jaw(n, f): JAW[0] = .74 + .52 * loud(n, f)
def lips(p, x, y, c_, s, er, dy=24):
    if not c_: return p
    p = p.copy(); sk = np.median(p[y + int(er[1] * 1.15):y + int(er[1] * 1.15) + 8, x - 12:x + 12, :3].reshape(-1, 3), 0); m = np.zeros(p.shape[:2], np.float32); cv2.ellipse(m, (x, y), er, 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; q = p[..., :3] * (1 - m) + sk * m; q = np.ascontiguousarray(q.clip(0, 255).astype(np.uint8))
    def f(c):
        ink = (.13, .08, .08); c.set_line_cap(1)
        if c_ == "M": c.set_source_rgb(*ink); c.set_line_width(6 * s / 5); c.move_to(x - 11 * s, y); c.line_to(x + 11 * s, y); c.stroke(); return
        w, h = {"A": (10, 9), "E": (12, 5.5), "O": (7.5, 8), "U": (5, 5.5), "F": (10, 4), "C": (9.5, 5)}[c_]; w, h = w * s, h * s * JAW[0]
        def e(): c.save(); c.translate(x, y + h * .25); c.scale(w, h); c.arc(0, 0, 1, 0, 7); c.restore()
        e(); c.set_source_rgb(.36, .08, .10); c.fill(); c.save(); e(); c.clip()
        if c_ in "EFC": c.set_source_rgb(.97, .96, .94); c.rectangle(x - w, y + h * .25 - h, 2 * w, h * (.8 if c_ == "F" else .6)); c.fill()
        if c_ in "AO": c.set_source_rgb(.80, .33, .35); c.save(); c.translate(x, y + h * 1.15); c.scale(w * .7, h * .5); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
        c.restore(); e(); c.set_source_rgb(*ink); c.set_line_width(5.5 * s / 5); c.stroke()
    on(q, f); return np.dstack([q, p[..., 3]])
DADM = lambda p, c, k=1.: lips(p, 623, 537, c, 5.6, (88, 40))
DADH = lambda p, c: lips(p, 519, 519, c, 5.4, (84, 38))
ZOEH = lambda p, c: lips(p, 665, 733, c, 5.6, (132, 48))
def cam(o, z, cx, cy, sh=0):                                                                              # never past the picture's own edge
    b = lambda v, h: min(max(v, h / z), 2 * h - h / z); return F.cam(o, z, b(cx, 540), b(cy, 960) + sh) if abs(z - 1) > 1e-4 or sh else o
WHO = VP.who
def lean(body, sh, sq, yh=806.):                                                                          # a figure with his palms on the table leans and bows about his wrists; the hands' own layer stays
    b = body.astype(np.float32); b[..., :3] *= b[..., 3:] / 255.; b = cv2.warpAffine(b, np.float32([[1, -sh, sh * yh], [0, 1 - sq, sq * yh]]), (b.shape[1], b.shape[0])); b[..., :3] /= np.maximum(b[..., 3:] / 255., 1e-3); return b.clip(0, 255).astype(np.uint8)
def who(n):                                                                                              # "vale_mid@4": the same drawing, his head 4 px lower: he talks with his head too
    if "%" in n: a, q = n.split("%"); i, j = map(int, q.split(",")); b, h, T = who(a); return lean(b, .022 * i, .012 * j), h, T
    if n[-1] == "~": b, h, T = who(n[:-1]); return b, h * 0, T                                               # without his hands: they come from the drumming clip
    if n[:6] == "vale_x": return memo(("vx", n), lambda: vface(int(n[6:8])))
    if "@" not in n: return WHO(n) if n[:7] != "vale_m_" else memo(("vm", n), lambda: vmouth(n))
    a, d = n.split("@"); d = int(d); b, h, T = who(a); src = b; b = b.copy(); b[d:470 + d] = src[:470]; return b, h, T
VP.who = who; nod = lambda n, f, m: "%s@%d" % (m if m[-1] == "M" else m + str(min(5, int(6 * loud(n, f)))), round(8 * loud(n, f))) if m else m      # the digit: how far the voice opens him
def memo(k, f):
    if k not in S._c: S._c[k] = f()
    return S._c[k]
VM = {"A": "vale_m_A", "O": "vale_m_O", "E": "vale_m_E", "C": "vale_m_C", "U": "vale_m_U", "F": "vale_m_F", "M": "vale_m_M"}
VBOX = (454, 386, 578, 450)
def valetone(p, base):
    """a library face in the painted Vale's own colours: his skin with its soft shading, his folds as strong, his black hair (Tomas, 31 Dec 07:20)"""
    f, g = p[..., :3], base[..., :3].astype(np.float32); skin = lambda q, al: (al > 250) & (q[..., 2] > 190) & (q[..., 1] > 140) & (q[..., 2] - q[..., 0] > 25)
    m = skin(g, base[..., 3]); m[560:] = False; ref = np.median(g[m], 0); w = np.float32(m); B = lambda x: cv2.GaussianBlur(x, (0, 0), 14); lo = B(g * w[..., None]) / np.maximum(B(w), .02)[..., None] - ref; lo = np.where(B(w)[..., None] > .1, lo, 0).clip(-14, 10)
    a = np.maximum(p[..., 3:], 1) / 255; q = f / a; n = skin(q, p[..., 3]); n[560:] = False; med = np.median(q[n], 0); warm = ((q[..., 2] - q[..., 0]) / 45).clip(0, 1) * ((q[..., 2] - 70) / 110).clip(0, 1) * np.float32((q[..., 1] > q[..., 2] * .55))
    d = q - med; fold = ((-d[..., 1] - 4) / 8).clip(0, 1) * ((60 + d[..., 1]) / 20).clip(0, 1); t = med + d * (1 + .7 * fold[..., None]) + (ref - med) + lo; o = q * (1 - warm[..., None]) + t * warm[..., None]
    dark = ((75 - q.max(2)) / 25).clip(0, 1); dark[330:] = 0; o = o * (1 - dark[..., None]) + (o.mean(2, keepdims=True) * np.float32([1.12, .92, .92])) * dark[..., None]
    return np.dstack([o.clip(0, 255) * a, p[..., 3]])
def vface(i):
    """one of his 48 library faces on the painted body, by the head's own box: he acts with his face, nobody bends him (Tomas, 30 Dec 20:14)"""
    b, h, T = WHO("vale"); l = cv2.imread(S.S2 + "/characters/new_faces_library/vale/%02d.png" % i, -1).astype(np.float32); l[..., :3] *= l[..., 3:] / 255; kx, ky = 353 / 267., 371 / 299.
    w = cv2.warpAffine(l, np.float32([[kx, 0, 512 - 159 * kx], [0, ky, 111 - 10 * ky]]), (b.shape[1], b.shape[0]), flags=cv2.INTER_CUBIC).clip(0, 255); w = valetone(w, b); a = w[..., 3:] / 255; o = b.astype(np.float32); al = np.maximum(o[..., 3:], w[..., 3:])
    return np.dstack([(o[..., :3] * (1 - a) + w[..., :3]).clip(0, 255), al]).astype(np.uint8), h, T
def vmouth(n):
    """his own painted mouths made narrower, wider, flatter: seven sounds from two drawings (Tomas, 30 Dec 18:33)"""
    c, j = n[7], (int(n[8]) if len(n) > 8 else 3)
    if c == "M": return WHO("vale")
    src = WHO("vale_open" if c in "OA" else "vale_mid")[0]; kx, ky = {"O": (.58, 1.05), "E": (1.22, .82), "U": (.56, .95), "F": (1.02, .52), "A": (1., 1.), "C": (.94, .92)}[c]; ky *= .72 + .085 * j; kx *= 1.03 - .012 * j
    x0, y0, x1, y1 = VBOX; p = src[y0:y1, x0:x1, :3].astype(np.float32); sk = np.median(np.r_[p[:3].reshape(-1, 3), p[-3:].reshape(-1, 3)], 0); m = np.uint8(np.abs(p - sk).max(2) > 26); k, l, st, ce = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((3, 3)))); i = 1 + st[1:, 4].argmax(); a = cv2.GaussianBlur(np.float32(l == i), (0, 0), .8); cx, cy = ce[i]
    M_ = np.float32([[kx, 0, cx - kx * cx], [0, ky, cy - ky * cy]]); t = lambda q: cv2.warpAffine(q, M_, (x1 - x0, y1 - y0), flags=cv2.INTER_CUBIC); q = t(p * a[..., None]); a2 = t(a).clip(0, 1)[..., None]
    o = src.copy(); clean = cv2.inpaint(np.uint8(p), cv2.dilate(np.uint8(a > .05), np.ones((7, 7))), 5, cv2.INPAINT_TELEA).astype(np.float32); o[y0:y1, x0:x1, :3] = (clean * (1 - a2) + q).clip(0, 255).astype(np.uint8); b, h, T = WHO("vale_mid"); return o, h, T
# ---- the shots
SOFTV = lambda i: memo(("tv", i), lambda: _tv(i))
def _tv(i):
    v = cv2.VideoCapture(S.CLIP); v.set(1, 204 + i); _, f = v.read(); f = cv2.resize(f, (1080, 1920))[380:1330].copy()
    q = f[740:, 585:]; m = np.uint8((q.max(2) < 95) | ((q[..., 2] > 190) & (q[..., 0] < 70))) * 255; h = lambda x, i=cv2.INTER_AREA: cv2.resize(x, None, fx=.25, fy=.25, interpolation=i); m = cv2.dilate(m, np.ones((25, 25)))      # the train of her dress, cut by the screen, was a black hump over Dad's head
    fill = cv2.resize(cv2.inpaint(h(q), np.uint8(h(m, 0) > 0), 5, cv2.INPAINT_TELEA), (q.shape[1], q.shape[0]), interpolation=cv2.INTER_CUBIC); a = cv2.GaussianBlur(np.float32(m / 255.), (0, 0), 3)[..., None]; f[740:, 585:] = np.uint8(q * (1 - a) + fill * a)
    def side(c):                                                                                        # the screen's sides: the set's own pink, no streaks from her hair
        ok = np.float32((c[..., 1] < 60) & (c.max(2) > 95)); w = cv2.GaussianBlur(ok.sum(1)[:, None], (0, 0), sigmaX=1, sigmaY=30); return cv2.GaussianBlur((c * ok[..., None]).sum(1)[:, None], (0, 0), sigmaX=1, sigmaY=30).reshape(-1, 1, 3) / np.maximum(w, 1e-3).reshape(-1, 1, 1)
    L_, R_ = [np.uint8(np.repeat(side(f[:, x].astype(np.float32)), 304, 1).clip(0, 255)) for x in (slice(0, 24), slice(1056, 1080))]
    return cv2.resize(np.hstack([L_, f, R_]), (1280, 720), interpolation=cv2.INTER_AREA)
def studio(vm, tv, key):
    q = S._c.setdefault("st", {}); k = vm, key
    if k not in q:
        if len(q) > 24: q.pop(next(iter(q)))
        q[k] = VP.scene("podcast", [(vm, 270, .74)], tv=tv)
    return q[k]
DVC = os.path.join(os.path.dirname(AR[5]), "dv")                                                                                    # the frames of Tomas's Gemini clip of 31 Dec 06:56 (order 63), 1280x720, 240 of them
def smoke(sm):                                                                                          # only wide pieces of it and never his head: lines and fingers stay as drawn
    cv2.ellipse(sm, (642, 140), (152, 152), 0, 0, 360, 0, -1); e = cv2.getStructuringElement(2, (13, 13)); return cv2.min(cv2.dilate(cv2.erode(sm, e), cv2.getStructuringElement(2, (17, 17))), cv2.morphologyEx(sm, cv2.MORPH_CLOSE, np.ones((5, 5))))
def dadkey(i):
    c = cv2.imread(DVC + "/%03d.png" % i).astype(np.float32); m = cv2.GaussianBlur(np.minimum(c[..., 0], c[..., 2]) - c[..., 1], (0, 0), .7); b = np.median(c[20:200, 20:200].reshape(-1, 3), 0); a = (1 - np.clip((m / (min(b[0], b[2]) - b[1]) - .10) / .78, 0, 1))[..., None]
    f = ((c - (1 - a) * b) / np.maximum(a, .1)).clip(0, 255); v = f[..., 1] + 7; e = (np.minimum(f[..., 0], f[..., 2]) > v) & (m > 14)
    for j in (0, 2): f[..., j] = np.where(e, np.minimum(f[..., j], v), f[..., j])
    t = f.max(2) - f.min(2); sm = np.uint8((t < 60) & (f.min(2) > 70) & (f.max(2) < 225) & (a[..., 0] > .05)); sm[:, :655] = 0; sm[400:] = 0; sm[:235, :735] = 0; sm = cv2.GaussianBlur(np.float32(smoke(sm)), (0, 0), 1.2)[..., None] if i > 40 else np.zeros_like(a)      # the smoke: one soft grey, none of the key's green or pink
    if i > 40:                                                                                          # on his face the smoke is only a veil (Tomas, 31 Dec 07:55)
        e = np.zeros(t.shape, np.uint8); cv2.ellipse(e, (642, 140), (134, 146), 0, 0, 360, 1, -1); e[:196] = 0; e[:, :655] = 0; sk = np.median(f[200:230, 545:575].reshape(-1, 3), 0); w = cv2.GaussianBlur(np.float32(((68 - t) / 16).clip(0, 1) * e * (f.min(2) > 105)), (0, 0), 1.)[..., None]; f = f * (1 - .72 * w) + sk * .72 * w; t = f.max(2) - f.min(2)
    if i > 40: h = np.ones(t.shape, np.uint8); cv2.ellipse(h, (642, 140), (150, 150), 0, 0, 360, 0, -1); h[400:] = 0; h[:, :655] = 0; h = (h > 0) & (t < 64) & (f.min(2) > 60); f = np.where(h[..., None], f.mean(2)[..., None], f)
    y = cv2.GaussianBlur(f.mean(2), (0, 0), 3)[..., None]; f = f * (1 - sm) + (y * np.float32([1.02, .99, 1.])) * sm; a = a * (1 - sm) + cv2.GaussianBlur(a[..., 0], (0, 0), 3)[..., None] * sm
    r = np.ones((720, 1280, 1), np.float32); r[627:] = 0; g = cv2.morphologyEx(np.uint8((f[..., 1] > f[..., 2] + 6) & (f[..., 1] > 90) & (a[..., 0] > .9)), cv2.MORPH_OPEN, np.ones((3, 3))); n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(g[600:690], cv2.MORPH_CLOSE, np.ones((9, 9)))); z = np.uint8(np.isin(l, [j for j in range(1, n) if st[j, 4] > 1500]))
    for y in range(27, 74): x = np.where(z[y])[0]; x = x if len(x) else np.where(z[:y].any(0))[0]; r[600 + y, max(0, x[0] - 5):x[-1] + 6] = 1
    r[627:674] = cv2.blur(r[627:674, :, 0], (3, 5))[..., None]; a = a * r; return np.dstack([f * a, a * 255]).clip(0, 255).astype(np.uint8)      # under the table's edge only the notes show, they stand on it
def valearm(o):
    """Vale's near arm with its hand, whole: he sits in front of Dad's coat, so the coat never cuts his hand"""
    c = cv2.GaussianBlur(o, (0, 0), 1.).astype(int); z = np.zeros(o.shape[:2], np.uint8); w = np.s_[1165:1520, 352:535]; c = c[w]; hand = (c[..., 2] > 195) & (c[..., 1] > 145); hand[:225] = 0; sl = (c.max(2) < 82) & (c.min(2) > 34) & (c.max(2) - c.min(2) < 22); sl[255:] = 0
    n, l, st, ce = cv2.connectedComponentsWithStats(cv2.morphologyEx(np.uint8(sl), cv2.MORPH_OPEN, np.ones((5, 5)))); j = 1 + int(np.argmax(st[1:, 4])); z[w] = cv2.morphologyEx(np.uint8((l == j) | hand), cv2.MORPH_CLOSE, np.ones((13, 13))); return cv2.GaussianBlur(np.float32(cv2.dilate(z, cv2.getStructuringElement(2, (13, 13)))), (0, 0), .8)[..., None]
def dad(base, i, m=None):
    """he and his notes, whole, out of the clip: one hand, never a cut hand over a drawn one (Tomas, 31 Dec 06:36); m: our own mouth"""
    q = memo(("dk", i), lambda: dadkey(i)).astype(np.float32); q = lips(q, 639 + 5 * (i > 40), 236, m, 2.3, (46 if i > 40 else 36, 16)) if m else q; k = 1.2; w = cv2.warpAffine(np.float32(q), np.float32([[k, 0, 778 - 638 * k], [0, k, 1446.3 - 627 * k]]), (1080, 1920), flags=cv2.INTER_CUBIC).clip(0, 255); o = (base * (1 - w[..., 3:] / 255) + w[..., :3]).clip(0, 255)
    if i < 20: q = memo("varm", lambda: valearm(base)); o = o * (1 - q) + base * q
    return np.uint8(o)
def drum(o, i):
    """Vale's two hands on the table, the left one drumming: Tomas's clip of 31 Dec 06:59 (a round of 32 drawings), in this Vale's skin"""
    def g():
        c = cv2.imread(os.path.dirname(AR[5]) + "/vv/%03d.png" % (i % 32 + 1)).astype(np.float32); sk = np.uint8((c[..., 2] > 215) & (c[..., 1] > 170) & (c[..., 0] > 130)); sk[:812] = 0; sk[1000:] = 0; n, l, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(sk, cv2.MORPH_CLOSE, np.ones((13, 13)))); sk &= np.uint8(np.isin(l, [j for j in range(1, n) if st[j, 4] > 6000]))
        m = cv2.GaussianBlur(np.float32(cv2.dilate(sk, cv2.getStructuringElement(2, (21, 21)))), (0, 0), 1.); a = cv2.GaussianBlur(np.float32(sk), (0, 0), 1.)[..., None]; q = np.float32([22, 30, 46]) * (1 - a) + np.float32([175, 201, 243]) * a; w = np.dstack([q * m[..., None], m * 255]); return cv2.warpAffine(w, np.float32([[.7, 0, -407.5], [0, .7, 834]]), (1080, 1920), flags=cv2.INTER_AREA)
    w = memo(("dr", i % 32), g); return np.uint8((o * (1 - w[..., 3:] / 255) + w[..., :3]).clip(0, 255))
def palm(f):                                                                                            # which drawing of the hand: 17 is up, 1 lies on the notes
    if f < HIT: return int(round(17 - 16 * (max(0, f) / HIT) ** 2))
    u = max(beat(f, LINE["dad_star"] + 13, 9), beat(f, LINE["vale_sofia"] + 34, 16)); return int(round(1 + 13 * u)) if u > .02 else 1      # and it lies still between the pats
def beat(f, a, n): u = (f - a) / n; return math.sin(math.pi * u) if 0 < u < 1 else 0.                      # there and back
def A(f):                                                                                               # the slam, the order, Vale
    jaw("dad_star", f)
    v = "vale_blink" if f in (HIT, HIT + 1, HIT + 2) or LINE["vale_sofia"] - 8 <= f < LINE["vale_sofia"] - 5 else nod("vale_sofia", f, VM.get(lip("vale_sofia", f))) or "vale"; i = (f // 2) % 18; i = i if i < 10 else 18 - i
    if f >= X0 + XL and v == "vale": k = LINE["vale_sofia"]; v = "vale_x28" if f < k else "vale_x32" if f >= k + 30 else v      # he looks at Dad, asks, and smirks after "Obviously."
    d = f - X0 - XL; o = dad(studio(v, SOFTV(i), i) if d < 0 else drum(studio(v + "~", SOFTV(i), i), d), palm(f), lip("dad_star", f)); q = f - HIT; sh = 16 * math.exp(-q / 2.) * math.cos(q * 2.6) if 0 <= q < 9 else 0; t = f - XL * (f >= X0); u = ez((t - 20) / (B0 - XL - 20)); w = ez((f - X0 + 8) / 8) if f < X0 else 0; 
    if f >= X0 + XL: return cam(o, 1.12, 0, 1000, sh)                                                    # nearer than the first look at them, and still: he answers
    return cam(o, 1.03 + .10 * u + .75 * w, 540 - 40 * u, 960 + 20 * u - 330 * w, sh)      # w: the camera dives at the television on "her"
def Xs(f):                                                                                              # "her" fills the screen: Sofia on the studio's television, singing (Tomas, 30 Dec 18:59)
    g = f - X0; z = 3.4; M = np.float32([[z, 0, 540 - 540 * z], [0, z, -335 * z]]); w = np.zeros((720, 1280, 3), np.uint8)
    b = memo("xb", lambda: cv2.warpAffine(VP.scene("podcast", [], tv=w), M, (1080, 1920), flags=cv2.INTER_CUBIC)); y0, y1 = int((386 - 335) * z), int((692 - 335) * z)
    def pink():
        p = np.full((1920, 1080, 3), (49, 13, 108), np.uint8); [cv2.circle(p, (560, 700), r, c, -1, cv2.LINE_AA) for r, c in ((640, (64, 20, 148)), (430, (78, 32, 170)))]; return p
    p = memo("xp", pink).copy(); put(p, unmul(cv2.imread(SONG + "/%03d.png" % g, -1)), 520, 105 + 1950 * .82, .82); o = b.copy(); o[y0:y1] = p[y0:y1]
    v = memo("xv", lambda: 1 - .22 * np.clip(np.abs(np.linspace(-1, 1, y1 - y0)) - .75, 0, 1)[:, None, None] * 4); o[y0:y1] = np.uint8(o[y0:y1] * v); return cam(o, 1.0 + .07 * ez(g / XL), 500, 900)
def Ys(f):                                                                                              # and here "her" is two: the picture fills the screen before Pam asks
    g = f - Y0; p = memo("yp", lambda: S.photo(False)).copy(); K = [1 + .30 * math.exp(-(g - a) / 2.4) * math.cos((g - a) * .9) if g >= a else 1 for a in (3, 12)]      # a ring jumps on Zoe, then on Sofia
    full = np.zeros((1920, 1280, 3), np.uint8); full[:720] = p
    def rings(c):
        for (x, y, r), k in zip(((440, 392, 312), (1024, 425, 112)), K): c.arc(x, y, r * k, 0, 7); c.set_source_rgb(.10, .05, .12); c.set_line_width(30 * k); c.stroke_preserve(); c.set_source_rgb(.99, .82, .22); c.set_line_width(17 * k); c.stroke()
    q = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1280, 720); rings(cairo.Context(q)); q.flush(); a = np.ndarray((720, 1280, 4), np.uint8, q.get_data()).astype(np.float32); p = np.uint8((p * (1 - a[..., 3:] / 255.) + a[..., :3]).clip(0, 255))
    o = S.hall(p, 1.50, 548, 600); m = memo("pb", lambda: S.tall(S.reink(S.cell(S.C + "pam_gemini/library_v2/pam_library_T_turn.png", 15, 4, eat=13)))); u = ez((g - 9) / 8)                      # Pam from behind (the next shot's own drawing): to the one, to the other
    put(o, tiltat(m, 5 - 11 * u, m.shape[1] / 2, m.shape[0] * .6), 300 + 420 * u, 2290 + 671 * .8 - 26 * math.sin(math.pi * u), .8); return cam(o, 1.0 + .06 * ez(g / YL), 560, 900)
_bg = F.bg
def softbg(l):
    """the cafe a sixth softer in contrast, so that it stays behind the people (31 Dec 08:46); the roof letters keep theirs, they are the gag"""
    def g():
        b = _bg(l).astype(np.float32); m = np.full((HH, W), .17, np.float32); m[:470, :720] = 0; m = cv2.GaussianBlur(m, (0, 0), 60)[..., None]; return np.uint8((b * (1 - m) + np.float32([176, 150, 140]) * m).clip(0, 255))
    return memo(("soft", l), g).copy()
F.bg = softbg
def zoeorder(g):                                                                                        # Zoe with the full pot, out of her pour clip; she blinks once
    def mk(i):
        q = smiling(zoelayer()).astype(np.float32)
        if i: e = pourkey(i); m = np.zeros(q.shape[:2], np.float32); cv2.ellipse(m, (575, 525), (165, 62), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 7)[..., None] * (q[..., 3:] > 250) * (e[..., 3:] > 250); q = q * (1 - m) + e * m
        return q
    i = {13: 79, 14: 82, 15: 82, 16: 79}.get(g, 0); return memo(("zo", i), lambda: mk(i))
def Bs(f):                                                                                              # she orders from Zoe; the camera draws back, Zoe goes out at the left, and behind her there was a fan all the time (Tomas, 31 Dec 08:27)
    g = f - B0; u = ez((g - 21) / 12); L = lambda a, b: a + (b - a) * u; X, Y, K = F.SOF; z = L(1.95, 1.42)
    o = cv2.warpAffine(F.frame(g % 17, False, sof=np.zeros((8, 8, 4), np.uint8)), np.float32([[z, 0, 540 - L(1055, 698) * z], [0, z, 960 - L(1130, 1200) * z]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    put(o, unmul(cv2.imread(TALK + "/%03d.png" % min(g + 9, 79), -1)), (X - L(684, 698)) * z + 540, (Y - L(1130, 1200)) * z + 960, K * z)
    if u < 1:
        k = 1.3; s_ = 1 - (1 - min(1, (g + 2) / 9.)) ** 2; q = zoeorder(g); w = cv2.warpAffine(q, np.float32([[k, 0, -500 - 170 * (1 - s_) - 1500 * u], [0, k, 1945 - 1080 * k - 14 * abs(math.sin(s_ * math.pi * 2))]]), (W, HH), flags=cv2.INTER_AREA).clip(0, 255); o = np.uint8((o * (1 - w[..., 3:] / 255) + w[..., :3]).clip(0, 255))
    return o
def live(f):                                                                                            # through Zoe's phone: she pops up before the lens, Sofia behind her
    jaw("zoe_selfie", f)
    g = f - C0; o = memo("lv", lambda: cv2.GaussianBlur(F.cam(S.CAFE(), 1.25, 560, 860), (0, 0), 3)).copy(); put(o, unmul(cv2.imread(TALK + "/%03d.png" % (g % 14), -1)), 905, 1560, .47); u = min(1, (g + 4.3) / 6); y = 760 * (1 - u) ** 2 - 34 * math.sin(math.pi * u) * u; c = lip("zoe_selfie", f); w = ez((f - LINE["zoe_selfie"] - 13) / 11); put(o, ZOEH(S.zoe(5), c), 400 - 22 * w, 1700 + y + 95 * w - 7 * loud("zoe_selfie", f), .80 + .10 * w); return o      # w: she comes nearer to the lens on "For the show!"
def view(o):                                                                                             # her phone's camera: the picture between two black bars, the round button
    def d(c):
        c.set_source_rgb(.05, .05, .07); c.rectangle(0, 0, W, 236); c.rectangle(0, 1580, W, 340); c.fill(); c.set_source_rgb(1, 1, 1); c.set_line_width(9); c.arc(540, 1735, 78, 0, 7); c.stroke(); c.arc(540, 1735, 60, 0, 7); c.fill(); c.set_line_width(8); c.set_line_cap(1)
        for x, y, sx, sy in ((60, 292, 1, 1), (1020, 292, -1, 1), (60, 1524, 1, -1), (1020, 1524, -1, -1)): c.move_to(x + 80 * sx, y); c.line_to(x, y); c.line_to(x, y + 80 * sy); c.stroke()
    on(o, d); return o
def card(rings, sc, ang, x, y, o):
    p = memo(("ph", rings), lambda: _photo(rings)); q = cv2.copyMakeBorder(p, 24, 76, 24, 24, cv2.BORDER_CONSTANT, value=(250, 250, 250)); a = np.dstack([q, np.full(q.shape[:2], 255, np.uint8)]).astype(np.float32); h, w = q.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, sc); M[:, 2] += (x - w / 2, y - h / 2); b = cv2.warpAffine(a, M, (W, HH), flags=cv2.INTER_AREA); al = b[..., 3:] / 255; return np.uint8(o * (1 - al) + b[..., :3])
def _photo(n):
    o = S.photo(False)
    def f(c):
        for x, y, r in ((440, 392, 312), (1024, 425, 112))[:n]: c.arc(x, y, r, 0, 7); c.set_source_rgb(.10, .05, .12); c.set_line_width(30); c.stroke_preserve(); c.set_source_rgb(.99, .82, .22); c.set_line_width(17); c.stroke()
    on(o, f); return o
def Cs(f):
    if f < FLASH: return view(live(f))
    g = f - FLASH; o = memo("cb", lambda: cv2.GaussianBlur(S.CAFE(), (0, 0), 14)); u = min(1, g / 6); o = card(0, .78 * (1 + .38 * (1 - u) ** 2), 3 * u, 540, 860, o.copy()); return np.uint8(np.clip(o * .35 + 160, 0, 255)) if g < 1 else o
ONE, VOTE = 29, 57
def Ds(f):                                                                                              # Vale leans out from behind his fan; the picture beside him, a ring on each face as he counts
    g = f - D0; q = f - LINE["vale_vote"]; m = nod("vale_vote", f, VM.get(lip("vale_vote", f)))
    b = F.bg("UPTIMEZ"); o = b.copy(); body, hand, T = VP.who("vale"); m = m or ("vale_x26" if q < 1 else "vale_x36" if q >= VOTE + 6 else "vale_x32"); body = VP.who(m)[0] if m[:6] == "vale_x" else F.head(body, m); k = .64; bx, y = 467, F.TY + (body.shape[0] - T) * k                          # both palms lie on the table and stay there (Tomas, 30 Dec 18:07: they sank into it)
    put(o, body, bx, y, k); t = F.table(); o = np.uint8(o * (1 - t) + b * t); on(o, lambda c: (F.fan(c, 1., f * .83, 690, 920, 100), F.button(c, 726, 1084, 0))); put(o, F.arms(body), bx, y, k); put(o, hand, bx, y, k); o = cam(o, 1.75, 518, 790)
    n = 0 if q < 1 else 1 if q < 8 else 2; u = min(1, g / 6); pop = .06 * math.exp(-(q - (1 if n == 1 else 8)) / 2.) if n else 0; return card(n, .60 + pop, -3, 600 + 900 * (1 - ez(u)), 415, o)
BOX = ((0, 0, W, 723, 540, 430, 1.10), (0, 737, 533, 1229, 268, 215, 1.2), (547, 737, W, 1229, 285, 215, 1.2), (0, 1243, W, HH, 540, 130, 1.16))
def blink(p):                                                                                            # the robot's own eyes, shut: two short bars of the same light
    q = p.copy(); e = np.uint8((np.abs(p[..., :3].astype(int) - (255, 250, 184)).max(2) < 34) & (p[..., 3] > 200)); n, l, st, ce = cv2.connectedComponentsWithStats(e); K = [i for i in range(1, n) if st[i, 4] > 900]
    m = cv2.dilate(np.uint8(np.isin(l, K)), np.ones((9, 9))) > 0; x, y, w, h = st[K[0], :4]; q[m, :3] = p[int(y + h + 14), int(x + w / 2), :3]
    for i in K: x, y, w, h = st[i, :4]; cv2.line(q, (int(x + 8), int(y + h / 2)), (int(x + w - 8), int(y + h / 2)), (255, 250, 184, 255), 12, cv2.LINE_AA)
    return q
FC = lambda n: memo(("fc", n), lambda: blink(FC("ro_blank")) if n == "ro_shut" else unmul(cv2.imread(S.A + "/f_%s.png" % n, -1)))
def cut(i): return memo(("wb", i), lambda: _cut(i))
def _cut(i):                                                                                             # the four rooms, empty (the guards stand in theirs: they never move)
    if i == 0: h = S.hall(S.photo(), 1.9, 660, 1240)[470:470 + HH]; return cv2.copyMakeBorder(h, 0, HH - h.shape[0], 0, 0, cv2.BORDER_REPLICATE)
    if i == 1: c = cv2.imread(S.A + "/ceo0.png"); k = 540 / 440; return cv2.warpAffine(c, np.float32([[k, 0, -336 * k], [0, k, -790 * k]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return S.watch("tense")
def ruby(n):
    def g(): r = cv2.imread(S.S2 + "/characters/ruby_library/ruby_%s.png" % n)[..., :3]; k = 533 / 880; return cv2.warpAffine(r, np.float32([[k, 0, 0], [0, k, -20 * k]]), (W, HH), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    return memo(("rb", n), g)
MOMX = {4: 190, 5: 204, 1: 190, 7: 256}
def wall(f, P, zz):
    """everyone at home, each in his own room. P: per person the frames at which he takes his next drawing; the new one lands with a small drop and stands. The rooms do not slide (Tomas, 30 Dec 20:14-20:19)."""
    def at(L):
        a, n = [q for q in L if q[0] <= f][-1]; d = f - a; return n, (0 if a <= 0 else 20 * math.exp(-d / 3.2) * math.cos(d * .8))
    o = cut(3).copy(); g = 7; y1, y2 = 730, 1236
    def part(im, box, eye, z): x0, y0, x1, yy = box; w, h = x1 - x0, yy - y0; cx, cy = eye; o[y0:yy, x0:x1] = cv2.warpAffine(im, np.float32([[z, 0, cx - cx * z], [0, z, cy - cy * z]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)[:h, :w]
    h = cut(0).copy(); n, d = at(P["mom"]); put(h, S.MOM(n), MOMX[n], 1130 + d, .80); n, d = at(P["bot"]); put(h, FC(n), 905, 815 + (d if n != "ro_shut" else 0), .70); n, d = at(P["pam"]); put(h, FC(n), 545, 815 + d, .72); part(h, (0, 0, W, y1 - g), (540, 430), 1 + (zz[0] - 1) * .45)
    c = cut(1).copy(); n, d = at(P["client"]); put(c, FC(n), 272, 585 + d, .55); part(c, (0, y1 + g, 540 - g, y2 - g), (268, 215), zz[1]); part(ruby(at(P["ruby"])[0]), (540 + g, y1 + g, W, y2 - g), (285, 215), zz[2]); return o
ZW = (1.12, 1.12, 1.12)
TENSE = dict(mom=[(-9, 4), (E0 + 3, 5)], pam=[(-9, "pam_stare"), (E0 + 6, "pam_avert"), (E0 + 13, "pam_doubt")], bot=[(-9, "ro_blank"), (E0 + 9, "ro_shut"), (E0 + 11, "ro_blank")], client=[(-9, "cl_bored"), (E0 + 10, "cl_suspicious"), (E0 + 17, "cl_puzzled")], ruby=[(-9, "R11"), (E0 + 20, "R12")])
def Es(f): return wall(f, TENSE, ZW)
# ---- who they voted for, one by one (Tomas, 31 Dec 10:36: like a song contest; the reactions were sluggish). "It's a free vote", and everyone gives it to Zoe; only the robot wanted the other one
def badge(o, x, y, r, d=9):
    """Zoe's face in gold with a tick; d: frames since it landed"""
    if d < 0: return o
    r = r * (1 + .45 * math.exp(-d / 1.6) * math.cos(d * .9)); k = r / 270; q = cv2.warpAffine(memo("vp0", lambda: S.photo(False)), np.float32([[k, 0, x - 425 * k], [0, k, y - 334 * k]]), (W, HH), flags=cv2.INTER_AREA); m = np.zeros((HH, W), np.float32); cv2.circle(m, (int(x), int(y)), int(r), 1, -1, cv2.LINE_AA); m = m[..., None]; o = np.uint8(o * (1 - m) + q * m)
    def dr(c):
        c.arc(x, y, r, 0, 7); c.set_source_rgb(.10, .05, .12); c.set_line_width(r * .26); c.stroke_preserve(); c.set_source_rgb(.99, .82, .22); c.set_line_width(r * .15); c.stroke(); t = r * .34; c.translate(x + r * .74, y - r * .74); c.arc(0, 0, t, 0, 7); c.set_source_rgb(.10, .62, .32); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(t * .17); c.stroke(); c.set_line_width(t * .27); c.set_line_cap(1); c.set_line_join(1); c.move_to(-t * .46, t * .05); c.line_to(-t * .12, t * .4); c.line_to(t * .48, -t * .35); c.stroke()
    on(o, dr); return o
LAND = 3                                                                                                 # the vote lands: his face changes on the same drawing
def hop(q): return -34 * math.exp(-q / 2.6) * math.cos(q * .75) if q >= 0 else 0
def V1(f):
    q = f - I0 - LAND; o = memo("v1", lambda: cv2.GaussianBlur(S.hall(S.photo(), 2.4, 700, 1300), (0, 0), 3)).copy(); n = 1 if q >= 0 else 5; put(o, S.MOM(n), 560 + 27 * (n == 5), 2150 + hop(q), 1.55); return badge(o, 195, 420, 145, q)
def V2(f):                                                                                               # the Client behind his desk
    def room(): c = cv2.imread(S.A + "/ceo0.png"); k = 1.6; return cv2.warpAffine(c, np.float32([[k, 0, 540 - 555 * k], [0, k, 1335 - 1302 * k]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    q = f - I0 - VT - LAND; b = memo("v2", room); o = b.copy(); put(o, FC("cl_relief" if q >= 0 else "cl_puzzled"), 540, 1705 + hop(q), 1.15); o[1337:] = b[1337:]; return badge(o, 190, 400, 145, q)
def V3(f):
    q = f - I0 - 2 * VT - LAND; r = ruby("R24" if q >= 0 else "R12"); k = 1.95; o = cv2.warpAffine(r, np.float32([[k, 0, 540 - 285 * k], [0, k, 1130 - 330 * k + hop(q) * .6]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return badge(o, 190, 420, 145, q)
def V4(f):                                                                                               # two votes, no face moves
    def g(): b = cv2.imread(S.A + "/club.png"); b = cv2.warpAffine(b, np.float32([[1.9, 0, -486], [0, 1.9, -700]]), (W, HH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); t = S.tall(S.crisp(S.cell(S.C + "big_men_gemini/library_v1/guard_library_D_basic.png", 1, 4, eat=5))); put(b, t, 255, 590 + t.shape[0] * 1.02, 1.02); put(b, t, 825, 590 + t.shape[0] * 1.02, 1.02, True); return b
    q = f - I0 - 3 * VT - LAND; return badge(badge(memo("v4", g).copy(), 255, 390, 135, q), 825, 390, 135, q)
_scr = RM.screen; SCI = [0, 0]                                                                             # the clip's drawing on his screen, how much snow
def surf_(im): a = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy(); return cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]), a
def heart(c, x, y, r):
    c.new_path(); c.move_to(x, y + .9 * r); c.curve_to(x - 1.5 * r, y - .1 * r, x - .75 * r, y - 1.2 * r, x, y - .4 * r); c.curve_to(x + .75 * r, y - 1.2 * r, x + 1.5 * r, y - .1 * r, x, y + .9 * r); c.close_path(); c.set_source_rgb(.05, .03, .08); c.set_line_width(r * .35); c.stroke_preserve(); c.set_source_rgb(1, .30, .48); c.fill()
def rscreen(k, state, look=(0, 0), talk=0., side=1, seed=0, t=0.):
    """the robot's head is a screen: Sofia's clip with hearts, two caught eyes, snow, Zoe with a tick"""
    if state not in ("sofia", "zoe", "caught", "snow"): return _scr(k, state, look, talk, side, seed, t)
    c = k.c; el = lambda d=0: (c.save(), c.scale(RM.SRX - d, RM.SRY - d), c.arc(0, 0, 1, 0, 7), c.restore())
    c.new_path(); el(); c.set_source_rgb(.075, .10, .21); c.fill()
    if state == "caught":
        for sx in (-1, 1): c.arc(sx * 17, -5, 12, 0, 7); c.set_source_rgb(.72, .98, 1); c.fill(); c.arc(sx * 17 + look[0] * 6, -5 + look[1] * 6, 5, 0, 7); c.set_source_rgb(.05, .08, .18); c.fill()
        c.save(); c.translate(0, 20); c.scale(5, 6.5); c.arc(0, 0, 1, 0, 7); c.restore(); c.set_source_rgb(.72, .98, 1); c.set_line_width(3); c.stroke(); return
    if state == "snow": im = np.repeat(np.repeat(np.random.default_rng(SCI[0]).integers(30, 230, (18, 32), np.uint8), 40, 0), 40, 1); im = np.dstack([im, im, im]); cx, cy, r_ = 640, 360, 330
    else: im, cx, cy, r_ = ((lambda i: SOFTV(i if i < 10 else 18 - i))(SCI[0] % 18), 558, 250, 215) if state == "sofia" else (memo("vp0", lambda: S.photo(False)), 425, 334, 250)
    s_, a_ = surf_(im); c.save(); el(); c.clip(); q = RM.SRY / r_ * .98; c.translate(-cx * q, -cy * q); c.scale(q, q); c.set_source_surface(s_, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore(); c.new_path(); el(); c.set_source_rgb(*{"sofia": (1, .45, .62), "zoe": (.99, .82, .22), "snow": (.6, .66, .74)}[state]); c.set_line_width(4); c.stroke()
    if state == "sofia":
        for i, (x, y, r) in enumerate(((-34, -22, 8), (36, 18, 9), (33, -26, 5.5))): heart(c, x, y, r * (1 + .22 * math.sin(SCI[0] * .9 + 2 * i)))
    elif state == "zoe": c.arc(33, -24, 11, 0, 7); c.set_source_rgb(.10, .62, .32); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(2); c.stroke(); c.set_line_width(3.4); c.move_to(27, -24); c.line_to(31.5, -19); c.line_to(39, -29); c.stroke()
RM.screen = rscreen
SEE, SNOW, SAFE = 14, 23, 26                                                                              # he sees the others' votes; his screen breaks up; he votes like everyone
def Vr(f):
    g = f - RV; o = memo("vr", lambda: cv2.GaussianBlur(S.hall(S.photo(), 2.4, 880, 1300), (0, 0), 3)).copy(); SCI[0] = g; st = "sofia" if g < SEE + 1 else "caught" if g < SNOW else "snow" if g < SAFE else "zoe"; look = (-1, .1) if g < SEE + 5 else (0, 0)
    b = math.sin(g * .55) if g < SEE else 0; u = ez((g - SEE) / 4) * (1 - ez((g - SNOW) / 4)); z = ez((g - SAFE + 1) / 4); jolt = 30 * math.exp(-(g - SEE - 1) / 2.) * math.cos(g - SEE - 1) if g > SEE else 0; wv = 9 * math.sin((g - SAFE) * .9) if g > SAFE + 2 else 0
    RM.w.ANT_DX[0] = -7 * b - 6 * u; pose = (.03 * b + .035 * u, 0, 0, (-22 + 5 * b - 30 * u, -6 + 5 * b - 44 * u), (22 + 5 * b + 30 * u + 12 * z, 6 + 5 * b + 44 * u + (116 + wv) * z))
    q = rig(lambda c: RM.robot(c, 800, 1700, 4.9, pose, st, look, 1, talk=0, badge=False, head_dx=3 * b + 4 * u, head_rot=.07 * b + .07 * u), w=1600); RM.w.ANT_DX[0] = 0.; put(o, q, 540, 2440 - jolt, 1.2)
    for i, y in enumerate((330, 560, 790)): o = badge(o, 112 - 330 * ez((g - SNOW) / 4), y, 82, g - 9 - 2 * i)      # what the others gave, at the edge of his eye
    return o
def rig(fn, h=2000, w=1000):
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); fn(Ctx(cairo.Context(s_), 0)); s_.flush(); return unmul(np.ndarray((h, w, 4), np.uint8, s_.get_data(), strides=(s_.get_stride(), 4, 1)).copy())
def Rs(f):
    """the robot sings her song: he has just voted for the other one. He rocks on his wheel, the arms swing after him and open on the last long note; Mom rocks with him from her feet; Pam's eyes go to him, then to us.
    Sizes: the cast line-up v4 (uptimez-lineup-civil-war-v4: Mom .83, Pam .72, the robot .65 of Don), so he is the shortest and stands in front."""
    q = f - HUM; o = memo("hs", lambda: S.hall(S.photo(), 1.7, 880, 1355)).copy(); on(o, lambda c: [(F.PR.ell(c, x, y, a, 26), c.set_source_rgba(.25, .16, .08, .28), c.fill()) for x, y, a in ((234, 1690, 195), (572, 1784, 130), (880, 1690, 165))])
    e = min(1, max(0, (q + 2) / 7)) * min(1, max(0, (HL + 1 - q) / 7)); ph = 2 * math.pi * q / 34.; w = math.sin(ph) * e; lag = math.sin(ph - .7) * e; dip = abs(math.cos(ph)) * e; op = ez((q - HL * .76) / 6) * (1 - ez((q - HL + 1) / 5))      # op: the last note
    look = (-1., -.1) if 14 <= q < HL - 6 else (0, 0); face = "stare" if q >= HL - 6 else "quiet"; pam = memo(("pg", look, face), lambda: rig(lambda c: PM.pam(c, 500, 1950, 5.0, "stand", face, look=look, badge=False))); put(o, tiltat(pam, 1.6 * ez((q - 14) / 6) * (1 - ez((q - HL + 6) / 6)), 500, 1950), 888, 1690 + 50 * .578, .578)
    m = S.MOM(7); k = .92; put(o, m, 234 + (467.5 - 361) * k, 1690 + (1250 - 1183) * k, k)
    W_ = RM.w; W_.ANT_DX[0] = -9 * lag; arm = 16 * lag * (1 - op); pose = (0., 5 * dip, 0, (-22 - arm + 10 * op, -6 - 74 * op), (22 - arm - 10 * op, 6 + 74 * op)); t = round(min(1., loud("robot_hum", f + 1) * 1.7), 2) if 0 <= q < HL else 0
    b = rig(lambda c: RM.robot(c, 800, 1700, 4.9, pose, "eager", (0, -.25 * op), 1, talk=t, badge=False, head_dx=5 * lag, head_rot=.10 * lag, wobble=.058 * w), w=1600); W_.ANT_DX[0] = 0.; put(o, b, 572, 1784 + 300 * .567, .567); return cam(o, 1.0 + .04 * ez((f - R0) / 70), 545, 964)
def back(n):
    """order 62 (Gemini, 30 Dec 20:24): the three from behind, each off the green; Mom is mirrored, her roller is on the other side when we stand behind her"""
    x0, x1 = {"mom": (150, 690), "bot": (700, 1230), "pam": (1260, 1740)}[n]; c = cv2.imread(S.S2 + "/gemini-orders/s2-vote/62_three_backs_gemini.png")[:, x0:x1].astype(np.float32); m = cv2.GaussianBlur(c[..., 1] - np.maximum(c[..., 0], c[..., 2]), (0, 0), .8); a = (1 - ((m / 255 - .10) / .7).clip(0, 1))[..., None]
    f = ((c - (1 - a) * np.float32([0, 255, 0])) / np.maximum(a, .08)).clip(0, 255); f[..., 1] = np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2]) + 8); q = np.dstack([f, a * 255]).clip(0, 255).astype(np.uint8); return q[:, ::-1].copy() if n == "mom" else q
BK = 34                                                                                                   # frames of the song seen from the front before we go behind them
def Bs2(f):
    """the reverse of the same shot: they stand before the television and rock to her song, each a little later than the next; the figures are whole and rock on their feet"""
    q = f - HUM; o = memo("bk", lambda: S.hall(S.photo(), 1.0, 540, 1060)).copy(); e = min(1, max(0, (HL + 1 - q) / 7)); on(o, lambda c: [(F.PR.ell(c, x, y, a, 24), c.set_source_rgba(.25, .16, .08, .28), c.fill()) for x, y, a in ((236, 1702, 165), (540, 1790, 100), (850, 1702, 185))])
    for n, x, y, k, a, l in (("pam", 236, 1700, .86, 2.6, .5), ("mom", 850, 1700, .86, 3.2, .9), ("bot", 540, 1788, .86, 5.2, 0)):
        p = memo(("bk", n), lambda: back(n)); h, w = p.shape[:2]; ph = 2 * math.pi * q / 34. - l; put(o, tiltat(cv2.copyMakeBorder(p, 0, 0, 80, 80, cv2.BORDER_CONSTANT), a * math.sin(ph) * e, w / 2 + 80, 1038), x, y + 42 * k, k)
    return cam(o, 1.0 + .03 * ez((f - HUM - BK) / 40), 540, 900)
def tiltat(p, a, x, y): return cv2.warpAffine(p, cv2.getRotationMatrix2D((x, y), a, 1), (p.shape[1], p.shape[0]), flags=cv2.INTER_LINEAR) if abs(a) > .02 else p
def tilt(p, a):                                                                                         # the whole figure leans about his feet
    h, w = p.shape[:2]; return cv2.warpAffine(p, cv2.getRotationMatrix2D((w / 2, h), a, 1), (w, h), flags=cv2.INTER_LINEAR)
def Fs(f):
    jaw("dad_vote", f)
    g = f - F0; q = f - LINE["dad_vote"]; o = memo("hr", lambda: S.hall(S.photo(True))).copy(); c = lip("pam_which", f); pam = unmul(cv2.imread(S.A + "/f_pam_doubt_%s.png" % (c or "x"), -1)); w = f - LINE["pam_which"]; put(o, tilt(pam, -3.5 * ez((w + 4) / 6) + 6 * ez((w - 6) / 6)) if w > -5 else pam, 215 + 38 * ez((w + 4) / 6) - 26 * ez((w - 6) / 6), 1996 - 14 * ez((w + 4) / 6) - 8 * loud("pam_which", f), .85)
    a = -1.6 * math.sin(math.pi * min(1, max(0, (q - 2) / 16))); put(o, tilt(DADH(S.dad("hold_full"), lip("dad_vote", f)), a), 690, 2400 - 14 * math.sin(math.pi * min(1, max(0, (q - 2) / 16))), .72); t = g - YL * (f >= Y0); u = ez(t / 46); return cam(o, 1 + .07 * u, 560, 1120)
def Gs(f):                                                                                              # one step and his head is over Sofia
    g = f - G0; u = ez((g - 2) / 10); o = memo("h5", lambda: S.hall(S.photo(True), 1.42, 540, 560)).copy(); l = loud("dad_free", f); put(o, memo("db", lambda: S.tall(S.reink(S.T(15)))), 905 + 560 * (1 - u), 1690 + 671 * .9 + 14 * abs(math.sin(math.pi * min(1, g / 6))) * (u < 1) + 7 * l, .9)
    p = memo("pb", lambda: S.tall(S.reink(S.cell(S.C + "pam_gemini/library_v2/pam_library_T_turn.png", 15, 4, eat=13)))); put(o, p, 230 - 16 * u, 2130 + 671 * .8 + 20 * ez((g - 8) / 7), .8); z = 1 + .05 * ez((g - 12) / 34); return cam(o, z, 540, 900)
def Hs(f):
    g = f - H0; q = f - TAP; o = memo("h6", lambda: S.hall(S.photo(True), 1.9, 540, 1240)).copy(); d = 10 * math.sin(math.pi * min(1, max(0, (q + 4) / 8))); b = ez(g / 8); put(o, tilt(memo("pp", lambda: S.tall(S.pam_phone(votescreen(0)[90:1140]))), 2.6 * (1 - b) - 1.8 * beat(f, TAP - 5, 9) + 1.2 * beat(f, TAP + 3, 10)), 540 - 46 * (1 - b), 1800 + 671 + d * 2.2 + 30 * (1 - b), 1.); X, Y = 540 + (850 - 625) * 1., 0
    if 0 <= q < 9:
        def r(c): c.set_source_rgba(.99, .82, .22, 1 - q / 9); c.set_line_width(11); c.arc(TX_, TY_, 24 + 13 * q, 0, 7); c.stroke()
        on(o, r)
    z = 1 + .22 * ez(g / 20); return cam(o, z, 640, 1200)
TX_, TY_ = 668, 1318
GH = S.S2 + "/../pick-a-side/gem_hands/"; TI = 8; QUAD = np.float32([[318, 578], [926, 500], [1068, 1738], [462, 1816]])      # Pick a Side's own phone in Pam's hand, and its screen
def votescreen(on_):
    """two faces to choose from, no numbers; on_: 0..1 the pressed one takes the gold and a tick, the other goes grey"""
    w, h = 620, 1230; b = np.full((HH, W, 3), (58, 27, 48), np.uint8); p = memo("vsp", lambda: S.photo(False)).copy()
    for (sx, sy, sr), (cx, cy, cr), z in (((425, 334, 270), (310, 390, 262), 1), ((1030, 392, 150), (310, 925, 205), 0)):
        k = cr / sr; q = cv2.warpAffine(p, np.float32([[k, 0, cx - sx * k], [0, k, cy - sy * k]]), (W, HH), flags=cv2.INTER_CUBIC); m = np.zeros((HH, W), np.float32); cv2.circle(m, (cx, cy), cr, 1, -1, cv2.LINE_AA); m = m[..., None]
        if not z: q = np.uint8(q * (1 - .62 * on_) + (q.mean(2, keepdims=True) * .45 + 30) * .62 * on_)
        b = np.uint8(b * (1 - m) + q * m); g_ = on_ if z else 0
        on(b, lambda c: (c.arc(cx, cy, cr, 0, 7), c.set_line_width(20 + 16 * g_), c.set_source_rgb(*((.99, .82, .22) if z and on_ > .2 else (.86, .84, .90))), c.stroke()))
    if on_ > .2:
        def tk(c): e = .6 + .4 * on_ + .25 * math.sin(math.pi * on_); c.translate(508, 196); c.scale(e, e); c.arc(0, 0, 74, 0, 7); c.set_source_rgb(.10, .62, .32); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.stroke(); c.set_line_width(20); c.set_line_cap(1); c.set_line_join(1); c.move_to(-34, 4); c.line_to(-9, 30); c.line_to(36, -26); c.stroke()
        on(b, tk)
    return b[:h, :w]
def Ti(f):                                                                                              # her thumb of a vote, close: nobody understood it from afar (two viewers, 30 Dec 20:50)
    q = f - TAP; o = memo("tib", lambda: cv2.GaussianBlur(S.hall(S.photo(True), 1.9, 540, 1240), (0, 0), 7)).copy(); k = .98; ox, oy = -128, -440; sq = 1 if q in (0, 1) else 0; ph = memo("tip", lambda: cv2.imread(GH + "pam_phone_cu.png", -1)); u = ez((q + 6) / 6) - .35 * ez((q - 5) / 7)
    v = votescreen(round(min(1, max(0, q / 5)), 2)); h, w = v.shape[:2]; a = np.zeros((h, w), np.uint8); cv2.rectangle(a, (44, 0), (w - 44, h), 255, -1); cv2.rectangle(a, (0, 44), (w, h - 44), 255, -1); [cv2.circle(a, c_, 44, 255, -1) for c_ in ((44, 44), (w - 44, 44), (44, h - 44), (w - 44, h - 44))]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), QUAD); s_ = cv2.warpPerspective(np.dstack([v, a]), M, (ph.shape[1], ph.shape[0]), flags=cv2.INTER_AREA).astype(np.float32); al = s_[..., 3:] / 255; p = ph.astype(np.float32).copy(); p[..., :3] = p[..., :3] * (1 - al) + s_[..., :3] * al; K_ = np.float32([[k, 0, ox], [0, k, oy + 5 * sq]]); pr = p.copy(); pr[..., :3] *= pr[..., 3:] / 255; t = cv2.warpAffine(pr, K_, (W, HH), flags=cv2.INTER_AREA); o = np.uint8((o * (1 - t[..., 3:] / 255) + t[..., :3]).clip(0, 255))
    fx, fy = K_ @ np.float32([*(cv2.perspectiveTransform(np.float32([[[330, 560]]]), M)[0, 0]), 1]); x, y = fx - 620 * (1 - u), fy + 760 * (1 - u) + 8 * sq; hd = memo("tih", lambda: cv2.resize(cv2.imread(GH + "pam_tap.png", -1), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)); qs, an = .30, .26
    def d(c):
        def fr(): c.translate(x, y); c.rotate(an); c.scale(-qs, qs); c.translate(-900, -456)
        PU = [v_ / 255. for v_ in PUR]
        for pts, g0 in SLEEVE:
            c.save(); fr()
            if pts is None: c.scale(2, 2); z_ = np.ascontiguousarray(np.dstack([np.uint8(hd[..., :3] * (hd[..., 3:] / 255.)), hd[..., 3]])); sf_ = cairo.ImageSurface.create_for_data(z_, cairo.FORMAT_ARGB32, hd.shape[1], hd.shape[0], hd.shape[1] * 4); c.set_source_surface(sf_, 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint()
            else:
                for col, g in (((.15, .10, .09), 34), (PU, 0)): c.set_source_rgb(*col); c.new_path(); [c.line_to(a_ + g * dx, b_ + g * dy) for a_, b_, dx, dy in pts]; c.close_path(); c.fill()
            c.restore()
    on(o, d)
    if 0 <= q < 8: on(o, lambda c: (c.arc(fx, fy, 60 + 34 * q, 0, 7), c.set_source_rgba(.99, .82, .22, 1 - q / 8), c.set_line_width(20), c.stroke()))
    return cam(o, 1 + .03 * ez((q + 6) / 24), fx, fy)
PUR = (103, 71, 143)
SLEEVE = ((((1370, 2390, -1, -1), (2400, 2060, 1, -1), (3700, 5600, 1, 0), (2300, 5900, -1, 0)), 0), (None, 0), (((1330, 2330, -1, -1), (2360, 1990, 1, -1), (2500, 2400, 1, 1), (1470, 2740, -1, 1)), 0))
def mug(o):                                                                                              # the cafe's own mug (studio_downtime_s2), at the table's near edge
    def d(c): DT.mug(Ctx(c, 0), 604, 1106, MUG)
    on(o, d)
def Js(f):
    g = f - J0 + JG; n = "vale_and" if g < 64 else "vale_zoe"; m = nod(n, f, VM.get(lip(n, f))); z = F.zoew(g)
    o = F.frame(g, True, sof=unmul(cv2.imread(F.DV + "/%03d.png" % min(g, 139), -1)), mouth=m, zoe_=z, extra=mug); u = ez((g - 82) / 14); return cam(o, 1 + .22 * u, 540 - 40 * u, 960 + 110 * u)
# ---- the star brings Father his coffee (Tomas, 30 Dec 19:40): Runway clip on magenta, order 60; its canvas is 1920x1080, Father lies on it exactly as our own drawing
POUR = os.path.join(os.path.dirname(AR[5]), "zp"); KZ, KX, KY = .80, 335.5, 560                          # the clip's canvas in the shot: scale, its left edge, the frame's y of its top
def dadc(n, gaze=0):
    """coffee_v1 on the clip's canvas; gaze: his own pupils moved to the right by so many px, inside his own eyes"""
    def f():
        d = S.dad(n).astype(np.float32); d[..., :3] *= d[..., 3:] / 255; k = .70; q = cv2.warpAffine(d, np.float32([[k, 0, 1180 - d.shape[1] * k / 2], [0, k, 30]]), (1920, 1500), flags=cv2.INTER_AREA).clip(0, 255)
        if gaze:
            for x0, x1 in ((1078, 1180), (1212, 1314)):
                e = q[281:324, x0:x1, :3].copy(); h, w = e.shape[:2]; lum = e.min(2); eye = np.zeros((h, w), np.uint8)
                for y in range(h):                                                                     # between the outline's two sides everything is eye
                    z = np.nonzero(e[y].max(1) < 90)[0]
                    if len(z) > 3: eye[y, z[0] + 5:z[-1] - 4] = 1
                ys = np.nonzero(eye.any(1))[0]; eye[max(0, ys[-1] - 4):] = 0; eye = cv2.erode(eye, np.ones((3, 5))); pu = ((lum < 120) & (eye > 0)).astype(np.uint8); n_, l_, st, _ = cv2.connectedComponentsWithStats(pu)
                if n_ < 2: continue
                b = cv2.dilate(np.uint8(l_ == 1 + st[1:, 4].argmax()), np.ones((3, 3))) * eye; col = np.median(e[(l_ > 0) & (lum < 60)], 0) if ((l_ > 0) & (lum < 60)).any() else np.zeros(3); m = cv2.warpAffine(cv2.GaussianBlur(b.astype(np.float32), (0, 0), .8), np.float32([[1, 0, gaze], [0, 1, 0]]), (w, h)) * eye
                bs = cv2.GaussianBlur(b.astype(np.float32), (0, 0), .7)[..., None]; e = e * (1 - bs) + 252 * bs; m = m[..., None]; q[281:324, x0:x1, :3] = e * (1 - m) + col * m
        return q
    return memo(("dc", n, gaze), f)
def pourkey(i):
    """a clip frame off the magenta: premultiplied; the glass keeps its body"""
    c = cv2.resize(cv2.imread(POUR + "/%03d.png" % i), (1920, 1080), interpolation=cv2.INTER_CUBIC).astype(np.float32); m = cv2.GaussianBlur(np.minimum(c[..., 0], c[..., 2]) - c[..., 1], (0, 0), .9); a = 1 - ((m / 255. - .10) / .70).clip(0, 1)
    n, l, st, _ = cv2.connectedComponentsWithStats(np.uint8(a > .5)); a *= cv2.dilate(np.uint8(l == 1 + st[1:, 4].argmax()), np.ones((5, 5))); a = a[..., None]; f = ((c - (1 - a) * np.float32([255, 0, 255])) / np.maximum(a, .08)).clip(0, 255); v = f[..., 1] + 16; e = (np.minimum(f[..., 0], f[..., 2]) > v) & (f[..., 0] > .55 * f[..., 2]);      # magenta has both; his red jacket has not
    f[..., 0] = np.where(e, v, f[..., 0]); f[..., 2] = np.where(e, v, f[..., 2]); return np.dstack([f * a, a * 255])
def over(o, q, dx=0, dy=0): M = np.float32([[KZ, 0, (dx - KX) * KZ], [0, KZ, KY + dy]]); w = cv2.warpAffine(q, M, (1080, 1920), flags=cv2.INTER_AREA).clip(0, 255); o[:] = np.uint8((o * (1 - w[..., 3:] / 255.) + w[..., :3]).clip(0, 255))
def zoelayer():                                                                                          # she and the pot alone, before he has them: what the first frame adds to his drawing
    q = pourkey(1).copy(); d = dadc("hold_empty")[:1080]; bg = d[..., :3]; df = cv2.GaussianBlur(np.abs(q[..., :3] - bg).max(2), (0, 0), 1.5); m = np.uint8((df > 30) | ((q[..., 3] > 128) & (d[..., 3] < 20))); m[:, 1092:] = 0; m[545:, 838:] = 0; m[:366, 800:] = 0; sp = np.zeros_like(m); cv2.fillPoly(sp, [np.array([[1026, 432], [1078, 444], [1084, 476], [1030, 482]])], 1); m[:, 1030:] &= sp[:, 1030:]; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5))); m[380:530, 885:1030] |= np.uint8(cv2.ellipse(np.zeros((1080, 1920), np.uint8), (961, 462), (74, 72), 0, 0, 360, 1, -1)[380:530, 885:1030])
    n, l, st, _ = cv2.connectedComponentsWithStats(m); m = np.uint8(l == 1 + st[1:, 4].argmax()); m = cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7))).astype(np.float32), (0, 0), 1.); return q * m[..., None]
def smiling(q, c=None, x=639, y=609):
    """the Runway clip has her mouth flat: her own library smile (sheet 32a, second head) goes on it, and our sounds while she talks (Tomas, 30 Dec 20:35)"""
    q = q.copy(); z = S.zoe(5)[690:790, 545:785, :3].astype(np.float32); s0 = np.median(z[60:75, 5:20].reshape(-1, 3), 0); sk = np.median(q[y + 22:y + 28, x - 45:x - 25, :3].reshape(-1, 3), 0); m = np.zeros(q.shape[:2], np.float32); cv2.ellipse(m, (x, y + 4), (40, 17), -4, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; q[..., :3] = q[..., :3] * (1 - m) + sk * m
    if c and c != "M": return lips(q, x, y, c, 2.0, (34, 14))
    M = cv2.getRotationMatrix2D((118, 30), 4, .44); M[:, 2] += (x - 118, y - 30); e = np.zeros(z.shape[:2], np.float32); e[14:96, 6:234] = 1; w, e = [cv2.warpAffine(v, M, (q.shape[1], q.shape[0]), flags=cv2.INTER_AREA) for v in (z - s0, cv2.GaussianBlur(e, (0, 0), 4))]; q[..., :3] = np.clip(q[..., :3] + w * e[..., None], 0, 255); return q
def Qs(f):                                                                                              # she sees who pours his coffee: side-eye 304, then CONTEMPT 305, at us (Tomas, 30 Dec 20:35)
    g = int((f - Q0) * 1.36); o = memo("qs", lambda: cv2.GaussianBlur(cv2.warpAffine(S.CAFE("Z"), np.float32([[1.9, 0, 540 - 404 * 1.9], [0, 1.9, 700 - 560 * 1.9]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE), (0, 0), 5)).copy(); p = S.tall(unmul(cv2.imread(LOOK + "/%03d.png" % g, -1))); put(o, p, 560, 500 + p.shape[0] * 1.18 - 26 * ez((g - 9) / 13), 1.18); return cam(o, 1.0 + .07 * ez(g / 36), 560, 1180)
LOOK = os.path.join(os.path.dirname(AR[6]), "dl")
def barlayer():                                                                                         # DOWNTIME's bar, order 61 (Gemini), off its magenta: it hides that the clip has Zoe only to the hips, and keeps the faces out of the phone's dead zones
    c = cv2.imread(H + "/../../../gemini-orders/s2-vote/61_downtime_bar_gemini.png").astype(np.float32); m = cv2.GaussianBlur(np.minimum(c[..., 0], c[..., 2]) - c[..., 1], (0, 0), .8); a = (1 - ((m / 255 - .12) / .7).clip(0, 1))[..., None]; a[480:] = 1
    f = ((c - (1 - a) * np.float32([255, 0, 255])) / np.maximum(a, .08)).clip(0, 255); v = f[..., 1] + 16; e = np.minimum(f[..., 0], f[..., 2]) > v
    for j in (0, 2): f[..., j] = np.where(e, v, f[..., j])
    w = cv2.warpAffine(np.dstack([f * a, a * 255]).astype(np.float32), np.float32([[.5625, 0, 0], [0, .5625, 1176]]), (1080, 1920), flags=cv2.INTER_AREA); w[1782:] = w[1779]; return w
def downtime():                                                                                          # the cafe's window behind them, only Z lit
    return cv2.GaussianBlur(cv2.warpAffine(S.CAFE("Z"), np.float32([[1.3, 0, 540 - 470 * 1.3], [0, 1.3, 560 - 560 * 1.3]]), (1080, 1920), borderMode=cv2.BORDER_REPLICATE), (0, 0), 1.6)
def Ks(f):                                                                                              # he drinks it dry; the winner of the vote walks in from the left and fills his cup; he looks at her, at us, and knows nothing
    jaw("zoe_coffee", f); c = lip("zoe_coffee", f); g = f - K0; o = memo("h0k", downtime).copy(); gz = 16 if 9 <= g < 15 or 50 <= g < 58 else 0
    if g < 20:
        u = 1 - (1 - min(1, max(0, (g - 8) / 11.))) ** 2; over(o, dadc("sip" if g < 8 else "hold_empty", 0 if g < 8 else gz), 0, 5 * math.exp(-(g - 8) / 2.) if g >= 8 else -3 * math.sin(g * .9))
        if g >= 8: over(o, smiling(memo("zl", zoelayer), c), -760 * (1 - u), -16 * abs(math.sin(u * math.pi * 2)))
    else:
        t = 4 + (g - 20) * 2 if g < 27 else 18 + (g - 27) * 2.47 if g < 44 else 60 + (g - 44) * 3 if g < 48 else 73 + (g - 48); q = smiling(pourkey(int(min(97, round(t)))), c); d = dadc("hold_empty", gz); over(o, d); w = memo("dm", lambda: dadmask()); over(o, q); over(o, d * np.r_[w, np.ones((420, 1920, 1), np.float32)])
    w = memo("bar", barlayer); o = np.uint8((o * (1 - w[..., 3:] / 255.) + w[..., :3]).clip(0, 255)); return cam(o, 1.0 + .035 * ez(g / KL), 500, 900)
def dadmask(): m = np.ones((1080, 1920), np.float32); m[332:660, 700:1222] = 0; m[:, :838] = 0; m[660:850, :1000] = 0; m[1040:] = 1; return cv2.GaussianBlur(m, (0, 0), 3)[..., None]
def Ls(f):                                                                                              # he smokes, turns over the notes and pays again; Vale waits
    jaw("dad_other", f); g = f - L0; e = end("dad_other"); a = LINE["dad_other"]; i = 62 + 4 * g / 5. if f < a else 66 + 21 * (f - a) / (e - a) if f < e else min(99, 87 + (f - e)); v = "vale_blink" if g in (8, 9, 10) else "vale_x28"
    return cam(dad(drum(studio(v + "~", S.photo(), "photo"), g), int(round(i)), lip("dad_other", f)), 1.01 + .05 * ez(g / (Z0 - L0)), 0, 985)
FLIP = 7
def Zs(f):                                                                                              # the studio's television: Zoe is switched back to Sofia, and we are at the start again, his hand up
    g = f - Z0; i = ((f - N) // 2) % 18; i = i if i < 10 else 18 - i; o = dad(studio("vale", *((S.photo(), "photo") if g < FLIP else (SOFTV(i), i))), 17)
    if g in (FLIP, FLIP + 1): o = o.copy(); o[388:690, 262:822] = np.uint8(o[388:690, 262:822] * .55 + 90) if g == FLIP else o[388:690, 262:822]
    w = ez((g - 12) / 9); return cam(o, 1.85 - .82 * w, 540, 540 + 420 * w)
SHOTS = ((0, A), (X0, Xs), (X0 + XL, A), (B0, Bs), (C0, Cs), (D0, Ds), (E0, Es), (F0, Fs), (Y0, Ys), (Y0 + YL, Fs), (G0, Gs), (H0, Hs), (H0 + TI, Ti), (I0, V1), (I0 + VT, V2), (I0 + 2 * VT, V3), (I0 + 3 * VT, V4), (RV, Vr), (R0, Rs), (HUM + BK, Bs2), (J0, Js), (K0, Ks), (Q0, Qs), (L0, Ls), (Z0, Zs))
CUTS = [a for a, _ in SHOTS] + [N]
# ---- bubbles: words, head (x, y, r), mouth, chin, place; at 1080 on the finished frame
SAY = json.load(open(H + "/wom_vote_bubbles.json")) if os.path.exists(H + "/wom_vote_bubbles.json") else {}
def overhead(o, b, n):
    """row `overhead` of rules-bubbles.md (a face on each side of the robot): the box stays, the tail's tip follows the antenna's ball, found on the drawn frame."""
    sp = FB.speech; x0, y0, x1, y1 = b["ball"]; w = o[y0:y1, x0:x1].astype(int); ys, xs = np.nonzero((abs(w - (50, 208, 255)).sum(2) < 90)); tip = ((x0 + xs.mean()) / 2, (y0 + ys.min()) / 2 - 1)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); sf.set_device_scale(2, 2); k = Ctx(cairo.Context(sf), 0); before = FB.G.snapshot(sf); rows, size, font, bw, bh = sp._metrics(k, b["say"], False, b["w"]); cx, bot = b["at"]; box = (cx - bw / 2, bot - bh, cx + bw / 2, bot); sp._paint(k, box, tip, rows, size, font)
    F = FB.G.check(sf, box, tip, [tuple(v / 2 for v in q) for q in b["faces"]], above=tip, before=before); S._c.setdefault("faults", {}).setdefault(n, []).extend(F); a = np.ndarray((1920, 1080, 4), np.uint8, sf.get_data()).astype(np.float32); return np.clip(o * (1 - a[..., 3:] / 255.) + a[..., :3], 0, 255).astype(np.uint8)
def bubble(o, f):
    for n, b in SAY.items():
        a = LINE[n]; e = max(end(n), a + 20); s = max(c for c in CUTS if c <= a); e = min(e, min(c for c in CUTS if c > a))
        if a <= f < e and b["place"] == "overhead": o = overhead(o, b, n)
        elif a <= f < e: L = FB.Line(b["say"], tuple(b["head"]), tuple(b["mouth"]), b["place"], avoid=[tuple(v) for v in b.get("avoid", ())], chin=tuple(b["chin"]) if b.get("chin") else None); w0 = FB.speech.MAX_W[0]; FB.speech.MAX_W[0] = b.get("w", w0); o = L.draw(o); FB.speech.MAX_W[0] = w0; S._c.setdefault("faults", {})[n] = L.faults
    return o
def frame(f): return bubble([s for a, s in SHOTS if a <= f][-1](f), f)
def job(f): cv2.setNumThreads(1); o = frame(f); cv2.imwrite(WK + "/%04d.png" % f, o if SIZE == 1080 else cv2.resize(o, (SIZE, SIZE * 16 // 9), interpolation=cv2.INTER_AREA)); return dict(S._c.get("faults", {}))
def sound():                                                                                            # made sounds and the voices; no music yet
    n = int(N / 24 * R); x = np.zeros(n + 2 * R); r = np.random.default_rng(5); tt = lambda d: np.arange(int(d * R)) / R; lp = lambda y, k: np.convolve(y, np.ones(k) / k, "same")
    def add(f, y): i = int(f / 24 * R); x[i:i + len(y)] += y[:len(x) - i]
    def thud(g): q = tt(.3); return g * (np.sin(2 * np.pi * np.cumsum(60 + 80 * np.exp(-q * 38)) / R) * np.exp(-q * 15) + 1.6 * lp(r.standard_normal(len(q)), 14) * np.exp(-q * 26))
    def tick(fr, g, k=95): q = tt(.09); return g * np.exp(-q * k) * (np.sin(2 * np.pi * fr * q) + .5 * r.standard_normal(len(q)))
    def pour(d, g):                                                                                      # made: a thin stream in a cup that fills, the note climbs
        q = tt(d); y = np.zeros(len(q)); [y.__iadd__(np.where(q > a, np.sin(2 * np.pi * (520 + 620 * a / d + 900 * (q - a)) * (q - a)) * np.exp(-(q - a) * 60), 0)) for a in np.sort(r.uniform(0, d - .05, 70))]; h = sg.sosfilt(sg.butter(2, (900, 4200), "band", fs=R, output="sos"), r.standard_normal(len(q))); return g * (y * .55 + h * .5) * np.minimum(1, np.minimum(q, d - q) / .06)
    def whoosh(d, g): q = tt(d) / d; return g * 5 * lp(r.standard_normal(len(q)), 40) * np.sin(np.pi * q) ** 2
    def room(a, b, g): m = int((b - a) / 24 * R); e = np.clip(np.minimum(np.arange(m), m - np.arange(m)) / (.05 * R), 0, 1); add(a, g * e * lp(r.standard_normal(m), 160) * 8)
    def motor(a, b, g): m = int((b - a) / 24 * R); q = np.arange(m) / R; e = np.clip(np.minimum(q, q[::-1]) / .06, 0, 1); add(a, g * e * (.6 * np.sin(2 * np.pi * 118 * q) + .3 * np.sin(2 * np.pi * 236 * q) + 1.3 * lp(r.standard_normal(m), 90) * 6 * (1 + .35 * np.sin(2 * np.pi * 19 * q))))
    room(0, N, .010); add(HIT, thud(.5)); add(LINE["dad_star"] + 21, thud(.16)); add(LINE["vale_sofia"] + 49, thud(.2)); add(HIT + 1, tick(2400, .05, 40)); motor(B0, C0, .035); add(B0 + 21, whoosh(.45, .10)); motor(C0, FLASH, .012); add(C0 + 1, whoosh(.3, .10)); add(FLASH, tick(2100, .28)); add(FLASH + 2, tick(1500, .24)); add(D0, whoosh(.28, .12)); motor(D0, E0, .02)
    for q, fr in ((1, 990), (8, 1320)): add(LINE["vale_vote"] + q, tick(fr, .12, 40))
    for i, L in enumerate((TENSE,)):                                                                      # a small tick on every new face, higher when they are relieved
        for j, who_ in enumerate(('mom', 'pam', 'client', 'ruby')):
            for a, _ in L[who_][1:]: add(a, tick((820, 1250)[i] + 110 * j, .16, 70))
    add(G0 + 2, whoosh(.4, .16)); add(G0 + 9, thud(.12)); add(TAP, tick(1200, .26, 70)); bell = lambda fr, g: (lambda q: g * np.exp(-q * 7) * (np.sin(2 * np.pi * fr * q) + .35 * np.sin(2 * np.pi * 2.76 * fr * q) * np.exp(-q * 9)))(tt(.5)); [add(I0 + i * VT + LAND, bell(v, .13)) for i, v in enumerate((784, 880, 988, 1047))]; add(I0 + 3 * VT + LAND, bell(1319, .10)); [add(RV + 9 + 2 * i, tick(1500 + 200 * i, .10, 60)) for i in range(3)]; add(RV + SEE + 1, tick(300, .2, 30)); (lambda q: add(RV + SNOW, .10 * r.standard_normal(len(q)) * np.minimum(1, (q[-1] - q) / .02)))(tt((SAFE - SNOW) / 24)); add(RV + SAFE, bell(1175, .15)); j = sf.read(AR[7])[0]; add(J0, j[int(JG / 24 * R):int(4 * R)]); motor(J0 + 95 - JG, K0, .035); add(K0 + 8, tick(3100, .08, 60)); [add(K0 + v, thud(.07)) for v in (11, 16)]; add(K0 + 27, pour(.72, .10)); add(Q0 + 13, tick(520, .20, 40)); [add(L0 + v, tick(2600, .07, 45)) for v in (14, 19, 24, 28, 33, 37, 41, 46)]; add(L0 + 1, whoosh(.5, .05)); [add(a + v + 32 * j, tick(430, .13, 38)) for a in (X0 + XL, L0) for j in (0, 1) for v in (4, 8, 12, 16, 21)]; add(Z0 + FLIP, tick(1500, .28)); add(Z0 + FLIP + 1, tick(2400, .12, 40)); add(Z0 + 12, whoosh(.35, .08))
    for k in LINE: add(LINE[k], sf.read(VD + k + ".wav")[0] * (.85 if k == "robot_hum" else 1.))
    x = x[:n + 2 * R]; x[:2 * R] += x[n:n + 2 * R]; x = x[:n]; sf.write(WK + "/s.wav", mix(x, r), R, subtype="FLOAT")
def music(src):
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(np.float64); return y / np.sqrt((y ** 2).mean())
def mix(vo, r):
    """fame is a sound: the money's slap starts her song, the picture's click ends it; Vale's theme runs the vote and dies when Father's head covers Sofia; her song is back in the fan's wind and winds down with the button. After it nothing plays till the next slap."""
    n = len(vo); MU = np.zeros(n + 3 * R); fr = lambda f: int(f / 24 * R); t = np.arange(int(1.1 * R)) / R; ir = r.standard_normal(len(t)) * np.exp(-5.2 * t); ir = sg.sosfilt(sg.butter(2, (220, 4200), "band", fs=R, output="sos"), ir); ir /= np.sqrt((ir ** 2).sum()); tele = lambda y: sg.sosfilt(sg.butter(2, (260, 4600), "band", fs=R, output="sos"), y)
    def bed(src, t0, a, b, g, tv=False, ring=True, fade=.01):
        y = src[int(t0 * R):int(t0 * R) + fr(b - a)].copy(); y = tele(y) * 1.25 if tv else y; e = int(fade * R); y[:e] *= np.linspace(0, 1, e); y[-480:] *= np.linspace(1, 0, 480); MU[fr(a):fr(a) + len(y)] += y * g
        if ring: q = sg.fftconvolve(y[-int(.4 * R):], ir)[int(.4 * R):] * .5 * g; MU[fr(b):fr(b) + len(q)] += q
    so, va = music(S.CLIP), music(S.S2 + "/location-pack/vale/music/vale_podcast_theme.mp3"); T = 8.38; at_ = lambda f: T + (f - HIT) / 24
    bed(so, T, HIT, X0, .050, tv=True, ring=False, fade=.003); bed(so, at_(X0), X0, X0 + XL, .080, ring=False); bed(so, at_(X0 + XL), X0 + XL, B0, .045, tv=True, ring=False); bed(so, at_(B0), B0, C0, .066, ring=False); bed(so, at_(C0), C0, FLASH, .058)
    bed(va, 0, D0, F0, .062, ring=False); bed(va, (F0 - D0) / 24, F0, G0 + 9, .040, tv=True)
    bed(so, T, RV, RV + SEE, .050, tv=True, ring=False, fade=.003)                                      # her song out of his own screen, till he sees the others
    a, b, c = J0, J0 + 21 - JG, J0 + 34 - JG; bed(so, T, a, b, .066, ring=False); m = fr(c - b); v = np.linspace(1, 0, m) ** 1.4; p = int(T * R) + fr(b - a) + np.cumsum(v); MU[fr(b):fr(b) + m] += np.interp(p, np.arange(len(so)), so) * .066 * np.sqrt(v)      # the record is braked by hand
    e = np.sqrt(sg.fftconvolve(vo ** 2, np.ones(4800) / 4800, "same").clip(0)); d = 1 - .66 * np.clip(sg.fftconvolve(e, np.ones(4800) / 4800, "same") / .035, 0, 1); return np.clip(vo + MU[:n] * d, -.97, .97)
def mux(): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i", WK + "/%04d.png", "-i", WK + "/s.wav", "-af", "aresample=192000,alimiter=limit=.295:level=false:attack=4:release=80,aresample=48000,volume=8.2dB", "-ar", "48000", "-vf", "scale=out_color_matrix=bt709", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
if __name__ == "__main__":
    os.makedirs(WK, exist_ok=True); print("frames", N, "%.1f s" % (N / 24), "cuts", CUTS, LINE)
    if "TIMES" in os.environ: json.dump(dict(cuts=[["%s%d" % (g.__name__, i), a / 24, b / 24] for i, ((a, g), b) in enumerate(zip(SHOTS, CUTS[1:]))], lines={k: [LINE[k] / 24, DUR[k]] for k in LINE}, song=8.38 + (X0 - HIT) / 24), open(os.environ["TIMES"], "w")); sys.exit()
    if "SOUND" not in os.environ:
        ks = [int(v) for v in os.environ["ONLY_F"].split(",")] if "ONLY_F" in os.environ else range(N); F.zoe(0), F.zoe(5)
        with mp.get_context("fork").Pool(4) as p: r = p.map(job, ks, chunksize=6 if len(ks) > 50 else 1)
        print("bubble faults", {k: v for q in r for k, v in q.items()})
        if "ONLY_F" in os.environ: sys.exit()
    sound(); mux()
