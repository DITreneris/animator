"""THE BEST CANDIDATE, reskin proposal (13 Dec, Tomas: "verta daryti ir įdiegti labiau mūsų kambarį"): the interview
room keeps its layout, cameras, people, bubbles and marks; its surfaces and fittings are drawn the canon's way, from
the canon room's own code (DITreneris/uptimez src/bp_set.py, lock v3, loaded read-only from a checkout):
  - wall colour, floor (boards, window warmth), the window's blind bars, the wall band (at this room's rail height,
    DADO_Y, so the rail stays under every seated chin), the baseboard in the canon colour (gap at this room's door);
  - the BIAS MONITOR in the canon screen's family (dark frame, light bezel, navy bar, the state panel inset);
    every word on it as v4;
  - the INTERVIEWS door: canon frame and wood, the word on a gold plate above it (as DLX's DOWNLOADS plate);
  - WE HIRE ON MERIT in the canon poster's frame (navy frame, cream mat, the cast shadow); its words as v4;
  - the ficus: the canon's plant, scaled to this room.
Canon units map into this room by world = canon / 0.60 (Don is 0.60 in the canon, 1.0 here), floor on floor.
  python3 bc_reskin.py OUT CANON_SRC t ...   -> OUT/v4_<t>.png and OUT/rs_<t>.png"""
import importlib.util
import math
import os
import sys
import cairo

S_CANON = 0.60
WOOD_INSERT = [None]                       # set by setup(): the inserts' table top, for the film to hook
OX = -100.0


def load_canon(src):
    spec = importlib.util.spec_from_file_location("bp_canon", os.path.join(src, "bp_set.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def setup(S, bs):
    """Patch the episode's set module S (bc_set) so backdrop() draws the reskinned room."""
    kit = S.kit
    FY = S.FLOOR_Y

    def to_canon(c):                       # canon (x, y) -> this room
        c.translate(OX, FY); c.scale(1 / S_CANON, 1 / S_CANON); c.translate(0, -bs.F)

    def wall(k):
        c = k.c
        c.set_source_rgb(*bs.WALL); c.rectangle(-900, -1200, 3600, FY + 1200); c.fill()
        c.set_source_rgb(*bs.FLOOR_C); c.rectangle(-900, FY, 3600, 1600); c.fill()
        saved = bs._baseboard
        bs._baseboard = lambda kk: None    # the canon's runs leave gaps at the canon doors; this room's is below
        try:
            c.save(); to_canon(c); bs._floor(k); bs._ambience(k); c.restore()
        finally:
            bs._baseboard = saved
        # the wall band at this room's rail (DADO_Y), drawn as the canon draws it
        c.set_source_rgba(0.42, 0.34, 0.26, 0.04); c.rectangle(-900, S.DADO_Y, 3600, FY - S.DADO_Y); c.fill()
        c.set_source_rgba(0.35, 0.28, 0.22, 0.16); c.set_line_width(1.1 / S_CANON)
        c.move_to(-900, S.DADO_Y); c.line_to(2700, S.DADO_Y); c.stroke()
        # the baseboard, canon colour and height, with this room's door gap
        x0 = S.POS["door"] - S.DOOR_W / 2 - 10
        x1 = S.POS["door"] + S.DOOR_W / 2 + 10
        h = 9 / S_CANON
        for a, b in ((-900, x0), (x1, 2700)):
            kit.rect(k, a, FY - h, b - a, h, bs.BASE, 102, shadow=False, lw=1.3 / S_CANON)
        S.brand.lockup(c, 1100, 250, 24)          # the canon's logo (bp_set._logo): on the wall, no plate

    def ficus(k, x=197, sway=0.0):
        c = k.c
        c.save()
        c.translate(x, FY + 14); c.scale(1 / S_CANON, 1 / S_CANON); c.translate(-188, -bs.F)
        if sway:
            c.translate(188, bs.F - 34); c.rotate(math.radians(sway) * 0.3); c.translate(-188, -(bs.F - 34))
        bs._ficus(k)
        c.restore()

    def poster(k):
        x, y, w, h = S.POSTER
        c = k.c
        bs._cast(k, x - 7, y - 7, w + 14, h + 14, 2 / S_CANON)
        kit.rect(k, x - 7, y - 7, w + 14, h + 14, (0.20, 0.24, 0.32), 140, shadow=False, lw=2.2)
        kit.rect(k, x, y, w, h, (0.93, 0.90, 0.82), 141, shadow=False, lw=1.4)
        c.set_source_rgb(*S.NAVY); c.rectangle(x + 1, y + 1, w - 2, 20); c.fill()
        S.brand.mark(c, x + 6, y + 3, 15, zzz=False)
        kit.text(k, "UPTIMEZ VALUES", x + w / 2 + 8, y + 12, 8.5, (1, 1, 1), font="Inter", bold=True)
        kit.text(k, "WE HIRE", x + w / 2, y + 48, 27, S.NAVY)
        kit.text(k, "ON MERIT", x + w / 2, y + 80, 27, S.brand.GREEN)

    def monitor(k, state="idle", t=0.0):
        """v1 of the reskin had the canon screen's light bezel: the words lost a fifth of their size (Tomas: A, no
        bezel). Now v4's screen and words, size and place as they were, in the canon screen's frame (wall bracket,
        dark frame) with its navy bar across the top; the bar carries v4's small BIAS MONITOR label."""
        c = k.c
        x, y, w, h = S.MON
        col, lines, small = S.STATES[state]
        kit.rect(k, x + w / 2 - 14, y - 24, 28, 18, (0.30, 0.32, 0.36), 153, shadow=False, lw=1.6)
        kit.rect(k, x - 8, y - 8, w + 16, h + 16, (0.16, 0.17, 0.20), 150, lw=2.4)
        kit.rect(k, x, y, w, h, col, 151, shadow=False, lw=1.6)
        c.set_source_rgba(1, 1, 1, 0.10); c.move_to(x, y); c.line_to(x + w * 0.42, y); c.line_to(x + w * 0.2, y + h)
        c.line_to(x, y + h); c.close_path(); c.fill()
        bar = 18
        c.set_source_rgb(*S.NAVY); c.rectangle(x, y, w, bar); c.fill()
        if state != "idle":
            kit.text(k, "BIAS MONITOR", x + 44, y + 12.5, 7.5, (1, 1, 1), font="Inter", bold=True)
        n = len(lines)
        top = y + (h - (16 if small else 0)) / 2 - (n - 1) * 17 + (6 if state != "idle" else 0)
        if state == "idle":
            top += bar / 2                                 # v4's idle words are centred: centred under the bar now
        for i, t_ in enumerate(lines):
            c.select_font_face("Lilita One", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            size = 34
            c.set_font_size(size); e = c.text_extents(t_)
            size = min(size, size * (w - 34 - (38 if state == "clear" else 0)) / e.x_advance)
            kit.text(k, t_, x + w / 2 - (17 if state == "clear" else 0), top + i * 34, size, (1, 1, 1))
        if small:
            kit.text(k, small, x + w / 2, y + h - 15, 9.5 if len(small) < 24 else 8.2, (1, 1, 1), font="Inter", bold=True)
        if state == "clear":
            c.set_source_rgb(1, 1, 1); c.set_line_width(7); c.set_line_cap(1); c.set_line_join(1)
            c.move_to(x + w - 46, y + h / 2 + 2); c.line_to(x + w - 36, y + h / 2 + 14); c.line_to(x + w - 16, y + h / 2 - 14)
            c.stroke()
        on = state != "idle" or int(t * 2) % 2 == 0
        kit.ellipse(k, x + w - 10, y + h + 3, 2.6, 2.6, (0.3, 0.95, 0.5) if on else (0.2, 0.3, 0.25), 152,
                    shadow=False, outline=False)

    door0 = S.door

    def door(k, open_=0.0):
        """v4's door, its swing and corridor as they are, in the canon's frame colour and wood; the word INTERVIEWS
        moves off the leaf onto a gold plate above the frame, as the canon's DON · CEO plate."""
        c = k.c
        x0, y0 = S.POS["door"] - S.DOOR_W / 2, FY - S.DOOR_H
        saved = (S.ms.DOOR, S.ms.DOOR_DARK)
        S.ms.DOOR, S.ms.DOOR_DARK = bs.WOOD, bs.WOOD_DARK
        c.save()
        try:
            door0(k, open_)
        finally:
            S.ms.DOOR, S.ms.DOOR_DARK = saved
            c.restore()
        # the frame, recoloured over v4's light one: canon FRAME, same outline
        c.save()
        c.set_source_rgb(*bs.FRAME)
        fx, fy, fw, fh = x0 - 10, y0 - 10, S.DOOR_W + 20, S.DOOR_H + 10
        c.rectangle(fx, fy, fw, fh); c.rectangle(x0 + fw - 10 - 10 + 10, fy + 10, -(S.DOOR_W), fh - 10)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.fill()
        c.set_source_rgb(*kit.INK); c.set_line_width(2.2); c.rectangle(fx, fy, fw, fh); c.stroke()
        c.restore()
        if open_ < 0.5:                    # the leaf's own plaque goes: paint it back to the leaf's wood
            w = S.DOOR_W * (1 - 0.82 * open_)
            c.set_source_rgb(*bs.WOOD); c.rectangle(x0 + 21, y0 + 57, w - 42, 28); c.fill()
        pw, ph = S.DOOR_W * 0.7, 40          # narrower than the frame: whole or out in every door camera
        px, py = S.POS["door"] - pw / 2, y0 - 10 - ph - 10
        kit.rect(k, px, py, pw, ph, (0.85, 0.70, 0.30), 806, lw=2.0)
        bs._fit(c, "INTERVIEWS", px, py + ph / 2 + 5, pw - 8, 14, (0.25, 0.18, 0.05))

    def table(k, items=True, phone=None):
        """v4's table, same shape and marks, in the canon desk's colours (lock v3 counter): a light top, the warm
        front a step darker, the apron and the grooves darker again."""
        c = k.c
        t0, X0, X1 = S.TABLE_TOP, S.TABLE_X0, S.TABLE_X1
        kit.cut(k, [(X0 + 10, t0), (X1 - 10, t0), (X1, t0 + 18), (X0, t0 + 18)], bs.TOP, lw=2.2)
        kit.rect(k, X0, t0 + 18, X1 - X0, 12, bs.FRONT_DARK_V3, 970, shadow=False, lw=2)
        kit.rect(k, X0 + 12, t0 + 30, X1 - X0 - 24, S.FEET + 14 - (t0 + 30), bs.FRONT_V3, 972, lw=2)
        c.set_source_rgb(*bs.FRONT_DARK_V3); c.set_line_width(2)
        for gx in range(X0 + 80, X1 - 40, 120):
            c.move_to(gx, t0 + 32); c.line_to(gx, S.FEET + 12); c.stroke()
        if items:
            S.nameplate(k, S.POS["don"] - 44, t0 + 9)
        if phone:
            S.props.phone_small(k, S.POS["don"] + 70, t0 + 7, 1.0, buzz=(phone == "buzz"))

    def wood(k):
        """The inserts' table top filling the frame: the canon desk's top, its two seams a step darker."""
        c = k.c
        kit.rect(k, -20, -20, 580, 1000, bs.TOP, 930, shadow=False, outline=False)
        c.set_source_rgb(0.80, 0.75, 0.64); c.set_line_width(3)
        for y in (250, 700):
            c.move_to(-10, y); c.line_to(550, y + 14); c.stroke()

    S.wall, S.ficus, S.poster, S.monitor, S.door, S.table = wall, ficus, poster, monitor, door, table
    WOOD_INSERT[0] = wood
    # the panel seen from below (s_pov) and anything else drawn in the table's wood: the canon front
    S.ts.WOOD, S.ts.WOOD_DARK = bs.FRONT_V3, bs.FRONT_DARK_V3


if __name__ == "__main__":
    out, canon_src = sys.argv[1], sys.argv[2]
    ts = [float(a) for a in sys.argv[3:]]
    os.makedirs(out, exist_ok=True)
    import bc_anim4 as A4
    A = A4.A
    A.load_pushes()
    for t in ts:
        A.still(t).write_to_png(os.path.join(out, "v4_%07.2f.png" % t))
    bs = load_canon(canon_src)
    setup(A.S, bs)
    for t in ts:
        A.still(t).write_to_png(os.path.join(out, "rs_%07.2f.png" % t))
    print("ok")
