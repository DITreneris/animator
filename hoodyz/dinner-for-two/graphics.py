"""Title and speech in final display coordinates, independent of the kitchen camera."""
import cairo,math
from math import cos,sin,radians
import stage as S,poses as P,actors as C
from stage import rr,path,local,oval,ln,NAVY,GOLD,INK
from shots import screen,voice_pose
from poses import ROW
WHITE='#ffffff'
# One speech balloon per line. Its shape stays still, its pointer follows the speaker.
LINES={'h_two':('DINNER FOR TWO.',465,554,60,338),
       'ai_on':('ON IT!',650,295,65,696),
       'h_that':('SHE CAN’T EAT THAT!',511,652,57,365),
       'ai_know':('I KNOW.',584,329,65,574),
       'ai_ram':('MORE RAM, PLEASE.',597,613,59,562)}
def prepare():
    c=S.ctx
    fo=cairo.FontOptions();fo.set_hint_style(cairo.HINT_STYLE_NONE)
    fo.set_hint_metrics(cairo.HINT_METRICS_OFF);c.set_font_options(fo)
    c.select_font_face('Lilita One')
def ink(label,key,x,y,size,fill,slot,record,maxw):
    c=S.ctx;c.save();prepare();c.set_font_size(size)
    ex=c.text_extents(label)
    if ex.width>maxw:
        size*=maxw/ex.width;c.set_font_size(size);ex=c.text_extents(label)
    c.new_path()
    c.move_to(x-ex.width*.5-ex.x_bearing,y-ex.height*.5-ex.y_bearing)
    c.text_path(label)
    l,t,r,b=c.path_extents()
    gaps=[l-slot[0],t-slot[1],slot[2]-r,slot[3]-b]
    record.append(dict(role=key,text=label,box=[round(v,3) for v in (l,t,r,b)],inside=slot,
                       inset=round(min(gaps),3),font_size=round(size,3)))
    S.col(fill);c.fill();c.restore()
def rail(label,scale,rec):
    rr(64,215,892,150,43,WHITE,INK,7)
    rr(77,237,211,106,52,NAVY)
    with local(123,291,sx=.47):
        path([(-34,34),(-34,-4),(-34,-46,34,-46,34,-4),(34,34)],WHITE)
        oval(0,-2,20,18,'#ffdebe')
    w=294*scale;h=112*scale;cx=783;y=290;half=3*scale
    L=cx-w*.5;R=cx+w*.5
    rr(L,y-h*.5,w,h,h*.49,GOLD,INK,2*half)
    rec['pill']=[L-half,y-h*.5-half,R+half,y+h*.5+half]
    rec['pill_count']=1;rec['label']=label;rec['pop']=round(scale,4)
    words=rec['boxes']
    ink('HOODYZ','brand',202,290,31,WHITE,[77,237,288,343],words,108)
    ink('ME + MY AI','series',454,290,59,NAVY,[288,219,L-half,361],words,261)
    ink(label,'state',cx,y,52*scale,INK,[L+half,y-h*.5+half,R-half,y+h*.5-half],words,222*scale)
def target(p,cam):
    # Compute screen coordinates from actual actor transforms.
    if p['row']['speaker']=='Hoody':
        x,y,a=p['h']
        ear=C.fromlocal((x,y),a,(122*1.083,18*1.083))
        lip=C.fromlocal((x,y),a,(0,68*1.083))
        x,y=screen(cam,(ear[0],lip[1]));return (x+20,y)
    side=1
    turn=p.get('turn',-.22 if p['f']==58 else .52);z=P.ROBOT_SCALE
    ax=-82+turn*40
    if side==1:ax+=164-abs(turn)*30
    pt=C.fromlocal(p['a'],float(p['row']['AI_head_tilt_deg']),(ax*z,-8*z))
    x,y=screen(cam,pt)
    return (x+side*20,y)
def speech(p,cam,rec):
    key=p['row']['bubble']
    if not key:return
    label,x,w,size,base=LINES[key];l=x-w*.5
    top=384;h=120;b=top+h
    tx,ty=target(p,cam);c=S.ctx
    # A continuous outline prevents a horizontal seam where the tail joins the box.
    r=40;pi=math.pi
    c.new_path();c.arc(l+w-r,top+r,r,-pi/2,0);c.arc(l+w-r,b-r,r,0,pi/2)
    c.line_to(base+24,b);c.line_to(tx,ty)
    tip=c.get_current_point()
    c.line_to(base-24,b)
    c.arc(l+r,b-r,r,pi/2,pi);c.arc(l+r,top+r,r,pi,pi*1.5)
    c.close_path();S.finish(WHITE,INK,7)
    rec.update(bubble=key,tail=[round(d,4) for d in tip],base=[base,b],speaker=p['row']['speaker'],balloon=[l-3.5,top-3.5,l+w+3.5,b+3.5])
    ink(label,'dialogue',x,top+h/2,size,INK,[l+3.5,top+3.5,l+w-3.5,b-3.5],rec['boxes'],w-77)
def draw(f,cam,p=None):
    row=ROW[f];rec=dict(boxes=[],bubble='',speaker='')
    rail(row['rail'],float(row['pill_scale_pct'])/100,rec)
    if row['bubble']:speech(p or voice_pose(f),cam,rec)
    return rec

