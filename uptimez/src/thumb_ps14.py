"""PICK A SIDE (episode 14): the cover, three versions (28 Dec; /cover, docs/rules-covers.md 0-2). The film's own rigs, faces and hands
on a plain wall under a cover camera; no film frame is cropped. The series' joke title (thumb_dh_loops.headline's type).
  A EVERYONE'S WITH ME.  Don, eyes shut, thumbs up, alone on his side of the line; the whole office on the other
  B WHO INVITED YOU?     Don's face through the fallen blind; three women look down at him
  C PICK A SIDE.         Don orders it with the tape roll; his mother stands on both sides
python3 thumb_ps14.py OUT [A B C]"""
import inspect, os, sys, textwrap
import cairo
OUT, VS = sys.argv[1], sys.argv[2:] or list("ABC"); sys.argv = ["x"]
import ps_film_fix as fx, ps_film as pf, ps_scenes as ps
fx.setup(); exec(textwrap.dedent(inspect.getsource(fx.master).split("import os, shutil, subprocess\n")[1].split("ps.HIRES[0] = 2")[0]), dict(ps=ps, pf=pf, dp=fx.dp))
import ps_gem_hands as PG, ps_don_canon as DC, ps_cast_canon as CC, ps_frame as FR, ps_don_faces as DF, ps_sofia_faces as SF, ps_cut10 as CUT, ps_life, kit
PG.install(); DC.install(); CC.install(); FR.install(); ps.HIRES[0] = 2
INK, GOLD = (0.13, 0.11, 0.10), (0.98, 0.80, 0.22); F, X = ps.F, ps.tape_x


def headline(c, lines, y, size=190, lead=.93, w=950):
    c.identity_matrix(); c.select_font_face("Lilita One"); c.set_font_size(size)
    while max(c.text_extents(t).x_advance for t in lines) > w:
        size -= 2; c.set_font_size(size)
    for i, t in enumerate(lines):
        yy = y + i * size * lead; x = 540 - c.text_extents(t).x_advance / 2; c.set_line_join(1)
        c.new_path(); c.move_to(x + 8, yy + 11); c.text_path(t); c.set_source_rgba(0, 0, 0, .35); c.set_line_width(24); c.stroke_preserve(); c.fill()
    for i, t in enumerate(lines):
        yy = y + i * size * lead; x = 540 - c.text_extents(t).x_advance / 2
        c.new_path(); c.move_to(x, yy); c.text_path(t); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*GOLD); c.fill()


def wall(c, fy):
    """the office's wall and floor, lit in the middle, nothing on it"""
    c.set_source_rgb(.918, .867, .765); c.paint(); g = cairo.RadialGradient(270, 330, 60, 270, 380, 620); g.add_color_stop_rgba(0, 1, .97, .88, .55); g.add_color_stop_rgba(1, .55, .42, .25, .22); c.set_source(g); c.paint()
    c.rectangle(0, fy, 540, 960 - fy); c.set_source_rgb(.722, .635, .502); c.fill(); c.set_source_rgb(*INK); c.set_line_width(4); c.move_to(0, fy); c.line_to(540, fy); c.stroke()


def look(sid, t, don=None, sofia=None):
    PG.use(sid, t); ps_life.STILL.add(sid)
    if don: DF.FACES[sid] = [(-9, *don)]
    if sofia: SF.FACES[sid] = [(-9, *sofia)]


def A(k, cam):
    look("6.1E", 1.0, (111,), (356, 1)); L = X(100); CUT_tape(k)
    ps.mom(k, (L + 60, F + 14), "folded", "unimpressed", (-1, .3)); ps.pam(k, (L + 122, F + 30), "cup_mid", "quiet", (-1, 0)); SOF(k, (L + 36, F + 60), "stand", "smile", (-1, 0), None, False)
    ps.robot(k, (L + 100, F + 112), arms=((-10, 0), (10, 0)), look=(-1, 0), tilt=-.05); ps.don(k, (L - 58, F + 112), "thumbs", "smug", (0, 0))


def curl(k, sh):
    """his one hair, out over the slats (the film's blind hides it): the rig's own, lifted off the whole figure"""
    g = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1200, 1200); gc = cairo.Context(g); gc.translate(600, 1150); gc.scale(4, 4); o, _ = ps.don(pf.Ctx(gc, 0), (0, 0), "stand", "neutral", (0, 0)); hx, hy = o["head"][:2]; s_ = ps.SC["don"]
    c = k.c; x, y, z = __import__("ps_story").DON_13[0] * 540, __import__("ps_story").DON_13[1] * 960, __import__("ps_story").DON_13[2] * __import__("ps_story").CAM_13[2]
    c.save(); c.translate(x, y); c.scale(z, z); c.translate(0, 19.5 * s_); c.rectangle(hx - 26 * s_, hy - 100 * s_, 52 * s_, 47 * s_); c.clip(); c.scale(1 / 4, 1 / 4); c.translate(-600, -1150); c.set_source_surface(g, 0, 0); c.paint(); c.restore()


def B(k, cam):
    import mom_bc; cu0 = mom_bc.mo._curler; mom_bc.mo._curler = lambda c, x, y, *a, **kw: cu0(c, x + 5, y + 8, *a, **kw)      # her curler sits in the hair here
    try:
        B_(k, cam)
    finally:
        mom_bc.mo._curler = cu0


def B_(k, cam):
    CUT.K_13[:] = [(0, 0, 1), (9, 0, 1)]                       # upright, as approved: the film leans him since v22
    look("1.3", 1.7, ((95, (69, 70, 71)),), (304,)); sh = pf.SHOT_FN["1.3"](1.7); sh["cast"](k); c = k.c; c.restore(); c.save(); c.translate(270, 585); c.scale(1.36, 1.36); c.translate(-262, -530); sh["fg"](k); curl(k, sh)


def C(k, cam):
    look("2.3", .5, (40,)); CUT_tape(k); ps.mom(k, (X(56), F + 56), "folded", "unimpressed", (-1, .3)); o, _ = ps.don(k, (X(110) - 97, F + 116), (-30, 60, 140, 40), "grin", (1, 0)); ps.roll_up(k, o)


VERS = {"A": (A, (X(100) + 20, F - 89, 1.93), 0, ["EVERYONE'S", "WITH ME."], 375), "B": (B, (433.5, 730, 2.05), 0, ["WHO INVITED YOU?"], 345), "C": (C, (X(80) - 37, F - 58, 2.42), 0, ["PICK A SIDE."], 410)}


def build(v):
    fn, cam, fy, title, ty = VERS[v]; s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); c = cairo.Context(s); c.scale(2, 2); cx, cy, z = cam; wall(c, 480 + (F - cy) * z); k = pf.Ctx(c, 0)
    c.save(); c.translate(270, 480); c.scale(z, z); c.translate(-cx, -cy); fn(k, cam); c.restore(); headline(c, title, ty); s.write_to_png("%s/ps_14_cover_%s.png" % (OUT, v)); print(v, flush=True)


def CUT_tape(k):
    CUT.long_tape(k, ps.pss, F, 0, 460)


def SOF(*a):
    return CUT_SOF(*a)


import ps_end10 as E10; CUT_SOF = E10.shots()["fn"]["sof"]
for v in VS:
    build(v)
