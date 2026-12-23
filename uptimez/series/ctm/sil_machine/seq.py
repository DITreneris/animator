import cairo, math
exec(open('sil.py').read().split('for name in')[0])
def head_turn(c, back):
    # a nose bump: toward the machine (left) or over his shoulder (right)
    x = 220 + (24 if back else -24)
    c.move_to(x, 130); c.line_to(x + (9 if back else -9), 138); c.line_to(x, 142); c.close_path(); c.fill()
frames = []
for k in range(3):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); base(c); lid(c, 1.25)
    if k == 0:   # the box shown in his hand over the open top
        head_turn(c, False)
        arm(c, [(198, 175), (150, 170), (118, 168)]); c.rectangle(92, 150, 30, 22); c.fill()
    if k == 1:   # the hand in the machine
        head_turn(c, False)
        arm(c, [(198, 175), (140, 175), (108, 214)])
    if k == 2:   # the hand out, open and empty; he looks over his shoulder
        head_turn(c, True)
        arm(c, [(198, 175), (150, 172), (120, 165)])
        for a in (-0.5, -0.15, 0.2, 0.55):   # spread fingers: empty
            c.set_line_width(4); c.move_to(118, 165); c.line_to(118 - 14 * math.cos(a), 165 + 14 * math.sin(a)); c.stroke()
    s.write_to_png("seq_%d.png" % k)
