"""One continuous 9:16 shot. Hand-animated characters, deterministic mint and lift."""
from cast import *
from mint import lift, machine, money, dock
def stage(header=True):
    sf,c=new()
    background(c,header)
    return sf

def picture(f,bg):
    # r2: the warped clock (loopback.py). Before cue 589 every layer is the original cue.
    from loopback import picture_at,zoom,ANCHOR
    sf,c=new()
    z=zoom(f)
    if z<=1.0001:
        c.set_source_surface(bg,0,0);c.paint()
        picture_at(c,f)
        return sf
    # r3: the push-in redraws the vector scene larger; the series bar stays put on top.
    c.save()
    c.translate(*ANCHOR);c.scale(z,z);c.translate(-ANCHOR[0],-ANCHOR[1])
    background(c,False)
    picture_at(c,f)
    c.restore()
    # The sky above the bar stays the wide shot's sky, so no cut-off room shows above it.
    c.save();c.rectangle(0,0,1080,340);c.clip();background(c,False);c.restore()
    rail(c)
    return sf

def picture_e(f,bg):
    # The E frame, kept for comparison: one clock for every layer.
    sf,c=new()
    c.set_source_surface(bg,0,0);c.paint()
    ch=ceo(c,f)
    manager(c,f)
    # The moving lift and the rider both pass in front of the drive.
    machine(c,f)
    lift(c,f)
    ai(c,f)
    dock(c)
    hoody(c,f)
    desks(c)
    money(c,f)
    manager_front(c,f)
    if 540<=f<POST[1]:
        # The hand encloses the outside of the stolen coin.
        p=claw(f,-1)
        h=last_coin(f)
        glove(c,p,milk,.80,-1,'hold',atan2(p[1]-h[1],p[0]-h[0]))
    glove(c,*ch)
    return sf
