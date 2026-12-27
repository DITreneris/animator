import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
G='set_gemini/'; D=G+'7_drone/'; O='/home/claude/ag/out/e03/'
def v(p,cx,cy,w):
    a=cv2.imread(p); z=1080/w; M=np.float32([[z,0,540-cx*z],[0,z,960-cy*z]]); return Image.fromarray(cv2.warpAffine(a,M,(1080,1920),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)[...,::-1])
f=lambda z,b='Bold':ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%b,z)
import subprocess; lil=subprocess.run(['fc-match','-f','%{file}','Lilita One'],capture_output=True,text=True).stdout
city=v(D+'1_city.jpg',728,1600,1100); block=v(D+'2_block.jpg',722,1230,1449); bld=v(D+'3_building.jpg',724,1210,1449)
dad=Image.open(O+'frames_v3/n5c_say.png').convert('RGB'); con=Image.open(O+'frames_v3/n2b.png').convert('RGB')
win=v(D+'3_building.jpg',615,1400,560)
w1=bld.copy(); d=ImageDraw.Draw(w1); d.line((540,760,470,1020),fill='#ffffff',width=16); d.polygon([(430,1000),(500,1022),(458,1075)],fill='#ffffff')
pw=block.copy(); d=ImageDraw.Draw(pw); d.text((540,560),'POW!',font=ImageFont.truetype(lil,210),fill='#ffc93c',stroke_width=14,stroke_fill='#26190f',anchor='mm')
tv=Image.open(O+'frames_tv/5.png').convert('RGB'); tvh=Image.open(O+'frames_tv/6.png').convert('RGB'); pw.paste(tv.crop((0,0,1080,340)).crop((0,0,1080,240)),(0,0))
R=[('1. E03, 2,5 s: dronas neria prie stalo',[(city,'miestas'),(block,'kvartalas'),(bld,'stogas'),(con,'Sofía atverčia sutartį')]),
('2. E03, 13 s: nuo terasos vienu aukštu žemyn, pas Dad',[(Image.open(O+'frames_v3/5b.png').convert('RGB'),'vynas ant Ruby'),(w1,'dronas leidžiasi'),(win,'šviečiantis langas'),(dad,"Dad: I'm paying her.")]),
('3. Ruby TV, 7 s: kumštis girdisi visame mieste',[(tv,'kumštis į stalą'),(pw,'dreba visas kvartalas'),(tvh,'vynas į veidą')])]
W,H,g=300,533,20; im=Image.new('RGB',(4*(W+g)+g,3*(H+104)+16),'#f6f3ee'); d=ImageDraw.Draw(im)
for r,(t,L) in enumerate(R):
    y=16+r*(H+104); d.text((g,y),t,font=f(28),fill='#1b1b22')
    for i,(a,c) in enumerate(L): x=g+i*(W+g); im.paste(a.resize((W,H),Image.LANCZOS),(x,y+42)); d.text((x,y+H+48),c,font=f(21,'Medium'),fill='#1b1b22')
im.save(O+'E03_dronas.png'); print(im.size)
