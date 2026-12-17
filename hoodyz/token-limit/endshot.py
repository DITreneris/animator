"""The printed terms on the same axis as the empty tube in frame zero."""
from math import sin, cos, pi
import cartoon as d
from cartoon import tx, sm, window, grad, shape, line, ell, rr, txt, K
def last_shot(f):
    d.tiled(900,158,'d3f0ef','9bd7d1',6)
    for x,y in [(68,236),(82,238),(378,641),(391,640)]:
        line((x,y),(x+16,y-16),'eefffa',4)
    with tx(218,385,3.54):
        d.holder(38)
        # Match the holder, tangent and axle of the bare cardboard tube.
        r=31.5
        a,b=-28.,29.
        period=36.
        feed=period*(sm(f,14,22)+sm(f,22,30))
        twist=window(f,14,20,27,33)
        phase=feed/r
        reach=sm(f,6,14)
        handx=24+(1-reach)*45
        handy=22+feed+(1-reach)*6
        if reach:
            with tx(handx,handy,.437,-.06+.19*twist):
                d.pinch_back(0,0,0)
        # The hanging strip stays keyed to the fingers along its right edge.
        def pos(s,x):
            if s<=0:return x,r*sin(s/r)
            u=max(0,min(1,s/(29+feed)))
            return x+1.6*twist*u*sin(u*pi),s+(1.45-2.2*twist)*(25-x)/53*u*u
        def paper_band(u,v,x,y,col):
            if u>=29+feed or v<=-r*pi/2: return
            u=max(-r*pi/2,u)
            v=min(v,29+feed)
            if v<=u:return
            shape([pos(u,x),pos(u,y),pos(v,y),pos(v,x)],col,None)
        # Continuous cream stock with a lit cylinder and a free lower edge.
        end=29+feed
        pts=[(a,-r),(b,-r)]
        pts.extend([pos(end*j/17,b) for j in range(18)])
        pts.extend([pos(end-.7*(i%2),b-(b-a)*i/38) for i in range(1,39)])
        pts.extend([pos(end*j/17,a) for j in range(16,-1,-1)])
        shape(pts,grad(0,-r,0,10,'dfca9e','fff5de','fffbec','fff6df'),K,1.95)
        # English film. Every hanging sheet is headed TERMS.
        for copy in [-3,-2,-1,0]:
            z=copy*period+feed
            ink='17243a'
            soft='505867'
            c=z+1
            if c>=-r*pi/2+6:
                q=1 if c>0 else cos(c/r)
                if q>.52:
                    xx,yy=pos(c,0)
                    txt(xx+3.4,yy,'TERMS',(8 if copy==0 else 7.3)*q,ink,35.8 if copy==0 else 41.4,.22)
            paper_band(z+6.6,z+7.6,-17.4,24,'19636d')
            for j,right in enumerate([23,20,16,24,13]):
                y=z+10+2.9*j
                paper_band(y,y+1.32,-17.4 if j not in (0,3) else -13,right,soft)
            for j in range(9): paper_band(z+26.2,z+26.85,-17.4+4.9*j,-15.1+4.9*j,'a7977e')
        # Windings of paper visible around the original cardboard hub.
        ell(a,0,9.3,r,'eadbb8',K,1.95)
        for k in (28,24.3,20):
            ell(a,0,k*.293,k,None,'bda479',.58)
        for theta in (phase-.44,phase+2.7):
            line((a+5.35*cos(theta),17.9*sin(theta)),(a+8.6*cos(theta),29.5*sin(theta)),'b89b70',.59)
        ell(a,0,4.84,15,'bf8851',K,1.38)
        ell(a-.55,0,3.1,10.3,'68432d',K,1.05)
        rr(-46,-4.2,19,8.4,3,'8296a3',K,1.55)
        if reach:
            with tx(handx,handy,.437,-.06+.19*twist):
                d.pinch_front(0,0,0)
