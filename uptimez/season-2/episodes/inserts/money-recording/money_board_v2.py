"""The board sheets from the stills already on disk.   python3 money_board_v2.py <frames dir> <out dir>"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
FR, OUT = sys.argv[1:3]; F = lambda z, b=True: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), z); INK, RED, BG = (40, 28, 23), (190, 30, 35), (250, 246, 238)
BOARD = [("01_1", "1", "0:00.1", "Paspaudžia anteną: robotas susiploja", ""), ("01_5", "1", "0:00.8", "Atšoka. Donas pakelia pirštą: dar vieną", ""), ("02", "2", "0:01.5", "Nori dar vieno paminėjimo", "DON: Any more?"), ("03a", "3", "0:02.0", "Robotas ieško", ""),
         ("03b", "3", "0:02.6", "Ekrane įsijungia įrašas", ""), ("04", "4", "0:04.4", "CAM 06: krepšys su liūtu", ""), ("05", "5", "0:05.9", "Donas mato gražų kadrą, ne pinigus", "DON: Great lighting."), ("06", "6", "0:07.0", "Įrašo šviesa krinta ant jo: jam tinka", ""),
         ("07a", "7", "0:08.7", "Vaizdas sustoja. Dono kadre nėra", "ROBOT: Recipient: unknown."), ("07b", "7", "0:10.0", "Tik žiūrovui: sustojęs krepšys", ""), ("08a", "8", "0:11.5", "Donas žiūri ne į ekraną, o į savo kaktą", ""), ("08b", "8", "0:13.9", "Pirštas vėl ant antenos → 0:00", "")]
def tile(im, d, n, x, y, w, head, sub, line="", col=INK):
    a = Image.open(os.path.join(FR, n + ".png")).convert("RGB").resize((w, w * 16 // 9), Image.LANCZOS); im.paste(a, (x, y)); y += a.height; d.text((x + 4, y + 8), head, font=F(24), fill=col); d.text((x + 4, y + 40), sub, font=F(18, False), fill=INK); d.text((x + 4, y + 66), line, font=F(20), fill=RED)
def board():
    w, g, cols = 448, 20, 4; h = w * 16 // 9 + 110; rows = -(-len(BOARD) // cols); im = Image.new("RGB", (cols * (w + g) + g, rows * h + 100), BG); d = ImageDraw.Draw(im); d.text((g, 20), "PINIGŲ ĮRAŠAS · lenta v2 · 14,0 s, kilpa · atidarymas A „Mygtukas“", font=F(34), fill=INK)
    for i, (n, s, t, sub, line) in enumerate(BOARD): tile(im, d, n, g + (i % cols) * (w + g), 90 + (i // cols) * h, w, "%s kadras · %s" % (s, t), sub, line)
    im.save(os.path.join(OUT, "money_board_v2.png"))
STRIP = [("01_0", "0:00.00", "ima spausti"), ("01_1", "0:00.13", "suplotas"), ("01_2", "0:00.33", "laiko; Donas patenkintas"), ("01_3", "0:00.47", "paleidžia: robotas ištįsta"), ("01_4", "0:00.60", "susitraukia atgal"), ("01_5", "0:00.80", "ramu; pirštas: dar vieną")]
def strip():
    w, g = 400, 16; im = Image.new("RGB", (6 * (w + g) + g, w * 16 // 9 + 160), BG); d = ImageDraw.Draw(im); d.text((g, 16), "PIRMA SEKUNDĖ · 6 piešiniai iš 15 · juokas 0:00.13", font=F(32), fill=INK)
    for i, (n, t, sub) in enumerate(STRIP): tile(im, d, n, g + i * (w + g), 72, w, t, sub)
    im.save(os.path.join(OUT, "money_first_second_v2.png"))
board(); strip()
