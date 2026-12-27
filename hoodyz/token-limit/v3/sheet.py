"""Stills of film frames: python3 sheet.py out.png columns width frame frame ..."""
import sys; from film import *
from PIL import ImageDraw
out,C,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=[int(x) for x in sys.argv[4:]]; h=w*16//9; o=Image.new('RGB',(C*(w+12)+12,((len(F)+C-1)//C)*(h+12)+12),'white')
for i,n in enumerate(F):
    a=np.frombuffer(frame(n).get_data(),np.uint8).reshape(1920,1080,4)[...,2::-1]; im=Image.fromarray(a.copy()).resize((w,h),Image.LANCZOS); ImageDraw.Draw(im).text((8,h-16),f'{n}  {n/30:.2f} s',fill=(200,0,0)); o.paste(im,(12+i%C*(w+12),12+i//C*(h+12)))
o.save(out if os.path.isabs(out) else O+out)
