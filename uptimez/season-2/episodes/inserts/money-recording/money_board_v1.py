"""The board sheets from the stills already on disk.   python3 money_board_v1.py <frames dir> <out dir>"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
FR, OUT = sys.argv[1:3]; F = lambda z, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), z); INK, RED, BG = (40, 28, 23), (190, 30, 35), (250, 246, 238)
BOARD = [("01a", "1", "0:00.0", "Pirštas spaudžia anteną: robotas susiploja", ""), ("01b", "1", "0:00.5", "Atšoka, akys didelės. Donui patinka", ""), ("02", "2", "0:01.0", "Jis nori dar", "DON: Any more?"), ("03a", "3", "0:02.0", "Robotas ieško", ""),
         ("03b", "3", "0:02.6", "Ekrane įsijungia įrašas", ""), ("04", "4", "0:03.0", "CAM 06: krepšys su liūtu", ""), ("05", "5", "0:05.0", "Donas mato gražų kadrą, ne pinigus", "DON: Great lighting."), ("06", "6", "0:07.0", "Įrašo šviesa krinta ant jo: jam tinka", ""),
         ("07a", "7", "0:08.0", "Vaizdas sustoja. Dono kadre nėra", "ROBOT: Recipient: unknown."), ("07b", "7", "0:10.0", "Tik žiūrovui: sustojęs krepšys", ""), ("08a", "8", "0:11.5", "Donas žiūri ne į ekraną, o į savo kaktą", ""), ("08b", "8", "0:13.0", "Pirštas vėl ant antenos → 0:00", "")]
def tile(im, d, n, x, y, w, head, sub, line="", col=INK):
    a = Image.open(os.path.join(FR, n + ".png")).convert("RGB").resize((w, w * 16 // 9), Image.LANCZOS); im.paste(a, (x, y)); y += a.height; d.text((x + 4, y + 8), head, font=F(24), fill=col); d.text((x + 4, y + 40), sub, font=F(18, False), fill=INK); d.text((x + 4, y + 66), line, font=F(20), fill=RED)
def board():
    w, g, cols = 448, 20, 4; h = w * 16 // 9 + 110; rows = -(-len(BOARD) // cols); im = Image.new("RGB", (cols * (w + g) + g, rows * h + 100), BG); d = ImageDraw.Draw(im); d.text((g, 20), "PINIGŲ ĮRAŠAS · lenta v1 · 14,0 s, kilpa · atidarymas A „Mygtukas“", font=F(34), fill=INK)
    for i, (n, s, t, sub, line) in enumerate(BOARD): tile(im, d, n, g + (i % cols) * (w + g), 90 + (i // cols) * h, w, "%s kadras · %s" % (s, t), sub, line)
    im.save(os.path.join(OUT, "money_board_v1.png"))
OPEN = [("A · MYGTUKAS (siūlau)", "Donas spaudžia roboto anteną kaip mygtuką: robotas susiploja ir atšoka.", (("01a", "0:00", "suploja"), ("01b", "0:00.5", "atšoka"), ("08b", "paskutinis kadras", "pirštas vėl ant antenos → 0:00"))),
        ("B · VEIDRODIS", "Roboto ekrano vidus: Donas prisiploja prie stiklo ir žiūri į savo kaktą.", (("B1", "0:00", "trenkiasi į stiklą"), ("B2", "0:01", "robotas atsitraukia"), ("B9", "paskutinis kadras", "pro įrašą mato tik save → 0:00"))),
        ("C · STABDYMAS", "Robotas atlekia taip greitai, kad jo veidas ekrane atvažiuoja vėliau.", (("C1", "0:00", "veidas nuslysta į šoną"), ("C2", "0:00.7", "veidas grįžta į vietą"), ("C9", "paskutinis kadras", "Donas siunčia atnešti dar → 0:00")))]
def openings():
    w, g = 400, 18; h = w * 16 // 9 + 190; im = Image.new("RGB", (3 * (w + g) + g, 3 * h + 20), BG); d = ImageDraw.Draw(im)
    for r, (name, what, fr) in enumerate(OPEN):
        y = 20 + r * h; d.text((g, y), name, font=F(32), fill=RED if r == 0 else INK); d.text((g, y + 44), what, font=F(21, False), fill=INK)
        for c, (n, t, sub) in enumerate(fr): tile(im, d, n, g + c * (w + g), y + 84, w, t, sub)
    im.save(os.path.join(OUT, "money_openings_ABC.png"))
board(); openings()
