"""The Double Agent 15a 3.2, the pour (30 Dec, Tomas: "Taip"): the jug's handle joined to the glass at both ends (it hung a gap
away), the stream ends IN her coffee (its round end lay over the mug's rim), and
the gold chain of her glasses, that she wears in every other shot of the part (behind the counter pam_fs takes it off). Opt-in: ON[0]; everything else draws as before."""
import math

ON = [False]


GLANCE = (0.53, 0.93)                                        # 3.2: up at the glass, where Father and the Client sit


def look(td):
    """3.2: her eyes: the mug, one sly look up at the office, the mug (Tomas's clip has four looks in 2.7 s; the pour has 0.9 s)"""
    if not ON[0] or not GLANCE[0] - .07 <= td < GLANCE[1] + .07:
        return (1, 0.9)
    return (0.55, -1.0) if GLANCE[0] <= td < GLANCE[1] else (0.95, 0.0)


def flow(k, lip, mx, my, s, t):
    """the stream of Tomas's clip (30 Dec, PAM_kava.mp4): it sways as it falls, its glints run down into the mug"""
    import kit
    c = k.c; P = []
    b = (lip, (lip[0] + (mx - lip[0]) * .55, lip[1] + s), (mx, lip[1] + (my - lip[1]) * .35), (mx, my + s))
    for i in range(33):
        u = i / 32.0; v = 1 - u; q = (v ** 3, 3 * v * v * u, 3 * v * u * u, u ** 3)
        x, y = (sum(q[j] * b[j][d] for j in range(4)) for d in (0, 1))
        dx, dy = (3 * (v * v * (b[1][d] - b[0][d]) + 2 * v * u * (b[2][d] - b[1][d]) + u * u * (b[3][d] - b[2][d])) for d in (0, 1))
        n = math.hypot(dx, dy) or 1; w = 1.15 * s * math.sin(math.pi * u) * math.sin(2 * math.pi * (1.15 * u - 2.3 * t))
        P.append((x - dy / n * w, y + dx / n * w))
    c.save(); c.set_line_cap(1); c.set_line_join(1)
    for col, lw in ((kit.INK, 6.5 * s + 2), ((0.52, 0.32, 0.16), 6.5 * s), ((0.80, 0.60, 0.40), 1.6 * s)):
        c.set_source_rgb(*col); c.set_line_width(lw); c.new_path(); c.move_to(*P[0])
        for p in P[1:]:
            c.line_to(*p)
        if lw < 2 * s:
            c.set_dash([7.5 * s, 6.0 * s], -48 * s * t)
        c.stroke()
    c.restore()


def install():
    import da_cups as cu
    import da_layouts as L
    if getattr(L.coffee_pot, "_p15", False):
        return
    pot0, st0 = L.coffee_pot, cu.stream

    def coffee_pot(k, x, y, s=1.0, ang=0.0):
        if ON[0]:
            c = k.c; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
            c.set_source_rgb(*L.INK); c.set_line_width(5); c.set_line_cap(0); c.set_line_join(1); c.new_path()
            c.move_to(14, -26.5); c.line_to(22, -25); c.arc(22, -16, 9, -math.pi / 2, math.pi / 2); c.line_to(17, -6.5); c.stroke()
            c.restore()
        return pot0(k, x, y, s, ang)

    def stream(k, lip, mug_base, s, wob=0.0):
        if not ON[0]:
            return st0(k, lip, mug_base, s, wob)
        c = k.c; x, y = mug_base[0], mug_base[1] - 29 * s       # the coffee's level in the mug
        c.save(); c.new_path(); c.rectangle(min(lip[0], x) - 40, lip[1] - 60, abs(lip[0] - x) + 80, y - lip[1] + 60); c.new_sub_path()
        c.save(); c.translate(x, y); c.scale(3.8 * s, .8 * s); c.arc(0, 0, 1, 0, math.pi); c.restore(); c.close_path(); c.clip()
        try:
            import da_frame15 as FR
            return flow(k, lip, x, mug_base[1] - 30 * s, s, FR.AT[1] // 2 / 15.0)
        finally:
            c.restore()
    import pam_fs
    import pam_mf
    nc0 = pam_fs._draw_no_chain

    def no_chain(k, x, y, state, seed=0):
        import da_frame15 as FR
        if ON[0] and FR.AT[0] == "s3 3.2-3.2":
            return pam_mf.__dict__["_chain15"](k, x, y, state, seed)
        return nc0(k, x, y, state, seed)
    pam_mf._chain15 = pam_mf.glasses_draw                        # (the drawer with the chain, kept before any swap)
    pam_fs._draw_no_chain = no_chain
    pb, pam0 = pam_fs.pb, pam_fs.pb.pam                          # and the flower, as in the other shots (pam_fs takes it off too)

    def pam(*a, **kw):
        import da_frame15 as FR
        if ON[0] and FR.AT[0] == "s3 3.2-3.2" and len(a) > 15:
            a = a[:15] + (True,) + a[16:]
        return pam0(*a, **kw)
    pb.pam = pam
    coffee_pot._p15 = True
    L.coffee_pot, cu.stream = coffee_pot, stream
