from PIL import Image,ImageDraw,ImageFont
import numpy as np,glob,os
os.makedirs('kambariai',exist_ok=True)
S=997
fl={'5':'UPTIMEZ','4':'CAIN','3':'VALE','2':'TYRĖJAS','1':'DR. OTTO'}
f=ImageFont.truetype(sorted(glob.glob('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))[0],30)
T=380;G=10;L=70
W=Image.new('RGB',(L+5*(T+G),5*(T+G)+G),(245,240,230));d=ImageDraw.Draw(W)
for r,n in enumerate('54321'):
  for c,k in enumerate('ABCDE'):
    a=np.array(Image.open(f'{n}{k}.png').convert('RGB')).astype(float)
    # siule 732: eilute/stulpelis perkeliami is kaimynu, tik jei issiskiria
    b=a.copy()
    for ax in (0,1):
      m=np.abs(np.diff(a,axis=ax)).mean(axis=(1-ax,2)); 
      for s in range(729,735):
        pass
      x=b if ax==0 else b.transpose(1,0,2)
      lo,hi=x[730].copy(),x[734].copy()
      for i in range(731,734): x[i]=lo+(hi-lo)*(i-730)/4
    im=Image.fromarray(b.round().astype('uint8')); im.save(f'kambariai/{n}{k}.png')
    x,y=L+c*(T+G),G+r*(T+G)
    W.paste(im.resize((T,T),Image.LANCZOS),(x,y))
    d.rectangle((x,y,x+58,y+40),fill=(30,25,25)); d.text((x+8,y+2),n+k,font=f,fill='white')
  t=Image.new('RGB',(T,L-10),(245,240,230)); ImageDraw.Draw(t).text((T//2,28),fl[n],font=f,fill=(30,25,25),anchor='mm')
  W.paste(t.rotate(90,expand=True),(0,G+r*(T+G)))
W.save('Kambariai_5x5.png'); print(W.size)
