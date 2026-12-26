from jay_props import *
import jay_props as J
import cairo, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
def surf(w=W,h=H): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); return s,cairo.Context(s)
def at(c,f,x,y,s=1,rot=0,flip=False,**k): c.save(); c.translate(x,y); c.scale(-s if flip else s,s); c.rotate(math.radians(rot)); f(c,**k); c.restore()
def path(c,p,col,w=6):              # p: [(x,y) start, (c1,c2,end)...]
    c.move_to(*p[0]); [c.curve_to(*a,*b,*e) for a,b,e in p[1:]]; c.close_path(); fs(c,col,w)
def shadow(c,x,y,a,b): c.save(); c.translate(x,y); c.scale(a,b); c.arc(0,0,1,0,2*math.pi); c.restore(); c.set_source_rgba(.10,.16,.16,.38); c.fill()
# ---------- daiktai v2
def can(c,**k):
    tube(c,[(70,-55),(170,-70),(210,-190),(300,-262)],24,'#4f9a4f'); poly(c,[(276,-300),(348,-262),(320,-226),(262,-262)],'#3f8543')
    for i in range(3): el(c,301+i*13,-270+i*10,3.5,3.5,'#1f4a26',0)
    tube(c,[(-84,-140),(-205,-190),(-200,-20),(-92,-40)],18,'#4f9a4f')
    path(c,[(-66,-172),((-130,-140),(-128,-20),(-78,0)),((-30,8),(30,8),(78,0)),((128,-20),(130,-140),(66,-172)),((30,-178),(-30,-178),(-66,-172))],'#58a758')
    tube(c,[(-56,-172),(-76,-300),(76,-300),(56,-172)],18,'#4f9a4f'); el(c,0,-172,67,16,'#26502c'); cv(c,[(-82,-120),(-98,-90),(-98,-55),(-84,-30)],10,'#8fd08a')
def drop(c,x,y,z): path(c,[(x,y-z*1.8),((x+z,y-z*.4),(x+z,y+z),(x,y+z)),((x-z,y+z),(x-z,y-z*.4),(x,y-z*1.8))],'#7cc4e8',4)
def spark(c,x,y,a,z=1):
    c.save(); c.translate(x,y); c.rotate(math.radians(a)); c.scale(z,z); p=[(0,0),(-9,-20),(8,-28),(-5,-56)]; ln(c,p,15,INK); ln(c,p,7,'#ffe14d'); c.restore()
def puff(c,x,y,z): 
    path(c,[(x-30*z,y+14*z),((x-54*z,y+8*z),(x-44*z,y-24*z),(x-22*z,y-20*z)),((x-16*z,y-46*z),(x+22*z,y-44*z),(x+22*z,y-18*z)),((x+48*z,y-20*z),(x+50*z,y+14*z),(x+26*z,y+14*z)),((x+10*z,y+24*z),(x-14*z,y+24*z),(x-30*z,y+14*z))],'#b9b4ad',5)
def mixer(c,state='dry',fx=True,**k):
    poly(c,[(-190,-124),(190,-124),(222,0),(-222,0)],'#4a5062'); poly(c,[(-222,0),(222,0),(222,46),(-222,46)],'#30343f')
    for x in (-196,196): el(c,x,23,6,6,'#8b909c',4)
    for i in range(3):
        x=-160+i*42; ln(c,[(x,-104),(x-5,-22)],7,'#17191f'); y=(-84,-48,-66)[i]; rr(c,x-18,y-10,32,20,4,'#f0e6d2',4)
    c.save(); c.translate(-18,-22); c.rotate(math.radians(24)); ln(c,[(0,0),(0,-92)],15,INK); ln(c,[(0,-4),(0,-90)],6,'#a9afbb'); el(c,0,-104,17,17,'#f2c14e',5); c.restore()
    if fx and state!='dry':
        w='#7cc4e8'             # plona, netaisyklinga bala, penki ploni varvekliai
        for x,l,z in ((-150,70,5),(-112,104,7),(-58,58,4),(-20,88,6),(24,46,4)): ln(c,[(x,-12),(x,l)],z*2+7,INK); ln(c,[(x,-16),(x,l)],z*2,w); drop(c,x,l+26,z)
        path(c,[(-186,-58),((-176,-78),(-140,-66),(-122,-80)),((-96,-98),(-84,-70),(-62,-66)),((-40,-62),(-24,-84),(4,-70)),((30,-58),(14,-40),(40,-34)),((66,-26),(52,-8),(30,-12)),((8,-16),(2,0),(-18,-4)),((-40,-8),(-52,-26),(-76,-14)),((-98,-2),(-116,-18),(-134,-8)),((-160,2),(-196,-26),(-186,-58))],w,4)
        cv(c,[(-160,-56),(-146,-68),(-126,-62),(-116,-70)],5,'#e3f5fc'); cv(c,[(-30,-58),(-16,-66),(-4,-62),(4,-56)],5,'#e3f5fc')
    el(c,112,-48,80,46,'#1d1f26')
    if state!='short': path(c,[(48,-54),((50,-128),(174,-128),(176,-54)),((160,-22),(64,-22),(48,-54))],'#e23b2e'); cv(c,[(72,-76),(82,-98),(104,-106),(122,-106)],8,'#ff9384')
    else:                         # spyruoklė nuo pagrindo iki mygtuko
        for i in range(7):
            x,y=112+i*2.6,-56-i*17; c.save(); c.translate(x,y); c.rotate(.18); c.scale(34,11); c.arc(0,0,1,0,2*math.pi); c.restore(); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke()
            c.save(); c.translate(x,y); c.rotate(.18); c.scale(34,11); c.arc(0,0,1,0,2*math.pi); c.restore(); c.set_source_rgb(*hx('#c3c8d2')); c.set_line_width(7); c.stroke()
        c.save(); c.translate(134,-182); c.rotate(math.radians(12)); path(c,[(-64,0),((-62,-74),(62,-74),(64,0)),((48,24),(-48,24),(-64,0))],'#e23b2e'); cv(c,[(-40,-22),(-30,-42),(-10,-50),(6,-50)],8,'#ff9384'); c.restore()
        if fx:
            for x,y,a,z in ((40,-40,-40,1.25),(190,-50,40,1.25),(44,-100,-14,1.0),(-192,-70,-52,1.15)): spark(c,x,y,a,z)
            puff(c,-150,-176,.8); puff(c,-118,-246,1.05)
def mic(c,**k):                     # senas radijo mikrofonas: lygi oranžinė kempinė šakutėje
    el(c,0,-10,76,20,'#3b3f4b'); tube(c,[(0,-20),(0,-80),(0,-130),(0,-186)],15,'#8b909c')
    c.save(); c.translate(0,-250); c.rotate(math.radians(16)); tube(c,[(-74,-20),(-80,96),(80,96),(74,-20)],13,'#3b3f4b')
    rr(c,-58,-104,116,178,56,'#e8743b'); rr(c,-62,-26,124,24,5,'#3b3f4b',5); cv(c,[(-34,-58),(-30,-80),(-14,-88),(0,-88)],8,'#f7a678')
    for s in (-1,1): el(c,s*72,-14,13,13,'#c3c8d2',5)
    c.restore()
def phones(c,leaf='up',**k):
    tube(c,[(-98,-90),(-104,-272),(104,-272),(98,-90)],22,'#3b3f4b')
    for s in (-1,1): rr(c,s*100-41,-132,82,136,32,'#e8743b'); rr(c,s*100-41+(50 if s<0 else -10),-114,42,100,18,'#2b2e38',5)
    L=(38,) if leaf=='up' else (158,)
    for i,a in enumerate(L):
        c.save(); c.translate(62,-218); c.rotate(math.radians(a)); el(c,0,-50,24,56,'#58a758' if (len(L)==1 or i==1) else '#a9cfa2',5); ln(c,[(0,6),(0,-88)],4,'#22602f'); c.restore()
def lf(c,x,y,a,l,w,col,sag=0):
    c.save(); c.translate(x,y); c.rotate(math.radians(a)); path(c,[(0,0),((-w*.8,-l*.2),(-w*1.3+sag,-l*.98),(sag,-l)),((w*1.3+sag,-l*.98),(w*.8,-l*.2),(0,0))],col,6); cv(c,[(0,-6),(0,-l*.35),(sag*.5,-l*.65),(sag*.85,-l*.84)],4,'#22602f' if col[1]<'8' else '#7c7a2c'); c.restore()
def pot(c,thirsty=False,**k):       # tikras: stiebas, lapai skirtinguose aukščiuose; ištroškęs = tas pats augalas nulinkęs
    if not thirsty:
        tube(c,[(0,-90),(10,-170),(-14,-230),(4,-320)],10,'#7a5a34')
        for x,y,a,l,w,g in ((2,-140,-82,118,34,18),(4,-168,72,132,36,-20),(-2,-222,-58,136,38,20),(-2,-250,50,120,34,-14),(4,-312,-24,112,32,10),(4,-314,26,104,30,-8)): lf(c,x,y,a,l,w,('#3f8f4a','#4a9c50')[l%4==0],g)
    else:
        tube(c,[(0,-90),(4,-190),(40,-290),(112,-222)],10,'#7a5a34')
        for x,y,a,l,w,g in ((2,-140,-150,112,28,-10),(4,-168,142,120,28,12),(20,-226,-166,128,30,-8),(48,-256,160,112,28,8),(108,-226,196,112,28,-8),(110,-224,150,98,26,8)): lf(c,x,y,a,l,w,('#a3a24a','#8f9a48')[l%4==0],g)
    poly(c,[(-62,-80),(62,-80),(46,0),(-46,0)],'#c8673a'); rr(c,-72,-104,144,32,7,'#dc7a47'); ln(c,[(18,-66),(8,-46),(20,-28)],4,'#7d3a1c')
def plastic(c,wet=False,**k):       # plastikinis: vienodi lapai, blizgesys, siūlė, didelė kaina
    tube(c,[(0,-90),(0,-160),(0,-220),(0,-290)],9,'#168a48')
    for y in (-128,-196,-264):
        for d in (-1,1): el(c,d*66,y,60,29,'#2fc46f',6); ln(c,[(d*12,y),(d*112,y)],4,'#168a48'); ln(c,[(d*66-22,y-14),(d*66+18,y-14)],9,'#d6ffe5')
    el(c,0,-318,29,34,'#2fc46f',6); ln(c,[(-9,-332),(-9,-312)],9,'#d6ffe5')
    rr(c,-64,-104,128,104,10,'#f4f1ea'); ln(c,[(0,-100),(0,-4)],4,'#c9c2b4'); ln(c,[(-46,-82),(-46,-24)],9,'#ffffff')
    ln(c,[(40,-120),(98,-66)],4); c.save(); c.translate(98,-66); c.rotate(math.radians(8)); poly(c,[(-46,14),(0,-10),(46,14),(46,104),(-46,104)],'#ffd23f'); el(c,0,12,7,7,'#f4efe4',4)
    for i,w in enumerate((6,3,8,3,5,8,3)): ln(c,[(-30+i*10,44),(-30+i*10,86)],w)
    c.restore()
    if wet:
        drop(c,97,52,13)
        for x,y in ((-96,-222),(-52,-150),(60,-222),(112,-150)): path(c,[(x,y-20),((x+12,y-4),(x+12,y+11),(x,y+11)),((x-12,y+11),(x-12,y-4),(x,y-20))],'#7cc4e8',4)
TVS=(-166,-262,300,216)             # ekrano langas
def oldtv(c,img=None,**k):
    ln(c,[(-24,-290),(-112,-392)],8); ln(c,[(16,-290),(48,-352),(92,-346)],8); el(c,-114,-396,20,17,'#c9cdd6',5)
    rr(c,-150,-22,44,30,4,'#3b2a20'); rr(c,106,-22,44,30,4,'#3b2a20'); rr(c,-196,-294,392,282,26,'#a4673b'); rr(c,-180,-278,328,248,34,'#2a2d36')
    x,y,w,h=TVS; c.save(); c.move_to(x+14,y+6); c.curve_to(x+w*.3,y-8,x+w*.7,y-8,x+w-14,y+6); c.curve_to(x+w+8,y+h*.3,x+w+8,y+h*.7,x+w-14,y+h-6); c.curve_to(x+w*.7,y+h+8,x+w*.3,y+h+8,x+14,y+h-6); c.curve_to(x-8,y+h*.7,x-8,y+h*.3,x+14,y+6); c.close_path()
    p=c.copy_path(); c.set_source_rgb(*hx('#cfe3e6')); c.fill_preserve(); c.clip()
    if img is not None: paste(c,img,x-8,y-8,w+16,h+16)
    c.restore(); c.append_path(p); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    el(c,171,-222,20,20,'#f0e6d2',5); ln(c,[(171,-222),(180,-235)],6); c.save(); c.translate(172,-150); c.rotate(.35); rr(c,-11,-15,22,30,4,'#f0e6d2',4); c.restore()
    for i in range(3): ln(c,[(160,-90+i*18),(184,-90+i*18)],5,'#5f361b')
def big(c,img=None,**k):            # storas senas televizorius, paverstas ant šono; antena kyšo į šoną
    ln(c,[(196,-430),(282,-486)],8); ln(c,[(196,-390),(262,-372),(270,-330)],8); el(c,286,-489,17,15,'#c9cdd6',5)
    for y in (-560,-130): rr(c,-222,y,26,46,4,'#2c2f28')
    rr(c,-198,-700,396,690,24,'#8c9468'); rr(c,-180,-682,360,592,34,'#2a2d36')
    x,y,w,h=-160,-662,320,552; c.save(); c.move_to(x+8,y+14); c.curve_to(x+w*.3,y-6,x+w*.7,y-6,x+w-8,y+14); c.curve_to(x+w+6,y+h*.3,x+w+6,y+h*.7,x+w-8,y+h-14); c.curve_to(x+w*.7,y+h+6,x+w*.3,y+h+6,x+8,y+h-14); c.curve_to(x-6,y+h*.7,x-6,y+h*.3,x+8,y+14); c.close_path()
    p=c.copy_path(); c.set_source_rgb(*hx('#cfe3e6')); c.fill_preserve(); c.clip()
    if img is not None: paste(c,img,x-6,y-6,w+12,h+12); c.set_source_rgba(.75,.9,1,.10); c.paint()
    c.restore(); c.append_path(p); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    el(c,-132,-50,24,24,'#f0e6d2',5); ln(c,[(-132,-50),(-116,-62)],6); el(c,-70,-50,15,15,'#f0e6d2',5)
    for i in range(5): ln(c,[(40+i*24,-68),(40+i*24,-32)],5,'#5d6444')
    for a,b,q in ((-160,-700,-38),(160,-700,38)): c.save(); c.translate(a,b); c.rotate(math.radians(q)); rr(c,-26,-52,52,100,2,'#d3d6dd',4); c.restore()
def onair(c,on=False,**k):
    ln(c,[(-90,-124),(-90,-96)],8); ln(c,[(90,-124),(90,-96)],8)
    rr(c,-150,-100,300,100,16,'#e02a1e' if on else '#4d3f3e'); rr(c,-134,-85,268,70,9,'#ff4a36' if on else '#382d2d',4); text(c,'ON AIR',0,-32,50,'#ffffff' if on else '#655454')
def rate(c,n=2,**k):                # per visą plotį, dviem eilėmis
    rr(c,-470,-640,940,640,22,'#fff3d6',8)
    for i,(x,y) in enumerate(((-318,-370),(-22,-370),(274,-370),(-172,-80),(124,-80))):
        c.save(); c.translate(x-22,y); c.scale(.60,.60)
        if i<n: can(c)
        else:
            c.push_group(); can(c); m=c.pop_group(); c.set_source_rgb(*hx('#d9ccaa')); c.mask(m)
        c.restore()
_k=[]
def paste(c,im,x,y,w,h):
    k=max(w/im.width,h/im.height); im=im.resize((math.ceil(im.width*k),math.ceil(im.height*k)),Image.LANCZOS); l=(im.width-w)//2; im=im.crop((l,0,l+w,h)).convert('RGBA')
    a=np.array(im)[...,[2,1,0,3]].copy(); _k.append(a); s=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,w,h); c.set_source_surface(s,x,y); c.paint()
# ---------- vaizdai ekranuose
F=lambda z:ImageFont.truetype(subprocess.run("fc-match -f '%{file}' 'Inter:style=ExtraBold'",shell=True,capture_output=True,text=True).stdout,z)
def news(p,box):                    # viena stambi antraštė vietoj trijų eilučių
    im=Image.open(p).convert('RGB').crop(box).resize((948,560),Image.LANCZOS); o=Image.new('RGB',(948,696),'#c01f25'); o.paste(im,(0,0)); d=ImageDraw.Draw(o)
    t='UPTIMEZ EXPLODED'; f=F(74); d.text((474-d.textlength(t,font=f)/2,562),t,font=f,fill='white'); return o
CL=Image.open('f/clip_k0.png').convert('RGB').crop((15,33,285,508)); PAM=Image.open('f/clip_k8.png').convert('RGB').crop((15,33,285,508))
BOOM=news('f/clip_g3.7.png',(0,166,406,406)); FIC=news('f/clip_g5.8.png',(0,166,406,406))
# ---------- studija
WALL='#e0bf9c'; SURF='#6fa39d'; EDGE='#46736e'
def tray(c,x,y,r=0,egg=False):
    c.save(); c.translate(x,y); c.rotate(math.radians(r)); rr(c,-104,-138,208,276,12,'#aeaaa0',6)
    for i in range(3):
        for j in range(4): el(c,-66+i*66,-100+j*67,26,26,'#837f76',5); el(c,-66+i*66,-90+j*67,15,12,'#9d998f',0)
    if egg: el(c,0,-104,23,29,'#fbf0dc',5); cv(c,[(-9,-112),(-6,-122),(0,-124),(3,-124)],5,'#ffffff')
    c.restore()
def wall(c,trays=True,shelf=True):
    c.set_source_rgb(*hx(WALL)); c.paint(); poly(c,[(-10,1500),(1090,1500),(1090,1930),(-10,1930)],'#6b5140')
    if trays:
        for x,y,r in ((650,500,0),(870,500,0),(650,788,0),(870,788,0),(650,1076,0),(874,1080,5)): tray(c,x,y,r,(x,y)==(870,500))
    if not shelf: return
    rr(c,30,640,430,28,5,'#8a5733'); 
    for x in (80,410): poly(c,[(x-9,668),(x+9,668),(x+9,712),(x-9,712)],'#5f3a20',5)
def desk(c):                        # senos durys ant dviejų ožių
    for x in (190,890):
        for d in (-1,1): poly(c,[(x+d*30-16,1520),(x+d*30+16,1520),(x+d*120+16,1930),(x+d*120-16,1930)],'#b98a52')
        rr(c,x-104,1700,208,34,4,'#a47640')
    poly(c,[(24,1398),(1056,1398),(1092,1486),(-12,1486)],SURF); rr(c,-20,1486,1120,56,4,EDGE)
    poly(c,[(70,1412),(470,1412),(456,1472),(44,1472)],'#7db0aa',4); poly(c,[(560,1412),(960,1412),(984,1472),(570,1472)],'#7db0aa',4)
    rr(c,1002,1414,30,58,5,'#c99a3e',5); el(c,1017,1434,12,12,'#f0c869',5)
def ghost(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.push_group(); g='#f3e8da'
    poly(c,[(-150,0),(-140,-215),(-70,-262),(70,-262),(140,-215),(150,0)],g,5); el(c,0,-405,135,160,g,5); c.pop_group_to_source(); c.paint_with_alpha(.9); text(c,'JAY',0,-120,50,'#7a5a44'); c.restore()
def front(c,state='dry'):
    for x,a in ((150,84),(440,250),(768,56),(908,52)): shadow(c,x,1462 if x!=440 else 1482,a+12,13)
    at(c,mixer,440,1436,1.08,state=state); at(c,mic,150,1466,1.0); at(c,pot,775,1464,.66,thirsty=True,flip=True); at(c,plastic,905,1464,.62)
def lamp(c,on): at(c,onair,760,338,.92,on=on)
if __name__=='__main__':
    s,c=surf(); wall(c); desk(c); s.write_to_png('01_studija_darbinis.png')
    s,c=surf(); wall(c); at(c,oldtv,245,642,1.0,img=BOOM); lamp(c,False); at(c,big,752,1214,.90,rot=2,img=CL); ghost(c,345,1440,1.2); desk(c); front(c); s.write_to_png('kadras_platus.png')
    s,c=surf(); c.save(); c.translate(-62,-250); c.scale(2.42,2.42); wall(c); at(c,oldtv,245,642,1.0,img=FIC); c.restore(); s.write_to_png('kadras_tv.png')
    # K4: tas pats stalas, ta pati eilė (pultas kairėje, augalas dešinėje)
    s,c=surf(); wall(c,False,False); tray(c,860,330,0,True); tray(c,1090,330); tray(c,860,620); tray(c,1090,620); at(c,onair,372,470,2.0)
    poly(c,[(-10,1090),(1090,1090),(1090,1520),(-10,1520)],SURF); rr(c,-20,1520,1120,110,4,EDGE); poly(c,[(-10,1630),(1090,1630),(1090,1930),(-10,1930)],'#6b5140')
    shadow(c,400,1470,410,34); shadow(c,862,1392,84,17); at(c,pot,862,1390,.95,thirsty=True); at(c,mixer,390,1390,1.62,state='short')
    c.push_group(); poly(c,[(640,575),(700,520),(1100,600),(1100,740),(715,650),(665,650)],'#f3e8da',6); c.pop_group_to_source(); c.paint_with_alpha(.95)
    ST=((474,446,13),(462,410,9),(452,372,11),(442,330,7),(484,482,8),(436,292,5))
    for q in (0,1):
        for x0,x1,w in ST: cv(c,[(x0,806),(x0-22,880),(x1+4,1000),(x1,1252+(x1%3)*14)],w+(8 if q==0 else 0),INK if q==0 else '#7cc4e8')
    for x,a in ((288,-58),(322,-30),(372,-12),(420,14),(470,34),(505,56)): 
        c.save(); c.translate(x,1286); c.rotate(math.radians(a)); path(c,[(-9,0),((-7,-26),(-3,-44),(0,-62)),((5,-42),(9,-24),(9,0)),((4,5),(-4,5),(-9,0))],'#7cc4e8',4); c.restore()
    for x,y,z in ((238,1206,9),(270,1160,7),(330,1188,7),(520,1190,8),(560,1232,9),(400,1176,6),(300,960,7),(398,930,6)): drop(c,x,y,z)
    at(c,can,860,790,1.0,rot=40,flip=True)
    s.write_to_png('kadras_001_stambus.png')
    # lapai
    def lab(c,n,x,y,z=23): c.select_font_face('Inter',0,1); c.set_font_size(z); c.move_to(x,y); c.set_source_rgb(.15,.12,.1); c.show_text(n)
    IT=[('1. Laistytuvas',can,.78,{},-25),('2. Pultas, sausas',mixer,.8,{},0),('3. Pultas, šlapias',mixer,.8,{'state':'wet'},0),('4. Pultas, iššoko mygtukas',mixer,.8,{'state':'short'},0),
        ('5. Tikras augalas',pot,.82,{},0),('6. Tikras, ištroškęs',pot,.82,{'thirsty':True},-20),('7. Plastikinis augalas',plastic,1.0,{},-15),('8. Plastikinis, šlapias: nepakinta',plastic,1.0,{'wet':True},-15),
        ('9. Mikrofonas',mic,1.0,{},0),('10. Ausinės',phones,1.0,{},0),('11. Lapelis nulinkęs',phones,1.0,{'leaf':'down'},0),('12. Klipo ekranas: TV ant šono',big,.49,{},-20),
        ('13. Senas televizorius',oldtv,.84,{},0),('14. ON AIR, užgesusi / dega',None,0,{},0),('15. Įvertinimas 2 iš 5',rate,.41,{},0)]
    S,c=surf(1680,1880); c.set_source_rgb(*hx('#f4efe4')); c.paint()
    B,k=surf(1680,1880); k.set_source_rgb(1,1,1); k.paint()
    for i,(n,f,z,st,ox) in enumerate(IT):
        x,y=(i%4)*420,(i//4)*470
        for q,g in ((c,0),(k,1)):
            lab(q,n,x+20,y+36)
            if g: q.push_group()
            if f: at(q,f,x+210+ox,y+(425 if f is not mixer else 330),z,**st)
            else: at(q,onair,x+210,y+225,1.0); at(q,onair,x+210,y+385,1.0,on=True)
            if g: m=q.pop_group(); q.set_source_rgb(0,0,0); q.mask(m)
    S.write_to_png('rekvizitai_v1.png'); B.write_to_png('siluetai.png')
    s,c=surf(); wall(c,True,False); at(c,rate,540,1240,.98); s.write_to_png('kadras_ivertinimas.png')
    o=Image.new('RGB',(2145,1140),'#f4efe4'); d=ImageDraw.Draw(o)
    for i,(f,n) in enumerate((('kadras_001_stambus.png','D. 0:01, vanduo į pultą'),('kadras_platus.png','B. Platus'),('kadras_tv.png','C. Televizorius'),('kadras_ivertinimas.png','E. Įvertinimas'),('01_studija_darbinis.png','A. Tuščia studija'))):
        im=Image.open(f).convert('RGB'); x=20+i*425; o.paste(im.resize((400,711),Image.LANCZOS),(x,60)); d.text((x,20),n,font=F(25),fill='#222'); o.paste(im.resize((152,270),Image.LANCZOS),(x+124,840))
    d.text((20,805),'Telefono dydžiu:',font=F(22),fill='#777'); o.save('studija_kadrai_v1.png')
    for fn,L in (('02_rekvizitai_A_darbinis.png',[(can,.9,{},-25),(mixer,.95,{},0),(mixer,.95,{'state':'short','fx':False},0),(mic,1.05,{},0),(pot,1.05,{},0),(pot,1.05,{'thirsty':True},-20)]),
                 ('03_rekvizitai_B_darbinis.png',[(plastic,1.15,{},-20),(phones,1.1,{},0),(oldtv,.95,{},0),(big,.62,{},-20)])):
        n=3 if len(L)==6 else 2; w=520; S,c=surf(w*n,1040); c.set_source_rgb(*hx('#e9e4da')); c.paint()
        for i,(f,z,st,ox) in enumerate(L): at(c,f,w*(i%n)+w/2+ox,(i//n)*520+(470 if f is not mixer else 400),z,**st)
        S.write_to_png(fn)
