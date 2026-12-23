"""Good Morning, Ruby: "How to Be a Politician's Wife" (Tomas, 23 Dec 15:42): four stills. Ruby and the studio = E02's own first frame; Suzan = his armchair sheet and faces.
    E02_CUT=<E02 cut> python3 wom_suzan_board_v1.py -> board/suzan/*.png"""
import os, sys, math, subprocess, cv2, numpy as np
import wom_cain_ad_v1 as C
H = C.H; CH = os.path.join(H, "..", "..", "..", "characters"); sys.path.insert(0, CH); import politician_turn as PT, politician_sot as PS
G = os.path.join(CH, "politician", "gemini"); ARM, FACE = [cv2.imread(os.path.join(G, n + ".jpg")) for n in ("suzan_armchair", "suzan_sheet_picked")]; O = os.path.join(H, "board", "suzan"); os.makedirs(O, exist_ok=True)


def base(t="0"):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", t, "-i", os.environ["E02_CUT"], "-frames:v", "1", "/tmp/_e02.png"], check=True); return cv2.resize(cv2.imread("/tmp/_e02.png"), (1080, 1920), interpolation=cv2.INTER_CUBIC)


def empty(im, live=True):
    """the guest gone: wall, the whole gold panel, the rug; the screen shows her husband."""
    s = im.copy(); im = im.copy(); im[560:1008, 720:1080] = s[560:1008, 360:720][:, ::-1]; im[560:1008, 1046:] = s[540:548, 1046:].mean(0, keepdims=True); im[1010:1050, 590:1080] = s[1010:1050, 470:480].mean(1, keepdims=True); im[1050:1300, 590:1080] = s[1080:1090, 480:560].reshape(-1, 3).mean(0)
    red = (s[..., 2].astype(int) - s[..., 1] > 90) & (s[..., 1] < 75); y, x = np.mgrid[0:1920, 0:1080]; rug = (((x - 540) / 560.) ** 2 + ((y - 1405) / 205.) ** 2 < 1) & (y > 1290) & (x > 560); im[rug & ~(red & (x > 1040))] = np.median(s[1530:1560, 480:560].reshape(-1, 3), 0)

    def fn(c):
        x, y, r = 905, 770, 178
        for i in range(24):
            c.move_to(x, y); c.arc(x, y, r, i * math.pi / 12, (i + 1) * math.pi / 12); c.close_path(); c.set_source_rgb(*((.93, .73, .27) if i % 2 else (1, .89, .58))); c.fill()
        c.arc(x, y, r, 0, 7); c.set_source_rgb(*C.INK); c.set_line_width(5); c.stroke()
        for x0, w, col in ((36, 194, C.BL), (230, 188, C.RD)):
            c.rectangle(x0, 272, w, 222); c.set_source_rgb(*col); c.fill()
        C.text(c, "VOTE FOR", 228, 340, 44, line=6); C.text(c, "CAIN", 228, 430, 92, line=9); C.text(c, "YES.", 228, 480, 36, (1, .85, .3), 5)
        if not live:
            c.rectangle(792, 422, 166, 42); c.set_source_rgb(.23, .20, .22); c.fill(); C.text(c, "LIVE", 874, 453, 28, (.45, .42, .43), face="Inter")
    return C.ink(im, fn)


def put(im, i, cx, foot, h):
    P = 1300; g = cv2.copyMakeBorder(im, P, P, P, P, cv2.BORDER_REPLICATE).astype(np.float32); PS.on(g, i, cx + P, foot + P, h); return np.clip(g[P:-P, P:-P], 0, 255).astype(np.uint8)


def trim(i):
    ys, xs = np.nonzero(i[..., 3] > 20); return i[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


SEAT = trim(PT.cut(ARM, 1540, 330, 2060, 1170, 9))


def wide(t="0", live=True):
    return put(empty(base(t), live), SEAT, 815, 1535, 925)


def close(n, live=True):
    x = 30 + 418 * n; i = trim(PT.cut(FACE, x, 945, x + 418, 1416, 9)); bg = cv2.GaussianBlur(C.crop(empty(base(), live), 560, 330, 520), (0, 0), 9); g = put(bg, i, 540, 1690, 1500); g[1668:] = g[1667:1668]
    def lamp(c):
        c.rectangle(60, 190, 250, 96); c.set_source_rgb(*((.83, .10, .14) if live else (.24, .21, .23))); c.fill_preserve(); c.set_source_rgb(*C.INK); c.set_line_width(7); c.stroke(); C.text(c, "LIVE", 185, 260, 64, (1, 1, 1) if live else (.48, .45, .46))
    return C.ink(g, lamp)


def cap(im, who, s):
    return C.sub(im, who, s) if s else im


if __name__ == "__main__":
    S = [("1", cap(wide(), "ruby", "How do you become a politician's wife?")), ("2", cap(close(0), "suzan", "Rule one. Smile.")), ("3", cap(close(3, False), "suzan", "Until the red light goes off.")), ("4", cap(close(4), "suzan", "Always keep a suitcase packed."))]
    for n, i in S:
        cv2.imwrite(os.path.join(O, n + ".png"), i)
    cv2.imwrite("/tmp/Suzan_pas_Ruby_kadrai_v1.png", np.hstack([cv2.copyMakeBorder(cv2.resize(i, (540, 960), interpolation=cv2.INTER_AREA), 12, 12, 6, 6, cv2.BORDER_CONSTANT, value=(255, 255, 255)) for _, i in S]))
