C0=(1.05,255,452)
def pt(cam,p,r=None):
    z,x,y=cam; q=(270+(p[0]-x)*z,480+(p[1]-y)*z); return q+(r*z,) if r else q
def p7(cam,p):
    x,y,z=cam; return (270+(p[0]-x)*z,480+(p[1]-y)*z)+((p[2]*z,) if len(p)>2 else ())
tr("a0","0.1",A_(face=(91,None,0),whole=True,cam=C0))
tr("a1","0.1",A_(face=(60,37,0),throne=8,lean=.12,dx=8,strokes=True,bits=.05,cam=(1.03,292,452)))
tr("a2","0.1",A_(face=(60,37,0),throne=36,lean=.40,dx=16,lift=10,bits=.22,cam=(1.0,378,452)))
C3=(1.25,318,470)
tr("a3","0.1",lambda: T15.say(T15.armrest(D,face=(40,71,0),throne=70,lean=0,dx=14,rest=True,cam=C3),"I'm not fine.",(426,348,66),mouth=(426,388),pin=(202,352,348,400),aim=(368,382)))
def a4():
    C4=(1.1,250,470); su=T15.armrest(D,face=(40,69,0),throne=0,lean=0,dx=14,rest=True,cam=(.98,264,452))
    return T15.say(su,'File a complaint.',(65,516,46),mono=True,above=(63,446),pin=(18,356,160,432))
tr("a4","0.1",a4)
tr("c0","7.4",C_(62,face=(97,97)))
tr("c1","7.4",C_(64,robot="pull",face=(97,97)))
tr("c2","7.4",C_(68,robot="show",star=(20,-290,1.2)))
def cc(n,face,who,txt):
    su,H,cam=T15.clip74(D,n,face=face,robot="show",star=(-52,12,.1)); d,rb=p7(cam,H["don"]),p7(cam,H["robot"])
    print(d,rb)
    if who=="r": return T15.say(su,txt,rb,mono=True,others=[d],above=(rb[0]-2,rb[1]-rb[2]-16),over=(467,rb[1]-rb[2]-31,190)),
    return T15.say(su,txt,d,mouth=(d[0],d[1]+d[2]*.6),others=[rb],pin=(228,452,424,500),aim=(209,491)),
tr("c3","7.4",lambda: cc(80,None,"r","One clip. Four cents.")[0])
tr("c4","7.4",lambda: cc(80,(40,71),"d","I will kill you!")[0])
tr("c5","7.4",lambda: cc(88,(40,69),"r","Threat logged.")[0])
tr("m0","6.8",M_(17)); tr("m1","6.8",M_(29)); tr("m2","6.8",M_(53))
