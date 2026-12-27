"""E07 shot 1 on Tomas's second Gemini clip (27 Dec, 720x1280, 24 fps): his Don, paper and bang; our TV with the count; the star of the fuse goes after the bang.
Ruby on the TV and Don say their lines (e07_voices.py): one mouth per drawing, 12 a second, 2 frames ahead of the sound (docs/rules-lipsync.md).
  python3 e07_shot1_clip.py <clip.mp4> <out.mp4> [stills dir]"""
import sys; CLIP, DST = sys.argv[1:3]; ST = sys.argv[3] if len(sys.argv) > 3 else None; sys.argv = ["x", "/tmp/e07"]
import e07_props_v2 as P, cv2, numpy as np, subprocess, soundfile as sf, os, json, cairo, kit, speech, iwry_mouths as IM
from scipy import signal
sys.path.insert(0, os.path.join(P.E05, "../02-risen")); import e02_lips as LP
HIT = 17; PLAN = [*range(7, 67), *range(67, 106, 3), *range(111, 123), *range(136, 148), *range(169, 217)]          # clip frames kept: the held ones go
W, H = 1080, 1920; TVB = np.s_[150:760, 40:1080]; tvs = {}


SAY = {"1_ruby": 1.60, "2_don": 4.62}; V = {n: sf.read(os.path.join(P.HERE, "voices", n + ".wav")) for n in SAY}; PH = json.load(open(os.path.join(P.HERE, "voices/phones.json"))); TF = 12
CELL = {"": 18, "M": 12, "C": 21, "E": 17, "A": 24, "O": 29, "U": 20, "F": 13}          # Ruby's own painted mouths (ruby_talk pictures) by sound
TIP = (180, 524); X0 = 192                                                               # Don's bubble, row `overhead`: the tail on his bare scalp, right of his hair


def lips(n):
    """{drawing: mouth code}; m, b, p, f, v keep a drawing of their own"""
    Q, carry = [], None; end = len(V[n][0]) / V[n][1]
    for p, a, b in PH[n]:
        if p in ".,!?:;": carry = None; continue
        if p in "\u02c8\u02cc ": carry = a if carry is None else carry; continue
        Q.append((LP.MAP.get(p, "C"), SAY[n] + (a if carry is None else carry) - 1 / 15, SAY[n] + min(b, end) - 1 / 15)); carry = None
    out = {}
    for d in range(int(Q[0][1] * TF), int(Q[-1][2] * TF) + 1):
        w = {}
        for c, x, y in Q: o = min((d + 1) / TF, y) - max(d / TF, x); w[c] = w.get(c, 0) + max(0, o) * (1.4 if c in "AEOU" else 1)
        if max(w.values()) > .02: out[d] = max(w, key=w.get)
    for c, x, y in Q:
        if c in "MF": out[int((x + y) / 2 * TF)] = c
    return out


LIP = {n: lips(n) for n in SAY}


def don_says(o, code):
    """the Day One mouth over the clip's own smile, found in this picture"""
    x0, y0 = 280, 1245; q = o[y0:1345, x0:460]; m = (q.max(2) < 110).astype(np.uint8); n, L, st, ce = cv2.connectedComponentsWithStats(m, 8)
    b = max((i for i in range(1, n) if 50 < st[i][2] < 130 and st[i][3] < 50), key=lambda i: st[i][4], default=None)
    if b is None: return o
    x, y = x0 + ce[b][0], y0 + ce[b][1]; sk = np.median(o[int(y) + 28:int(y) + 36, int(x) - 20:int(x) + 20].reshape(-1, 3), 0)[::-1] / 255
    a = np.dstack([o, np.full((H, W), 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, W, H); c = cairo.Context(f); c.translate(x, y); c.scale(3.3, 3.3); IM.mouth(kit.Ctx(c, 0), 0, 0, code, tuple(sk), erase=(17, 9.5)); f.flush(); return a[..., :3].copy()


def bubble(o, line):
    k = kit.Ctx(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 8, 8)), 0); bw = speech._metrics(k, line, False)[3]; return P.S.bubble(o, line, TIP, "above", X0 - TIP[0] + bw / 2)


LINE = "A thousand people mentioned UptimeZ!"
def caption(im, s):
    """Ruby TV's own caption (ruby-tv/02-suzan ... boards_v4 `cap`: cream card, red bar, Inter bold), one row at the foot of the TV's picture; no name: she is the host"""
    im = im.copy(); im[574:, 690:] = im[573, 690:]          # the studio's table edge, else a white sliver under the card
    a = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy(); f = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, im.shape[1], im.shape[0]); c = cairo.Context(f); c.select_font_face("Inter", 0, 1); z = 47; c.set_font_size(z); w = c.text_extents(s).x_advance + 74; h = 88; x, y = 540 - w / 2, 500
    c.rectangle(x, y, w, h); c.set_source_rgb(.99, .96, .89); c.fill_preserve(); c.set_source_rgb(.13, .09, .09); c.set_line_width(4); c.stroke(); c.rectangle(x, y, 16, h); c.set_source_rgb(.78, .06, .15); c.fill(); c.move_to(x + 44, y + 60); c.set_source_rgb(.13, .09, .09); c.show_text(s); f.flush(); assert x > 14, "the caption is wider than the TV"; return a[..., :3].copy()


def back(txt, i):
    if (txt, i) not in tvs:
        keep = P.S.shown(caption(P.TVL.dress(P.studio(i), "LIVE"), LINE) if txt == LINE else P.TVL.dress(P.studio(i), "LIVE", txt))
        try: tvs[txt, i] = P.SP.render(P.CAM, P.TV, [lambda k: P.cannon(k, 0, False, False)])
        finally: P.SP.ruby_16x9 = keep
    return tvs[txt, i]


def main():
    cap = cv2.VideoCapture(CLIP); F = {}
    n = 0
    while True:
        ok, f = cap.read(); n += 1
        if not ok: break
        if n in PLAN or n == 1: F[n] = cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4)
    first = cv2.GaussianBlur(F[1], (5, 5), 0); q = np.array([[890, 1300], [1080, 1300], [1080, 1505], [818, 1505], [818, 1428], [843, 1414]], np.int32)
    fm = np.zeros((H, W), np.uint8); cv2.fillPoly(fm, [q], 255); fm = cv2.GaussianBlur(fm, (5, 5), 0).astype(np.float32)[..., None] / 255
    e = subprocess.Popen("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -i /tmp/e07/clip2_cut.wav -c:v libx264 -crf 15 -pix_fmt yuv420p -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart".split() + [DST], stdin=subprocess.PIPE)
    for t, n in enumerate(PLAN):
        d = t // 2; i = CELL[LIP["1_ruby"][d]] if d in LIP["1_ruby"] else (17, 18, 19, 18)[d // 4 % 4]; said = SAY["1_ruby"] - .08 <= t / 24 < SAY["1_ruby"] + len(V["1_ruby"][0]) / V["1_ruby"][1] + .22 and not P.S.MUTE[0]; b = back("999 PEOPLE" if n < HIT else LINE if said else "1,000 PEOPLE!", i)          # people, not mentions: later the answer to "who are they?" is one name
        f = F[n]; o = f.copy()
        dn = d; d = (cv2.absdiff(cv2.GaussianBlur(f, (5, 5), 0), first).max(2) > 34).astype(np.uint8); a = cv2.GaussianBlur(cv2.dilate(d, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0)[TVB][..., None]
        o[TVB] = (f[TVB] * a + b[TVB] * (1 - a)).astype(np.uint8)
        if n >= HIT + 1: y = np.s_[1280:1510, 820:1080]; o[y] = (b[y] * fm[y] + o[y] * (1 - fm[y])).astype(np.uint8)
        if dn in LIP["2_don"]: o = don_says(o, LIP["2_don"][dn])
        if SAY["2_don"] - .06 <= t / 24 < SAY["2_don"] + len(V["2_don"][0]) / V["2_don"][1] + .35: o = bubble(o, "You're welcome.")
        if t == 0: cv2.imwrite("/tmp/e07/first.png", o)          # the end flies into this very picture
        e.stdin.write(cv2.cvtColor(o, cv2.COLOR_BGR2RGB).tobytes())
        if ST: os.makedirs(ST, exist_ok=True); cv2.imwrite(ST + "/%03d.png" % t, cv2.resize(o, (360, 640), interpolation=cv2.INTER_AREA)); (t in (4, 40, 46, 112, 116, 120, 124)) and cv2.imwrite(ST + "/full_%03d.png" % t, o)
    e.stdin.close(); e.wait()


def sound():
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", CLIP, "-ar", "48000", "/tmp/e07/clip2.wav"]); a, sr = sf.read("/tmp/e07/clip2.wav", always_2d=True); k = sr // 24; out = np.zeros((len(PLAN) * k, a.shape[1])); s = 0
    while s < len(PLAN):                                                     # runs of whole frames keep their sound; sped-up ones ring on from the run before
        e = s
        while e + 1 < len(PLAN) and PLAN[e + 1] == PLAN[e] + 1: e += 1
        if e > s: m = (e - s + 1 + (12 if s == 0 else 0)) * k; x = a[(PLAN[s] - 1) * k:(PLAN[s] - 1) * k + m].copy(); r = 480; x[:r] *= np.linspace(0, 1, r)[:, None]; x[-r * 4:] *= np.linspace(1, 0, r * 4)[:, None]; x = x[:len(out) - s * k]; out[s * k:s * k + len(x)] += x
        s = e + 1
    out *= 10 ** (-1.5 / 20)
    for n, g in (("1_ruby", 1.5), ("2_don", 1.5)):
        v, r = V[n]; v = signal.resample_poly(v, sr, r)
        if n == "1_ruby": v = signal.sosfilt(signal.butter(2, (260, 5200), "band", fs=sr, output="sos"), v) * 1.15          # out of the TV
        j = int(SAY[n] * sr); v = v[:len(out) - j]; out[j:j + len(v)] = out[j:j + len(v)] * .35 + np.tanh(v[:, None] * g * 1.3) * .62
    out *= min(1, .89 / np.abs(out).max()); sf.write("/tmp/e07/clip2_cut.wav", out, sr)


if __name__ == "__main__": sound(); main()
