"""Production board and boundary proofs from the encoded movie. No reconstructions."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,subprocess
from blocking import CUTS
from poses import CHIP_LAND
W,H=432,768
def decoded(filename,width=432):
    h=width*16//9
    p=subprocess.Popen(['ffmpeg','-v','error','-threads','3','-i',filename,'-vf',f'scale={width}:{h}:flags=lanczos','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    for i in range(504):
        buf=p.stdout.read(width*h*3)
        assert len(buf)==width*h*3
        yield Image.frombytes('RGB',(width,h),buf)
    assert not p.stdout.read() and p.wait()==0
def font(s,b=False):return ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',s)
def title(s):return ImageFont.truetype('assets/LilitaOne-Regular.ttf',s)
ink='#131c32';gold='#ffce2c';paper='#fffdf7';blue='#c6d9f1'
PICKS=[(4,'Vakarienė dviem'),(58,'Pirma porcija'),(118,'Kas čia per kištukas?'),(156,'Smūgis pro šalį'),
       (193,'Dar žiupsnelį varžtų'),(236,'Servetėlė ant akių'),(264,'Eva pasuka padėklą'),(300,'Vieta užimta'),
       (340,'Dabar jis suprato'),(399,'Dar truputį RAM'),(477,'Paskutinė mikroschema'),(497,'Padavėjas lieka stovėti')]
def make_board(ims):
    gap=16;pad=38;w,h=324,576;step=h+76;total=pad*2+w*4+gap*3
    page=Image.new('RGB',(total,162+3*step+56),ink);d=ImageDraw.Draw(page)
    d.text((pad,25),'H O O D Y Z     /     M E  +  M Y  A I',font=font(19,True),fill=gold)
    d.text((pad,49),'DINNER FOR TWO',font=title(82),fill=paper)
    d.rounded_rectangle((total-pad-294,35,total-pad,81),radius=23,fill=gold)
    d.text((total-pad-147,58),'G4_1    /    MONTAŽAS B',anchor='mm',font=font(19,True),fill=ink)
    d.text((total-pad,111),'16,8 s     •     504 kadrai     •     30 fps',anchor='rm',font=font(21),fill=blue)
    for i,(f,txt) in enumerate(PICKS):
        x=pad+(i%4)*(w+gap); y=157+(i//4)*step
        clip=ims[f].resize((w,h),Image.Resampling.LANCZOS)
        page.paste(clip,(x,y));d.text((x+1,y+h+23),'F%03d'%f,anchor='lm',font=font(18,True),fill=gold)
        face=font(19,True)
        if d.textlength(txt,font=face)>w-66:face=font(17,True)
        assert d.textlength(txt,font=face)<w-61,txt
        d.text((x+64,y+h+23),txt,font=face,anchor='lm',fill=paper)
    y=page.height-63
    d.line((pad,y,total-pad,y),fill='#3c506f',width=2)
    d.text((pad,y+29),'F294   →   F339      Žiūrovas turi 1,5 s suprasti, kas atsitiko, kol Hoody dar nieko nemato.',font=font(19),anchor='lm',fill=blue)
    d.text((total-pad,y+29),'F503   →   F000',font=font(19,True),anchor='rm',fill=gold)
    page.save('review/Dinner_for_Two_G4_1_board.png')
def triptych(ims,groups,name):
    n=len(groups);width=265;height=363
    image=Image.new('RGB',(width*6,((n+1)//2)*height),ink);d=ImageDraw.Draw(image)
    for i,(centre,frames) in enumerate(groups):
        for j,k in enumerate(frames):
            x=i%2*width*3+j*width;y=i//2*height
            pic=ims[k].crop((0,124,W,683)).resize((254,329),Image.Resampling.LANCZOS)
            image.paste(pic,(x,y))
            d.text((x+7,y+331),'F%03d'%k,font=font(16,True),fill=gold if k==centre else paper)
    image.save(f'qa/{name}.jpg',quality=93,subsampling=0)
def main():
    cc=[(k,[k-1,k,k+1]) for k in CUTS]+[(0,[502,503,0])]
    gg=[(k,[k-1,k,k+1]) for k in [15,118,184,236,258,294,339,CHIP_LAND]]
    rr=[(None,[120,121,122]),(None,[123,124,125]),(None,[126,127,128]),(339,[338,339,340])]
    ss=[(None,[432,433,434]),(None,[439,446,449]),(None,[450,454,458]),(None,[459,471,473])]
    ids={i for i,_ in PICKS}|{f for _,ks in cc+gg+rr+ss for f in ks}
    pics={i:im for i,im in enumerate(decoded('review/Dinner_for_Two_G4_1.mp4')) if i in ids}
    make_board(pics)
    for group,n in [(cc,'cuts'),(gg,'impacts'),(rr,'pullback'),(ss,'stroke')]:triptych(pics,group,n)
if __name__=='__main__':main()

