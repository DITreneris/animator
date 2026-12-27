"""the picked spoon take, bracelet off (no bracelet in his other table paintings)."""
from PIL import Image,ImageDraw
import os; H=os.path.dirname(os.path.abspath(__file__)); S=4
a=Image.open(H+'/5_spoon/pinch_open_one_bracelet.jpg').convert('RGB'); b=(480,960,640,1080); t=a.crop(b).resize((160*S,120*S),Image.LANCZOS); d=ImageDraw.Draw(t); f=lambda P:[((x-480)*S,(y-960)*S) for x,y in P]
P=f([(543,984),(584,1032),(560,1052),(521,1008)]); d.polygon(P,fill=(252,251,248)); d.line(P+P[:2],fill=(38,26,23),width=6*S,joint='curve')
a.paste(t.resize((160,120),Image.LANCZOS),b[:2]); a.save(H+'/5_spoon/spoon_picked.png'); a.crop((130,940,800,1340)).save('/home/claude/ag/out/e03/tmp/s.png')
