"""Going Down, trečias pataisymas: virvė iki kirpimo PRIRIŠTA prie Pam stalo (kaip „One Sip“ v3).  Viršuje patikra_4/pataisymai_4b.py; nei jis, nei s4/gd_film.py neliečiami.
   . /tmp/cv/env.sh; OW=540 python3 pataisymai_4c.py OUT.mkv a-b | python3 pataisymai_4c.py LAPAS.png t,t,t        (tos pačios komandos);  OFFC=1,2,3 išjungia blokus
   Importuojant: G=pataisymai_4c.G, G.frame(n)"""
import sys,os; A4="/home/claude/ag/heist/serijos/"; sys.path[:0]=[A4+"patikra_4",A4+"s3/v3"]
import pataisymai_4b as P4b,os3c_virve as V3,cv2,numpy as np; G,K4,b,P4=P4b.G,P4b.K4,P4b.b,P4b.P4
OFFC={int(x) for x in os.environ.get("OFFC","").split(",") if x}
# 1. iš jos kairio kumščio virvė eina per stalo kraštą žemyn į mazgą prie stalo kojos; laisvo išsiūrusio galo prieš kirpimą nėra, po kirpimo trumpas galas lieka pririštas   0,0-1,06 s ir mažoji Pam lange
UOD={1:[(548,672),(560,668),(566.4,660),(569.2,652),(571,643),(640,643),(640,730),(548,730)],2:[(1308-870,672),(1318-870,669),(1324.6-870,661),(1328.6-870,652),(1331-870,643),(1400-870,643),(1400-870,730),(1308-870,730)]}
KUM={1:[(500,590),(560,590),(572,612),(571.5,640),(569.4,652),(566.4,661),(559,669.4),(545,674),(500,674)],2:[(1262-870,590),(1322-870,590),(1334-870,612),(1332.6-870,640),(1329-870,652),(1325-870,661.5),(1318-870,670),(1306-870,674),(1262-870,674)]}
if 1 not in OFFC:
    pam2_=K4.pam2
    def pam2(n):
        p=pam2_(n).copy(); m=np.zeros(p.shape[:2],np.float32); cv2.fillPoly(m,[np.int32(np.float32(UOD[n])*16)],1.,cv2.LINE_AA,4); return p*(1-m)[...,None]
    K4.pam2=pam2; shot_=K4.pamshot
    def pamshot(n,loose=0):
        im=shot_(n,loose).astype(np.float32); x0=375 if n==1 else 275; k=1.98; X=lambda x,y:(600+(x-x0)*k,420+(y-160)*k); ex,ey=X(566,661) if n==1 else X(455,661)
        o=im.copy(); im=V3.sukta_virve(im,[(ex-250,2010),(ex-130,1850),(ex+78,ey+190),(ex-26,ey-22)],galas=20); m=np.zeros(im.shape[:2],np.float32); cv2.fillPoly(m,[np.int32(np.float32([X(*q) for q in KUM[n]])*16)],1.,cv2.LINE_AA,4); m=m[...,None]; return (im*(1-m)+o*m).clip(0,255).astype(np.uint8)
    K4.pamshot=G.pamshot=pamshot
    win_=K4.pamwin
    def pamwin(im,act=True):
        o=im.copy(); im=win_(im,act); X0,Y0=G.CX[0]+82+(440-275)*.215,G.RY[0]+30+(640-160)*.215
        def f(c):
            for w,col in ((5.0,G.INK),(3.0,(.80,.62,.37))): c.new_path(); c.move_to(X0,Y0); c.curve_to(X0+6,Y0+14,X0-2,Y0+30,X0-20,Y0+50); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
        s=b.win(im,0,0) if hasattr(b,"win") else K4.win(im,0,0); q=K4._pt(im.copy(),f)[s]; im[s]=q if act else im[s]; return im
    K4.pamwin=G.pamwin=pamwin
# 2. puodelis tuščias: kava išsiliejo „One Sip“ serijoje   1,06-23,1 s
if 2 not in OFFC:
    cup_=b.cup
    def cup(im,x,y):
        im=cup_(im,x,y)
        def f(c): c.save(); c.translate(x,y-26.6); c.scale(1,.27); c.arc(0,0,11.9,0,7); c.restore(); c.set_source_rgb(.74,.55,.20); c.fill_preserve(); c.save(); c.clip(); c.rectangle(x-13,y-31,7.5,9); c.set_source_rgb(.55,.39,.13); c.fill(); c.rectangle(x+4.6,y-31,3.2,9); c.set_source_rgb(.95,.80,.42); c.fill(); c.restore()
        return K4._pt(im,f)
    b.cup=cup
if __name__=="__main__": import textwrap; exec(textwrap.dedent(open(P4._src).read().split('if __name__=="__main__":')[1]),G.__dict__)
