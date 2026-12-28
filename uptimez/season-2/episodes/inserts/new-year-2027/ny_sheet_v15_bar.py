"""Step 3 sheet: the bar. Six frames of ny_film_v15 cropped to the screen.   python3 ny_sheet_v15_bar.py <out.png>"""
import sys; OUT = sys.argv[1]; sys.argv = ["x", "/dev/null", "1080"]
import ny_film_v15 as M, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
M.AV = ["x", "1080"]; F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
TL = [(0.15, "0:00  galva apvali"), (0.44, "viltis prieš 1 smūgį"), (0.85, "1 smūgis"), (1.15, "viltis prieš 2 smūgį"), (1.55, "2 smūgis"), (1.85, "viltis prieš 3 smūgį"), (2.20, "3 smūgis"), (3.90, "Donas ištrauktas")]
W, H = 648, 360; s = Image.new("RGB", (4 * W + 50, 2 * (H + 50) + 10), (245, 243, 238)); d = ImageDraw.Draw(s)
for i, (t, lab) in enumerate(TL):
    a = M.frame(round(t * 30))[190:790]; a = cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA); x, y = 10 + (i % 4) * (W + 10), 10 + (i // 4) * (H + 50)
    s.paste(Image.fromarray(a[..., ::-1].copy()), (x, y + 40)); d.text((x + 4, y + 4), lab, fill=(40, 30, 20), font=F)
s.save(OUT)
