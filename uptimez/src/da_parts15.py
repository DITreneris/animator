"""The Double Agent 15a in two parts (30 Dec, Tomas: "gal dar reikia pjauti i dvi dalis?" -> "darom").
  part 1 "An expense." (15a1): the throne, the tape, Father's ticket, the office; it ends with the robot at the throne and
  Don running back to it, so the loop's first line "Robots are not allowed." answers its last picture.
  part 2 "Your rule." (15a2): the heel, then a NEW shot 0.2: Don's toe on his own line, "Nobody crosses this line." /
  "Nobody?" / "Nobody!", which is what Mom hands back to him in 3.4."""
import math

AT02 = {"n1": 0.12, "n2": 2.15, "n3": 2.85}                   # his rule, the robot, him again
LEN02 = 3.75
TOE = ((0.75, 1.12), (1.50, 1.90), (2.90, 3.25))             # his toe on the line: "crosses", "line", "Nobody!"
DON_X, ROBOT_X = -34, 38                                     # from 3.4's marks (don_peek, mom_wall)


def s02_cast(t):
    import da_anim_s1 as A
    import da_anim_s3 as S3
    import da_layouts as L
    import kit
    td = A.drawn(t)

    def cast(k_):
        h, c = {}, k_.c
        S3.declare((("robot", "L", "robot_rest", "at rest"), ("robot", "R", "robot_rest", "at rest"),
                    ("don", "L", "quiet", "quiet"), ("don", "R", "quiet", "quiet")), k_)
        q = A.ease(A.seg(td, 2.03, 2.23)) - A.ease(A.seg(td, 2.85, 3.0))                    # its head tips as it asks
        mx, _ = S3.MARKS["mom_wall"]; rx, rf = mx + ROBOT_X, S3.F + 44
        L.shadow(k_, rx, rf + 2, 34)
        L.rp.HEAD_ROT[0] = -0.20 * q
        try:
            h["robot"] = A.robot_canon(k_, rx, rf, {}, tilt=-0.05 - 0.07 * q, look=(-1, -0.3))
        finally:
            L.rp.HEAD_ROT[0] = None
        x, f = S3.MARKS["don_peek"]; x += DON_X; s_ = A.SC["don"]
        toe = max([math.sin(math.pi * A.seg(td, a, b)) for a, b in TOE] + [0.0]) ** 0.7
        lean = 0.05 + 0.07 * A.ease(A.seg(td, 2.80, 2.95))
        L.DON_FEET[0] = (x, f); L.shadow(k_, x, f + 2, 36)
        c.save(); c.translate(x, f); c.rotate(lean); c.translate(-x, -f)
        kit.MOUTH[0] = 0.8 if any(__import__("da_split").talk(q_, AT02[q_], td) for q_ in ("n1", "n3")) else None
        try:
            o = A.rig_hands(k_, lambda kk, a4: L.dp.don(kk, x, f, s_, a4, "hard", (1, 0.2), chin=1, knee=0.62 * toe, hands=False), s_, {})
        finally:
            kit.MOUTH[0] = None
        c.restore()
        h["don"] = A._head(o, "don")
        return h
    return cast


def s02_surface(t):
    import da_split as D
    from da_motion import frame
    return frame(s02_cast(t), D._CAM["3.4"][0], tag=True, clips=20, office=dict(client="stand", sofia=True))


# the new and the renamed bubbles, measured on the new frames (30 Dec, Tomas on "SOFIA:": no names in the boxes; the tail
# points at whoever speaks, off the frame too): who, line, head, mouth, above, others, mono, aim, box or None
BUBBLES = {
    "N1": ("DON", "Nobody crosses this line.", (98, 245, 72), (98, 273), (112, 165), [(372, 455, 55)], False, None, None),
    "N2": ("ROBOT", "Nobody?", (372, 455, 55), None, (368, 392), [(98, 245, 72)], True, None, None),
    "N3": ("DON", "Nobody!", (110, 245, 72), (112, 275), (124, 165), [(372, 455, 55)], False, None, None),
    "L2": ("ROBOT", "He pays you.", (355, 450, 28), None, (350, 412), [(92, 375, 40)], True, None, None),          # 1.3
    "L2b": ("ROBOT", "He pays you.", (552, 350, 26), None, None, [], True, (512, 350), None),                      # 1.3b
    "L11": ("CLIENT", "Pam. We need you.", (500, 318, 26), None, None, [(212, 322, 62)], False, (470, 318), (280, 276, 454, 354)),     # (v17: off her face, at the door it comes from)
}

KEEP = {"15a1": ("1.1h", "s1 1.1 from 0.6 s - 1.3", "s1 1.3b-1.3b", "s2 2.1-2.1", "2.2"),
        "15a2": ("0.0", "0.1t", "0.2", "2.4", "3.1", "s3 3.2-3.2", "3.2b", "3.3", "s3 3.3r-3.3r", "3.4", "4.1", "5.1", "s4 4.2-4.2", "5.2")}
LEN22 = 3.4                                                  # part 1's last shot: he runs back to his throne


def _label(s):
    return s[3] if s[0] == "src" else s[1]


def _frames(s):
    return s[2] - s[1] if s[0] == "src" else (s[2][2] - s[2][1]) if s[0] in ("re", "pic") else int(round(s[2] * 30))


def episodes(all15a):
    """the two parts out of 15a's own list of shots"""
    by = {_label(s): s for s in all15a}
    s22 = by["2.2"]
    new = {"2.2 loop": ("new", "2.2", LEN22, s22[3], [(0.45, "casters", 0.16), (1.55, "clack", 0.45), (1.7, "casters", 0.16), (3.0, "skid", 0.35)], s22[5]),
           "0.2": ("new", "0.2", LEN02, "s02_surface", [(TOE[0][0] + 0.18, "tik", 0.4), (TOE[1][0] + 0.2, "tik", 0.4),
                                                        (TOE[2][0] + 0.17, "tik", 0.5)], AT02)}
    h = by["1.1h"]; new["1.1h loop"] = h[:4] + ([(0.22, "tag flick", 0.35)],) + h[5:]   # (30 Dec) the ticket spins to the price
    B15 = __import__("da_beat15"); q = by["3.4"]; a = B15.ADD34                             # (30 Dec, v16) the wall, the small cup
    new["3.4 wall"] = ("new", "3.4", q[2] + a, q[3], [(0.40, "quiet steps", 0.6), (B15.HIT, "boing", 0.9), (0.42, "skid", 0.35), (q[4][-1][0] + a, "needles", 0.4)],
                       {k: v + a for k, v in q[5].items()})
    new["4.1 cup"] = ("new", "4.1", B15.LEN41, "s41_surface", [(0.05, "quiet steps", 0.5), (0.87, "cup on saucer", 0.7)], {})
    SN = __import__("da_snatch15"); q = by["2.4"]                                             # (30 Dec) Pam is taken; one mug in the gift
    new["3.3 snatch"] = ("new", "3.3", SN.LEN, "s33_surface", SN.CUES, {"s3:3.3": 0.45})
    new["2.4 one"] = q[:4] + ([],) + q[5:]
    RK = __import__("da_rake15")                                                              # (30 Dec) the tape hits his chin at 0:00
    new["0.0 rake"] = ("new", "0.0", RK.LEN0, "ins_52e", RK.CUES0, {}); new["0.1t"] = ("new", "0.1t", RK.LEN1, "s01t_surface", RK.CUES1, {})
    v16 = {"3.3": "3.3 snatch", "2.4": "2.4 one", "0.0": "0.0 rake"}
    return {ep: [new[v16[l]] if ep == "15a2" and l in v16 else new["3.4 wall"] if (ep, l) == ("15a2", "3.4") else new["4.1 cup"] if (ep, l) == ("15a2", "4.1") else new.get("2.2 loop") if (ep, l) == ("15a1", "2.2") else new["1.1h loop"] if (ep, l) == ("15a1", "1.1h") else new.get(l) or by[l] for l in labs] for ep, labs in KEEP.items()}


def windows(ep, marks):
    """(row, first frame, last frame): 15a's own windows moved with their shots, the renamed and the new bubbles"""
    import da_split as D
    import da_split_bubbles as B
    at, n = [], 0
    for s in D.EPISODES["15a"]:
        at.append((n, _label(s))); n += _frames(s)
    new = {lab: g for g, lab in marks}
    out = []

    def row(lid):
        w, t, h, m, a, o, mono, aim, _pin = BUBBLES[lid]
        if aim:
            B.AIM[lid] = aim
        return (lid, ep, 0, "-", w, t, h, m, a, o, mono)
    for r, f0, f1 in B.windows("15a", at):
        g, lab = [q for q in at if q[0] <= (f0 + f1) // 2][-1]
        if r[0] == "L2":                                     # one line over a cut: at the robot, then from off the frame
            if "s1 1.3b-1.3b" in new:
                c = new["s1 1.3b-1.3b"]; g3 = [q for q in at if q[1] == "s1 1.3b-1.3b"][0][0]
                out += [(row("L2"), c - (g3 - f0), c - 1), (row("L2b"), c, c + f1 - g3)]
            continue
        if lab in new:
            d = int(round(__import__("da_beat15").ADD34 * 30)) if (ep, lab) == ("15a2", "3.4") else 0
            f0, f1 = f0 + d, f1 + d
            out.append((row("L11") if r[0] == "L11" else r, new[lab] + f0 - g, new[lab] + f1 - g))
    if "0.2" in new:
        g = new["0.2"]
        for lid, a, b in (("N1", AT02["n1"], AT02["n2"] - 0.04), ("N2", AT02["n2"], AT02["n3"] - 0.04), ("N3", AT02["n3"], LEN02 - 0.04)):
            out.append((row(lid), g + int(round(a * 30)), g + int(round(b * 30))))
    return sorted(out, key=lambda q: q[1])
