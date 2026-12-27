"""One terrace, two films (Tomas 26 Dec): E03 = what happened (quiet war), Ruby TV = her version (open war). Stills only.
  E02_CUT=<E02 cut> python3 e03_two_versions_v1.py"""
import os, sys, cv2, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); G = H + "/set_gemini/"; OUT = "/home/claude/ag/out/e03/"; F3 = OUT + "frames_v3/"; FT = OUT + "frames_tv/"
sys.path.insert(0, os.path.join(H, "..", "..", "ruby-tv")); import tv_kit as K
from PIL import Image, ImageDraw, ImageFont
R = lambda p: cv2.imread(G + p)


def clean(name):
    """his painting without the photo camera / the second contract."""
    a = R("4_fight/" + name + ".jpg")
    if name in ("pow", "flirt_sofia_boils"):
        b = R("3_card/card_forced_smile.jpg"); b = R("3_card/take_picked.jpg"); m = np.zeros(a.shape[:2], np.float32); cv2.rectangle(m, (-50, 1888), (352, 2700), 1, -1)
        reg = (slice(1940, 2500), slice(380, 440)); d = a[reg].reshape(-1, 3).mean(0) - b[reg].reshape(-1, 3).mean(0); m = cv2.GaussianBlur(m, (0, 0), 7)[..., None]; a = np.clip(a * (1 - m) + (b + d) * m, 0, 255).astype(np.uint8)
    if name == "cry_hug":
        m = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32([(248, 1290), (330, 1236), (540, 1336), (470, 1400)])], 255)
        y, x = np.nonzero(m); t = np.zeros_like(a); ref = a[1400:1440, 300:480].reshape(-1, 3).mean(0); up = a[1255:1285, 420:520].reshape(-1, 3).mean(0); a = cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA)
    return a


def view(a, cx, cy, w):
    """a camera on the painting (its own px), 1080x1920."""
    z = 1080 / w; M = np.float32([[z, 0, 540 - cx * z], [0, z, 960 - cy * z]]); return cv2.warpAffine(a, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def tv(im, on=True): im = im.copy(); im[:240] = K.HEAD; return K.live(im, on)


full = lambda a: view(a, 724, 1200, 1449)
def make():
    c = clean; w = R("4_fight/wine_in_face.jpg"); S = {}
    S["1"] = tv(view(w, 560, 960, 900)); S["2"] = K.ruby("R25"); S["3"] = tv(full(R("3_card/take_picked.jpg"))); S["3b"] = tv(full(R("5_spoon/napkins_thrown_shock.jpg"))); S["4"] = tv(full(c("flirt_sofia_boils"))); S["5"] = tv(full(c("pow")))
    S["6"] = tv(full(w)); S["7"] = tv(view(R("4_fight/shout_napkin.jpg"), 560, 1010, 1060)); h = c("cry_hug"); S["8"] = tv(full(h)); S["9"] = tv(view(h, 1000, 970, 760)); S["10"] = K.cap(K.ruby("R24"), "ruby", "I forgive her."); o = K.ruby("R16"); S["11"] = K.live(o, False)
    for k, v in S.items(): cv2.imwrite(FT + k + ".png", v)
    a = R("5_spoon/spoon_picked.png"); b5 = R("6_napkin_back/napkin_picked.png"); cv2.imwrite(F3 + "n8a.png", view(R("6_napkin_back/hug_picked.png"), 520, 1040, 1040)); cv2.imwrite(F3 + "n8b.png", view(R("6_napkin_back/print_on_blouse.png"), 282, 900, 480)); cv2.imwrite(F3 + "n7b.png", view(b5, 520, 1040, 1040)); cv2.imwrite(F3 + "n4.png", view(a, 520, 1040, 1040)); cv2.imwrite(F3 + "n3c.png", cv2.resize(R("3_card/take_picked.jpg"), (1080, 1920), interpolation=cv2.INTER_AREA))


P, N, L, O, M = "nupiešta", "tavo naujas", "iš bibliotekos", "laukia Gemini", "mūsų juodraštis"
COL = {P: "#1f7a4d", N: "#1f7a4d", L: "#1c6699", O: "#cc0f80", M: "#666666"}
A = [(G + "1_pour/A.png", .7, P, "LIVE. Ruby pila pro šalį"), (G + "1_pour/C_fixed.png", 1.8, P, "Vynas ant rankos, jis išsigąsta ir vėl šypsosi"), (F3 + "n2b.png", 2.2, M, "Sofía atverčia sutartį"), (G + "2_three/T.png", 2.0, P, "Ruby: I have a friend."),
     (F3 + "n3c.png", 2.2, N, "Jis renkasi kortelę"), (F3 + "n4.png", 2.5, N, "Šaukštelis, o servetėlė jau ištiesta"), (F3 + "n5a.png", 1.0, L, "Dzin"), (F3 + "5b.png", 1.0, P, "Vynas. Šypsena lieka"),
     (F3 + "n5c_count.png", 1.0, L, "Dad skaičiuoja pinigus"), (F3 + "n5c_say.png", 1.5, L, "Pakelia akis: I'm paying her."), (F3 + "n6a.png", 2.6, M, "LIVE išsijungia, veidas atšąla"), (F3 + "n7b.png", 3.5, N, "LIVE. Ruby: How thoughtful."), (F3 + "n8a.png", 2.0, N, "LIVE: apsikabina prieš kamerą"), (F3 + "n8b.png", 2.0, M, "Vynas liko ant Sofíos"), (F3 + "9a2.png", 2.0, P, "Vėl pila pro šalį"), (F3 + "9b.png", 2.0, P, "Atgal į pradžią")]
B = [("1", 1.0, N, "Vynas į veidą, 0:00"), ("2", 1.5, L, "Studija: Ruby sukrėsta"), ("3", 1.2, N, "Iš pradžių viskas ramu"), ("4", 1.7, N, "Jiedu įsimylėję, Sofía kaista"), ("3b", 1.2, N, "Sofía svaido servetėles"), ("5", 1.5, N, "Kumštis į stalą"), ("6", 1.5, N, "Vynas dar kartą, visas planas"),
     ("7", 1.5, N, "Sofía šaukia"), ("8", 1.7, N, "Ašaros, Klientas apkabina"), ("9", 1.7, N, "Arčiau: jos herojus"), ("10", 1.8, L, "Studija: I forgive her."), ("11", 1.7, L, "LIVE išsijungia: ašarų nėra, dažosi lūpas")]


def sheet(S, title, sub, out, cols, root=""):
    f = lambda z, b="Bold": ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-%s.otf" % b, z); W, HH, g = 360, 640, 22; rows = -(-len(S) // cols)
    im = Image.new("RGB", (cols * (W + g) + g, 126 + rows * (HH + 118)), "#f6f3ee"); d = ImageDraw.Draw(im); d.text((g, 20), title, font=f(38), fill="#1b1b22"); d.text((g, 74), sub, font=f(23, "Medium"), fill="#444"); t = 0
    for i, (p, s, k, w) in enumerate(S):
        x = g + (i % cols) * (W + g); y = 126 + (i // cols) * (HH + 118); im.paste(Image.open(root + p + ("" if p.endswith(".png") else ".png")).convert("RGB").resize((W, HH), Image.LANCZOS), (x, y)); q = f(18); tw = d.textlength(k, font=q) + 16
        d.rectangle((x, y + HH - 30, x + tw, y + HH), fill=COL[k]); d.text((x + 8, y + HH - 26), k, font=q, fill="white"); d.text((x, y + HH + 8), "%d. %s s" % (i + 1, ("%.1f" % t).replace(".", ",")), font=f(22), fill="#b8102a"); L_ = [""]
        for wd in w.split(): L_[-1:] = [(L_[-1] + " " + wd).strip()] if d.textlength(L_[-1] + " " + wd, font=f(21, "Medium")) < W else [L_[-1], wd]
        d.multiline_text((x, y + HH + 38), "\n".join(L_), font=f(21, "Medium"), fill="#1b1b22", spacing=4); t += s
    im.save(OUT + out); print(out, im.size, round(t, 2))


if __name__ == "__main__":
    make(); sheet(A, "1. E03 The Terrace: kaip buvo iš tikrųjų", "30 s, kilpa. Tylus karas", "E03_lenta_realybe.png", 8); sheet(B, "2. Ruby TV: kaip papasakojo Ruby", "18 s, kilpa. Atviras karas", "Ruby_TV_terasa_lenta.png", 6, FT)
