"""Day One v4 in the Blueprint office: the room's two layers, drawn by the CANON room code (DITreneris/uptimez,
src/bp_set.py, main), never by a copy. Runs inside the uptimez checkout's src/ (its own kit, acts_ob, blinds...):
    UPTIMEZ_SRC=/path/to/uptimez/src python3 day1_bp_layers.py out_dir w h scale cx cy z [cx cy z ...]
For each camera it writes back_<i>.png (everything behind Pam) and desk_<i>.png (the desk and the monitor, on
transparency: drawn over Pam). Camera: room point (cx, cy) to the frame's centre, zoom z, frame w x h logical.

Grill picks 9 Dec: the room as locked, minus what arrives in later episodes (STORYLINE.md): the HR robot (ep 3),
Mom, her plate, her mug and the 0 FOUND poster (ep 8), the OUR FIRST CLIENT portrait, the Client, the ARCHIVE
shredder (ep 9), the taped plan (ep 10); the FILES / LOST FILES cabinet's place takes the coffee cabinet (drawn by
Day One, not here). The search box is empty. Nothing in bp_set.py changes: this file calls its pieces in draw()'s
order and leaves out the ones above."""
import os
import sys

SRC = os.environ.get("UPTIMEZ_SRC", "/home/claude/uptimez/src")
sys.path.insert(0, SRC)
os.chdir(SRC)
import cairo        # noqa: E402
import kit          # noqa: E402
import bp_set as bs  # noqa: E402
import fs_set as fs  # noqa: E402
import set_ob as st  # noqa: E402
from kit import INK  # noqa: E402

assert os.path.dirname(os.path.abspath(bs.__file__)) == os.path.abspath(SRC), "bp_set must be the canon's"


def _wink_faces(real_mf):
    """Opt-in face "wink" (Day One v4, 9 Dec: three cold viewers read the canon's "wink" as a tired blink): the
    canon neutral face, then the eye on screen right shut under a lid with a curved lash line, its brow down, the
    other brow up; the glasses drawn again on top. Every other face goes straight through to the canon."""
    import pam_mf as pm

    def mf(inner, gstate, mouth_):
        std = real_mf(inner, gstate, mouth_)

        def face_draw(k, x, y, face, look, glasses=False, seed=0):
            std(k, x, y, face, (-1, look[1] if len(look) > 1 else 0), glasses=glasses, seed=seed)
            c = k.c
            c.new_path(); c.arc(x + 17, y - 1, 14.5, 0, 6.2832); c.set_source_rgb(*pm.SKIN); c.fill()
            c.set_source_rgb(*INK); c.set_line_width(4.4); c.set_line_cap(1)
            c.move_to(x + 5, y - 2); c.curve_to(x + 11, y + 6, x + 23, y + 6, x + 29, y - 2); c.stroke()
            pm._brows(c, x, y, ((-27, -22), (-9, -25)), ((9, -12), (27, -15)), w=3.8)
            pm.glasses_draw(k, x, y, gstate, seed)
        return face_draw
    return mf


def blank_query(k, x, y, w, h):
    """fs.screen types "blueprint"; on day one the box is empty, the cursor blinking at its start."""
    c = k.c
    sc = w / 150.0
    bx, by, bw, bh = x + 8 * sc, y + 21 * sc, w - 16 * sc, 18 * sc
    c.set_source_rgb(1, 1, 1); c.rectangle(bx + 1.2, by + 1.2, bw - 2.4, bh - 2.4); c.fill()
    c.set_source_rgb(*INK); c.rectangle(bx + 6 * sc, by + 3 * sc, 1.6 * sc, 12 * sc); c.fill()


def back(k):
    """bp_set.draw up to the people, without the later episodes' wall things; then Pam's chair."""
    saved = st.DOOR
    st.DOOR = (18, bs.F - 214, 116, 214)
    try:
        x0, w = bs._span()
        k.c.set_source_rgb(*bs.WALL); k.c.rectangle(x0, -40, w, bs.F + 40); k.c.fill()
        bs._wall_band(k)
        bs._floor(k)
        bs._ambience(k)
        st.door(k, 0.85)
        bs._glass_cool(k)
        if bs.DOOR_BLINDS[0]:
            bs.blinds.draw(k, st.DOOR, bs.DOOR_BLINDS[0], tone=bs._day_tone, seed=4900, cord=2)
        bs._mat(k)
        bs._ficus(k)
        fs.screen(k, "query", 148, 48, 136, 72)
        blank_query(k, 148, 48, 136, 72)
        bs._logo(k)
        bs._clock(k, 612, 118)
        bs._board(k, 668, 88)
        bs._cctv(k, 756, 100)
        bs._certificate(k, 796, 96)
        bs._office_glass(k)
        bs._ceo_door(k)
        bs._chair(k, bs.PAM[0] - 36, bs.BACK)
    finally:
        st.DOOR = saved


def desk(k):
    """The counter and the monitor; no plan, no plate, no mug (Mom's)."""
    bs._counter(k)
    top = bs.TOP_FRONT
    surface = top - 10
    bs.s3.monitor(k, 676, surface, 0.38)
    c = k.c
    c.save(); c.translate(676, surface); c.scale(0.38, 0.38)
    c.set_source_rgba(0.86, 0.93, 0.96, 0.75); c.set_line_width(6); c.move_to(-20, -41); c.line_to(2, -24); c.stroke()
    c.restore()


def layer(fn, w, h, scale, cx, cy, z, opaque):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * scale), int(h * scale))
    s.set_device_scale(scale, scale)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    if opaque:
        c.set_source_rgb(*bs.WALL); c.paint()
    c.translate(w / 2.0, h / 2.0); c.scale(z, z); c.translate(-cx, -cy)
    fn(k)
    return s


def pam_layer(w, h, scale, cam, spec):
    """Canon Pam alone on transparency (acts_ob's rig: pam_bc.pam inside acts_ob.arms, the canon hands).
    spec: {x, feet, s, pose: an acts_ob act name or a kit 4-tuple of arm angles, face, look}. Returns (surface, hands
    in device pixels)."""
    import json  # noqa
    import acts_ob as ac
    import pam_bc as pb
    import canon_hands
    canon_hands.setup(edition="2026-12-10")
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w * scale), int(h * scale))
    s_.set_device_scale(scale, scale)
    c = cairo.Context(s_); k = kit.Ctx(c, 0)
    cx, cy, z = cam
    c.translate(w / 2.0, h / 2.0); c.scale(z, z); c.translate(-cx, -cy)
    H = kit.PEOPLE["PAM"]["h"]
    pose = spec["pose"]
    if isinstance(pose, str) and pose in ("empty", "empty_low", "stand"):
        sy = -300 * H + 92
        pose = {"empty": ac._pose(H, left=(-22, sy + 60), right=(22, sy + 60)),
                "empty_low": ac._pose(H, left=(-22, sy + 84), right=(22, sy + 84)),
                "stand": (-8, 0, 8, 0)}[pose]
    pose = tuple(pose)
    kit.ARM_POSES["_d1"] = pose
    face = spec.get("face", "neutral")
    try:
        with ac.arms(), canon_hands.people(*spec.get("jobs", ("quiet", "quiet"))):
            hide = spec.get("hide")                         # opt-in: leave one hand undrawn (the film draws the canon grip there)
            if hide:
                o_hand = kit.HAND[0]
                cx_ = spec["x"]
                kit.HAND[0] = lambda k_, hx, hy, *a: None if (hx > cx_) == (hide == "right") else o_hand(k_, hx, hy, *a)
            import pam_mf as pm_
            o_mf = pm_._mf_faces
            if face == "wink":                              # the canon neutral face (her lips too), the wink drawn over it
                pm_._mf_faces = _wink_faces(o_mf)
                face = "neutral"
            try:
                o = pb.pam(k, spec["x"], spec["feet"], spec["s"], "_d1", face, look=tuple(spec.get("look", (0, 0))), seed=40,
                           mouth=spec.get("mouth"))
            except Exception:
                o = pb.pam(k, spec["x"], spec["feet"], spec["s"], "_d1", "neutral", look=tuple(spec.get("look", (0, 0))), seed=40)
            finally:
                pm_._mf_faces = o_mf
    finally:
        del kit.ARM_POSES["_d1"]
    hands = [c.user_to_device(*xy) for xy in o["hands"]]
    return s_, hands


if __name__ == "__main__":
    if sys.argv[1] == "pam":                   # pam out_dir w h scale specs.json  (one spec per line: cam + spec)
        import json
        out, w, h, scale, specs = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
        os.makedirs(out, exist_ok=True)
        res = []
        for i, line in enumerate(open(specs).read().splitlines()):
            job = json.loads(line)
            surf, hands = pam_layer(w, h, scale, job["cam"], job["spec"])
            surf.write_to_png(os.path.join(out, "pam_%d.png" % i))
            res.append([list(map(float, hh)) for hh in hands])
        json.dump(res, open(os.path.join(out, "pam_hands.json"), "w"))
        print("pam layers", len(res))
        sys.exit(0)
    out, w, h, scale = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
    cams = [tuple(map(float, sys.argv[i:i + 3])) for i in range(5, len(sys.argv), 3)]
    os.makedirs(out, exist_ok=True)
    for i, (cx, cy, z) in enumerate(cams):
        layer(back, w, h, scale, cx, cy, z, True).write_to_png(os.path.join(out, "back_%d.png" % i))
        layer(desk, w, h, scale, cx, cy, z, False).write_to_png(os.path.join(out, "desk_%d.png" % i))
    print("layers", len(cams), "from", os.path.abspath(bs.__file__))
