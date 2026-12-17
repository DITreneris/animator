import cairo, math
W,H=270,480
def base(c):
    c.set_source_rgb(1,1,1); c.paint(); c.set_source_rgb(0,0,0)
    c.rectangle(30,300,200,10); c.fill(); c.rectangle(45,310,8,120); c.fill(); c.rectangle(170,310,8,120); c.fill()
    c.rectangle(55,205,85,95); c.fill()                       # machine
    c.arc(220,135,22,0,2*math.pi); c.fill()                   # guard behind the table, right
    c.move_to(195,160); c.line_to(247,160); c.line_to(255,300); c.line_to(191,300); c.close_path(); c.fill()
    c.rectangle(200,300,20,130); c.fill(); c.rectangle(227,300,20,130); c.fill()
def arm(c,pts,w=11):
    c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
def lid(c,ang):   # hinged at the machine's top-left corner, swung up
    c.save(); c.translate(55,205); c.rotate(-ang); c.rectangle(0,-7,85,7); c.fill(); c.restore()
for name in ("A","B","C"):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); base(c)
    lid(c,1.25)
    if name=="A":   # his hand holds a small box just over the open top
        arm(c,[(198,175),(150,182),(112,186)]); c.arc(108,186,7,0,2*math.pi); c.fill(); c.rectangle(98,188,18,12); c.fill()
    if name=="B":   # his forearm goes down into the open top (the hand inside)
        arm(c,[(198,175),(140,175),(108,214)])
    if name=="C":   # a box drops from his hand into the open top, motion lines
        arm(c,[(198,175),(150,165),(112,160)]); c.arc(108,160,7,0,2*math.pi); c.fill()
        c.rectangle(101,186,14,11); c.fill()
        c.set_line_width(2)
        for dy in (170,177): c.move_to(103,dy); c.line_to(113,dy); c.stroke()
    s.write_to_png("sil_%s.png"%name)
