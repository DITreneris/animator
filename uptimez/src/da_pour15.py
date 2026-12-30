"""The Double Agent 15a 3.2, the pour (30 Dec, Tomas: "Taip"): the jug's handle joined to the glass at both ends (it hung a gap
away), the stream ends IN her coffee (its round end lay over the mug's rim), and
the gold chain of her glasses, that she wears in every other shot of the part (behind the counter pam_fs takes it off). Opt-in: ON[0]; everything else draws as before."""
import math

ON = [False]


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
            return st0(k, lip, mug_base, s, wob)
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
    coffee_pot._p15 = True
    L.coffee_pot, cu.stream = coffee_pot, stream
