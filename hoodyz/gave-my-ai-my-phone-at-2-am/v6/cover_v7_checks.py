# checks sheet for the three 2AM v7 covers: full size, the 120x213 feed, the 1080x1440 grid crop (y 240-1680)
from PIL import Image, ImageDraw, ImageFont
f = ImageFont.truetype('fonts/OpenSans-Bold.ttf', 24)
s = Image.new('RGB', (3 * 860, 1010), (22, 22, 22)); d = ImageDraw.Draw(s)
for i, v in enumerate('ABC'):
    im = Image.open(f'cover_v7_{v}.png').convert('RGB'); x = i * 860
    d.text((x + 10, 8), {'A': "A  SHE'S TYPING...", 'B': 'B2  LET GO. (outside review pick)', 'C': 'C  PSST.'}[v], fill=(255, 220, 0), font=f)
    s.paste(im.resize((506, 900)), (x + 10, 50)); s.paste(im.crop((0, 240, 1080, 1680)).resize((240, 320)), (x + 530, 50))
    t = im.resize((120, 213)); s.paste(t, (x + 530, 400)); s.paste(t.resize((180, 320), Image.NEAREST), (x + 665, 400))
s.save('cover_v7_checks.png')
