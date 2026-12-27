"""DJ Jay: rekvizitai (work frames, kodas). Kiekvienas daiktas: f(c, **state), savo koordinatės, (0,0) = apačios vidurys."""
import cairo, math, random
INK=(.16,.10,.08)
def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
def fs(c,col,w=6,ink=INK):
    c.set_source_rgb(*(hx(col) if isinstance(col,str) else col)); c.fill_preserve() if w else c.fill()
    if w: c.set_source_rgb(*ink); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def poly(c,p,col,w=6): c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); fs(c,col,w)
def rr(c,x,y,w,h,r,col,lw=6):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path(); fs(c,col,lw)
def el(c,x,y,a,b,col,w=6,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(a,b); c.new_sub_path(); c.arc(0,0,1,0,2*math.pi); c.restore(); fs(c,col,w)
def ln(c,p,w=6,col=INK):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.set_source_rgb(*(hx(col) if isinstance(col,str) else col)); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def cv(c,p,w,col): c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_source_rgb(*(hx(col) if isinstance(col,str) else col)); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def tube(c,p,w,col): cv(c,p,w+10,INK); cv(c,p,w,col)
def text(c,s,x,y,z,col,bold=True):
    c.select_font_face('Inter',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(z); e=c.text_extents(s); c.move_to(x-e.width/2-e.x_bearing,y); c.set_source_rgb(*hx(col)); c.show_text(s)

def can(c,**k):                     # Floros laistytuvas (flora_09-16, nr. 9): tas pats žalias
    tube(c,[(60,-60),(130,-80),(165,-130),(205,-172)],22,'#4f9a4f')
    poly(c,[(192,-205),(236,-160),(214,-146),(178,-186)],'#3f8543')
    tube(c,[(-70,-150),(-165,-170),(-160,-40),(-72,-40)],14,'#4f9a4f')
    poly(c,[(-72,-168),(70,-168),(84,0),(-84,0)],'#58a758')
    tube(c,[(-52,-168),(-50,-250),(50,-250),(52,-168)],14,'#4f9a4f')
    el(c,0,-168,71,17,'#26502c'); ln(c,[(-48,-130),(-54,-35)],9,'#8fd08a')
def pot(c,wilt=False,plastic=False,**k):
    L='#3f8f4a' if not plastic else '#35b56a'
    for a,s in ((-70,1),(-40,1.15),(-12,1.3),(16,1.25),(44,1.1),(72,.95)):
        c.save(); c.translate(0,-95); c.rotate(math.radians(a)); el(c,0,-70*s,20,62*s,L,5); ln(c,[(0,-20),(0,-105*s)],3,'#22602f'); c.restore()
    poly(c,[(-62,-80),(62,-80),(46,0),(-46,0)],'#c8673a'); rr(c,-72,-104,144,32,8,'#dc7a47')
    if plastic: rr(c,28,-66,52,30,4,'#fff7e0',4); ln(c,[(38,-51),(70,-51)],4)
def mixer(c,wet=False,**k):
    poly(c,[(-190,-96),(190,-96),(215,0),(-215,0)],'#4a4f5e'); poly(c,[(-215,0),(215,0),(215,26),(-215,26)],'#333744')
    for i in range(5):
        x=-150+i*52; ln(c,[(x,-78),(x-4,-16)],7,'#20232c'); y=(-60,-34,-50,-26,-56)[i]; rr(c,x-17,y-9,32,18,4,'#f0e6d2',4)
    for i in range(4): el(c,118+(i%2)*46,-68+(i//2)*40,14,11,('#e8743b','#f2c14e','#7fb069','#f0e6d2')[i],4)
    if wet:
        for x,y,a,b in ((-90,-60,62,17),(20,-34,84,19),(120,-70,42,12)): el(c,x,y,a,b,'#8fd0ee',4)
        for x in (-196,-60,96,188): el(c,x,46,9,17,'#8fd0ee',4)
        for x,y in ((-10,-130),(60,-150),(150,-128)): poly(c,[(x,y-34),(x+16,y-6),(x+5,y-7),(x+12,y+24),(x-14,y-4),(x-2,y-3)],'#ffd23f',4)
def mic(c,**k):                     # pigus mikrofonas ant lankstaus stovo, oranžinė kempinė
    el(c,0,-10,66,18,'#3b3f4b'); tube(c,[(0,-20),(0,-120),(-10,-190),(-44,-232)],11,'#8b909c')
    c.save(); c.translate(-62,-262); c.rotate(math.radians(-35)); rr(c,-22,10,44,46,8,'#3b3f4b'); el(c,0,-16,38,46,'#e8743b'); 
    for x,y in ((-14,-30),(8,-36),(-4,-12),(18,-14),(-20,-6)): el(c,x,y,3,3,'#a84a1e',0)
    c.restore()
def phones(c,**k):                  # ausinės su įstrigusiu lapeliu
    tube(c,[(-98,-90),(-100,-262),(100,-262),(98,-90)],22,'#3b3f4b')
    for s in (-1,1): rr(c,s*98-34,-112,68,112,26,'#e8743b'); rr(c,s*98-34+(44 if s<0 else -8),-98,32,84,14,'#2b2e38',5)
    c.save(); c.translate(64,-212); c.rotate(math.radians(38)); el(c,0,-48,23,54,'#58a758',5); ln(c,[(0,6),(0,-84)],4,'#22602f'); c.restore()
def onair(c,on=False,**k):
    ln(c,[(-90,-120),(-90,-96)],8); ln(c,[(90,-120),(90,-96)],8)
    rr(c,-150,-100,300,100,16,'#e23b2e' if on else '#5b4a48'); rr(c,-134,-85,268,70,9,'#ff6a55' if on else '#463836',4); text(c,'ON AIR',0,-32,50,'#fff6df' if on else '#8a7774')
def oldtv(c,**k):                   # mažas senas televizorius (Ruby laida)
    ln(c,[(-20,-262),(-80,-345)],7); ln(c,[(20,-262),(86,-335)],7); rr(c,-90,-20,36,24,4,'#3b2a20'); rr(c,54,-20,36,24,4,'#3b2a20')
    rr(c,-180,-262,360,250,20,'#a4673b'); rr(c,-160,-242,254,208,24,'#2a2d36'); rr(c,-146,-228,226,180,20,'#cfe3e6',4)
    el(c,136,-200,21,21,'#f0e6d2',5); el(c,136,-142,21,21,'#f0e6d2',5)
    for i in range(4): ln(c,[(116,-96+i*16),(156,-96+i*16)],5,'#5f361b')
def big(c,**k):                     # vertikalus ekranas (apžvelgiamas klipas), ant dviejų dėžių
    rr(c,-196,-692,392,692,14,'#2a2d36'); rr(c,-180,-676,360,640,4,'#cfe3e6',4); el(c,0,-18,7,7,'#7fb069',3)
def rate(c,n=2,**k):                # įvertinimas: 5 laistytuvai ant pagaliuko-lentelės
    rr(c,-300,-150,600,150,16,'#fff3d6')
    for i in range(5):
        c.save(); c.translate(-236+i*116,-38); c.scale(.27,.27)
        if i<n: can(c)
        else:
            for f in ('#d8cbb0',): poly(c,[(-72,-168),(70,-168),(84,0),(-84,0)],f,12); tube(c,[(60,-60),(130,-80),(165,-130),(205,-172)],18,f); tube(c,[(-52,-168),(-50,-250),(50,-250),(52,-168)],12,f)
        c.restore()
