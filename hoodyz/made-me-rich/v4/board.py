from PIL import Image,ImageDraw,ImageFont
import zipfile,csv
cuts=[0,36,78,120,162,204,237,273,306,351,399,435,462,483,549,600]
keys=[18,58,110,142,175,228,264,297,314,378,424,443,468,534,594]
labels=['The promise','All in','One million','High five','Church steps','One coin','The arrival','The driver','False hope','The theft','Too late','Departure','Last bet','Jackpot','Nothing']
im=Image.new('RGB',(2020,2460),'#101829')
d=ImageDraw.Draw(im)
def text(x,y,t,k,c='white'):
 d.text((x,y),t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',k),fill=c)
text(45,28,'HOODYZ    /    MY AI MADE ME RICH',52)
text(1445,46,'V4     /     20 SEC     /     30 FPS',29,'#ffd124')
with zipfile.ZipFile('RICH_v4_Frames.zip','w',8) as z,open('shots.csv','w') as stream:
 w=csv.writer(stream);w.writerow(['Shot','Title','First','Last','Key pose'])
 for i,n in enumerate(keys):
  a,b=cuts[i:i+2];assert a<=n<b
  x,y=46+i%5*390,126+i//5*771
  p='out/%d.png'%n
  im.paste(Image.open(p).resize((360,640),Image.Resampling.LANCZOS),(x,y))
  text(x,y+651,'%02d   %s'%(i+1,labels[i]),26,'#ffd124')
  text(x,y+692,'F%03d – %03d    /    %.2f s'%(a,b-1,a/30),21,'#bbccdf')
  z.write(p,'%02d_F%03d.png'%(i+1,n));w.writerow([i+1,labels[i],a,b-1,n])
im.save('RICH_v4_Board.png')
