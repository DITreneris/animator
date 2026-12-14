"""Layer order for the 504-frame rough. Lettering is always drawn after the world."""
import math,cairo
import stage as S,actors as C,objects as O,transfer as T,world as W,business as B,graphics as G
from stage import rr,ln,oval,path,tube,local,INK,NAVY
from blocking import *
from business import track,grip_back,grip_front,COOL,HEM,LINEN
from objects import mark
def prepare(p):
    f=p['frame']
    if not 30<=f<459:return
    p['blink_e']=f in [61,62,136,137,215,216,248,249,321,322,377,378,431,432]
    p['blink_h']=f in [38,39,162,163,364,365]
    p['egaze']=at(f,{30:-17,51:-20,90:-19,99:-8,113:-14,125:-16,147:-22,164:-18,184:-15,185:-15,219:-22,248:-7,261:6,277:-10,294:-23,310:-11,320:-23,413:-23,425:-17,448:-23})
    if 144<=f<=179:
        p['op']=at(f,{144:.15,147:.42,149:0,153:.86,158:.12,161:.48,165:.09,168:.68,174:1,179:.22})
    if f<37:p['op']=.42*(1-t(f,32,36))
    lean=t(f,144,157)*(1-t(f,208,225));step=t(f,237,247);z=math.sin(pi*step)
    p['feet_plan']=[(135-19*lean-14*step+12*t(f,248,267),lean,26*z),
                    (226+18*lean-6*step,lean,13*sin(t(f,241,250)*pi))]
def base(p):
    T.base(p,'scene')
def back(p,skip=()):
    for k in p['j']:
        if k not in skip:
            C.sleeve(p,k)
            if k=='E.L' and 31<=p['frame']<=60:C.brace(p)
            else:C.ball(p,k)
def food(p):
    f=p['frame'];deg=float(p['row']['tray_deg'])
    S.board(deg)
    for i in (-1,1):
        a,b=S.platepos(deg,i);S.plate(a,b)
        with local(a,b):
            track(p,'P1' if i<0 else 'P2','board')
            if i<0 and f>=60:
                S.pasta(deg+30*(1-t(f,60,64)))
                p['pasta']='P1 + tongs' if f<=63 else 'P1'
            if i>0 and f>=112:
                num=sum(f>=drop for drop in (194,202,208))
                S.cable(deg,num>0,num,plug=f>=118)
                p['cable']='P2 + tongs' if f==112 else ('P2 coil' if f<118 else 'P2 plug out')
                if 113<=f<=117:
                    z=t(f,113,118)
                    with local(24,-6,(-68+68*z),.32+.68*z,.32+.68*z):
                        tube([(0,0),(24,17,42,-7,57,0)],'#ef332d',10,'#47151c',2)
                        rr(55,-9,29,18,4,'#303a4d',INK,2.4)
                        rr(84,-7,14,14,1,'#c8d6dd',INK,2.5)
def kitchen(p):
    f=p['frame']
    S.island()
    if f<415:S.ram_module();mark(p,'RAM','ledge')
    if f<406:S.short_grater();mark(p,'grater','ledge')
    if f<379:S.left_fork();mark(p,'fork_l','counter')
    if f<305:S.right_fork();mark(p,'fork_r','counter')
    S.pan();S.tongs_rest()
    if f<40:
        with local(406,997,0,.68,.365):S.pasta(0)
        p['pasta']='pan'
    if f>=158:
        S.parked_tongs();mark(p,'tongs','rest')
    if f<165 or f>=216:
        S.season() if f<165 else S.season(0)
        mark(p,'shaker','ledge')
    S.bowl()
    if f<92:p['cable']='prep bowl'
    if f<65:S.folded_cloth();mark(p,'napkin','ledge')
    if f<305:S.candle()
    food(p)
def pasta(p):
    f=p['frame'];x,y=p['tip']
    if 40<=f<60:
        # Keep a single bunch attached to the jaws. Its footprint broadens just before landing.
        u=t(f,40,47);down=t(f,53,60)
        a,b=between((406,997),(x,y+41),u)
        a,b=between((a,b),(390,1240),down)
        with local(a,b,0,.68+.32*u,.365+.635*u):
            S.pasta(-15+30*u+15*down)
        if f>41:
            for i in (-17,-2,16):
                tube([(a+i,b+8),(a+i+22,b+37-19*down,a+i-23,b+57-24*down,a+i+4,b+65-36*down)],'#ffcd29',5.5,'#b65518',2)
        p['pasta']='tongs'
    if 42<=f<64:
        ax,ay=(a,b) if f<60 else (390,1233)
        for i in [-8,2,11]:
            tube([(x+i,y-5),(x+i-20,y+8,ax+i+18,ay-33,ax+i,ay-16)],'#ffd434',5,'#a85e24',2)
def lead(p):
    f=p['frame']
    if not 92<=f<=112:return
    if f<96:p['cable']='tongs, concealed';return
    x,y=p['tip']
    if f<112:p['cable']='tongs'
    u=t(f,96,105);v=t(f,103,112)
    xx,yy=between((640,993),(x, y+57),u)
    xx,yy=between((xx,yy),(690,1234),v)
    if f<105:
        tube([(640,994),(641-57*u,938-54*u,x-32,y-17,x,y)],'#ff3c28',13,'#6a1721',3)
    if 98<=f<112:
        with local(xx,yy,0,.19+.81*u,.24+.76*u):S.cable(22*(1-v),False,0,False)
    tube([(x,y-8),(x+40,y+22,x-28,yy-32,xx+9,yy-7)],'#f23d27',14,'#5b161c',3)
    ln([(x-2,y-6),(x+32,y+21,x-35,yy-33,xx+6,yy-8)],'#ff8d72',2.4)
def held_tool(p):
    f=p['frame'];a=p['tong_angle']
    C.sleeve(p,'A.L')
    pasta(p);lead(p)
    grip_back(p,'A.L',a,.88);seam.jaws(p);grip_front(p,'A.L',a,.88)
    mark(p,'tongs','A.L' if f<157 else 'rest + A.L')
    if 91<=f<=98:
        with local(640,1046,0,.916,1):
            path([(-63,-53),(-56,-10,-32,-1,-21,2),(21,2),(32,-1,56,-10,63,-53),
                 (55,-40,-55,-40,-63,-53)],S.hor(-57,60,'#14737d','#61bfbc','#04717a'),INK,4)
            ln([(-62,-53),(-48,-34,48,-34,62,-53)],'#bffff7',5)
def cloth_patch(a,b,c,d,fold=14):
    x,y=a;r,s=b;u,v=c;l,m=d
    path([(x,y),((x+r)/2,y+fold,r-26,s-7,r,s),(u,v),
          (u-32,v+12,l+38,m-15,l,m)],LINEN,INK,7)
    ln([(l+4,m-14),(l+32,m-26,u-33,v,u-4,v-14)],HEM,8)
    for t0 in [.28,.75]:
        aa=between(a,b,t0);bb=between(d,c,t0)
        ln([between(aa,bb,.18),between(aa,bb,.72)],'#c6d6e0',5)
def bib(p):
    f=p['frame'];x,y,a=p['h']
    collar=fromlocal((x,y),a,(-7,116));x,y=collar
    if f==227:collar=(177,844)
    hang=at(184 if f==185 else f,{89:140,134:151,151:141,166:122,198:124,219:128})
    bot=(x-59,y+hang);end=(x+80,y+hang-3)
    if f>=210:
        end=between(end,(265,978),t(f,210,219))
        if f>=219:
            end=p['j']['A.R'][2];bot=between(bot,(x-26,y+110),t(f,219,227))
    l=fromlocal(collar,a*.4,(-47,0));r=fromlocal(collar,a*.4,(53,2))
    if f>218:
        v=t(f,219,227);l=between(l,collar,v*.85);r=between(r,plus(collar,(44,2)),v)
    cloth_patch(l,r,end,bot,0)
    ln([l,collar,r],INK,4)
    track(p,'tuck','collar',collar);p['tuck']=list(collar)
    mark(p,'napkin','collar' if f<219 else 'collar + A.R')
    if 219<=f<=227:track(p,'hem','A.R',end)
def taking(p):
    f=p['frame']
    if f<70:
        l,r=p['corners'];u=t(f,65,70)
        for who in p['cloth_grips']:grip_back(p,who,0,.9)
        cloth_patch(l,r,plus(r,(-2,17+89*u)),plus(l,(-11,20+55*u)),5)
        track(p,'cloth.B','A.R',r);grip_front(p,'A.R',6,.92)
    elif f<=76:B.pass_cloth(p)
    else:
        l,r=p['corners']
        for who in p['cloth_grips']:grip_back(p,who,0,.9)
        h=at(f,{77:109,81:137,89:140})
        cloth_patch(l,r,plus(r,(13,h)),plus(l,(-16,h)),14*(1-t(f,85,89)))
        track(p,'cloth.A','H.R',l)
        if f>=78:track(p,'cloth.B','H.L',r)
        for who in p['cloth_grips']:grip_front(p,who,-10,.9,who=='H.R')
    if f==89:
        anchor=fromlocal(p['h'][:2],p['h'][2],(-7,116))
        ln([l,anchor,r],INK,4)
        p['tuck']=list(anchor);track(p,'tuck','collar',anchor)
    mark(p,'napkin',' + '.join(p['cloth_grips']))
def serve(p):
    f=p['frame'];base(p)
    skip=['A.L']
    if f<=42 or f>=62:skip.extend(['H.R','H.L'])
    if f>=61:skip.append('A.R')
    back(p,skip)
    if f>=90:bib(p)
    T.heads(p);kitchen(p)
    if f>=61:C.sleeve(p,'A.R')
    if 61<=f<65:C.open_hand(p,'A.R',-107,.8)
    if f>=75:
        if f<=80:C.open_hand(p,'A.R',-45,.8)
        else:C.ball(p,'A.R')
    if 'H.L' in skip:
        for k in ('H.R','H.L'):C.sleeve(p,k)
        if f<=42:
            if f<33:W.thumb(p)
            else:C.ball(p,'H.R')
            C.ball(p,'H.L')
        if 62<=f<=70:C.open_hand(p,'H.R',70,.79)
        if 62<=f<78:C.ball(p,'H.L')
        if f>=90:
            for k,ang in [('H.R',28),('H.L',-32)]:
                if f>=139:C.ball(p,k,ang,True)
                else:C.open_hand(p,k,ang,.73)
    if 65<=f<=89:taking(p)
    held_tool(p)
def swoosh(p):
    f=p['frame']
    if 153<=f<=160:
        x,y=p['j']['H.L'][2];fade=sin(pi*(f-152)/9)
        for i in range(3):
            a=13*i
            ln([(x-145,y+26-8*i),(x-120,y-20+a,x-68,y-31+a,x-43,y-25+a)],(1,.95,.8,.93*fade),5-i)
    if f in (184,185):
        for a,b in [((236,716),(237,682)),((259,720),(280,687)),((277,738),(316,718))]:
            ln([a,b],INK,9);ln([a,b],'#ffce17',4.5)
def stop_motion(p):
    # The right palm blocks the brow. The left arm keeps seasoning the dish.
    f=p['frame'];base(p)
    back(p,['H.R','H.L']+(['A.R'] if f>=175 else [])+(['A.L'] if f<223 else [])+(['E.R'] if f>=227 else []))
    if f<=227:bib(p)
    C.sleeve(p,'H.R');C.ball(p,'H.R',-14,True)
    if not 151<=f<=164:
        C.sleeve(p,'H.L');C.ball(p,'H.L',23,True)
    T.heads(p)
    if 151<=f<=164:
        C.sleeve(p,'H.L');C.ball(p,'H.L',23,True)
    if f>=175:C.sleeve(p,'A.R')
    if 175<=f<=208:
        C.palm_stop(p)
        with local(*p['j']['A.R'][2],12):track(p,'palm','H.brow' if 184<=f<=207 else 'free',(-28,-4))
    if 209<=f<=218:C.open_hand(p,'A.R',-46,.88)
    if 219<=f<=231:
        grip_back(p,'A.R',11,.94)
        if f>=228:
            O.caught_fabric(p);mark(p,'napkin','A.R')
        grip_front(p,'A.R',11,.94)
    if 232<=f<=236:
        C.open_hand(p,'A.R',-49,.93)
        if f<236:O.toss(p);mark(p,'napkin','air')
        else:B.veil(p);mark(p,'napkin','eyes')
    swoosh(p);kitchen(p)
    if f<=157:held_tool(p)
    elif f<165:C.sleeve(p,'A.L');C.open_hand(p,'A.L',-35,.82)
    elif f<=215:
        C.sleeve(p,'A.L')
        n=3-sum(f>=j for j in (189,197,203))
        grip_back(p,'A.L',p['shake'],.92)
        B.move_prop(p,'shaker','A.L',lambda:S.season(n),p['shake'],0,S.A['season'],(0,4))
        grip_front(p,'A.L',p['shake'],.92)
        mark(p,'shaker','A.L');O.season_flight(p)
    elif f<223:C.sleeve(p,'A.L');C.open_hand(p,'A.L',86,.8)
    if f>=227:
        C.sleeve(p,'E.R');C.open_hand(p,'E.R',191,.77)

def fork(p,who):
    f=p['frame'];x,y=p['j'][who][2]
    ai=who=='A.R'
    if ai and f>=400:B.fork(p,who);p['cable']='P2 + fork';return
    a=p['fa'] if ai else p['ea']
    typ='fork_l' if ai else 'fork_r'
    mark(p,typ,who)
    # First grip uses the utensil's parked origin. The next frames tip it off the stone.
    u=t(f,379,384) if ai else t(f,305,311)
    d=-17*u if ai else -33*u
    tx,ty=fromlocal((x,y),a,(0,d-62))
    if ai and f>=383:
        p['cable']='P2 + fork'
        u=t(f,383,400);lp=sin(pi*u)
        curve=[(402,1222),(420,1198,tx+44+25*lp,1196,tx+20,ty+86),(tx+12,ty+24,tx+56,ty+7,tx,ty)]
        join=t(f,395,400)
        curve=[between(q,b,join) for q,b in zip(curve,[(402,1222),(420,1198,552,1196,529,1104),(519,1042,562,1025,505,1018)])]
        tube(curve,'#f63e31',13,'#6d1923',4)
        ln([(405,1219),(432,1193,tx+39+25*lp,1195,tx+17,ty+85)],'#ff8469',3)
    if not ai and f>=309:
        p['pasta']='P1 + fork'
        scale=t(f,309,313)*(1-t(f,358,368))
        for i in [-7,6]:
            if scale>.01:
                mid=(1240+ty)/2
                tube([(tx+i,ty),(tx-15+i,mid,tx+i+19,mid+16,690+i,1232)],'#ffcd37',5,'#a85e24',2)
    grip_back(p,who,a,.87)
    with local(x,y,a):
        track(p,'cable fork' if ai else 'pasta fork',who)
        with local(0,d):S.utensil(0,0,0,ai and f==379)
        if ai and f>=383:
            angle=radians(float(p['row']['fork_turn_deg']))
            for yy in (-80,-69):
                v=9*cos(angle);tube([(-17,yy),(1,yy+11+v,20,yy-5-v,33,yy+2)],'#ed3627',8,'#661b23',3)
        if not ai and f>=309:
            v=7*sin(radians(p['twirl']))
            for yy in (-93,-77):tube([(-15,yy),(3,yy-6+v,11,yy+7-v,27,yy)],'#ffd434',6,'#a85e24',2)
    grip_front(p,who,a,.87,not ai)
def eva_front(p):
    C.sleeve(p,'E.L');C.ball(p,'E.L',32);C.sleeve(p,'E.R');fork(p,'E.R');S.candle()
def drape(p):
    f=p['frame']
    if f<330:
        B.veil(p)
    elif f<=355:
        y=p['hem_y'];x=176
        # The upper fold gradually flattens. Keep its continuous navy edging.
        u=t(f,330,337);d=max(mix(210,119,u),714-y)
        for k in ('H.L','H.R'):grip_back(p,k,0,.92)
        cloth_patch((x-120,y),(x+120,y+1),(x+127,y+d),(x-131,y+d),mix(-37,5,u))
        ln([(x-117,y+1),(x-62,y-9,x+41,y+8,x+119,y)],INK,4)
        for k in ('H.L','H.R'):grip_front(p,k,0,.92,k=='H.R')
    elif f<=367:
        l=p['j']['H.R'][2];r=p['j']['H.L'][2]
        u=t(f,355,364)
        a,b=p['j']['H.L'][1:]
        centre=between(a,b,.48)
        x,y=centre
        width=mix(0,49,u)
        grip_back(p,'H.R',-12,.9)
        c0=between(l,(x-48,y-40),u);c1=between(r,(x+39,y-44),u)
        cloth_patch(c0,c1,plus(c1,(15,149)),plus(c0,(-9,153)))
        grip_front(p,'H.R',-12,.9,True)
def choose(p):
    f=p['frame'];base(p)
    back(p,['E.R','H.R','H.L']+(['E.L'] if f>=305 else []))
    if f<356:
        for k in ('H.L','H.R'):C.sleeve(p,k)
        T.heads(p);drape(p)
        if 237<=f<257:
            for a,k in [(62,'H.R'),(-62,'H.L')]:
                if f<=250:C.open_hand(p,k,a,.78)
                else:C.grip_front(p,k,a,.82,k=='H.R')
        mark(p,'napkin','eyes' if f<=338 else 'held')
    else:
        T.heads(p);C.sleeve(p,'H.R')
        if f>=368:C.ball(p,'H.R')
    kitchen(p)
    if f<305:
        C.sleeve(p,'E.R')
        if f<248:C.open_hand(p,'E.R',191,.77)
        elif f<=288:O.rim_hand(p)
        elif f<294:C.open_hand(p,'E.R',mix(227,208,t(f,289,294)),.77)
        else:C.open_hand(p,'E.R',208,.77)
    else:eva_front(p)
    if f>=356:
        C.sleeve(p,'H.L')
        if f<361:C.ball(p,'H.L')
        else:C.open_hand(p,'H.L',-76,.84)
        if f<368:
            C.sleeve(p,'H.R');drape(p);mark(p,'napkin','fold')
        else:B.waiter(p);mark(p,'napkin','H.L forearm')
def service_scene(p):
    f=p['frame'];base(p);T.heads(p);kitchen(p)
    eva_front(p)
    C.sleeve(p,'A.L')
    if f<394:C.ball(p,'A.L')
    else:C.point_up(p)
    C.sleeve(p,'A.R')
    if f<379:C.open_hand(p,'A.R',75,.73)
    else:fork(p,'A.R')
    C.sleeve(p,'H.L');B.waiter(p);mark(p,'napkin','H.L forearm')
    C.sleeve(p,'H.R')
    if f>=406:O.raised_grater(p);mark(p,'grater','H.L')
    else:C.open_hand(p,'H.L',mix(-76,178,t(f,399,405)),.78)
    if f>=415:O.raised_board(p);mark(p,'RAM','H.R')
    elif f>=412:C.open_hand(p,'H.R',120,.72)
    else:C.ball(p,'H.R',-30)
    O.shaving(p)
def paint(p):
    f=p['frame']
    if f<=30:
        import opening
        opening.render(p)
    elif f<=143:serve(p)
    elif f<=236:stop_motion(p)
    elif f<=374:choose(p)
    elif f<=458:service_scene(p)
    else:
        T.make(p);p.update(pasta='P1 + fork',cable='P2 + fork')
def draw(f,width=1080,variant='B',words=True):
    p=key(f);prepare(p)
    cam,view=camera(f,variant)
    sf=S.new_canvas(width,width*16//9);S.ctx.scale(width/1080,width/1080)
    a,b,z=view;c=S.ctx;c.save();c.scale(z,z);c.translate(-a,-b)
    m=c.get_matrix();m.invert();p['inverse']=m
    paint(p)
    c.restore()
    p.update(view=view,cam=cam)
    if words:p['type']=G.draw(f,view,p)
    return sf,p

