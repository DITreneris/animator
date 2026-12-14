"""Secret Santa v14 board v1 (Tomas 14 Dec: "daryk board"). Stills only, no render.

The room shots are new compositions: the Blueprint room through set sheet v2's cameras and marks (ss14_set_sheet),
the Christmas props of props sheet v2, and v13's own characters with v13's poses, faces and props, drawn at the
canon home scales (Pam and Sofía 0.47, Don 0.60, the robot 0.48: the set sheet's stand-ins, measured). Their hands are
v13's, unchanged: ss_hands6 (edition 2026-12-10) and ss_mid62's per-shot hooks, as the shipped film draws them
(Tomas 14 Dec: no hand work). Glasses stay on the chain from shot 4 on (no "back on" beat). The close-ups and
inserts are v13's frames as they are (ss_anim6 at the same moment): their room, APPROVED and the trims come later.
python3 ss14_board.py OUTDIR"""
import math
import os
import sys

import cairo
import kit
import ss_hands6 as sh

sh.setup()                                    # v13's hands: canon_hands edition "2026-12-10", unchanged
import ss14_set_sheet as S                    # noqa: E402
import ss_mid62 as mid                        # noqa: E402
import ss_sb as sb                            # noqa: E402
import pam_ss as ps                           # noqa: E402
import don_ss as ds                           # noqa: E402
import robot_ss as rs                         # noqa: E402
import sofia_ss as so                         # noqa: E402
import xmas_bubbles as xb                     # noqa: E402
import speech                                 # noqa: E402
import speech_gate as gate                    # noqa: E402

speech.series_look()                          # the series' bubble look (9 Dec): Lilita 30, the robot bold mono 26
FAULTS = []                                   # (key, line, fault) from speech_gate.check on every bubble
KEY = [""]
TITLE = ["SECRET SANTA v14  ·  BOARD v2  (one shot per line; canon bubbles; v13 people and hands)"]

W, H = S.W, S.H
SC = {"PAM": 0.47, "SOFIA": 0.47, "DON": 0.60, "ROBOT": 0.48}
CAM = {n.split()[0]: cam for n, _, cam, _ in S.CAMS}


def scr(cam, x, y):
    cx, cy, z = cam
    return ((x - cx) * z + W / 2, (y - cy) * z + H / 2)


def above(cam, head, lift):
    x, y = scr(cam, *head)
    return (x, y - lift)


def room(cam_i):
    lay = S.layers([CAM[str(cam_i)]])[0]
    return lay


def compose(cam_i, behind, front, after=None, v13_name=None, gifts=False):
    """The room's back layer, the wall dressing, `behind(k)` (drawn under the counter), the counter layer, the gifts,
    `front(k)`, then `after(k, outs)` in screen space (bubbles). People are drawn in room units through the camera."""
    cam = CAM[str(cam_i)]
    back, desk = room(cam_i)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_surface(back, 0, 0); c.paint()
    outs = {}
    with sh.frame(), sh.shot(v13_name or "s2b"), mid.frame(v13_name or "s2b"):
        c.save(); S.cam(c, *cam); S.wall_dressing(k)
        if behind:
            outs.update(behind(k) or {})
        c.restore()
        c.set_source_surface(desk, 0, 0); c.paint()
        c.save(); S.cam(c, *cam)
        if gifts:
            S.gifts(k)
        if front:
            outs.update(front(k) or {})
        c.restore()
    if after:
        import ss_anim6 as A
        after(k, outs, cam, s)
    return s


T1 = 10.0                                         # xmas_bubbles' pop is done by then: the box at rest


def say(k, surf, text, head, others=(), avoid=(), mono=False, shout=False, name=None):
    """The canon's one drawer (rules-bubbles.md), checked on the pixels it painted. head (x, y, r) in 540 space, or None
    for a speaker off the frame (`card`)."""
    surf.flush()
    before = gate.snapshot(surf)
    box, tip = speech.draw(k, text, head, others=others, avoid=avoid, mono=mono, shout=shout, name=name)
    surf.flush()
    fill = speech.SHOUT_FILL if shout else (speech.TINT if (mono and speech.ROBOT[0]) else None)
    faces = ([head] if head else []) + list(others)
    for f in gate.check(surf, box, tip, faces, before=before, avoid=avoid, fill=fill):
        FAULTS.append((KEY[0], text.split("\n")[0], f))
    return box, tip


def face(cam, out, who):
    """A rig's head in 540 space: (x, y, r), r = 50 x the rig's scale x the camera's zoom (canon_picture)."""
    x, y = scr(cam, *out["head"])
    return (x, y, 50 * SC[who] * cam[2])


def rect_scr(cam, x0, y0, x1, y1):
    a, b = scr(cam, x0, y0), scr(cam, x1, y1)
    return (a[0], a[1], b[0], b[1])


def keep_clear(cam):
    """The signs and story props a bubble must not cover: the SECRET SANTA sign, Don's door plate, the gifts."""
    sx, sy, ss_ = S.SIGN
    return [rect_scr(cam, sx - 80 * ss_, sy - 50 * ss_, sx + 80 * ss_, sy + 50 * ss_),
            rect_scr(cam, *S.PLATE[:1], 164, S.PLATE[1], 196) if False else rect_scr(cam, S.PLATE[0], 164, S.PLATE[1], 196),
            rect_scr(cam, S.GIFTS_X[0], 295, S.GIFTS_X[1], 340)]


def pam(k, mark="PAM", pose="stand", face="neutral", **kw):
    x, f = S.MARK[mark]
    return ps.pam(k, x, f, SC["PAM"], pose, face, **kw)


def sofia(k, pose="stand", face="neutral", **kw):
    x, f = S.MARK["SOFIA"]
    return so.sofia(k, x, f, SC["SOFIA"], pose, face, seed=95, **kw)


def don(k, mark="DON", pose="stand", face="smug", **kw):
    x, f = S.MARK[mark]
    return ds.don(k, x, f, SC["DON"], pose, face, **kw)


def robot(k, mark="ROBOT", pose="stand", face="eager", **kw):
    x, f = S.MARK[mark]
    return rs.robot(k, x, f, SC["ROBOT"], pose, face, **kw)


# ---------------------------------------------------------------- the room keys
def k_whisper():
    def front(k):
        o2 = sofia(k, "stand", "neutral", look=(-0.8, 0.1))
        o = pam(k, pose=ps.POSE_WHISPER, face="neutral", look=(-1, 0), lean=4, lips=None)
        sb.lipstick_in_hand(k, o, SC["PAM"], 1.0)
        return {"pam": o, "sofia": o2}

    def after(k, o, cam, surf):
        say(k, surf, "Sofía… do you think I could pull off nude?", face(cam, o["pam"], "PAM"),
            others=[face(cam, o["sofia"], "SOFIA")], avoid=keep_clear(cam))
    return compose(2, None, front, after, "s1")


def k_lips():
    def front(k):
        o2 = sofia(k, "compact", "knowing", look=(-0.8, 0.1), compact_open=1.0)
        o = pam(k, pose="stand", face="neutral", look=(0.6, 0.2), apply=True)
        return {"pam": o, "sofia": o2}

    def after(k, o, cam, surf):
        say(k, surf, "On your lips, Pam.", face(cam, o["sofia"], "SOFIA"), others=[face(cam, o["pam"], "PAM")],
            avoid=keep_clear(cam))
    return compose(2, None, front, after, "s2b")


def k_mirrors():
    def front(k):
        o2 = sofia(k, "compact", "knowing", look=(-0.8, 0.1), compact_open=1.0)
        o = pam(k, pose="stand", face="neutral", look=(-1, 0.1), apply=True)
        return {"pam": o, "sofia": o2}

    def after(k, o, cam, surf):
        say(k, surf, "Don notices mirrors.", face(cam, o["sofia"], "SOFIA"), others=[face(cam, o["pam"], "PAM")],
            avoid=keep_clear(cam))
    return compose(2, None, front, after, "s2b")


def k_door():
    def front(k):
        r = robot(k, "ROBOT_DOOR", rs.POSE_CLIP, "tick")
        hx, hy = r["hands"][1]
        rs.clipboard(k, hx + 6 * SC["ROBOT"], hy - 4 * SC["ROBOT"], 1.2 * SC["ROBOT"], True, 42)
        d = don(k, "DON_DOOR", ds.POSE_WIDE_CARD, "showman", card="hand")
        return {"don": d, "robot": r}

    def after(k, o, cam, surf):
        rx, ry = scr(cam, *o["robot"]["screen"])
        say(k, surf, "Secret Santa! HR-approved!", face(cam, o["don"], "DON"),
            others=[(rx, ry, 40 * SC["ROBOT"] * cam[2])], avoid=keep_clear(cam), shout=True)
        x, y = scr(cam, *o["robot"]["hands"][1])
        xb.burst(k, "THUNK", min(x, 400), y + 40, T1, 0, size=34)
    return compose(3, None, front, after, "s3b")


def k_glasses():
    def front(k):
        d = don(k, "DON", "stand", "smug", look=(-1, 0.4), shades="down", lean=-8)
        o = pam(k, pose=ps.POSE_GLASSES_OUT, face="hopeful", look=(1, -0.35), glasses="hand", lean=2)
        return {"pam": o, "don": d}

    def after(k, o, cam, surf):
        say(k, surf, "Agent Santa. Licensed to gift.", face(cam, o["don"], "DON"), others=[face(cam, o["pam"], "PAM")],
            avoid=keep_clear(cam))
    return compose(4, None, front, after, "s4b")


def k_bring():
    def front(k):
        d = don(k, "DON", "stand", "neutral", look=(-1, -0.1), shades="down", lean=4)
        o = pam(k, pose=ps.POSE_SHY, face="hopeful", look=(1, -0.1), glasses="chain", lean=4)
        return {"pam": o, "don": d}

    def after(k, o, cam, surf):
        say(k, surf, "Don… what would you like Santa to bring?", face(cam, o["pam"], "PAM"),
            others=[face(cam, o["don"], "DON")], avoid=keep_clear(cam))
    return compose(4, None, front, after, "s5b")


def barred_on_gift(k):
    """Her barred tag on her red gift (Tomas 14 Dec: the end needs no new hand; the tag is left there)."""
    x, y, w, h = S.GIFTS[0][:4]
    c = k.c
    c.save(); c.translate(x + 9, y - h * S.GIFT_S - 4); c.scale(0.30, 0.30)
    sb.sss.tag(k, 0, 0, 1.0, ("from", "to", "kiss"), rot=0.22)
    c.restore()


def k_wide(face_r="eager", line=None, last=False):
    def front(k):
        barred_on_gift(k)
        r = robot(k, "ROBOT", "stand", face_r)
        d = don(k, "DON_END", "stand", "smug", look=(-1, -0.2), shades="down")
        o = pam(k, pose=ps.POSE_SHY, face="incredulous", look=(1, 0.3), glasses="chain")
        return {"pam": o, "don": d, "robot": r}

    def after(k, o, cam, surf):
        if line:
            rx, ry = scr(cam, *o["robot"]["screen"])
            say(k, surf, line, face(cam, o["pam"], "PAM"),
                others=[face(cam, o["don"], "DON"), (rx, ry, 40 * SC["ROBOT"] * cam[2])], avoid=keep_clear(cam))
    return compose(7, None, front, after, "s15b", gifts=True)


def k_push():
    def front(k):
        barred_on_gift(k)
        r = robot(k, "ROBOT", "stand", "proud", talk=0.6)
        o = pam(k, pose=ps.POSE_SHY, face="incredulous", look=(1, -0.2), glasses="chain")
        return {"pam": o, "robot": r}

    def after(k, o, cam, surf):
        rx, ry = scr(cam, *o["robot"]["screen"])
        say(k, surf, "He won't.", (rx, ry, 40 * SC["ROBOT"] * cam[2]), others=[face(cam, o["pam"], "PAM")],
            avoid=keep_clear(cam), mono=True)
    return compose(8, None, front, after, "s15b", gifts=True)


# ---------------------------------------------------------------- v13's own frames for the close-ups and inserts
def v13(t, line=None):
    """v13's frame with its old xmas_bubbles boxes left out; `line` is the canon bubble put back:
    ("card", text, name) for a speaker off the frame, or ("side", text, (x, y, r), mono) read off v13's frame."""
    import engine_v
    import ss_anim6 as A
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    saved = (xb.speech, xb.shout)
    xb.speech = xb.shout = (lambda *a, **kw: None)
    try:
        engine_v.render(A, int(round(t * 30)), s)
    finally:
        xb.speech, xb.shout = saved
    if line:
        k = kit.Ctx(cairo.Context(s), 0)
        if line[0] == "card":
            say(k, s, line[1], None, name=line[2])
        else:
            say(k, s, line[1], line[2], mono=line[3])
    return s


KEYS = [
    ("0.0", "CU Pam: frame 0 (v13)", lambda: v13(0.0)),
    ("1.6", "2 Sofía + Pam: the whisper", k_whisper),
    ("3.0", "2: 'On your lips, Pam.'", k_lips),
    ("6.5", "2: 'Don notices mirrors.'", k_mirrors),
    ("9.5", "3 Don's door + THUNK", k_door),
    ("12.5", "4 Pam + Don: glasses out", k_glasses),
    ("13.6", "glasses insert (v13)", lambda: v13(13.6, ("card", "Agent Santa. Licensed to gift.", "DON"))),
    ("16.0", "4: 'what would you like'", k_bring),
    ("19.0", "CU Don (v13)", lambda: v13(19.0, ("side", "Sofía.", (270, 295, 237), False))),
    ("21.8", "CU Pam (v13)", lambda: v13(21.8)),
    ("24.5", "writing insert (v13)", lambda: v13(24.5)),
    ("26.5", "CU Pam kiss (v13)", lambda: v13(26.5)),
    ("28.5", "CU robot screen (v13)", lambda: v13(28.5, ("side", "Personal data detected. Anonymizing.", (267, 670, 180), True))),
    ("32.5", "bars insert (v13)", lambda: v13(32.5)),
    ("34.6", "CU Pam stare (v13)", lambda: v13(34.6)),
    ("36.0", "7 Wide: 'Will Don get it?'", lambda: k_wide("eager", "Will Don get it?")),
    ("38.0", "8 Push-in: 'He won't.'", k_push),
    ("40.0", "APPROVED insert (v13)", lambda: v13(40.4, ("card", "You're welcome.", "HR"))),
    ("41.5", "7 last wide", lambda: k_wide("tick", None, True)),
    ("42.4", "CU Pam: the end (v13)", lambda: v13(42.4)),
]


def sheet(out, frames):
    tw, th, pad, cols = 216, 384, 18, 7
    rows = math.ceil(len(frames) / cols)
    Wd = pad + cols * (tw + pad)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, Wd, 96 + rows * (th + 52) + 20)
    c = cairo.Context(s)
    c.set_source_rgb(0.97, 0.96, 0.93); c.paint()
    c.select_font_face("Inter", 0, 1); c.set_font_size(22); c.set_source_rgb(*kit.INK)
    c.move_to(pad, 38); c.show_text(TITLE[0])
    c.select_font_face("Inter", 0, 0); c.set_font_size(12.5)
    c.move_to(pad, 62); c.show_text("v13's characters, poses and hands (edition 2026-12-10) on set sheet v3's marks and cameras; glasses on the chain "
                                    "from 4; the barred tag left on her gift. Times are v13's, before the trims.")
    c.move_to(pad, 80); c.show_text("Red: the platform overlays. Each frame also as a full-size PNG.")
    for i, (t, lab, f) in enumerate(frames):
        x = pad + (i % cols) * (tw + pad)
        y = 96 + (i // cols) * (th + 52)
        c.save(); c.translate(x, y); c.scale(tw / W, th / H); c.set_source_surface(f, 0, 0); c.paint()
        S.dead_zones(c); c.restore()
        c.set_source_rgb(*kit.INK); c.set_line_width(1); c.rectangle(x, y, tw, th); c.stroke()
        c.select_font_face("Inter", 0, 1); c.set_font_size(11.5); c.move_to(x, y + th + 16); c.show_text(t + " s")
        c.select_font_face("Inter", 0, 0); c.set_font_size(10.5); c.move_to(x, y + th + 31); c.show_text(lab)
    s.write_to_png(out)


def build(keys):
    """Every frame in memory first; nothing is written here."""
    del FAULTS[:]
    frames = []
    for t, lab, fn in keys:
        KEY[0] = t
        frames.append((t, lab, fn()))
    return frames


def main(d):
    """The hard stop (Tomas 14 Dec): a frame whose bubble fails speech_gate is never written, and neither is the sheet.
    Exit 1 on any fault."""
    frames = build(KEYS)
    if FAULTS:
        for f in FAULTS:
            print("BUBBLE FAULT", *f)
        print("bubble faults: %d. NOTHING WRITTEN." % len(FAULTS))
        sys.exit(1)
    os.makedirs(d, exist_ok=True)
    for t, lab, f in frames:
        f.write_to_png(os.path.join(d, "ss14_board_%05.1f.png" % float(t)))
    sheet(os.path.join(d, "ss14_board_v2.png"), frames)
    print("bubble faults: 0")


def selftest():
    """The stop must stop: a bubble planted on Pam's face (head given as the other speaker's) must fail the gate."""
    def planted():
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(s); c.set_source_rgb(0.9, 0.85, 0.75); c.paint()
        k = kit.Ctx(c, 0)
        say(k, s, "On your lips, Pam.", (270, 480, 60), others=[(270 + 140, 480, 60), (270 - 140, 480, 60)])
        return s
    build([("plant", "bubble between two faces", planted)])
    ok = bool(FAULTS)
    print("board stop plant: %s (%s)" % ("PASS" if ok else "FAIL: the plant was not caught", FAULTS[:1]))
    del FAULTS[:]
    return ok


if __name__ == "__main__":
    if sys.argv[1:2] == ["selftest"]:
        sys.exit(0 if selftest() else 1)
    if not selftest():
        sys.exit(1)
    main(sys.argv[1] if len(sys.argv) > 1 else "../secret-santa")
