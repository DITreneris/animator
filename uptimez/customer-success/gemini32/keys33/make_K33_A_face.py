import json,sys
from PIL import Image, ImageDraw
L='/home/claude/uptimez/the-blueprint/rough_work/pic_hands/don_gemini/library_v2/faces/cut/'
meta=json.load(open(L+'faces.json'))
n=sys.argv[1]; cx,cy,hw=float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
o=Image.open('K33_A_plan.png').convert('RGBA')
skin=o.getpixel((int(cx-60),int(cy-60)))
d=ImageDraw.Draw(o); d.ellipse((cx-95,cy-60,cx+95,cy+90),fill=skin)
f=Image.open(L+n+'.png'); b=meta[n]['box']; s=hw/b['w']
f=f.resize((round(f.width*s),round(f.height*s)),Image.LANCZOS)
o.alpha_composite(f,(round(cx-b['cx']*s),round(cy-4*s-b['cy']*s+ (b['cy']-f.height/s/2)*0)))
o.convert('RGB').save('K33_A.png'); o.crop((620,420,1020,900)).save('/tmp/hd.png')
