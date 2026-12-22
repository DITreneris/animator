"""Coming to the Meeting: the scene file (production process stage 4, the one source; 15 Dec, Tomas: "matau, kad
reikia daryti visą lentą, darom keliomis scenomis, tikrinam rankas, consistency, rekvizitus, burbulus ir jungiam po
truputį").

The film's order, each shot's source and length, its hand jobs, its lines (the picked takes) and their bubbles. The
drawings stay where they were approved: the building in `bld_blocking.SHOTS3` (v5 config), the office in `bld_office`
(v5, its stills in /tmp/ctm_office_<sid>.png), the new key 1.1pre in `bld_talk`. Generated from here: ctm_timing.json,
a board per scene with its checks, the joined board.

  python3 ctm_scenes.py timing            ->  ctm_timing.json (+ every line checked against its shot)
  python3 ctm_scenes.py scene 1           ->  ../series/ctm_board_v6_scene1.png + its check table on stdout
  python3 ctm_scenes.py all               ->  every scene, then ../series/ctm_board_v6.png

Checks per shot (a shot fails on any):
  HANDS   E16's gate (rv_hands: JOB, THUMB, POLE, FUNC) on the rig-drawn shots against the jobs below; a Gemini paint
          is declared as such (the gate cannot see a painted hand: the pass is the PNG, looked at)
  FACES   bld_blocking.audit3 (hidden faces, the title bar, the dead zones) on the building
  CAST    bld_blocking.continuity (who must be there, the invitation, doors, displays) on the building
  LINES   every line inside its shot (take length from the wav), the speaker in frame
  BUBBLES speech_gate on every bubble (bld_talk.place); nothing written on a fault
"""
import json
import os
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
CTM = os.path.join(HERE, "..", "coming-to-the-meeting")
SERIES = os.path.join(HERE, "..", "series")
VOX = os.path.join(HERE, "ctm_voices")
V = 6                                                     # the board version this file writes

# the guards' and the Client's hands are Gemini cut-outs (ctm_big_hands, Tomas 15 Dec): not listed to the gate, as
# every Gemini paint (the pass is the PNG, looked at)
# shot: id, src (bld | office | pre), t (s), hands ("who: L, R; ..."; "gemini" = a painted frame), lines [(take key,
# who, at s into the shot)]. Lengths: lines v3, except where a take does not fit (marked).
SCENES = [
    ("0", "the open: Don asleep, Pam polishes his dome", [
        dict(id="0.1", src="office", t=2.0, hands="gemini", lines=[("0.1_don", "don", 0.4)]),
    ]),
    ("1", "the building: Sofía left outside", [
        # 1.1 split (Tomas "A", 15 Dec): the key before the slam carries her line; 1.1 (Gemini) is the slam.
        # 1.5 s -> 1.0 + 1.0: the line needs ~1.0 s to reach "li—", and the slam needs its own second.
        dict(id="1.1pre", src="pre", t=1.0, hands="gemini", lines=[("1.1_sofia", "sofia", 0.1)]),
        dict(id="1.1", src="bld", t=1.0, hands="gemini"),
        dict(id="1.2", src="bld", t=1.2, hands="father: quiet, quiet"),
        dict(id="1.3", src="bld", t=1.5, hands="father: quiet, quiet"),
        # 1.4a 2.0 -> 2.4: Father's line (take C, 2.22 s) has its bubble here only (1.3 has no wall by him)
        dict(id="1.4a", src="bld", t=2.4, hands="father: quiet, quiet", lines=[("1.3_father", "father", 0.1)]),
        dict(id="1.4b", src="bld", t=2.4, hands="father: quiet, quiet",
             lines=[("1.4b_father", "father", 0.5)]),
        dict(id="1.5", src="bld", t=2.0, hands="gemini"),
        dict(id="1.6", src="bld", t=2.33, hands="father: quiet, quiet"),
        dict(id="1.7", src="bld", t=2.0, hands="father: quiet, quiet"),
    ]),
    ("3", "the office: the guards and the machine, Pam wipes", [
        dict(id="3.1a", src="office", t=0.6, hands="office"),
        dict(id="3.1b", src="office", t=0.9, hands="office"),
        dict(id="3.2", src="office", t=1.2, hands="office"),
        dict(id="3.3", src="office", t=1.2, hands="office"),
        dict(id="3.4a", src="office", t=1.0, hands="office"),
        dict(id="3.4b", src="office", t=0.8, hands="office"),
        dict(id="3.5", src="office", t=1.5, hands="gemini"),
        dict(id="3.6", src="office", t=1.0, hands="office"),
        dict(id="3.6b", src="office", t=1.4, hands="gemini"),
    ]),
    ("2", "the building: Sofía and the Client ride up", [
        dict(id="2.1a", src="bld", t=1.2, hands="gemini"),          # Sofía powders, the Client at the door (Tomas "A")
        dict(id="2.1", src="bld", t=1.5, hands="gemini"),            # 2.0 -> 1.5: the arrival is set up in 2.1a (audit, 15 Dec)
        dict(id="2.2", src="bld", t=1.2, hands="gemini"),
        # (16 Dec, ledger 123: the rhythm grill retimed 1.2, 1.3, 1.4a, 1.4b, 3.3, 3.4a, 2.2, 2.5)
        # 2.3a (the ride) and 2.3c (the lines in the car) cut (grill 16 Dec, ledger 109): the lines once, in 2.4b
        dict(id="2.3b", src="bld", t=2.1, hands="gemini"),       # 1.5 -> 2.1: + the third key, she primps, he presses

        dict(id="2.4", src="bld", t=1.3, hands="gemini"),        # the jam, wide
        dict(id="2.4b", src="bld", t=1.5, hands="gemini",         # the lines, closer
             lines=[("2.4_client", "client", 0.1), ("2.4_sofia", "sofia", 1.0)]),
        dict(id="2.5", src="bld", t=2.5, hands="gemini"),
    ]),
    ("K1", "E16's frame 0", [
        dict(id="K1", src="e16", t=2.0, hands="e16"),              # 1.0 -> 2.0: the punchline held (audit, 15 Dec)
    ]),
]
SCENE_IDS = [s[0] for s in SCENES]

# rects of a Gemini paint redrawn from the coded shot (same camera: the paint was made on our work frame)
CODED_RECTS = {"1.5": ((45, 195, 275, 252), "the display: lines v3 stalls it on 5 (the paint, made before, shows 3)")}

# THUMB faults that are the gate's, not the drawing's (skill 5d: two hands under one index where the drawing order
# changes): Sofía and the Client drawn alone each pass THUMB in these shots (15 Dec, board v6); together the Client's
# hand behind her (274, 605) and hers (245, 648) are counted as one body
THUMB_PAIR = {"2.2": "Sofía alone and the Client alone pass", "2.4": "Sofía alone and the Client alone pass",
              "2.4b": "the same pair as 2.4, closer"}

# faults seen in the frame that no gate catches, written in by hand until fixed (the process: "fixed means seen")
SEEN = {}

# 3.4a: the back guard's free hand, the rig's round fist → the big men's Gemini hand (Tomas, 15 Dec; canon
# client_hands / guard_clasp, uptimez PR #55): only the hand's box of the edit, on the still the run draws
OFFICE_PAINT = {"3.4a": ("guard_3_4a_final.png", (838, 900, 1012, 1124))}

BAG_ON = [True]   # the invitation's continuity rule is replaced by the bag's (plain_bld)

# Gemini frames where Sofía's painted right hand held the invitation: the bag is laid over it at her rig's wrist
BAG_ON_PAINT = set()   # tried on 1.1pre, 1.1, 1.5 (15 Dec): the painted envelope shows past the bag, and in 1.1 the bag
# lands in front of the glass: those three are re-painted by Gemini (work frames gemini/bag_<shot>_work.png)

# allowed by name, with the reason (process: "a known artefact ... allowed by name, never silenced in general")
ALLOW = {("1.4b", "guard"): "the guards fill the car behind Father: the shot is his face between them (blocking v3)"}


def picks():
    return {k: v["pick"] for k, v in json.load(open(os.path.join(VOX, "takes.json"))).items()}


def take_len(key, pick):
    w = wave.open(os.path.join(VOX, "%s_%s.wav" % (key, pick)))
    return w.getnframes() / float(w.getframerate())


def texts():
    return {k: v["text"] for k, v in json.load(open(os.path.join(VOX, "takes.json"))).items()}


def timing(write=True):
    """starts, the lines' absolute times, and LINES faults (a take past its shot; two lines overlapping)."""
    pk, tx = picks(), texts()
    t, shots, faults = 0.0, [], []
    for scid, _, rows in SCENES:
        for sh in rows:
            ls = []
            for key, who, at in sh.get("lines", []):
                ln = take_len(key, pk[key])
                if key == "1.1_sofia":
                    ln = min(ln, sh["t"] - at)                     # cut by the slam (the next shot), by design
                if at + ln > sh["t"] + 1e-6:
                    faults.append((sh["id"], "LINES", "%s (%s, %.2f s) runs %.2f s past the shot" %
                                   (key, pk[key], ln, at + ln - sh["t"])))
                if ls and at < ls[-1]["at"] + ls[-1]["len"] + 0.15:
                    faults.append((sh["id"], "LINES", "%s starts under the line before it" % key))
                ls.append(dict(key=key, who=who, take=pk[key], text=tx[key], at=at, len=round(ln, 3),
                               start=round(t + at, 3)))
            shots.append(dict(scene=scid, shot=sh["id"], start=round(t, 3), len=sh["t"], lines=ls))
            t += sh["t"]
    out = dict(film="Coming to the Meeting", version=V, total=round(t, 3), shots=shots)
    if write:
        json.dump(out, open(os.path.join(HERE, "ctm_timing.json"), "w"), indent=1, ensure_ascii=False)
    return out, faults


def _jobs(spec):
    rows = []
    for part in spec.split(";"):
        who, js = part.strip().split(":")
        for side, job in zip("LR", js.split(",")):
            if job.strip() != "-":
                rows.append((who.strip(), side, job.strip(), job.strip()))
    return rows


# keys this file adds to the building (blocking v3's data untouched; the camera registered at run time)
# 2.4b (Tomas "A", 15 Dec): the jam stays wide (2.4, now 1.3 s, no lines); the two lines on a closer two-shot of the
# same doorway, as 2.3c is to 2.3a (no wall beside either face in the wide: two tries)
EXTRA = {"2.4b": dict(id="2.4b", cam="C3", t=1.5, open=1.0,
                      who=[("sofia", (0.32, 2.5), (0.42, 3.4, 1.9)), ("client", (0.42, 3.4), (0.32, 2.5, 1.6), 0.97)],
                      gag="J5 (second)", what="Closer: stuck side by side in the doorway. CLIENT: \"After you.\" "
                                              "SOFÍA: \"I know.\" Neither moves")}
EXTRA["2.1a"] = dict(id="2.1a", cam="L2", t=1.2, patch_v4="sofia_2_1a_front_final.png",
                     who=[("sofia", (3.30, 2.60), (3.62, 4.45, 1.4)), ("client", (4.05, 0.30), (3.30, 2.60, 1.6))],
                     gag="the compact", what="Close: Sofía powders in the lobby; the Client waits in the street door. "
                                             "Klak, the compact into the bag (Tomas, 15 Dec)")
EXTRA_CAMS = {"C3": ("landing", dict(x=2.6, y=2.95, d=(-1, 0)), "landing → the lift, closer: the jam's two faces"),
              "L2": ("lobby", dict(x=3.62, y=4.45, d=(0, -1)), "lobby, close on Sofía, the street door behind her")}


def shot_src(sid):
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    for cid, (place, kw, label) in EXTRA_CAMS.items():
        if cid not in B.CAMS3:
            B.CAMS3[cid] = (place, R.Cam(kw["x"], kw["y"], kw["d"], f=B.MED), label)
    if sid == "1.1pre":
        return T.PRE_11
    if sid in EXTRA:
        return EXTRA[sid]
    return {s["id"]: s for s in B.SHOTS3}[sid]


SOFT_SHADOW = {"1.7": 0.7}     # the 16 Dec 1.7 review: the floor shadows (Father, the bench) 30 % lighter; 2.5 is a paint


def plain_bld(sh, out):
    """the shot drawn under E16's hand gate (installed by rv_board4_act1's import); returns the gate's faults."""
    import rv_board4_act1  # noqa: F401  (E16's machine first: canon hands and the gate, skill 5d)
    import rv_hands as rh
    import bld_blocking as B
    import bld_rooms as R
    import bld_talk as T
    src = shot_src(sh["id"])
    if sh["hands"] == "gemini":
        T.still_building(src, out)
        if sh["id"] in CODED_RECTS:                                # a state the paint predates, from the coded shot
            from PIL import Image
            T.v5_people(True)
            try:
                s_ = R.render(B.shot3_fn(src), B.MOOD[B.CAMS3[src["cam"]][0]])
            finally:
                T.v5_people(False)
            s_.write_to_png(out + ".coded.png")
            im, co = Image.open(out).convert("RGB"), Image.open(out + ".coded.png").convert("RGB")
            box = CODED_RECTS[sh["id"]][0]
            im.paste(co.crop(box), box[:2]); im.save(out)
        import ctm_big_hands as BH
        if BH.BAG[0] and sh["id"] in BAG_ON_PAINT:                 # the bag over the painted envelope
            T.v5_people(True)
            try:
                BH.bag_on_paint(out, lambda: R.render(B.shot3_fn(src), None))
            finally:
                T.v5_people(False)
        return []
    import ctm_big_hands as BH
    import bld_staging as ST
    T.v5_people(True)
    rh.begin()
    del BH.PASTED[:]
    ST.PERSON_SHADOW_K[0] = R.CONTACT_K[0] = SOFT_SHADOW.get(sh["id"], 1.0)
    try:
        s_ = R.render(B.shot3_fn(src), B.MOOD[B.CAMS3[src["cam"]][0]])
    finally:
        T.v5_people(False)
        ST.PERSON_SHADOW_K[0] = R.CONTACT_K[0] = 1.0
    s_.write_to_png(out)
    if BH.BAG[0] and any(p[0] == "sofia" for p in src["who"]) and "sofia_bag" not in BH.PASTED:
        return ["CAST Sofía without her bag (the bag replaced the invitation, 15 Dec)"] + [
            "HANDS " + f for f in rh.check(_jobs(sh["hands"])) if sh["hands"] != "gemini"]
    out_ = []
    for f in rh.check(_jobs(sh["hands"])):
        if f.startswith("THUMB") and sh["id"] in THUMB_PAIR:
            continue                                               # allowed by name (THUMB_PAIR), with the evidence
        out_.append("HANDS " + f)
    return out_


def office_faults():
    """bld_office's own gate results (the v5 run writes /tmp/ctm_office_<sid>.png and prints 'sid faults: ...')."""
    p = "/tmp/ctm_office_v6_faults.json"   # written only by the v6 run (a v5 run rewrites the same /tmp stills)
    if os.path.exists(p) and os.path.getmtime(p) >= os.path.getmtime("/tmp/ctm_office_3.6.png"):
        return json.load(open(p))
    import subprocess
    r = subprocess.run([sys.executable, "ctm_office_v6.py"], cwd=HERE, capture_output=True, text=True)
    got = {}
    for ln in r.stdout.splitlines():
        if " faults: " in ln and not ln.startswith(" "):
            sid, f = ln.split(" faults: ", 1)
            got[sid.strip()] = [] if f.strip() == "none" else [x.strip(" '[]") for x in f.split("', '")]
    json.dump(got, open(p, "w"))
    return got


def scene(scid, look=True):
    import rv_board4_act1  # noqa: F401  E16's machine before anything that enables hands_v4 (da_arms asserts it)
    import ctm_big_hands
    import bld_talk as T
    ctm_big_hands.SOFIA[0] = True                                  # her free hand too (Gemini S2, red manicure)
    ctm_big_hands.BAG[0] = True                                    # the handbag instead of the invitation (Tomas, 15 Dec)
    T.INVITE[0] = False
    T.PATCH_SWAP.update({"hands_%s_final.png" % s_: "hands_%s_bag.png" % s_     # Gemini re-paints, 15 Dec: only the
                         for s_ in ("1_1pre", "1_1", "1_5")})                  # hand-and-bag box laid on the approved frame
    T.PATCH_SWAP.update({"hands_1_5_final.png": "jewel_1_5_final.png",       # the rig's jewelry in the two pearl paints
                         "j4_final_v2.png": "jewel_2_3b_final.png"})          # (15 Dec, only the jewelry's boxes)
    ctm_big_hands.install()                                        # the big men's hands: Gemini cut-outs (15 Dec)
    import bld_blocking as B
    import bld_talk as T
    import speech
    speech.series_look()
    work = "/tmp/ctm_scenes"
    os.makedirs(work, exist_ok=True)
    tm, lfaults = timing()
    when = {s["shot"]: s for s in tm["shots"]}
    rows = dict((s[0], s[2]) for s in SCENES)[scid]
    byid = {s["id"]: s for s in B.SHOTS3}
    byid.update({k: shot_src(k) for k in list(EXTRA) + ["1.1pre"]})
    cont_issues = []
    if any(r["src"] == "bld" for r in rows):
        T.v5_people(True)                                          # the board's config (the invitation on)
        try:
            _r, cont_issues, _off = B.continuity()
        finally:
            T.v5_people(False)
    of = office_faults() if any(r["src"] == "office" for r in rows) else {}
    tiles, table = [], []
    for sh in rows:
        sid = sh["id"]
        plain = os.path.join(work, "%s_plain.png" % sid)
        faults, notes = [], []
        if sh["src"] in ("bld", "pre"):
            faults += plain_bld(sh, plain)
            if sh["src"] == "bld":
                for a in B.audit3(byid[sid]):  # noqa
                    if any(w in a for w in ("HIDDEN", "title bar", "dead zone", "out of frame", "DUCK")):
                        if (sid, a.split(" ")[0]) in ALLOW:
                            notes.append("allowed: %s (%s)" % (a, ALLOW[(sid, a.split(" ")[0])]))
                        else:
                            faults.append("FACES " + a)
                faults += ["CAST " + c for s_, _k, c in cont_issues if s_ == sid
                           and not (BAG_ON[0] and "invitation" in c)]           # the bag's own check is in plain_bld
            heads = T.heads_building(byid[sid])
        elif sh["src"] == "office":
            src = "/tmp/ctm_office_%s.png" % sid
            if not os.path.exists(src):
                office_faults()
            import cairo
            cairo.ImageSurface.create_from_png(src).write_to_png(plain)
            if sid in OFFICE_PAINT:                                # a Gemini box laid on the office still
                from PIL import Image
                f, box = OFFICE_PAINT[sid]
                im = Image.open(plain).convert("RGB")
                k = 1080 // im.width
                pt = Image.open(os.path.join(HERE, "..", "coming-to-the-meeting", "gemini", f)).convert("RGB").resize(im.size, Image.LANCZOS)
                b = tuple(v // k for v in box)
                im.paste(pt.crop(b), b[:2]); im.save(plain)
            faults += ["GATE " + f for f in of.get(sid, [])]
            heads = T.heads_office(sid) if sid in T.OFFICE_HEADS else {}
        else:                                                      # K1: E16's own frame 0, untouched
            k1 = os.path.join(HERE, "..", "the-review", "rv_K1.png")
            if not os.path.exists(k1):
                import rv_board4_act1 as A1
                im = A1.still("1.1a")[0]
                im.save(k1)
            import shutil
            shutil.copy(k1, plain)
            heads = {}
        if sh["hands"] == "gemini":
            notes.append("hands: a Gemini paint (the gate cannot see it; looked at)")
        faults += [k + " " + f for s_, k, f in lfaults if s_ == sid]
        if sid in SEEN:
            faults.append(SEEN[sid])
        out = plain
        lines = when[sid]["lines"]
        if lines:
            out = os.path.join(work, "%s.png" % sid)
            T.src_id[0] = sid
            got = T.place(plain, out, [(l["who"], l["text"]) for l in lines], heads)
            for who, text, box, tip, f in got:
                if f:
                    faults.append("BUBBLE %s %r: %s" % (who, text, f))
            if any(g[4] for g in got):
                out = plain
        tiles.append((sid, out, when[sid], faults, notes))
        table.append((sid, faults))
    path = os.path.join(SERIES, "ctm_board_v%d_scene%s.png" % (V, scid))
    sheet(path, scid, tiles)
    for sid, f in table:
        print("SHOT", sid, "clear" if not f else "; ".join(f))
    return path, table, tiles


def sheet(out, scid, tiles, per=5):
    from PIL import Image, ImageDraw, ImageFont
    import textwrap
    tw, th, cap = 270, 480, 120
    n = len(tiles)
    cols = min(per, n)
    rows_n = (n + per - 1) // per
    Sh = Image.new("RGB", (16 + cols * (tw + 14), 52 + rows_n * (th + cap)), (246, 244, 238))
    d = ImageDraw.Draw(Sh)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 15); f = ImageFont.truetype("DejaVuSans.ttf", 11)
    title = dict((s[0], s[1]) for s in SCENES).get(scid, "the whole film, %d shots" % len(tiles))
    d.text((16, 16), "COMING TO THE MEETING · board v%d · scene %s: %s" % (V, scid, title), fill=(0, 0, 0), font=fb)
    for i, (sid, path, w, faults, notes) in enumerate(tiles):
        x0 = 16 + (i % per) * (tw + 14); y0 = 46 + (i // per) * (th + cap)
        Sh.paste(Image.open(path).convert("RGB").resize((tw, th), Image.LANCZOS), (x0, y0))
        d.text((x0, y0 + th + 4), "%s · %.1f-%.1f s" % (sid, w["start"], w["start"] + w["len"]), fill=(0, 0, 0), font=fb)
        y = y0 + th + 24
        for l in w["lines"]:
            d.text((x0, y), "%s “%s” (%s, %.1f s)" % (l["who"].upper(), l["text"], l["take"], l["len"]),
                   fill=(30, 30, 110), font=f); y += 14
        for ln in [w_ for n_ in notes for w_ in textwrap.wrap(n_, 46)][:3]:
            d.text((x0, y), ln, fill=(90, 90, 90), font=f); y += 14
        msg = textwrap.wrap("; ".join(faults), 46)[:4] or ["checks clear"]
        for ln in msg:
            d.text((x0, y), ln, fill=(170, 30, 30) if faults else (20, 110, 40), font=f); y += 14
    Sh.save(out)
    print("wrote", out)


def main(argv):
    if not argv or argv[0] == "timing":
        tm, f = timing()
        print("total %.1f s" % tm["total"])
        for s in tm["shots"]:
            for l in s["lines"]:
                print("  %-6s %5.2f  %-7s %-22s %s %.2f s" % (s["shot"], l["start"], l["who"], l["text"], l["take"],
                                                            l["len"]))
        for x in f:
            print("FAULT", x)
        return not f
    if argv[0] == "all":
        tiles, bad = [], []
        for scid in SCENE_IDS:
            _, table, tl = scene(scid)
            tiles += tl
            bad += [(s, f) for s, f in table if f]
        tm, _ = timing()
        sheet(os.path.join(SERIES, "ctm_board_v%d.png" % V), "all", tiles, per=8)
        print("TOTAL %.1f s, %d shots, %d with faults" % (tm["total"], len(tiles), len(bad)))
        return not bad
    if argv[0] == "scene":
        _, table, _ = scene(argv[1])
        return not any(f for _, f in table)
    return False


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
