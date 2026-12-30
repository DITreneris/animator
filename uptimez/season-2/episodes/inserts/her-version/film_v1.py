"""Her Version, film v1 (draft 3): 15 drawings a second; LEN is the cut. The TV lies, the cut shows how it was, nobody explains it (Tomas 28 Dec, 1A 2A 3A); figures move pose to pose, nothing sways.
  python3 film_v1.py <dir> [shot ...] | list"""
import sys, os
from functools import lru_cache
ARG = sys.argv[1:]; sys.argv = ["x", "/tmp/hv_board"]
import board_v4
from board_v4 import *
import board_v4 as BV, board_v2 as B, vale_people_v1 as VP, soundfile as sf
import e03_film_v6 as F6
VOX = os.path.dirname(os.path.abspath(__file__)) + "/voices/"; M.VO = VOX; M.track.cache_clear() if hasattr(M.track, "cache_clear") else None
LEN = [("hit", 21), ("sofa", 25), ("back", 26), ("shh", 37), ("attacked", 21), ("did", 42), ("spill", 11), ("oops", 41), ("calm", 23), ("rub", 28), ("stain", 10), ("saved", 22), ("sign", 46), ("mute", 12), ("love", 32), ("camera", 60), ("her", 28), ("aim", 58), ("sip", 24), ("forgive", 30), ("again", 38)]
CUTS, _t = [], 0
for n_, k_ in LEN: CUTS.append((n_, _t, k_)); _t += k_
TOTAL = _t
TXT = {"there": "I was just sitting there!", "shh": "She's talking.", "attacked": "She attacked me!", "true": "Is that true?", "oops": "Oops.", "calm": "I stayed calm.", "saved": "He saved me.", "love": "Do you love him?", "camera": "The camera does.", "her": "And her?", "aim": "Good aim.", "forgive": "I forgive her.", "again": "Again."}
AT = {"there": ("back", 2), "shh": ("shh", 7), "attacked": ("attacked", 3), "true": ("did", 5), "oops": ("oops", 18), "calm": ("calm", 4), "saved": ("saved", 4), "love": ("love", 10), "camera": ("camera", 19), "her": ("her", 6), "aim": ("aim", 16), "forgive": ("forgive", 4), "again": ("again", 9)}
for k_, (s_, d_) in AT.items(): M.SAY[k_] = (TXT[k_], s_, d_)
def dur(n): return sf.info(VOX + n + ".wav").duration * 15
def on(n, d, a=1, b=3): return AT[n][1] - a + (12 if n == "shh" and a == 1 else 0) <= d <= AT[n][1] + dur(n) + b
# ---------------------------------------------------------------- Ruby: lips, lids, a lean about her waist
import poses_v1 as PO, raise_v1 as RA, sheets_v1 as SH, tween_v1 as TWN, glass_v1 as GL, remote_prop_v1 as RP
KN, KV = .675, .895; B.XV, B.XR = 262, 655; CX, WAIST = 469, 948                                 # Tomas's Gemini poses (28 Dec): scales, her face's middle and her waist in a cell
B.FR, B.FV = (B.XR, B.EDGE - (WAIST - 342) * KN), (B.XV, 1068); B.MR, B.CR = B.EDGE - (WAIST - 462) * KN, B.EDGE - (WAIST - 533) * KN - 16                    # the tail ends on her chin, above its line
MB = (334, 486, 598, 655)
def rlips(a, name, d, shut=False):
    """a: her 1300-high sheet. shut: this pose's painted mouth is wrong at rest (a smile, or none), so hers is drawn closed"""
    k, e = M.code(name, d) if name else ("", 0.)
    if k == "" and e < .08 and not shut: return a
    f = np.zeros((H, W, 3), np.uint8); f[:1300] = a; keep = M.code; M.code = lambda *_: (k or "M", max(e, .1) if k else .1)
    try: o = M.mouth(f, name or "again", d, 465, 560, (212 if name in ("attacked", "calm", "saved", "forgive", "aim") else 172) if k else 190, MB, (300, 520))[:1300]
    finally: M.code = keep
    o[430:503, 432:500] = a[430:503, 432:500]; return o
EYR = [(377, 405, 74, 34), (548, 405, 74, 34)]
def rlid(a, k):
    if k <= 0: return a
    f = np.zeros((H, W, 3), np.uint8); f[:1300] = a; return M.lid(f, EYR, k, M.px(f, 300, 500))[:1300]
def sheet(n, name, d, blink=(), shut=False): a, m = B.ruby(n); return rlid(rlips(a[:1300].copy(), name, d, shut), bl(d, *blink)), m[:1300]
def rot(k, x, y0, wx, wy, deg, sx=1., sy=1.):
    t = math.radians(deg); c, s = math.cos(t), math.sin(t); A = np.float32([[c * k * sx, -s * k * sy], [s * k * sx, c * k * sy]]); return np.hstack([A, np.float32([[x], [y0]]) - A @ np.float32([[wx], [wy]])])
PROPS = S2 + "/location-pack/vale/props/vale_ruby_%s.png"
def hang(im, name, x, y, w, shade=1., tilt=0.):
    """one of Vale's Ruby things, its top left at x, y in the room, w wide"""
    p = cv2.imread(PROPS % name, -1); k = w / p.shape[1]; p = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_AREA).astype(np.float32); h, w_ = p.shape[:2]; m = p[..., 3:] / 255; r = im[y:y + h, x:x + w_]; r[:] = (r * (1 - m) + p[..., :3] * shade * m).clip(0, 255).astype(np.uint8)
@once
def plate():
    """his room with her poster on the wall: he is loyal to her show and never says a word about it"""
    im = VP.R.closed_table(VP.R.load(("living", 4)), 4).copy(); x, y, w = 92, 452, 314; h = int(w * 1180 / 900); sh = np.zeros((H, W), np.float32); sh[y + 10:y + h + 12, x + 8:x + w + 14] = 1; im = (im * (1 - .45 * cv2.GaussianBlur(sh, (0, 0), 9)[..., None])).astype(np.uint8); hang(im, "poster", x, y, w, .92); return im
def glasson(im):
    """her glass stands on the table when she does not hold it"""
    def f(c): c.translate(806, 1450); c.scale(.50, .50); glass(c, 0, 0, 0, -165)
    return BV.draw(im, f)
_v = {}
def vale(name):
    """his head from the talking sheet on the body with one hand by the remote (the hands are not a pair); "glove": her foam finger on the raised arm; "glance": he looks at her"""
    if name not in _v:
        head, body = {"glance": ("vale_dust", "vale_dust"), "glove": ("vale", "vale_dust")}.get(name, (name if name != "vale_press" else "vale", "vale_press")); b, h, T = VP.who(body); b = b.copy(); b[:474] = VP.who(head)[0][:474]
        if head != body: b[430:640, 690:] = VP.who(body)[0][430:640, 690:]
        if name == "glove": b[425:512, 652:840] = 0                                            # his bare hand is inside the glove
        _v[name] = b, h, T
    return _v[name]
def rubyface(body, face, name, d, blink, wide=122):
    """her cell with lips on the sound and lids; at rest the painted face stands"""
    if body == "16": return RA.ruby16(face)
    a, m = PO.ruby(body, face); (e, _), h, w = PO.mark(a), *a.shape[:2]; f = np.zeros((H, W, 3), np.uint8); f[:h, :w] = a; x, y = int(e[0]) - 205, int(e[1]) + 50
    if name and name != "TVSMILE" and body != "sip":
        k, en = M.code(name, d)
        if not (k == "" and en < .08):
            z = np.zeros((H, W), np.float32); cv2.ellipse(z, (x, y + 4), (92, 44), 0, 0, 360, 1, -1); f = mix(f, np.full_like(f, np.median(a[y - 60:y - 36, x - 112:x - 90].reshape(-1, 3), 0).astype(np.uint8)), cv2.GaussianBlur(z, (0, 0), 4)); keep = M.code; M.code = lambda *_: (k or "M", max(en, .1))
            try: f = M.mouth(f, name, d, x, y, wide, (x - 84, y - 30, x + 84, y + 46), (x - 120, y - 40))
            finally: M.code = keep
            f[y - 60:y - 32, x - 24:x + 26] = a[y - 60:y - 32, x - 24:x + 26]
    if name == "TVSMILE":
        p, pm = tvsmile(); ph, pw = pm.shape; z = np.zeros((H, W), np.float32); cv2.ellipse(z, (x, y + 4), (92, 44), 0, 0, 360, 1, -1); sk = np.median(a[y - 60:y - 36, x - 112:x - 90].reshape(-1, 3), 0); f = mix(f, np.full_like(f, sk.astype(np.uint8)), cv2.GaussianBlur(z, (0, 0), 4)); p = (p + (sk - np.median(p[:30, :14].reshape(-1, 3), 0))).clip(0, 255).astype(np.uint8); Y0, X0 = y + 6 - ph // 2, x - pw // 2; f[Y0:Y0 + ph, X0:X0 + pw] = mix(f[Y0:Y0 + ph, X0:X0 + pw], p, pm); f[y - 60:y - 32, x - 24:x + 26] = a[y - 60:y - 32, x - 24:x + 26]
    q = bl(d, *blink)
    if q > 0 and face not in ("shut",): f = M.lid(f, [(x - 65, y - 121, 60, 31), (x + 70, y - 121, 60, 31)], q, M.px(f, x - 130, y - 40))
    return f[:h, :w], m
@once
def tvsmile():
    """the smile of the show, off her studio picture: (picture, alpha), its middle in the middle"""
    h = base24(); k = .765; c = h[559 - 72:559 + 72, 464 - 128:464 + 128]; m = np.zeros(c.shape[:2], np.float32); cv2.ellipse(m, (128, 72), (118, 58), 0, 0, 360, 1, -1); m[:18] = 0; f = lambda x: cv2.resize(x, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); return f(c), f(cv2.GaussianBlur(m, (0, 0), 4))
VM = {"hush": (516, 326), "remote": (531, 326), "look": (558, 335), "glove": (507, 338)}; VX = {"hush": 516, "remote": 523, "look": 505, "glove": 500}; VW = {"hush": 700, "remote": 700, "look": 707, "glove": 710}
@once
def vmouth_patch(kind):
    b = VP.who(kind)[0]; c = b[366:474, 432:592]; m = np.zeros(c.shape[:2], np.float32); cv2.ellipse(m, (80, 56), (66, 38), 0, 0, 360, 1, -1); r = .78 / .895; return cv2.resize(c[..., :3], None, fx=r, fy=r, interpolation=cv2.INTER_AREA), cv2.resize(cv2.GaussianBlur(m, (0, 0), 4), None, fx=r, fy=r)
BROW = [0]
def valepose(n, mth):
    if n[0] == "raise": return RA.vale_raise(n[1])
    a, m = PO.vale(n); a = a.copy()
    if n == "look" and BROW[0]:
        y0, y1, x0, x1 = 208, 236, 458, 546; r = a[y0:y1, x0:x1].copy(); _, L_, S_, _ = cv2.connectedComponentsWithStats(np.uint8(r.max(2) < 60)); q = cv2.GaussianBlur(cv2.dilate(np.uint8(L_ == 1 + S_[1:, 4].argmax()) * 255, EL(5)), (0, 0), .8) / 255.; sk = np.full_like(r, np.median(a[196:206, 470:530].reshape(-1, 3), 0).astype(np.uint8)); a[y0:y1, x0:x1] = mix(r, sk, q); u = BROW[0]; a[y0 - u:y1 - u, x0:x1] = mix(a[y0 - u:y1 - u, x0:x1], r, q)
    if mth in ("vale_mid", "vale_open") and n != "hush": p, pm = vmouth_patch(mth); x, y = VM[n]; h, w = pm.shape; r = a[y - h // 2 - 4:y - h // 2 - 4 + h, x - w // 2:x - w // 2 + w]; r[:] = mix(r, p, pm)
    return a, m
def paste(im, a, m, k, x, y, cx, cy, deg=0., bob=0.):
    A = rot(k, x, y, cx, cy, deg, 1 + .012 * bob, 1 - .022 * bob); return mix(im, cv2.warpAffine(a, A, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(np.float32(m), A, (W, H)))
def remote_at(img, x):
    t = np.roll(img, 232 - x, 1).copy(); B.remote(t); return np.roll(t, x - 232, 1)
def home(d, v="look", vm="vale", rub=("chest", "calm"), say=None, blink=(), lean=0., bob=0., tv=1., c=HOME, xv=None, xr=None, vlean=0., wide=122):
    """one drawing of the two on the sofa, no bubble. v: hush, remote, look, glove; rub: (body, face)"""
    lean = bob = vlean = 0.                                                               # Tomas, 28 Dec: no swaying; bodies stand, only hands, glass, eyes and lips move
    xv, xr = xv or B.XV, xr or B.XR; im = plate().copy(); im = np.roll(im, 0, 1); a, m = valepose(v, vm); im = paste(im, a, m, KV, xv, EDGE, VX["hush" if v[0] == "raise" else v], VW["hush" if v[0] == "raise" else v], vlean)
    a, m = rubyface(*rub, say, d, blink, wide); p = paste(im, a, m, KN, xr, EDGE + 2, CX, a.shape[0], lean, bob); p[EDGE:] = im[EDGE:]; im = p
    if c is not HOLD:
        dx = xv - B.XV; hang(im, "mug", 34 + max(dx, -14), 1364, 122); hang(im, "photo", 398 + dx, 1352, 104)
        if v != "remote": im = remote_at(im, 118 + dx)
    return cam(B.dusk(im, tv), *c)
MUTED = .5
FL = (1., .55, .8, 1., .7, .45, .95, .6)
def tvl(d): return FL[(d // 3) % 8]                                                     # the set's light on them, changing every fifth of a second
def talk_b(im, who, name, d, c, w, dx=None, xr=None):
    """the bubble under the chin of whoever speaks, still for the whole line"""
    if not on(name, d): return im
    z = W / c[0]; f = B.FR if who == "ruby" else B.FV; o = B.FV if who == "ruby" else B.FR; X, Y = P2(c, *f); my = P2(c, 0, B.MR if who == "ruby" else 1127)[1]; cy = P2(c, 0, B.CR if who == "ruby" else 1168)[1]
    if xr: X += (xr - B.XR) * z
    x0 = min(max(18, X / 2 - w[0] / 2), 466 - w[0]) if dx is None else X / 2 + dx; y0 = cy / 2 + 16; return M.bubble(im, "%s %d" % (name, d), TXT[name], (X, Y, 130 * z), (X, my), [(*P2(c, *o), 130 * z)], below=True, chin=(X / 2, cy / 2), pin=(x0, y0, x0 + w[0], y0 + w[1]))
def vmouth(name, d):
    if name == "shh" and d < AT[name][1] + 11: return "vale"
    if not on(name, d, 0, 0): return "vale"
    c, e = M.code(name, d); return "vale" if c in ("M", "F") or e < .10 else "vale_open" if c in ("A", "Æ", "E", "O") and e > .35 else "vale_mid"
# ---------------------------------------------------------------- her show
@once
def base24(): return cv2.imread(LIB + "ruby_library/ruby_R24.png")
def host_(name, d): a = base24().copy(); a[:1300] = rlid(rlips(a[:1300].copy(), name, d), bl(d, 1, 19)); e = M.code(name, d)[1]; dy = 0.; a = cv2.warpAffine(a, np.float32([[1, 0, 0], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE); return cv2.resize(a[20:790, 60:830], (372, 372), interpolation=cv2.INTER_AREA)
def narr(im, name, d): x, y = 40, 1064; im = im.copy(); im[y - 10:y + 382, x - 10:x + 382] = (28, 14, 176); im[y:y + 372, x:x + 372] = host_(name, d); w = BV.rtvcap_w(TXT[name]); dx = int(434 + w / 2 - 540); o = np.roll(rtvcap.cap(np.roll(im, -dx, 1).copy(), "", TXT[name]), dx, 1); return o if name == "there" else clear(im, o)      # "there" is made smaller with its TV
def clear(bare, im, end=936):
    """a card that reaches the app's buttons (x > 940) is made a touch smaller, its left foot stays (30 Dec: "She attacked me!" was 17 px over)"""
    y, x = np.where(np.abs(im.astype(int) - bare).max(2) > 0); x0, x1, y0, y1 = x.min(), x.max() + 1, y.min(), y.max() + 1
    if x1 <= end: return im
    k = (end - x0) / (x1 - x0); q = cv2.resize(im[y0:y1, x0:x1], (end - x0, round((y1 - y0) * k)), interpolation=cv2.INTER_AREA); o = bare.copy(); o[y1 - len(q):y1, x0:end] = q; return o
# the takes' old white contract is wiped off the table (E03's folder says CEO: SIGN HERE)
def _wipe_shout():
    a = TV.base("shout"); m = cv2.dilate(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32([(107, 1234), (160, 1193), (396, 1280), (322, 1334)])], 1), EL(21)); m = cv2.GaussianBlur(np.float32(m), (0, 0), 2); t = cv2.GaussianBlur(np.median(a[:, 425:455], 1).astype(np.float32), (1, 15), 0); f = a.copy(); f[:, :460] = t[:, None].astype(np.uint8); a[:] = mix(a, f, m)
_wipe_shout(); B.OLD["cry"] = ((), B.OLD["cry"][1]); _cry = TV.DRAW["cry"]
def cry_(d):
    a = _cry(d); col = tuple(v / 255 for v in np.median(a[1150:1180, 575:600].reshape(-1, 3), 0)[::-1]); C = ((352, 1182), (420, 1188), (500, 1194), (580, 1197))
    def f(c):
        path(c, ((360, 1118), (572, 1108), (580, 1197), (500, 1194), (420, 1188), (360, 1183)), col); c.move_to(*C[0]); [c.line_to(*p) for p in C[1:]]; c.set_source_rgb(*IK); c.set_line_width(5.5); c.stroke()
    return BV.draw(a, f)
TV.DRAW["cry"] = cry_
TV.shake = TV.DRAW["hit"].__globals__["shake"] = lambda d, a: (0., 0.)                                                       # the camera stands (Tomas, 29 Dec, 09:30): no shake, no push, in any shot
_TAKE = {}
def throw(d):
    """the throw itself, off Tomas's own Gemini take (wine_take1, 24 fps): Sofia takes the glass, it flies, Ruby and the Client reel. One camera, standing; the people move (Tomas, 29 Dec, 10:16)"""
    if d not in _TAKE:
        a = TV.DRAW["hit"].__globals__["take"]()[min(80, round(46 + d * 1.6))].copy(); y0, y1, x0, x1 = 652, 726, 146, 322; c = 340; m = np.zeros((y1 - y0, x1 - x0, 1), np.float32); m[10:-10, 10:-10] = 1; m = cv2.GaussianBlur(m, (0, 0), 4)[..., None]     # the bill on the table: the empty right side of the same table, mirrored
        ref = TV.DRAW["hit"].__globals__["take"]()[48]; p = ref[y0:y1, 2 * c - x1:2 * c - x0][:, ::-1]; a[y0:y1, x0:x1] = (a[y0:y1, x0:x1] * (1 - m) + p * m).clip(0, 255).astype(np.uint8)
        im = TV.cam(TV.up2(a), 940, 555, 838); from e03_date_v5 import folder; _TAKE[d] = folder(im, 759, 1051, 188, 4)
    return _TAKE[d]
def s_hit(d): return TV.show(throw(d))
import attacked_v1 as AK
def shout_(d): return TV.show(AK.pose(d))                                          # his drawings of 29 Dec, 10:31
def s_attacked(d): return narr(shout_(d), "attacked", d)
def ez(a, b, d, n): u = min(1, max(0, d / n)); u = u * u * (3 - 2 * u); return a + (b - a) * u
def s_calm(d): return narr(zoom("cry", 9 + d, 800, 645, 850), "calm", d)
def s_saved(d): return narr(zoom("cry", min(55, 43 + d), 700, 725, 830), "saved", d)
HOSTS = {}
def host_at(n):
    """a studio pose of the library, framed as this shot"""
    if n not in HOSTS: im = cv2.warpAffine(cv2.imread(LIB + "ruby_library/ruby_%s.png" % n), np.float32([[1, 0, 60], [0, 1, 215]]), (W, H), borderMode=cv2.BORDER_REPLICATE); HOSTS[n] = im
    return HOSTS[n]
def s_forgive(d):
    """the hand goes to the heart; "I forgive her."; and two hands make one for the camera (R09, R24, R18)"""
    im = None
    im = host_at([n for t, n, _ in FG if d >= t][-1])
    im = (host_at(FG[-1][1]) if im is None else im).copy(); a = base24().copy(); a[:1300] = rlid(rlips(a[:1300].copy(), "forgive", d), bl(d, 1, 18)); hd = cv2.warpAffine(a, np.float32([[1, 0, 60], [0, 1, 215]]), (W, H), borderMode=cv2.BORDER_REPLICATE); m = np.zeros((H, W), np.float32); m[:872, :800] = 1; m[:740] = 1; m[838:, 548:] *= [n for t, n, _ in FG if d >= t][-1] != "R21"; im = mix(im, hd, cv2.GaussianBlur(m, (0, 0), 2)); im[:240] = head_(); return rtvcap.cap(TV.K.live(im, True), "", TXT["forgive"])
FG = ((0, "R09", 0), (2, "R21", 0), (4, "R24", 0), (21, "R21", 0), (23, "R18", 0))
@once
def head_(): return TV.DRAW["cry"](53)[:240].copy()
# ---------------------------------------------------------------- the truth: only "Oops." is heard
def truth(n, d):
    vo = M.VO; M.VO = E3 + "/voices/" if n != "8b" else vo; k = M.track; M.track = (lambda _: ([""] * 120, np.zeros(120))) if n != "8b" else k; c = M.code
    if n != "8b": M.code = lambda *_: ("", 0.)
    try: return (oops(d) if on("oops", d, 1, 2) and d > 1 else nospoon(e3(n, d))) if n == "8b" else e3(n, d)
    finally: M.track, M.code, M.VO = k, c, vo
RUB = (8, 9, 10, 11, 11, 12, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 24, 24, 24, 24, 24, 22, 23, 24, 24, 24)                 # an arm round her, two rubs, a rest, one more small one
def s_rub(d): w = 770; return cam(truth("13", RUB[d]), w, 470 + (800 - w) * .25, 800 - (800 - w) * .4)
V5, F7 = F6.V5, sys.modules["e03_film_v7"]
import flow_v1 as FL2                                                                     # the terrace off Tomas's sheets of 28 Dec, 21:11
def s_sign(d):
    """he lifts the pen for her, writes his name with his tongue out, ends it with a flourish; and she takes the sheet"""
    return FL2.sign(d)
def s_oops(d):
    """Sofia holds the napkin out, Ruby takes it, and it is let go into the wine: "Oops."; a shrug; a smirk"""
    im = LF.candle(FL2.oops(d), FL2.oops, d, d).copy(); return M.bubble(im, "oops %d" % d, TXT["oops"], (294, 605, 190), (300, 760), [(785, 474, 170)], below=True, chin=(140, 412), pin=(46, 434, 178, 488)) if on("oops", d, 0, 4) else im
def s_stain(d): return cam(truth("14", d), 740, 440, 760)
# ---------------------------------------------------------------- at home
SOFA = (780, 455, 1060)
def tilt(t):
    """the glass in her raised fist: t 0 = held up, 1 = at her lips"""
    n = "g%02d" % round(t * 10); return n
def arm_t(t):
    a = B.src("R14"); o = arm14("bare").copy(); fist = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(fist, [np.int32(FIST)], 1); o = BV.draw(o, lambda c: glass(c, 640 - 12 * t, 655 + 13 * t, .10 - .96 * t, -165 + 25 * t)); o[fist > 0] = a[fist > 0]; return o
_old = B.ruby
@once
def ruby_t(n):
    if n[0] != "g": return _old(n)
    a, b = arm_t(int(n[1:]) / 10.)[:1300], arm14("bare")[:1300]; g = cv2.morphologyEx((np.abs(a.astype(int) - b).max(2) > 5).astype(np.uint8), cv2.MORPH_CLOSE, EL(25)); return a, np.maximum(bare_(), cv2.GaussianBlur(np.float32(g), (0, 0), .8))
@once
def bare_():
    keep = B.src; B.src = lambda _: arm14("bare")
    try: return BV._ruby("bare")[1][:1300]
    finally: B.src = keep
B.ruby = ruby_t
def s_sofa(d):
    """they watch it, delighted; she points at herself on the screen (o3, o4)"""
    n = which(d, (0, "u1"), (2, "u2"), (5, "u3"), (7, "u4"), (9, "u5"), (13, "u6"), (18, "u7"), (20, "u8")); return live(SH.frame(n), n, d, ((2, 9), (13, -13), (18, 11)), ((2, 4), (7, -5), (18, 4)), (21,))
sys.path.insert(0, S2 + "/location-pack/vale/props"); import vale_tv_wall_v3 as TW, inspect
@once
def heads():
    """the two of them and the sofa from behind, cut free: (picture, alpha); board v2's back(), drawn over black and over white"""
    q = inspect.getsource(B.back)
    for a, b in (("im = s2_tv.on_plate(wl, pic, hang=False)", "im = wl"), ("cv2.MORPH_OPEN, EL(3)", "cv2.MORPH_OPEN, EL(15)"), ("- .55) * 4", "- .78) * 5"), ("2.1, 440, 960", "2.1, 404, 960"), ("1.02, -110, 960", "1.02, -85, 960")): assert a in q; q = q.replace(a, b)
    i = q.index("; im[int(y):int(y) + int(h)"); q = q[:i] + "; im = np.full((H, W, 3), BG, np.uint8)" + q[q.index("\n", i):]; ns, o = dict(B.__dict__), []
    for g in (0, 255): ns["BG"] = g; exec(q, ns); o.append(ns["back"]().astype(np.float32))
    al = 1 - ((o[1] - o[0]).mean(2) / 255).clip(0, 1); K = 1.2; A = np.float32([[K, 0, 540 - 540 * K], [0, K, 1085 - K * 1019]]); f = lambda x: cv2.warpAffine(x, A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return f(o[0]), f(al).clip(0, 1)[..., None]
@lru_cache(None)
def heads_(r, v):
    """the same two with their heads turned: r, v: 0 = to the set, 1 = to each other"""
    p, al = heads(); s = sofa_(); q, qa = bare_heads(); P = 160; o, oa = p * 0, al * 0
    for x0, x1, cx, g, dx in ((0, 620, 300, 5. * r, 16 * r), (620, W, 960, -5.5 * v, -14 * v)):
        a = qa.copy(); a[:, :x0] = 0; a[:, x1:] = 0; b = q * a[..., None]; a, b = [cv2.copyMakeBorder(z, 0, 0, P, P, cv2.BORDER_REPLICATE) for z in (a, b)]; A = cv2.getRotationMatrix2D((cx + P, 1790), -g, 1.); A[0, 2] += dx - P
        a, b = [cv2.warpAffine(z, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) for z in (a, b)]; o = o * (1 - a[..., None]) + b; oa = oa * (1 - a[..., None]) + a[..., None]
    return o * (1 - s) + p * s, oa * (1 - s) + al * s
@once
def bare_heads():
    """the two heads without the sofa: their necks go on down behind it. (colour, alpha)"""
    p, al = heads(); s = sofa_()[..., 0]; al = al[..., 0]; q = p / np.maximum(al, .02)[..., None]; q, a = q.clip(0, 255).copy(), al.copy()
    for x in range(W): y = int(np.argmax(s[:, x] > .5)) - 5; q[y:, x] = q[y, x]; a[y:, x] = a[y, x]
    return q.astype(np.float32), a.astype(np.float32)
@once
def sofa_():
    """the sofa's back in heads(): what is green and all below it"""
    p, _ = heads(); g = np.uint8((p[..., 1] > p[..., 2] + 18) & (p[..., 1] > p[..., 0] + 8)); g[:1500] = 0; m = np.zeros((H, W), np.uint8)
    for x in range(W): y = np.flatnonzero(cv2.morphologyEx(g[:, x:x + 1], cv2.MORPH_OPEN, np.ones((9, 1), np.uint8))[:, 0]); m[(y[0] if len(y) else 1700) - 7:, x] = 1
    return cv2.GaussianBlur(np.float32(m), (0, 0), .8)[..., None]
def behind(pic, state, d, n, r=0., v=0.): p, al = heads_(round(r, 2), round(v, 2)); return cam((TW.wall(pic, state).astype(np.float32) * (1 - al) + p).clip(0, 255).astype(np.uint8), 1060, 540, 947)
def s_back(d):
    """the her on the wall talks first (Tomas 28 Dec: he says "She's talking." and nobody had spoken): her corner and her caption sit at the foot of the TV picture"""
    a = throw(min(20, round(2 + d * .8)))[395:1003].copy(); n = narr(np.zeros((H, W, 3), np.uint8), "there", d); w = BV.rtvcap_w(TXT["there"]); k = .82; q = n[1054:1446, 30:min(W, int(434 + w + 8))]; m = np.zeros((H, W), np.float32); m[1054:1446, 30:422] = 1; b = n[1054:1446, 422:].max(2) > 8; m[1054:1446, 422:] = cv2.morphologyEx(np.uint8(b), cv2.MORPH_CLOSE, EL(25)); m = m[1054:1446, 30:30 + q.shape[1]]
    f = lambda x: cv2.resize(x, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); q, m = f(q), f(m); h, w_ = m.shape; y, x = 608 - h - 16, 18; a[y:y + h, x:x + w_] = mix(a[y:y + h, x:x + w_], q, m); return behind(a, "on", d, 24, keys(d, (4, 0), (11, 1), (18, 1), (24, .2)), keys(d, (9, 0), (16, 1), (25, 1)))
def s_mute(d): return behind(cam(B.clean("cry", 44 + d), *CRY)[656:1264], "on" if d < 4 else "mute", d, 11, 0., keys(d, (5, 0), (9, 1)))
CRY = (760, 700, 745)
def nod(name, d, k=1.): return k * M.code(name, d)[1]
HOLD, HIS = (560, 694, 1075), (620, 280, 1085)                                                      # close on her without him; close on him
TABLE = lambda im: RP.lay(im, 566, 1556, 1.45)                                          # the approved remote (E01), where he left it
def run(d, *k):
    """painted drawings, one after another: (from drawing, name). Nothing is stretched between them (Tomas, 29 Dec: the stretching wriggles)"""
    n = k[0][1]
    for t, m in k:
        if d >= t: n = m
    return SH.frame(n)
import face_v1 as FC; SH.frame = FC.frame                                                # 30 Dec, 06:46: one nose, brown eyes on every sofa drawing
import colour_v1 as CO; SH.frame = CO.frame                                              # 30 Dec, 07:32: one hair, one lip colour, as in the library
import life_v1 as LF                                                                       # 29 Dec, 07:42: earrings, lids, wine, one reaction of whoever listens
def which(d, *k): return [m for t, m in k if d >= t][-1]
def live(im, n, d, ring=(), wine=(), lids=()):
    """Ruby's drawing n, alive: what hangs swings after a turn and stops, the wine comes level, she blinks on a thought"""
    im = LF.blink(im, n, LF.shut(d, *lids)); im = LF.earrings(im, n, max(-15, min(15, LF.swing(d, ring)))); return LF.slosh(im, n, max(-7, min(7, LF.swing(d, wine, 4., 1.8))))
def vlive(n, d, lids=()): return LF.vblink(SH.frame(n), n, LF.shut(d, *lids, slow=True))
def s_shh(d):
    """she starts to tell him; his finger goes up, for the her on the screen; she pulls back and cannot believe it (Tomas's drawings b1-b8)"""
    K = ((0, "b1"), (2, "b2"), (4, "b3"), (6, "b4"), (10, "b5"), (12, "b6"), (22, "b7"), (24, "b8")); im = run(d, *K); n = [m for t, m in K if d >= t][-1]; im = shush(im, n, d) if d >= 17 else im; q = which(d, (0, n), (30, "b5"), (33, "b4")); im = live(im, n, d, ((10, 7), (12, -7), (22, 14), (24, -10)), ((2, 6), (4, -5), (22, 7), (24, -7)), (27,)) if q == n else pair(im, live(SH.frame(q), q, d, ((30, 8),), ((30, 5),))); im = TABLE(im)          # she shouts, then her mouth closes while he still talks
    return M.bubble(im, "shh %d" % d, TXT["shh"], (400, 1028, 130), (360, 1108), [(860, 985, 150)], below=True, chin=(184, 562), pin=(56, 592, 192, 678)) if on("shh", d) else im
def s_did(d):
    """she drinks on it; "Is that true?"; she turns away, puts the glass down, folds her arms: that is her answer, and he smiles (d3-d8)"""
    n = which(d, (0, "d3"), (3, "r1"), (15, "r2"), (22, "r3"), (24, "r4"), (26, "r5"), (30, "r6"), (32, "r7"), (34, "r8")); im = live(vlive(n, d, (0,)), n, d, ((3, 6), (15, 11), (22, -14), (34, 9)), ((3, 6), (15, -7), (22, 7), (26, -7)), (9,)); im = vlips(TABLE(im), "true", d)
    return M.bubble(im, "true %d" % d, TXT["true"], (376, 1028, 130), (LIPS[0], LIPS[1]), [(860, 985, 150)], below=True, chin=(196, 574), pin=(84, 594, 274, 646)) if on("true", d) else im
LIPS = (402, 1108)
def vpatch(name, d):
    """his mouth for this sound: (picture, alpha); a narrow one on O and U, as open as the voice is loud. None: shut"""
    v = vmouth(name, d)
    if v == "vale": return None
    c, e = M.code(name, d); p, pm = vmouth_patch(v); sx = KV * (.74 if c in ("U", "O") else 1.); sy = KV * ((.62 + .5 * min(1, e)) if v == "vale_open" else (.70 + .5 * min(1, e))); return [cv2.resize(x, None, fx=sx, fy=sy, interpolation=cv2.INTER_AREA) for x in (p, pm)]
def vlips(im, name, d, at=None):
    """Mr. Vale's mouth on the sound, over the painted line"""
    q = vpatch(name, d)
    if q is None: return im
    p, pm = q; h, w = pm.shape; x, y = at or LIPS; sk = np.median(im[y + 34:y + 42, x - 40:x + 20].reshape(-1, 3), 0); z = np.zeros((H, W), np.float32); cv2.ellipse(z, (x, y), (46, 13), 0, 0, 360, 1, -1); im = mix(im, np.full_like(im, sk.astype(np.uint8)), cv2.GaussianBlur(z, (0, 0), 2)); r = im[y - h // 2:y - h // 2 + h, x - w // 2:x - w // 2 + w]; p = (p + sk - np.median(p[-9:-3, 10:-10].reshape(-1, 3), 0)).clip(0, 255).astype(np.uint8); r[:] = mix(r, p, pm); return im
FINGER = ((419, 1206), (430, 1140), (437, 1094), (443, 1071), (450, 1064), (459, 1063), (468, 1070), (471, 1084), (467, 1110), (460, 1156), (456, 1206)); TIP = {"b4": 0, "b5": -10, "b6": -5, "b7": -10, "b8": -6}
def shush(im, n, d):
    """he says it behind the raised finger: the mouth moves on both sides of it"""
    dx = TIP[n]; o = im.copy(); x, y = 430 + dx, 1098; sk = np.median(o[1076:1088, x - 40:x - 22].reshape(-1, 3), 0); z = np.zeros((H, W), np.float32); cv2.ellipse(z, (x + 2, y + 8), (30, 24), 0, 0, 360, 1, -1); a = mix(im, np.full_like(im, sk.astype(np.uint8)), cv2.GaussianBlur(z, (0, 0), 3)); q = vpatch("shh", d)
    if q is None: cv2.line(a, (x - 26, y), (x + 40, y - 2), (22, 16, 18), 5, cv2.LINE_AA)
    else: p, pm = q; h, w = pm.shape; s = a[y - h // 2 + 2:y - h // 2 + 2 + h, x - w // 2:x - w // 2 + w]; p = (p + sk - np.median(p[-9:-3, 10:-10].reshape(-1, 3), 0)).clip(0, 255).astype(np.uint8); s[:] = mix(s, p, pm)
    m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(FINGER) + (dx, 0)], 1, cv2.LINE_AA); return mix(a, o, cv2.GaussianBlur(np.float32(m), (0, 0), .7))
RLIPS = (811, 1104)
def rubylips(im, name, d, wide=76, at=None):
    """her mouth on the sound, on the drawing l6"""
    k, en = M.code(name, d); x, y = at or RLIPS
    if k == "" and en < .08: k = "M"
    z = np.zeros((H, W), np.float32); cv2.ellipse(z, (x, y + 2), (62, 32), 0, 0, 360, 1, -1); f = mix(im, np.full_like(im, np.median(im[y - 6:y + 6, x - 92:x - 76].reshape(-1, 3), 0).astype(np.uint8)), cv2.GaussianBlur(z, (0, 0), 4)); keep = M.code; M.code = lambda *_: (k, max(en, .1))
    try: f = M.mouth(f, name, d, x, y, wide, (x - 56, y - 22, x + 56, y + 30), (x - 80, y - 8))
    finally: M.code = keep
    return f
def s_love(d):
    """she is pleased with the show; "Do you love him?"; the glass stops at her lips, the smile goes, she looks into the wine (l1-l4)"""
    n = which(d, (0, "l1"), (2, "p2"), (4, "p1"), (17, "l3"), (24, "p3"), (26, "p4")); im = vlips(live(SH.frame(n), n, d, ((2, 7), (17, 9), (24, -9), (26, 6)), ((2, -6), (4, 7), (17, -5), (24, 7)), (20,)).copy(), "love", d); im = TABLE(im)
    return M.bubble(im, "love %d" % d, TXT["love"], (376, 1028, 130), LIPS, [(840, 985, 150)], below=True, chin=(196, 574), pin=(98, 594, 262, 672)) if on("love", d) else im
def s_camera(d):
    """she lowers the glass and sighs; "The camera does."; she hears what she has said, looks down, looks up into the lens, and there is the smile off the poster. He moves after her, never with her
    (30 Dec, polish: the line is over at 33, so she acts from 35, not from 42; quick into a pose, slow out of it)"""
    n = which(d, (0, "p4"), (1, "p6"), (3, "p7"), (6, "p8"), (13, "p7"), (15, "p6"), (17, "l6"), (35, "p7"), (39, "p6"), (40, "s1"), (45, "s2"), (46, "s3"), (48, "s4"), (50, "l8")); r = SH.frame(n)
    if n == "l6": r = rubylips(r, "camera", d)
    r = live(r, n, d, ((1, 8), (3, -9), (6, 8), (13, -6), (17, 14), (35, -10), (40, 12), (46, 6), (50, -12)), ((1, 6), (3, -7), (40, 7), (45, -7), (48, 7), (50, -5)), (27, 55))
    v = which(d, (0, "p4"), (7, "p8"), (29, "p5"), (43, "p8"), (48, "s2")); im = TABLE(pair(vlive(v, d, (11, 27)), r))          # he hears "the camera", blinks, and one eyebrow goes up
    return M.bubble(im, "camera %d" % d, TXT["camera"], (811, 1010, 150), RLIPS, [(376, 1000, 130)], below=True, chin=(405, 572), pin=(288, 592, 466, 670)) if on("camera", d) and d < 35 else im
SEAM = 524
def pair(vale, ruby):
    """he from one drawing, she from another: they never touch, the seam runs between his cheek and her glass"""
    m = np.clip((SEAM + 1.5 - np.arange(W, dtype=np.float32)) / 3, 0, 1)[None, :, None]; return (vale * m + ruby * (1 - m)).astype(np.uint8)
def s_her(d):
    """the show smile still on; he puts his chin on his fist: "And her?"; the smile goes stiff, then it goes, and the glass with it (m1-m3, his n1)"""
    v = run(d, (0, "q1"), (4, "n1")).copy(); v = vlips(v, "her", d, at=N1L) if d >= 4 else v
    n = which(d, (0, "q1"), (10, "q2"), (12, "m2"), (15, "q3"), (17, "m3"), (19, "q4"), (21, "q5"), (23, "q6"), (25, "q7"), (27, "q8")); im = TABLE(pair(v, live(SH.frame(n), n, d, ((10, 7), (23, -14), (27, 7)), ((21, 6), (23, -7)))))
    return M.bubble(im, "her %d" % d, TXT["her"], (420, 1040, 130), N1L, [(840, 985, 150)], below=True, chin=(222, 590), pin=(112, 612, 260, 664)) if on("her", d) and d >= 3 else im
N1L = (440, 1144)
def s_aim(d):
    """she looks away, remembers the wine; "Good aim."; the first smile that is not for the camera, and he laughs (m4, m5, m7, m8, his n2)"""
    e = int(AT["aim"][1] + dur("aim")) + 1; L = ((e + 1, "s1"), (e + 3, "m6"), (e + 5, "s2"), (e + 7, "s3"), (e + 9, "s4"), (e + 11, "s5"), (e + 15, "s6"), (e + 17, "s7"), (e + 19, "s8"), (e + 21, "s7"), (e + 23, "s6"), (e + 25, "s7"), (e + 27, "s8"))
    n = which(d, (0, "q8"), (4, "q7"), (10, "q6"), (13, "s2"), (15, "m5c"), *L); r = live(SH.frame(n), n, d, ((0, 5), (15, 14), (e + 7, 8), (e + 11, -7), (e + 17, 11), (e + 23, -9)), ((15, 6), (e + 5, 5), (e + 7, -7), (e + 17, 6), (e + 21, -6), (e + 25, 5)), (e + 2,))
    v = SH.frame("n1") if d < 21 else vlive("s1", d, (25,)) if d < e + 7 else SH.frame("n2") if e + 15 <= d < 54 else SH.frame(n)               # at the word "aim" his chin comes off his fist
    im = TABLE(pair(v, r))
    if 15 <= d <= e: im = rubylips(im, "aim", d, at=(821, 1111))
    return M.bubble(im, "aim %d" % d, TXT["aim"], (821, 1015, 150), (821, 1111), [(400, 1000, 130)], below=True, chin=(410, 575), pin=(384, 594, 466, 672)) if on("aim", d) and d <= e + 1 else im
def s_sip(d):
    """she drinks to that; he feels for the remote, lifts it and points (m8, o1, o2, his arm turned about the elbow)"""
    n = which(d, (0, "s8"), (3, "p2"), (5, "o1"), (15, "p2"), (17, "s3"), (20, "o2")); r = live(SH.frame(n), n, d, ((3, 8), (5, -9), (15, 10), (20, -6)), ((3, 6), (15, -7), (17, 6), (20, -4))); v = TABLE(SH.frame("s8")) if d < 5 else SH.frame("o1") if d < 14 else GL.vlift(keys(d, (14, 40), (15, 34), (18, 12), (19, 3), (20, -3), (21, 0)))
    m = (np.arange(W, dtype=np.float32)[None] < SEAM).repeat(H, 0); m[1476:1500, :588] = True; m[1500:, :690] = True; m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .8)[..., None]; return (v * m + r * (1 - m)).astype(np.uint8)
@once
def mouth5():
    """her painted mouth of o5, cut free: (the face without it, the mouth, its alpha)"""
    im = SH.frame("o5"); x0, y0, x1, y1 = 668, 1088, 792, 1172; r = im[y0:y1, x0:x1]; sk = np.median(im[1172:1180, 710:750].reshape(-1, 3), 0); m = np.uint8(np.abs(r.astype(int) - sk).max(2) > 46); k, L, S, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_CLOSE, EL(7))); m = np.uint8(L == 1 + S[1:, 4].argmax()); c = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]; cv2.drawContours(m, c, -1, 1, -1); bare = im.copy(); bare[y0:y1, x0:x1] = cv2.inpaint(r, cv2.dilate(m, EL(9)), 5, cv2.INPAINT_TELEA); return bare, r.copy(), cv2.GaussianBlur(np.float32(m), (0, 0), .8)
OPEN = {"A": (1., 1.04), "Æ": (1., 1.), "E": (1., .82), "C": (.98, .60), "O": (.72, .95), "U": (.66, .70), "F": (.95, .42), "M": (.95, .34)}
def again_lips(im, d):
    """her own painted mouth, as open as the sound; shut it is the closed one of o8"""
    c, e = M.code("again", d)
    if on("again", d, 0, 0) and c and c not in ("M", "F") and e > .12:
        bare, p, a = mouth5(); sx, sy = OPEN.get(c, (1., .8)); sy *= .72 + .36 * min(1, e); A = np.float32([[sx, 0, 668 + 62 * (1 - sx)], [0, sy, 1088 + 20 * (1 - sy)]]); return mix(bare, cv2.warpAffine(p, A, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(a, A, (W, H)))
    bare, _, _ = mouth5(); p, a = shut8(); A = np.float32([[1, 0, 671], [0, 1, 1092]]); return mix(bare, cv2.warpAffine(p, A, (W, H), borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(a, A, (W, H)))
@once
def shut8():
    """the closed mouth of o8, cut free"""
    im = SH.frame("o8"); r = im[1080:1152, 700:850]; sk = np.median(im[1150:1160, 740:780].reshape(-1, 3), 0); m = np.uint8(np.abs(r.astype(int) - sk).max(2) > 46); k, L, S, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_CLOSE, EL(5))); m = np.uint8(L == 1 + S[1:, 4].argmax()); return r.copy(), cv2.GaussianBlur(np.float32(m), (0, 0), .8)
def s_again(d):
    """"Again."; he raises the remote and presses; she holds her breath, and the wine flies again (o3, o5-o7)"""
    n = which(d, (0, "o3"), (2, "w1"), (4, "w2"), (6, "w3"), (8, "o5"), (22, "w4"), (24, "w5"), (26, "w6"), (28, "w7"), (31, "w6"), (33, "w8")); im = vlive(n, d, (12,)); im = pair(SH.frame("w4"), im) if 14 <= d < 22 else im          # he is ready before she is
    if 8 <= d < 22:
        o = again_lips(SH.frame(n), d); im = im.copy(); im[1060:1190, 640:830] = o[1060:1190, 640:830]
    im = live(im, n, d, ((2, -9), (6, 6), (8, 7), (22, 8), (28, -13), (33, 12)), ((2, 5), (6, -5), (28, 6), (33, -7)), (23,))
    return M.bubble(im, "again %d" % d, TXT["again"], (732, 1035, 150), (732, 1127), [(376, 1000, 130)], below=True, chin=(366, 588), pin=(330, 606, 456, 658)) if on("again", d) and 8 <= d < 22 else im
V4_ = sys.modules["e03_film_v4"]; B.F8.DRAW["14"] = F7.s_14; B.F8.DRAW["8"] = lambda d: V4_.cam(V4_.hit(d + 1), 1040, 530, 940)                       # the splash, the camera standing
DRAWN = {"hit": s_hit, "sofa": s_sofa, "back": s_back, "shh": s_shh, "attacked": s_attacked, "did": s_did, "spill": lambda d: truth("8", d), "oops": s_oops, "calm": s_calm, "rub": s_rub, "stain": s_stain, "saved": s_saved, "sign": s_sign, "mute": s_mute, "love": s_love, "camera": s_camera, "her": s_her, "aim": s_aim, "sip": s_sip, "forgive": s_forgive, "again": s_again}
# ---------------------------------------------------------------- the phone's own buttons (Tomas, 29 Dec, 08:29: the top stood empty, the hands lay under the app)
UP, LIP = 260, 1636                                                                      # the sofa picture goes up; under LIP there are only the table's planks
@once
def front():
    """the table's planks, longer: from where they start to the foot of the picture"""
    a = SH.frame("l1"); p = a[LIP:1880].copy(); p[:, :16] = p[:, 16:17]; n = H - (LIP - UP); q = np.empty((n, W, 3), np.uint8); q[:24] = p[:24]; q[24:n - 40] = cv2.resize(p[24:200], (W, n - 64), interpolation=cv2.INTER_LINEAR); q[n - 40:] = a[H - 40:]; q[n - 40:, :16] = q[n - 40:, 16:17]; return q
def lift(im): o = np.empty_like(im); o[:LIP - UP] = im[UP:LIP]; o[LIP - UP:] = front(); return o
SOFA_SHOTS = ("sofa", "shh", "did", "love", "camera", "her", "aim", "sip", "again")
for k_ in SOFA_SHOTS: DRAWN[k_] = (lambda g: lambda d: lift(g(d)))(DRAWN[k_])
if __name__ == "__main__":
    o = ARG[0]; os.makedirs(o, exist_ok=True); print("%d drawings, %.2f s" % (TOTAL, TOTAL / 15)); pick = ARG[1:]
    if pick != ["list"]:
        for n, t, k in CUTS:
            if pick and n not in pick: continue
            for d in range(k): cv2.imwrite(o + "/%03d.png" % (t + d), DRAWN[n](d), [cv2.IMWRITE_PNG_COMPRESSION, 1])
            print(n, flush=True)
        print("bubble faults:", [(t, f) for t, b, f in M.GATE if f])
    open(o + "/list.txt", "w").write("".join("file '%03d.png'\nduration 0.0666666667\n" % i for i in range(TOTAL)))
