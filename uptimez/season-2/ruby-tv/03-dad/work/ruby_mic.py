# LOCKED COPY for the finished film Lost Count only: its opening is timed on this code; the film never shows the folded arm. In the shared shelf that arm is deleted (Tomas, 27 Dec). Never import this anywhere else.
"""Ruby's microphone arm as a rig: one drawing of her, the arm in three pieces of paper (sleeve, forearm with the watch, hand with the microphone). The lengths never change; the elbow always hangs below.
    R = Rig(); R.frame(t, canvas_bgr, target=(x, y), at=(x, y), k=.68, talk=1.2, hold=3.0) -> canvas with her on it, at any fps
target         the GUEST'S MOUTH on the canvas; the microphone stops below and before it (clear=...), never over the face
at, k          her bottom-left corner on the canvas (None = she finds her own distance) and her scale (1 = 1920x1080)
talk, hold     seconds of MIC_IDLE before the arm goes, and of MIC_HOLD (the guest's answer)
mic_angle      degrees at the guest, 0 = lying to the right, -90 = upright; None = turned to the target by itself
elbow_bend     the least bend left in the stretched arm, degrees; if the guest is farther she leans, then R.short says how many px are missing
gaze           'guest', 'camera' or 'auto' (camera while she talks, guest while she listens)
lips(t)        a pose of lips.py for her mouth (or None = closed smile)
Times: EXTEND 11 frames, RETRACT 9 frames at 24 fps."""
import cv2, numpy as np, math, os, sys
D = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../runway/reusable/ruby-mic') + '/'; EXT, RET = 11 / 24, 9 / 24
C = lambda x, y: np.array([(x + 280) * 1.5, y * 1.5])                                  # read off the take at 1280x720, 280 px cropped
SH, EL, WR, MIC, MOUTH = C(399, 406), C(536, 457), C(694, 458), C(850, 372), C(301, 291); L1, L2 = np.linalg.norm(EL - SH), np.linalg.norm(WR - EL); INK, SKIN, CLOTH = (24, 32, 48), (143, 184, 236), (205, 228, 242)
ang = lambda v: math.atan2(v[1], v[0]); sm = lambda x: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, x))); lerp = lambda a, b, f: a + (b - a) * f
def soft(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x) * .35 + (1 - (1 - x) ** 3) * .65                  # leaves at once, arrives slowly
def poly(P): m = np.zeros((1080, 1920), np.uint8); cv2.fillPoly(m, [np.int32([C(*p) for p in P])], 255, cv2.LINE_AA); return m
def piece(im, P): o = im.copy(); o[..., 3] = np.minimum(o[..., 3], poly(P)); return o
def disc(im, c, r, col, lw): cv2.circle(im, tuple(int(v) for v in c), int(r), (*INK, 255), -1, cv2.LINE_AA); cv2.circle(im, tuple(int(v) for v in c), int(r - lw), (*col, 255), -1, cv2.LINE_AA)
def over(a, b): q = b[..., 3:].astype(np.float32) / 255; return (a * (1 - q) + b[..., :3] * q).clip(0, 255).astype(np.uint8)
def turn(piv, to, a, k=1., flip=False):
    """2x3: the piece's pivot goes to `to`, turned by a, scaled by k; flip mirrors it across its own length."""
    c, s = math.cos(a) * k, math.sin(a) * k; f = -1 if flip else 1; M = np.array([[c, -s * f], [s, c * f]]); return np.float32(np.hstack([M, (np.array(to) - M @ piv)[:, None]]))
class Rig:
    def __init__(s):
        a = cv2.imread(D + 'ruby_mic_listen.png', cv2.IMREAD_UNCHANGED); s.short = 0
        ARM = [(413, 366), (391, 432), (393, 440), (404, 520), (990, 520), (990, 330), (460, 330)]; body = a.copy(); body[..., 3] = np.minimum(body[..., 3], 255 - poly(ARM)); s.body = body
        s.sleeve = piece(a, [(409, 373), (389, 436), (400, 442), (529, 487), (551, 428), (430, 370)])
        f = piece(a, [(559, 420), (543, 490), (560, 500), (712, 500), (712, 425), (640, 425)]); f[..., 3] = np.minimum(f[..., 3], 255 - poly([(709, 420), (709, 500), (730, 500), (730, 420)])); fore = np.zeros_like(a); disc(fore, EL + (3, 5), 35, SKIN, 7); q = f[..., 3:] / 255.; s.fore = (fore * (1 - q) + f * q).astype(np.uint8)
        s.hand = piece(a, [(704, 440), (704, 478), (712, 520), (760, 525), (990, 520), (990, 330), (760, 330), (724, 425)])
        s.a0 = [ang(EL - SH), ang(WR - EL), ang(MIC - WR)]; s.reach = np.linalg.norm(MIC - WR)
        q = a[int(MOUTH[1]) - 50:int(MOUTH[1]) + 62, int(MOUTH[0]) - 100:int(MOUTH[0]) + 100, :3].astype(int); m = (np.abs(q - np.median(q[:8].reshape(-1, 3), 0)).max(2) > 26).astype(np.uint8); m[:16] = 0; n, l, z, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))); s.mm = cv2.GaussianBlur(cv2.dilate((l == 1 + z[1:, 4].argmax()).astype(np.float32), np.ones((9, 9))), (5, 5), 0)[..., None]; s.sk = np.median(q[:8].reshape(-1, 3), 0)
    def solve(s, w, side=1):
        """the two joint angles for a wrist. side 1: the elbow hangs below a stretched arm; -1: it stays outside when the hand is at her own mouth."""
        v = np.array(w, float) - SH; d = min(max(np.linalg.norm(v), abs(L1 - L2) + 4), L1 + L2 - .5); a1 = ang(v) + side * math.acos((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d)); e = SH + L1 * np.array([math.cos(a1), math.sin(a1)]); return a1, ang(SH + v / np.linalg.norm(v) * d - e)
    def draw(s, a1, a2, mic, gaze=1., lips=None, blink=0., lean=0.):
        """her at 1920x1080 on clear ground. mic: the microphone's own angle, radians."""
        body = s.body
        if lips is not None or gaze < .98 or blink: body = body.copy()
        if lips is not None:
            y, x = int(MOUTH[1]), int(MOUTH[0]); z = body[y - 50:y + 62, x - 100:x + 100, :3]; z[:] = z * (1 - s.mm) + s.sk * s.mm; import cairo; sys.path.insert(0, D + '../../../ruby-tv/01-otto/film'); from lips import draw_ruby
            b = np.zeros((200, 260, 4), np.uint8); sf = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, 260, 200); c = cairo.Context(sf); c.translate(130, 60); c.scale(.715, .715); draw_ruby(c, lips); sf.flush(); z = body[y - 72:y + 128, x - 130:x + 130, :3]; q = b[..., 3:] / 255.; z[:] = (z * (1 - q) + b[..., :3]).clip(0, 255)
        if gaze < .98:                                                                 # the irises slide back to the middle
            for ex, ey in (C(262, 216), C(350, 215)): x, y = int(ex), int(ey); z = body[y - 40:y + 40, x - 70:x + 70].copy(); X, Y = np.meshgrid(np.arange(140, dtype=np.float32), np.arange(80, dtype=np.float32)); body[y - 40:y + 40, x - 70:x + 70] = cv2.remap(z, X + 10 * (1 - gaze) * np.exp(-((X - 68) / 25) ** 2 - ((Y - 40) / 17) ** 2).astype(np.float32), Y, cv2.INTER_LINEAR)
        if blink:
            for i, (ex, ey) in enumerate((C(257, 216), C(351, 215))): p = (int(ex), int(ey)); cv2.ellipse(body, p, (46, 27), 0, 0, 360, (*[int(v) for v in s.sk], 255), -1, cv2.LINE_AA); cv2.ellipse(body, (p[0], p[1] - 9), (45, 20), 0, 12, 168, (*INK, 255), 7, cv2.LINE_AA)
        e = SH + L1 * np.array([math.cos(a1), math.sin(a1)]); w = e + L2 * np.array([math.cos(a2), math.sin(a2)]); UP = 420; W = lambda im, M: cv2.warpAffine(im, M + np.float32([[0, 0, 0], [0, 0, UP]]), (1920, 1080 + UP), flags=cv2.INTER_LINEAR); left = math.cos(a2) < 0
        body = cv2.copyMakeBorder(body, UP, 0, 0, 0, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); o = np.zeros_like(body); disc(o, SH + (0, UP - 1), 42, CLOTH, 7); fold = math.degrees(abs((a1 - a2 + math.pi) % (2 * math.pi) - math.pi)); fo = W(s.fore, turn(EL, e, a2 - s.a0[1], flip=left)); sl = W(s.sleeve, turn(SH, SH, a1 - s.a0[0])); hd = W(s.hand, turn(WR, w, (mic + s.a0[2]) if left else (mic - s.a0[2]), flip=left))
        for q in ((body, fo, sl, hd) if fold < 80 else (body, sl, fo, hd)): a = q[..., 3:].astype(np.float32) / 255; o = np.dstack([o[..., :3] * (1 - a) + q[..., :3] * a, 255 * (1 - (1 - o[..., 3:] / 255.) * (1 - a))]).clip(0, 255).astype(np.uint8)
        s.elbow = fold; s.w = w; s.mic = w + s.reach * np.array([math.cos(mic), math.sin(mic)]); return o if abs(lean) < .01 else cv2.warpAffine(o, turn(np.array([900., 1500.]), (900, 1500), math.radians(lean)), (1920, 1500), flags=cv2.INTER_LINEAR)
    IDLE_MIC = MOUTH + (22, 98); IDLE_A = math.radians(-104)
    def wrist_for(s, mic, a): return np.array(mic) - s.reach * np.array([math.cos(a), math.sin(a)])
    def plan(s, target, at, k, mic_angle, elbow_bend, clear):
        """the hold: where the microphone stops, with what lean."""
        T = np.array([(target[0] - at[0]) / k, 1080 + (target[1] - at[1]) / k]) + np.array(clear); far = math.sqrt(L1 * L1 + L2 * L2 + 2 * L1 * L2 * math.cos(math.radians(elbow_bend)))
        for lean in np.arange(0, 6.1, .5):
            r = math.radians(-lean); p = np.array([900., 1080.]); q = p + np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]]) @ (T - p); a = math.radians(mic_angle) if mic_angle is not None else min(math.radians(-25), max(math.radians(-68), ang(q - SH) - math.radians(26))); w = s.wrist_for(q, a); d = np.linalg.norm(w - SH)
            if d <= far: s.short = 0; s.lean = lean; return w, a, lean
        s.short = int((d - far) * k); s.lean = 6; return SH + (w - SH) * far / d, a, 6.
    def place(s, target, k, floor=1920, bend=22, clear=(-74, 104), mic_angle=None):
        """where she stands so that her arm keeps `bend` degrees at this guest: at=(x, floor)."""
        best = None
        for x in range(int(target[0] - 2300 * k), int(target[0] - 1330 * k), 3):
            s.plan(target, (x, floor), k, mic_angle, bend, clear); q = s.short + 40 * s.lean
            if q == 0: return x, floor
            if best is None or q < best[0]: best = (q, x)
        return best[1], floor                                                           # out of reach even so: R.short after frame(); raise her floor or take a bigger k
    def frame(s, t, canvas, target, at=None, k=.68, talk=1.2, hold=3., mic_angle=None, elbow_bend=14, clear=(-74, 104), gaze='auto', lips=None, blinks=(), out=False):
        at = at or s.place(target, k, clear=clear, mic_angle=mic_angle); w1, m1, ln = s.plan(target, at, k, mic_angle, elbow_bend, clear); p1 = s.solve(w1); m0 = s.IDLE_A; p0 = s.solve(s.wrist_for(s.IDLE_MIC, m0), -1); p0 = (p0[0], p0[1] - 2 * math.pi * (p0[1] > 0))
        f = lambda d: soft((t - talk - d) / EXT) - soft((t - talk - EXT - hold - d) / RET); u = t - talk - EXT; v = u - hold; st = lambda q, h: math.sin(q * 15) * math.exp(-q * 8) * h if q > 0 else 0
        x = f(0); dip = math.sin(math.pi * min(1, x * 1.35) ** .75) if x < .74 else 0.; low = math.sin(math.pi * min(1, max(0, (x - .34) / .66))) ** .8;            # out first past her own face, then up to the guest from below
        a1 = lerp(p0[0], p1[0], f(0)) + (math.radians(16) - lerp(p0[0], p1[0], f(0))) * dip * .85 + math.radians(24) * low + math.radians(.5 * math.sin(t * 2.3)); a2 = lerp(p0[1], p1[1], f(.03)) + math.radians(34) * low + math.radians(st(u, 2.5) + .7 * math.sin(t * 2.3 + 1) * f(0)); m = lerp(m0, m1, f(.07)) + math.radians(42) * dip + math.radians(22) * low + math.radians(st(u - .05, 6) + 1.2 * math.sin(t * 6.9) * (1 - f(0)))      # shoulder, elbow, wrist: each a little later; the wrist settles
        g = {'guest': 1., 'camera': 0.}.get(gaze, sm((t - talk + .12) / .12) * (1 - sm((v - .1) / .12))); r = s.draw(a1, a2, m, g, lips(t) if lips else None, any(0 <= t - b < .13 for b in blinks), ln * f(0))
        M = np.float32([[k, 0, at[0]], [0, k, at[1] - 1500 * k]]); H, W = canvas.shape[:2]; q = cv2.warpAffine(r, M, (W, H), flags=cv2.INTER_AREA); return q if out else over(canvas, q)
def export(target=(1560, 520), k=.9, fps=30, **kw):
    """the four phases as clear-ground webm for a cutting program: idle and hold loop (2.73 s each)."""
    import subprocess
    R = Rig(); P = 2 * math.pi / 2.3; st = .6; talk, hold = 2 * P, 3 * P + st; at = R.place(target, k, 1080); G = np.zeros((1080, 1920, 3), np.uint8); t1 = talk + EXT + st + P; t2 = talk + EXT + hold      # hold starts and ends on the breath where extend stops and retract starts
    for n, a, b in (('idle', 0, P), ('extend', talk, talk + EXT + st), ('hold', t1, t1 + P), ('retract', t2, t2 + RET + .1)):
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1920x1080', '-r', str(fps), '-i', '-', '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-crf', '18', '-b:v', '0', D + 'ruby_mic_%s.webm' % n], stdin=subprocess.PIPE)
        for i in range(round((b - a) * fps)): p.stdin.write(R.frame(a + i / fps, G, target, at=at, k=k, talk=talk, hold=hold, out=True, gaze='camera' if n == 'idle' else 'auto', **kw).tobytes())
        p.stdin.close(); p.wait()
if __name__ == '__main__': export()
