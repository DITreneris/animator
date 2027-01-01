import cv2,numpy as np,cairo
W,H=2400,1900; bg=np.zeros((H,W,3),np.float32); bg[:]=(222,236,244)
T=[(211,"1 snaudžia"),(212,"2 tylos!"),(213,"3 garsiau"),(214,"4 įtaria"),(215,"5 tai jis!"),(216,"6 atsisuka per vėlai"),(217,"7 nieko nėra"),(218,"8 byla išspręsta"),(201,"9 tarnyboje"),(202,"10 neskuba"),(203,"11 traukia pultelį"),(204,"12 „Nejudėk!“"),(205,"13 įkaltis"),(206,"14 viską suprato"),(207,"15 vėl per vėlai"),(208,"16 užsirašo")]
def put(n,cx,by,h):
    p=cv2.imread("lapas/fk_%d.png"%n,-1).astype(np.float32); k=h/375; p=cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); a=np.clip(p[...,3:]/255,0,1); x=int(cx-p.shape[1]/2); y=int(by-p.shape[0]); s=bg[y:y+p.shape[0],x:x+p.shape[1]]; s[:]=s*(1-a)+p[...,:3]*a
put(203,330,800,620)
for i,(n,_) in enumerate(T): put(n,150+300*(i%8),1290+470*(i//8),330)
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
def t(x,y,w,z,b=0,col=(.12,.09,.08),f="DejaVu Sans",ce=0): c.select_font_face(f,0,b); c.set_font_size(z); e=c.text_extents(w); c.set_source_rgb(*col); c.move_to(x-(e.width/2 if ce else 0),y); c.show_text(w)
t(700,150,"MR. MUSTARD",110,f="Lilita One"); t(706,215,"Detektyvas, kuris visas bylas sprendžia per televizorių",40,1,(.62,.40,.08))
for i,(a,d) in enumerate((("Ko nori","ramiai pažiūrėti laidą"),("Kuo tiki","ko nerodo per televizorių, to nebuvo"),("Ydos","visada pasitiki savimi, visada sekunde per vėlai"),("Ginklas","televizoriaus pultelis dėkle vietoj pistoleto"),("Silueto ženklai","ūsai, kepurė, pilvas, plonos kojos, šlepetės"),("Ūsai = jausmai","nukarę – nuobodu, atsistoję – išsigando"),("Jo pokštas arkoje","nusikaltimas vyksta už jo lango, jis mato jį tik ekrane"),("Finalas, 5 serija","pulteliu išjungia paskutinę šviesą: save patį televizoriuje"))): t(706,300+i*66,a,32,1); t(1130,300+i*66,d,32)
for i,(n,w) in enumerate(T): t(150+300*(i%8),1345+470*(i//8),w,25,1,ce=1)
c.set_source_rgb(.62,.40,.08); c.rectangle(60,870,W-120,5); c.fill(); s.flush(); a=np.ndarray((H,W,4),np.uint8,s.get_data()).astype(np.float32); bg=bg*(1-a[...,3:]/255)+a[...,:3]; cv2.imwrite("../siusti/Tyrejas_Mr_Mustard_lapas.png",bg.clip(0,255).astype(np.uint8))
