"""E03 order 4 (spoon + napkin): work frame made only of his own paintings; hands are library cuts."""
import os,sys,math
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); O='/home/claude/ag/out/e03/gemini_orders_v2/3_spoon_and_napkin/'
L=lambda p:Image.open(os.path.join(H,p)).convert('RGB')
base=L('3_card/card_worried.jpg'); im=base.copy(); shout=L('4_fight/shout_napkin.jpg'); sm=L('3_card/card_smirk_horns.jpg')
def paste(src,P,off=(0,0),f=.8):
    m=Image.new('L',src.size,0); ImageDraw.Draw(m).polygon([(x,y+560) for x,y in P],fill=255); m=m.filter(ImageFilter.GaussianBlur(f)); im.paste(src,off,m)
# her sly face, inside the face only
paste(sm,[(206,196),(440,196),(446,250),(436,320),(405,365),(340,388),(262,372),(215,330)],f=5)
# arms of the shouting take, without glass and pointing hand
paste(shout,[(220,392),(186,402),(150,450),(126,600),(130,642),(180,676),(290,682),(318,682),(326,628),(290,609),(222,588),(222,480),(262,420)])
paste(shout,[(384,398),(415,394),(432,418),(474,516),(522,444),(545,424),(582,462),(556,490),(482,608),(455,610),(426,590),(426,520),(400,450)])
# the two glasses stay in front
def g(x0,y0,dy=0): paste(base,[(x0-6,y0),(x0+90,y0),(x0+88,y0+60),(x0+72,y0+92),(x0+54,y0+100),(x0+54,y0+138),(x0+92,y0+152),(x0+76,y0+166),(x0+10,y0+166),(x0-4,y0+152),(x0+36,y0+138),(x0+36,y0+100),(x0+14,y0+90),(x0,y0+60)],(0,dy))
g(423,581)
g(146,632)
ref=Image.open(O+'ref_hands_v1.png').convert('RGB')
def cut(P):
    a=np.array(ref).astype(int); bgd=(abs(a-np.array([213,212,216])).max(2)<14).astype(np.uint8)
    import cv2
    n,lab=cv2.connectedComponents(bgd); k=np.zeros_like(bgd)
    for i in range(1,n):
        if (lab==i).sum()>400: k|=(lab==i).astype(np.uint8)
    blue=((a[...,2]-a[...,0]>12)&(a.max(2)>90)).astype(np.uint8); blue[:535,:460]=0; k|=blue
    cv2.ellipse(k,(262,198),(46,68),0,0,360,0,-1)
    k=cv2.dilate(k,np.ones((3,3),np.uint8)); m=Image.new('L',ref.size,0); ImageDraw.Draw(m).polygon(P,fill=255)
    al=np.array(m)*(1-k); r=ref.convert('RGBA'); r.putalpha(Image.fromarray(al.astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))); return r
def put(r,piv,at,z,rot):
    r=r.transpose(0); piv=(r.width-1-piv[0],piv[1]); k=math.radians(rot); c,s=math.cos(k)/z,math.sin(k)/z; x,y=at[0],at[1]+560
    t=r.transform(im.size,Image.AFFINE,(c,s,piv[0]-c*x-s*y,-s,c,piv[1]+s*x-c*y),Image.BICUBIC); im.paste(t,(0,0),t)
sp=cut([(100,100),(345,100),(345,520),(322,552),(250,590),(100,440)]); np_=cut([(470,60),(712,60),(730,140),(722,640),(470,640)])
put(np_,(722,112),(570,450),.60,0)
d=ImageDraw.Draw(im); q=[(628,1262),(642,1294),(668,1284),(676,1262)]; d.polygon(q,fill=(252,251,248)); d.line(q,fill=(38,26,23),width=5,joint='curve')
put(sp,(292,568),(320,652),.47,30)
def cuff(P):
    d=ImageDraw.Draw(im); P=[(x,y+560) for x,y in P]; d.polygon(P,fill=(252,251,248)); d.line(P+[P[0],P[1]],fill=(38,26,23),width=6,joint='curve')
cuff([(546,428),(578,462),(553,488),(522,456)]); cuff([(298,630),(324,630),(318,674),(290,670)])
im.save(O+'E03_4_darbinis_kadras.png'); im.crop((0,560,900,1500)).save('/home/claude/ag/out/e03/tmp/w.png')
