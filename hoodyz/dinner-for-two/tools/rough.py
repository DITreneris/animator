from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
import sys,tempfile
sys.path.insert(0,str(Path(__file__).parent.parent))
import art,os
def pic(f,w=540,words=False):
    sf,p=art.draw(f,w,words=words);sf.flush()
    return Image.frombytes('RGB',(w,w*16//9),bytes(sf.get_data()),'raw','BGRX')
def grid(path,frames,tile_width=325,cols=4,crop=(0,420,1080,1100),words=False):
    w=tile_width;h=round(w*(crop[3]-crop[1])/(crop[2]-crop[0]))
    out=Image.new('RGB',(cols*(w+3),((len(frames)+cols-1)//cols)*(h+21)), '#121e35')
    d=ImageDraw.Draw(out)
    for i,f in enumerate(frames):
        im=pic(f,1080,words).crop(crop).resize((w,h),Image.Resampling.LANCZOS)
        x=i%cols*(w+3);y=i//cols*(h+21)
        out.paste(im,(x,y));d.text((x+5,y+h+1),'F%03d'%f,fill='#ffce4d',font=ImageFont.truetype('DejaVuSans-Bold.ttf',14))
    out.save(path)
if __name__=='__main__':
    scratch=Path(tempfile.gettempdir())
    grid(scratch/'directing.png',[0,4,8,10,11,12,14,15,16,17,18,20,21,23,26,31])
    grid(scratch/'hands41.png',[4,10,12,14,15,16,17,18],398,3,(0,735,650,1085))
    grid(scratch/'lbl.png',[4,12,15,24],270,4,(0,0,1080,1920),True)
