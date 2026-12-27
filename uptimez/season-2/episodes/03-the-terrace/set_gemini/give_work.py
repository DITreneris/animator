"""E03 order 5 (the soaked napkin goes back): work frame from his own paintings."""
import os,sys,math,cv2,cairo
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); O='/home/claude/ag/out/e03/gemini_orders_v2/4_napkin_goes_back/'
sys.path.insert(0,os.path.dirname(H)); import e03_paint as EP; E=EP.E
R=lambda p:cv2.imread(os.path.join(H,p)); base=R('3_card/take_picked.jpg'); im=base.copy(); Y=560
def mask(P,f=.8):
    m=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32([(x,y+Y) for x,y in P])],255); return cv2.GaussianBlur(m,(0,0),f).astype(np.float32)[...,None]/255
def paste(src,P,f=.8):
    global im; m=mask(P,f); im=(im*(1-m)+src*m).astype(np.uint8)
def draw(fn):
    global im; b=cv2.cvtColor(im,cv2.COLOR_BGR2BGRA).copy(); s=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_RGB24,im.shape[1],im.shape[0]); c=cairo.Context(s); c.translate(0,Y); c.set_line_join(1); c.set_line_cap(1); fn(c); s.flush(); im=b[...,:3].copy()
INK=(.15,.10,.09); col=lambda x,y:tuple(base[y+Y,x][::-1]/255.)
def poly(c,P,fill,w=6,smooth=False):
    c.new_path()
    if smooth:
        n=len(P); m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2); c.move_to(*m(P[-1],P[0]))
        for i in range(n):
            p=c.get_current_point(); a=P[i]; b=m(P[i],P[(i+1)%n]); c.curve_to((p[0]+2*a[0])/3,(p[1]+2*a[1])/3,(b[0]+2*a[0])/3,(b[1]+2*a[1])/3,*b)
    else: [c.line_to(*q) for q in P]
    c.close_path(); c.set_source_rgb(*fill)
    if w: c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(w); c.stroke()
    else: c.fill()
# her composed smile
paste(R('5_spoon/client_wipes_ruby_angry.jpg'),[(206,196),(440,196),(446,250),(436,320),(405,365),(340,388),(262,372),(215,330)],5)
# Ruby's glass off the table
paste(R('4_fight/shout_napkin.jpg'),[(416,612),(520,612),(520,745),(416,745)],2)
sl=col(425,560) ; suit=col(415,470); tab=col(690,720)
# old arm of Ruby lifted out
draw(lambda c:poly(c,[(440,590),(516,588),(516,616),(440,618)],col(530,610),0))
arm=[(572,474),(632,474),(645,540),(672,580),(690,622),(740,648),(786,676),(780,694),(744,694),(690,686),(652,668),(632,628),(600,545)]
am=mask(arm,.7); bl=(cv2.GaussianBlur(base,(3,3),0).astype(int)); k=((bl[...,0]-bl[...,2]>22)&(bl[...,1]>95)).astype(np.uint8); k[:Y+566]=0; k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((4,4),np.uint8)); am=am*(1-k[...,None]); layer=base.copy()
draw(lambda c:(poly(c,[(630,470),(700,470),(700,574),(610,578),(604,520)],col(700,500),0),poly(c,[(600,575),(700,571),(790,640),(800,700),(650,705),(600,640)],tab,0),c.move_to(560,580),c.curve_to(620,575,680,572,730,571),c.set_source_rgb(*INK),c.set_line_width(8),c.stroke()))
paste(base,[(752,650),(800,620),(870,560),(872,650),(800,662),(788,664),(768,650)],.6)
draw(lambda c:poly(c,[(748,640),(768,646),(783,664),(784,690),(748,690)],tab,0))      # her other hand stays
# sleeve, cuff, open palm
draw(lambda c:poly(c,[(398,560),(400,600),(402,660),(440,705),(540,757),(574,712),(522,672),(476,628),(446,580),(440,540)],suit,6,True))
draw(lambda c:poly(c,[(408,480),(438,480),(446,600),(410,610)],suit,0))
paste(base,[(544,756),(578,708),(600,700),(660,700),(704,732),(704,752),(690,782),(630,786),(580,770)])
# wine on the dress and the table
W=(.45,.04,.19)
draw(lambda c:(poly(c,[(668,410),(700,392),(735,400),(765,388),(790,412),(786,450),(792,480),(780,500),(770,480),(758,520),(744,520),(738,486),(722,540),(708,540),(702,490),(688,505),(678,480),(662,450)],W,5,True),
 poly(c,[(800,722),(850,708),(905,716),(900,742),(850,752),(808,744)],W,0,True),
 (c.save(),c.translate(905,735),c.scale(5,5),E.glass(c,0,0,1.05,0,78),c.restore())))
draw(lambda c:(c.save(),c.translate(652,722),c.scale(5.2,5.2),E.napkin_soaked(c,0,0,.9,1) if E.napkin_soaked.__code__.co_argcount>4 else E.napkin_soaked(c,0,0,.9),c.restore()))
# Ruby's own arm, turned at the elbow so that the hand presses the napkin
M=cv2.getRotationMatrix2D((603,478+Y),-23,1.0); L=cv2.warpAffine(layer,M,(im.shape[1],im.shape[0]),flags=cv2.INTER_CUBIC); q=cv2.warpAffine(am,M,(im.shape[1],im.shape[0]))[...,None]; im=(im*(1-q)+L*q).astype(np.uint8)
cv2.imwrite(O+'E03_5_darbinis_kadras.png',im); cv2.imwrite('/home/claude/ag/out/e03/tmp/w.png',im[Y:1500,:1100])
