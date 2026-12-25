"""Be My Guest, animation round (24 Dec, his /grill-me picks A, A, A): the bill grows a word at a time, Don takes a pose per word, his bubble goes empty when Vale presses. Stills and a 2 s test, no film.
    RW=/tmp/rw E02_CUT=... python3 wom_guest_board_v3.py [sheets | test]"""
import sys; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
import math, os, subprocess, cv2, numpy as np, wom_guest_cut_v2 as G
from PIL import Image, ImageDraw, ImageFont
S, B1, B3, C0, V, E, INK, paint, txt, W, HH = G.S, G.B1, G.B3, G.C0, G.V, G.E, G.INK, G.paint, G.txt, G.W, G.HH; SK = B1.P.surf
# ---- 1. the till receipt: the approved bill is its head, one cell a word, and the paper unrolls
CW, CH, TY, RED = 146, 112, 1738, (.80, .12, .14)
def receipt(c, words, x0=12, u=1., total=None, head=True, CW=CW):
    """words: what he said. u: how far the last cell has unrolled. The free end is a roll of paper that gets smaller."""
    hw = 304 if head else 0; cells = [(w, "$100") for w in words] + ([("TOTAL", total)] if total else []); L = hw + CW * (len(cells) - 1 + u) if cells else hw; c.save(); c.translate(x0, TY); c.rotate(-.012); t, b = -CH / 2., CH / 2.; R = 30 - 1.8 * len(cells)
    c.rectangle(6, t + 12, L + R, CH); c.set_source_rgba(0, 0, 0, .38); c.fill(); c.rectangle(0, t, L, CH); c.set_source_rgb(.98, .96, .90); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.save(); c.rectangle(0, t + 3, L, CH - 6); c.clip()
    if head: txt(c, "DON TALKED", hw / 2, -6, 46, INK); txt(c, "$100 PER WORD", hw / 2, 40, 38, RED)
    for i, (w, p) in enumerate(cells):
        x = hw + CW * i; c.set_source_rgb(*INK); c.set_line_width(4); c.set_dash([9, 8]); c.move_to(x, t + 6); c.line_to(x, b - 6); c.stroke(); c.set_dash([]); hot = w == "TOTAL"; c.select_font_face("Lilita One"); c.set_font_size(46); k = min(46, 46 * (CW - 22) / c.text_extents(w).width); txt(c, w, x + CW / 2, -6, k, RED if hot else INK); txt(c, p, x + CW / 2, 42, 38 if hot else 42, RED)
    c.restore(); c.rectangle(L - 4, t - 5, R, CH + 10); c.set_source_rgb(.90, .87, .79); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.rectangle(L + 5, t - 2, 7, CH + 4); c.set_source_rgb(1, .99, .95); c.fill(); c.restore()


FAR, NEAR = (-60, 186, 1200), S.NEAR
_bill = B3.bill
def father(words, u=1., near=False, eyes=0, key=("A", 13200, 0), text=None, code=None, total=None, brow=0):
    """his room; eyes: -1 on the paper's left end .. 1 on its right end, 0 at us. The phone lies on the paper."""
    keep = S.FA; S.FA = look(eyes) if eyes else G._fa; B3.bill = lambda c, *a: receipt(c, words, 12 if not near else 98, u, total, not near, 176 if near else CW)
    try: return E.room("x%s%s" % (text, near), text, code, G.tv(*key), NEAR if near else FAR, near, brow=brow, tv=not near)
    finally: S.FA = keep; B3.bill = _bill


def look(e):
    """his own eyes: the lids as painted, only the pupil goes down and across."""
    def fn(c):
        for x in (481, 597):
            c.save(); c.rectangle(x - 60, 1131, 120, 60); c.clip(); z = G._fa[1120:1190, x - 45:x + 45]; c.save(); c.translate(x, 1131); c.scale(30, 25); c.arc(0, 0, 1, 0, math.pi); c.close_path(); c.restore(); c.set_source_rgb(1, .99, .99); c.fill_preserve(); c.clip(); c.arc(x + 13 * e, 1146, 12.5, 0, 7); c.set_source_rgb(.13, .09, .11); c.fill(); c.restore()
    return paint(G._fa, fn)


# ---- 2. two more bodies for a happy Don: his own open hands from "worry" and "shock" under his own smiling head
def happy(body):
    b, h, t = G._w("don_" + body); a, _, _ = G._w("don_calm"); dy = {"worry": -10, "shock": -9}[body]; hd = cv2.warpAffine(a, np.float32([[1, 0, 0], [0, 1, dy]]), (1024, 1024)); y, x = np.mgrid[0:1024, 0:1024]; cy = 389 + dy; m = ((((x - 558) / 232.) ** 2 + ((y - cy) / 212.) ** 2) < 1) | ((y < cy - 120) & (x > 340) & (x < 780)); o = b.copy(); m2 = m & (y < 574); o[m2] = hd[m2]; return o, h, t


_w0 = G._w; HB = {"don_low": happy("shock"), "don_high": happy("worry")}; G._w = lambda n: HB[n] if n in HB else _w0(n)
for n, dy in (("low", -9), ("high", -10)): (m, e, c) = G.DM["calm"]; G.DM[n] = ((m[0], m[1] + dy, m[2], m[3]), tuple((x, y + dy, r) for x, y, r in e), (c[0], c[1] + dy))
PX = {"high": 34}
def studio(pose, price, c="", lean=0, sq=0, vp="vale", ray=False, z=1., **k):
    G.vale(vp, **k); G.don(pose, c, lean=lean, sq=sq); return G.meter(G.STU(dx=PX.get(pose, 0), press="press" in vp), price, ray=ray, z=z)


POSE = ("point", "low", "high"); wd = G.wd("finds")
def finds(f, step=1):
    """one word, one pose: 4 frames back, 1 frame across, past it, and it settles."""
    f = f if step == 1 else f - (f - G.T["finds"][0]) % step; i = max(0, sum(f >= x for x in wd) - 1); q = sum(f >= x for x in wd); g = f - wd[i]; nx = wd[i + 1] - f if i < 2 else 99; pose = POSE[i]
    ant = G.e3((5 - nx) / 4.) if nx <= 4 else 0; r = math.exp(-g / 4.2) * math.cos(g * .78) if g >= 0 else 0; d = {"point": -1, "low": -1, "high": -1}[pose]
    return dict(pose=pose, lean=(-30 * r if pose != "high" else -9 * r) + 20 * ant, sq=-.045 * r + .035 * ant, price=100 * q, c=G.shape("finds", f) if G.on("finds", f, 2) else "", ray=q == 3 and f < wd[2] + 12, z=1 + .09 * G.hit(f, wd, 4.))


def shot(f, step=1):
    a = finds(f, step); im = studio(a["pose"], a["price"], a["c"], a["lean"], a["sq"], ray=a["ray"], z=a["z"] if a["z"] > 1.005 else 1.); return S.psay("cf", im, "UptimeZ finds everyone!", "point", S.TWO) if G.on("finds", f) else G.crop(im, *S.TWO)


# ---- 3. the bubble that goes empty
def ending(state, pose, c, cam=None, press=True):
    G.vale("vale_press" if press else "vale", smk=2 if state != "words" else 0); G.don(pose, c); im = S.scene([("@v", B1.XV, B1.KV), ("don_@d", B1.XD + PX.get(pose, 0), B1.KD)], press=True); im = G.fee(im, "PAID" if state != "words" else "$27,000", state == "words", 1.); im = G.offair(im) if state != "words" else im
    if state == "none": return G.crop(im, *(cam or S.TWO))
    o = S.psay("cf", im, "UptimeZ finds everyone!", "point", S.TWO); x0, y0, x1, y1 = [2 * v for v in C0.BUB["dpp7cf"][1]]
    if state == "empty": o = paint(o, lambda q: (q.rectangle(x0 + 8, y0 + 8, x1 - x0 - 16, y1 - y0 - 16), q.set_source_rgb(1, 1, 1), q.fill()))
    if state == "pop":
        o = G.crop(im, *S.TWO); cx, cy, a, b = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2

        def fn(q):
            for i in range(12):
                t = i * math.pi / 6 + .2; x, y = cx + a * 1.0 * math.cos(t), cy + b * 1.0 * math.sin(t); q.save(); q.translate(x, y); q.rotate(t); q.rectangle(-10, -9, 44 if i % 2 else 28, 18); q.set_source_rgb(1, 1, 1); q.fill_preserve(); q.set_source_rgb(*INK); q.set_line_width(5); q.stroke(); q.restore()
        o = paint(o, fn)
    return o


def blank(o, u=1.):
    """the words slide down out of the bubble."""
    x0, y0, x1, y1 = [int(2 * v) for v in C0.BUB["dpp7cf"][1]]; a = (y0 + 8, y1 - 8, x0 + 8, x1 - 8); z = o[a[0]:a[1], a[2]:a[3]].copy(); r = np.full_like(z, 255); k = int(u * z.shape[0])
    if k < z.shape[0]: r[k:] = z[:z.shape[0] - k]
    o = o.copy(); o[a[0]:a[1], a[2]:a[3]] = r; return o


def burst(o, u):
    x0, y0, x1, y1 = [2 * v for v in C0.BUB["dpp7cf"][1]]; cx, cy, a, b = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2

    def fn(q):
        for i in range(12):
            t = i * math.pi / 6 + .2; k = 1 + .55 * u; q.save(); q.translate(cx + a * k * math.cos(t), cy + b * k * math.sin(t)); q.rotate(t); q.rectangle(-10, -9 * (1 - u), (44 if i % 2 else 28) * (1 - .5 * u), 18 * (1 - u)); q.set_source_rgb(1, 1, 1); q.fill_preserve(); q.set_source_rgb(*INK); q.set_line_width(5 * (1 - .6 * u)); q.stroke(); q.restore()
    return paint(o, fn) if u < 1 else o


ff = lambda q, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), q)
def sheet(P_, out, n, w=420):
    h = w * 16 // 9; R = -(-len(P_) // n); I = Image.new("RGB", (n * (w + 26) + 26, R * (h + 100) + 20), "white"); D = ImageDraw.Draw(I)
    for i, (a, b, im) in enumerate(P_): x, y = 26 + i % n * (w + 26), 20 + i // n * (h + 100); I.paste(Image.fromarray(cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]), (x, y)); D.text((x, y + h + 8), a, font=ff(21), fill=(20, 20, 20)); D.text((x, y + h + 40), b, font=ff(17, False), fill=(90, 90, 90))
    I.save(out)


if __name__ == "__main__":
    if ARGS == ["test"]:
        a, d = G.T["finds"]; p = subprocess.Popen("ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1120x1040 -r 30 -i - -i /tmp/guest2.wav -t 1".split()[:0] + ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1120x1040", "-r", "30", "-i", "-", "-stream_loop", "2", "-i", "/tmp/finds.wav", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", "/tmp/Dono_judesio_bandymas.mp4"], stdin=subprocess.PIPE)
        L = [np.hstack([cv2.copyMakeBorder(cv2.resize(shot(f, s), (540, 960), interpolation=cv2.INTER_AREA), 70, 10, 10, 10, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for s in (1, 2)]) for f in range(a, a + d)]
        for i in L: cv2.putText(i, "A", (24, 52), 0, 1.5, (20, 20, 20), 4, cv2.LINE_AA); cv2.putText(i, "B", (584, 52), 0, 1.5, (20, 20, 20), 4, cv2.LINE_AA)
        for _ in range(3):
            for i in L: p.stdin.write(i.tobytes())
        p.stdin.close(); p.wait(); sys.exit()
    bg = lambda fn: paint(np.full((HH, W, 3), 214, np.uint8), fn); sil = lambda im: np.repeat(np.where((np.abs(im.astype(int) - 214).max(2) > 3)[..., None], 20, 255).astype(np.uint8), 3, 2); WD = ["MY", "DAD", "AND", "ANOTHER", "THING"]
    def three(c):
        for i, n in enumerate((0, 2, 5)): c.save(); c.translate(24, -1738 + 420 + 420 * i); c.scale(1, 1); receipt(c, WD[:n], 0); c.restore()
    P = bg(three); sheet([("1. Trys ilgiai", "Prieš, po „My dad!“, po „And another thing!“", P), ("2. Siluetas", "Popierius ir susuktas galas", sil(P)), ("3. „What am I paying for?“", "MY, DAD jau ant stalo", father(WD[:2], eyes=-.6, text="What am I paying for?", code="O")), ("4. „And another thing!“", "Žodis – langelis. Akys seka galą.", S.tvline(father(WD, .55, eyes=.9, key=("A", 13500, 1), brow=11), "And another thing!")), ("5. Popierius per visą stalą", "Antakis pakyla, akys gale", father(WD, eyes=1, key=("", 13500, 0), brow=22)), ("6. „How much for silence?“", "Suma ir telefonas greta", father(["ANOTHER", "THING"], near=True, text="How much for silence?", code="C", total="$13,500"))], "/tmp/Be_My_Guest_cekis.png", 6)
    sheet([("1. Prieš mygtuką", "Donas pradeda iš naujo.", ending("words", "point", "A", press=False)), ("2. Paspaudė", "Žodžiai dingo, burbulas liko.", ending("empty", "low", "O")), ("3. Kalba toliau", "Didžiausias gestas, tuščias burbulas.", ending("empty", "high", "A")), ("4. Sprogsta", "Prieš pat kilpą.", ending("pop", "point", "")), ("5. Paskutinis kadras", "Pirštas = pirmas kadras.", ending("none", "point", "", G.ENDC))], "/tmp/Be_My_Guest_tyla.png", 5)
    F = [wd[0] - 2, wd[0] + 1, wd[0] + 8, wd[1] - 1, wd[1], wd[1] + 2, wd[1] + 9, wd[2] - 1, wd[2], wd[2] + 2, wd[2] + 12]; sheet([("%d. %.2f s" % (i + 1, f / 30.), {3: "atsitraukia", 4: "šauna", 5: "peršoka", 6: "sustoja: „finds“", 7: "atsitraukia", 8: "šauna", 9: "peršoka", 10: "sustoja: „everyone!“", 2: "sustoja: „UptimeZ“"}.get(i, ""), shot(f)) for i, f in enumerate(F)], "/tmp/Be_My_Guest_gestai.png", 6, 330)
