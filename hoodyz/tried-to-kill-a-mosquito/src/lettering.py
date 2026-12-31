"""HOODYZ screen-space overlay. No scene text is burned into the cel artwork."""
import math, cairo

SAFE=dict(x0=60,y0=210,x1=960,y1=1600)
RAIL_CX,RAIL_CY,RAIL_SX,RAIL_SY=510,300,.84,.96
RAIL_PLATE=(-499,-75,998,137)
BALLOON=(-171,-149,342,124)

def label(g,string,x,y,w,h,fill,weight=4):
    c=g.C
    c.save()
    c.select_font_face('DejaVu Sans',0,1)
    c.set_font_size(100)
    e=c.text_extents(string)
    c.translate(x,y)
    c.scale(w/e.width,h/e.height)
    c.move_to(-e.x_bearing-e.width/2,-e.y_bearing-e.height/2)
    c.text_path(string)
    g.col(fill)
    if weight:
        c.set_line_width(weight)
        c.stroke_preserve()
    c.fill()
    c.restore()

def _stage_on_head(g,f,lx,ly):
    x,y,r,sx,sy=g.headpose(f)
    a=math.radians(r)
    return (x+lx*sx*math.cos(a)-ly*sy*math.sin(a),
            y+lx*sx*math.sin(a)+ly*sy*math.cos(a))

def speaker_tip(g,f):
    # Hoody: 20 px beside the right ear, at mouth height.
    ear=g.T.project(f,_stage_on_head(g,f,104,18))
    mouth=g.T.project(f,_stage_on_head(g,f,0,82))
    return ear[0]+20, mouth[1]

def balloon_pose(g,f):
    k=g.F(f,(36,.0),(37,.45),(40,1.04),(43,1),(60,1),(64,.48),(65,.0))
    tipx,tipy=speaker_tip(g,f)
    # Sit above Hoody's hair, clear of the visor. The tail still ends beside the ear.
    bx,by=tipx-70, tipy-200
    return k,bx,by,tipx,tipy

def rail_box():
    x,y,w,h=RAIL_PLATE
    x0=RAIL_CX+x*RAIL_SX-4
    y0=RAIL_CY+y*RAIL_SY-4
    return x0,y0,x0+w*RAIL_SX+8,y0+h*RAIL_SY+8

def balloon_box(g,f):
    if not 37<=f<=64:return None
    k,bx,by,_,_=balloon_pose(g,f)
    x,y,w,h=BALLOON
    return bx+x*k, by+y*k, bx+(x+w)*k, by+(y+h)*k

def boxes(g,f):
    out=[('rail',)+rail_box()]
    balloon=balloon_box(g,f)
    if balloon:out.append(('balloon',)+balloon)
    if 37<=f<=64:
        tipx,tipy=speaker_tip(g,f)
        out.append(('tail',tipx,tipy,tipx,tipy))
    return out

def rail(g,f):
    # The rail stays still. A single status capsule flips in place AFTER contact.
    g.put(RAIL_CX,RAIL_CY,0,RAIL_SX,RAIL_SY)
    g.rr(-497,-65,994,130,38,'111930',a=.22)
    g.rr(-499,-75,998,137,39,'FFFEFA',8,'0D1023')
    g.rr(-481,-47,204,81,40,'19243D',5,'0F1328')
    g.rr(-464,-32,45,49,21,'FEFFFF')
    g.rect(-464,-9,45,22,'FEFFFF')
    g.el(-441,-10,14,12,'FFDBBC')
    g.path([(-453,-12),(-450,-20,-443,-24,-437,-20),(-430,-22,-427,-16,-428,-12),(-436,-13,-440,-19,-443,-15),(-448,-16,-450,-13,-453,-12)],'49271A')
    label(g,'HOODYZ',-347,-6,121,22,'FFFEF8',4.5)
    label(g,'ME + MY AI',-84,-6,336,43,'19243D',4.5)
    label_name=g.T.label(f)
    squash=g.F(f,(0,1),(348,1),(350,.55),(351,1.18),(366,1.18),(370,1),(472,1),(474,.55),(475,1.18),(478,1.05),(479,1))
    g.put(302,-6,0,1,squash)
    g.rr(-176,-47,352,94,47,'FFCF1C',7,'0E1020')
    label(g,label_name,0,0,243 if f<351 or f>=475 else 292,39,'111429',4.3)
    g.pop()
    g.pop()

def request(g,f):
    if not 37<=f<=64:return
    k,bx,by,tipx,tipy=balloon_pose(g,f)
    g.put(bx,by,0,k,k)
    g.rr(-169,-139,344,124,39,'131830',a=.21)
    g.rr(-171,-149,342,124,38,'FFFFFF',8,g.ink)
    # Tail is drawn in balloon space, then the tip is the speaker point.
    tx,ty=(tipx-bx)/max(k,.001),(tipy-by)/max(k,.001)
    g.path([(-18,-28),(tx,ty),(16,-28)],'FFFFFF',7,g.ink)
    g.rect(-16,-40,32,18,'FFFFFF')
    label(g,'GET IT.',0,-86,244,56,'17203C',4.2)
    g.pop()
