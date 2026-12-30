"""PICK A SIDE v10: who says it, how the mouth goes and where the line stands (Tomas, 28 Dec 14:13: every mouth off, bubbles of 4-5-6 rows).
Lips: docs/rules-lipsync.md. Rhubarb's shapes of the take (ps_visemes10), the series' one mouth set (iwry_mouths) through each rig's OWN mouth
argument, 2 frames ahead; nobody has a second mouth painted on the face. The robot: its face glows with its voice.
Bubbles: docs/rules-bubbles.md. speech.series_look (30 / mono 26), never more than two rows, the tail 10-20; a long line in two boxes, one after
the other. install() last, after ps_cut10."""
import json, math, os
VIS = {"A": "M", "B": "C", "C": "E", "D": "A", "E": "O", "F": "U", "G": "F", "H": "E", "X": None}   # of_film, rv_film4_life
AHEAD, DPS = 2 / 30.0, 15
CODE, TALK, _C = {}, [0.0], {}
OPEN = {}                                                     # v21: who: 0..1, how open the voice is, over the last three drawings: the body goes with it
WIDE = {None: 0.0, "M": 0.0, "F": .3, "C": .5, "U": .6, "E": .7, "O": .9, "A": 1.0}
# (shot, line): [(until, rows, x0, y0, "side" | "up" | "below")]: the box never moves while its words are up; only the tail follows
AT = {("1.3", "Who invited you?"): [(9, ["Who invited", "you?"], 170, 586, "below")],
      ("1.4", "My father has a meeting. Without me."): [(1.46, ["My father", "has a meeting."], 20, 300, "side"), (9, ["Without me."], 58, 318, "side")],
      ("2.3", "Pick a side."): [(9, ["Pick a", "side."], 78, 290, "side")],
      ("2.5N", "General Pam? Your step!"): [(1.00, ["General", "Pam?"], 18, 306, "up"), (9, ["Your", "step!"], 36, 325, "up")],
      ("2.6", "I don't pick sides, Donnie."): [(9, ["I don't pick", "sides, Donnie."], 312, 288, "side")],
      ("2.9", "Border breach. One heel."): [(9, ["BORDER BREACH.", "ONE HEEL."], 111, 146, "up")],
      ("2.9b", "Diplomatic heel."): [(9, ["Diplomatic", "heel."], 21, 350, "side")],
      ("2.10", "And you?"): [(9, ["And you?"], 318, 362, "side")],
      ("2.10R", "Both."): [(9, ["BOTH."], 211, 384, "up")],
      ("3.1R", "Smile. Recording."): [(9, ["SMILE.", "RECORDING."], 194, 353, "up")],
      ("3.1R", "Chin up, Donnie."): [(9, ["Chin up,", "Donnie."], 274, 326, "side")],
      ("3.3", "Public post? Human approval required."): [(.90, ["PUBLIC POST?"], 203, 128, "up"), (9, ["HUMAN APPROVAL", "REQUIRED."], 168, 98, "up")],
      ("3.4", "Approved."): [(9, ["Approved."], 73, 256, "up")],
      ("4.3", "That one."): [(9, ["That", "one."], 364, 486, "side")], ("4.3", "Invite her."): [(9, ["Invite her."], 286, 502, "side")], ("4.3", "Her too."): [(9, ["Her too."], 272, 434, "side")],
      ("5.3G", "Access denied."): [(9, ["ACCESS", "DENIED."], 332, 296, "up")], ("5.3G", "Welcome."): [(9, ["WELCOME."], 188, 506, "side")],
      ("5.4C", "Border breach. One CEO."): [(9, ["BORDER BREACH.", "ONE CEO."], 234, 139, "up")],
      ("6.1E", "Everyone's with me."): [(9, ["Everyone's", "with me."], 18, 268, "up")]}


TIP = {("2.9b", "Diplomatic heel."): (6, 30), ("2.10", "And you?"): (-2, 24)}      # v24: the tip moved off her lashes, off his headset, onto the cheek

def cues(take):
    if take not in _C:
        _C[take] = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ps_voices", "visemes", take + ".json")))["mouthCues"]
    return _C[take]


def code_at(take, t, n):
    """the mouth of the drawing that starts t s into the take: a shut m/b/p or an f/v inside it wins (never lost), else what fills most of it"""
    a, b = t + AHEAD, t + AHEAD + 1.0 / DPS; q = []
    for c in cues(take):
        d = min(b, c["end"]) - max(a, c["start"])
        if d > 0:
            q.append((d + (.05 if c["value"] in "AG" and d > .02 else 0), c["value"]))
    return VIS[max(q)[1]] if q else None


def spoken(sid, t):
    """v23 (Tomas 29 Dec, the mouth gate): is somebody speaking here? Then the shot is drawn for every one of the 30 frames, not for every second one"""
    import ps_cut10 as C, ps_film as pf
    real, dt = C.ALIAS.get(sid, (sid, 0)); t += dt
    return any(a - .07 <= t <= a + len(pf._take(k)[0]) / pf._take(k)[1] + .07 for a, k in zip(pf.TAKE_AT.get(real, []), pf.TIMING[real]["takes"]))


def install():
    import cairo, kit, speech, iwry_mouths as im, ps_film as pf, ps_scenes as ps, ps_gem_hands as PG, dh_cast as dc, client_of as cof, robot_ps as rp, ps_don_faces as DF, pm_ps
    look0 = pf.drawing

    def now(sid, t):
        CODE.clear(); OPEN.clear(); TALK[0] = 0.0; line = pf.TIMING[sid]["line"]; i = pf.part_at(sid, t) if line else None
        if i is None:
            return
        who = ps.says(line)[i][0]; tk = pf.TIMING[sid]["takes"][i]; c = code_at(tk, t - pf.TAKE_AT[sid][i], 0)
        if who == "robot":
            TALK[0] = pf.loud(sid, t)
        else:
            if c:
                CODE[who] = c
            OPEN[who] = sum(w * (.35 * WIDE[code_at(tk, t - pf.TAKE_AT[sid][i] - j / 30, 0)] + .75 * pf.loud(sid, t - j / 30)) for j, w in enumerate((.4, .3, .2, .1)))      # v23: the take's loudness too: it never stands still inside a word

    def drawing(sid, t):
        import ps_cut10 as C
        real, dt = C.ALIAS.get(sid, (sid, 0)); swap = None
        if sid in C.RELINE:                                   # another line on the same picture (4.3h: Father once more)
            swap = pf.TIMING[real], pf.TAKE_AT[real]; pf.TIMING[real], pf.TAKE_AT[real] = C.RELINE[sid]
        now(real, t + dt)
        try:
            return look0(sid, t)
        finally:
            CODE.clear(); OPEN.clear(); TALK[0] = 0.0; dc.MOUTH_CODE[0] = None; cof.MOUTH34[0] = None
            if swap:
                pf.TIMING[real], pf.TAKE_AT[real] = swap
    pf.drawing = drawing; pf.mouth = lambda *a, **kw: None     # the ellipse over the face: gone

    # --- each rig's own mouth
    m0 = pm_ps.mom; pm_ps.mom = lambda k, *a, **kw: m0(k, *a, **(dict(kw, mouth={"C": "E", "F": "E", "U": "O"}.get(CODE["mom"], CODE["mom"])) if CODE.get("mom") else kw))      # her own set: M E A O
    s0 = ps.sp.sofia; ps.sp.sofia = lambda k, *a, **kw: s0(k, *a, **(dict(kw, mouth=CODE["sofia"]) if CODE.get("sofia") else kw))
    f0 = dc.father

    def father(*a, **kw):
        dc.MOUTH_CODE[0] = CODE.get("father")
        try:
            return f0(*a, **kw)
        finally:
            dc.MOUTH_CODE[0] = None
    dc.father = father; g = cof.client.__globals__; c0 = g["_face"]

    def his(f0):
        """his turned head: the sound's mouth INSTEAD of his own, and without the turned-down ends of the shut one, which are drawn apart"""
        F = f0.__globals__["FACES"]

        def f(k, y, face, look, mouth, seed, chin):
            v = CODE.get("client"); q = F.get(face); keep = q.get("corners") if isinstance(q, dict) else None; v = v if v and v != "M" else None
            if v and keep:
                q["corners"] = 0
            try:
                return f0(k, y, face, look, v or mouth, seed, chin)
            finally:
                if v and keep:
                    q["corners"] = keep
        return f
    c1 = cof._face; g["_face"] = his(c0)
    if c1 is not c0:
        cof._face = his(c1)
    r0 = rp.robot

    def robot(k, x, feet, s=rp.S_OFFICE, *a, **kw):            # its voice on its face: the rim lights up with it
        o = r0(k, x, feet, s, *a, **kw)
        if TALK[0] > .08 and s > .3:
            c = k.c; sx, sy = o["screen"]; r = 50 * s; q = kw.get("tilt", 0.0); sx, sy = x + (sx - x) * math.cos(q) - (sy - feet) * math.sin(q), feet + (sx - x) * math.sin(q) + (sy - feet) * math.cos(q); c.save()
            for w, al in ((.20, .30), (.09, .95)):
                c.new_path(); c.arc(sx, sy, .84 * r, 0, 2 * math.pi); c.set_source_rgba(.45, .95, 1.0, al * min(1, .25 + TALK[0])); c.set_line_width(w * r); c.stroke()
            c.restore()
        return o
    rp.robot = robot
    DF.CODE = CODE                                            # Don: the canon's eyes, the series' talking mouth

    # --- the boxes
    speech.series_look(); d0 = speech._draw

    def _draw(k, text, head, mouth=None, above=None, aim=None, mono=False, name=None, others=(), avoid=(), pin=None, safe=None):
        v = AT.get((PG.SID[0], text))
        if v is None or head is None:
            return d0(k, text, head, mouth, above, aim, mono, name, others, avoid, pin, safe)
        rows, x0, y0, how = next(q[1:] for q in v if PG.T[0] < q[0]); kk = k if isinstance(k, speech.Ctx) else speech.Ctx(k, 0); _r, size, font, _w, _h = speech._metrics(kk, text, mono); c = kk.c; w = 0
        for r in rows:
            c.select_font_face(font, 0, speech._weight(font)); c.set_font_size(size); w = max(w, c.text_extents(r).x_advance)
        box = (x0, y0, x0 + w + 28, y0 + size * 1.15 * len(rows) + 18); hx, hy, r = head; my = mouth[1] if mouth is not None else hy + .35 * r
        if how == "up":
            tip = (above[0], above[1]) if above is not None and mono else (min(max(hx, box[0] + 24), box[2] - 24), 0)
            if not mono:                                      # the bare scalp under the box's own middle, beside the curl
                dx = tip[0] - hx; tip = (tip[0], hy + 2 - math.sqrt(max(0, (1.0 * r) ** 2 - dx * dx)))
        elif how == "below":
            tip = (hx, hy + .93 * r)
        else:
            side = 1 if (box[0] + box[2]) / 2 > hx else -1; dx, dy = TIP.get((PG.SID[0], text), (0, 0)); 
            if (PG.SID[0], text) == ("4.3", "Invite her."):          # v25: he leans in, the tail stays at his cheek
                import ps_cut10 as C10, ps_life as PL; u_ = PL.ev(C10.LEAN_43, PG.T[0], C10.LEN["4.3"])[0]; dx, dy = 2 + 4 * u_, 18 + 56 * u_
            tip = (hx + side * r * .84 + dx, my + dy)
            if (PG.SID[0], text) == ("4.3", "Invite her."): tip = (tip[0], max(tip[1], box[1] + 16))      # never above the box: no tail was painted
        speech._paint(kk, box, tip, rows, size, font, mono); return box, tip
    speech._draw = _draw
