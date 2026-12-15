"""One continuous 9:16 shot. Hand-animated characters, deterministic mint and lift."""
from cast import *
from mint import lift, machine, money, dock
def stage(header=True):
    sf,c=new()
    background(c,header)
    return sf

def picture(f,bg):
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
    if f>=540:
        # The hand encloses the outside of the stolen coin.
        p=claw(f,-1)
        h=last_coin(f)
        glove(c,p,milk,.80,-1,'hold',atan2(p[1]-h[1],p[0]-h[0]))
    glove(c,*ch)
    return sf
