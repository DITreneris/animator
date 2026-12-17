"""Coming to the Meeting: blocking v1 of the office (15 Dec, Tomas "judam toliau").

The building is boarded (bld_blocking, v5); the office was not. The office is E16's canon room (rv_set_bp: the Blueprint
seen in 9:16, its marks and cameras CAMS_V3, night v2), drawn by E16's act I machine (rv_board4_act1.still: the night
grade, the props, the hand gate, the edges). Nothing of the room moves; the cast stands on its plan:

  scene 0   the open: Don asleep across the throne (K1's sprawl), Pam beside it dusting him like furniture (0:01)
  scene 3   the guards duck in at the glass door (the canon door is 214 units high, a guard 264: the J2 gag again),
            sweep (the door's blind; Don, asleep), the coffee machine (one knocks, one listens), nod, and flank the door;
            Pam watches from her place, then silently wipes where they touched (no line: Tomas's pick)
  close     E16's frame 0 (K1), unchanged

Hands here are the canon rest (`quiet`) and the guards' folded pose (dh_cast.GUARD_POSE); the duster, the knock, the
ear and the wipe are hand jobs for the hands step (the building's order: blocking first, hands after).

  python3 bld_office.py   ->  ../series/bld_office_v1_board.png, ../coming-to-the-meeting/coming-to-the-meeting-office-v1.md
"""
import os
import textwrap

import cairo

from PIL import Image, ImageDraw, ImageFont

import rv_board4_act1 as A
import rv_set_bp as S
import rv_board4 as B
import dh_cast as dc

HERE = os.path.dirname(os.path.abspath(__file__))
SERIES = os.path.join(HERE, "..", "series")
CTM = os.path.join(HERE, "..", "coming-to-the-meeting")
FRONT, MID, BACK, F = S.FRONT, S.MID, S.BACK, S.F
GS = B.F_S                                   # the guards at Father's scale (the same rig family: dh_cast._heavy)
DOOR = (18, F - 214, 116, 214)               # pt_room's glass door in the back wall (x, top, w, h)
DOOR_CLIP = (DOOR[0], DOOR[1], DOOR[2], 5000)   # v3: the jambs and the lintel cut him, the threshold does not (v2 cut
                                                # his shoes at the door's foot: "no feet", outside review 15 Dec)
DUCK_DOOR = 0.80                             # 264 units of guard under a 214-unit lintel (measured, rigs at s)
K1_STATE = dict(tag="TOMORROW", chair="none")
V3 = [False]                                 # v3 (15 Dec, second outside review, Tomas "proceed"): the door's threshold,
                                             # the moon patch kept off people, the full block in 3.4
CAM_DOOR = (140, 350, 2.15)                  # R moved left onto the glass door (R itself shows only its right edge)
PAM2 = "pam: quiet, quiet"
NOPAM = "pam: -, -"


def guard(k, x, f, flip=False, seed=1600, duck=1.0, clip=None):
    """a guard on his mark; duck squashes him about his feet (as bld_staging.stand); clip: only inside a rect"""
    c = k.c
    c.save()
    if clip:
        c.rectangle(*clip); c.clip()
    if duck != 1.0:
        c.translate(x, f); c.scale(1, duck); c.translate(-x, -f)
    B.contact(k, x, f, 46)
    try:
        o = dc.guard(k, x, f, GS, flip=flip, seed=seed)
    finally:
        c.restore()
    return o


def sprawl(k):
    import rv_poses as rpo
    o = A.moved(k, A.OLD2NEW[0], A.DY_SEAT, lambda: rpo.don_sprawl(k, "T", report=True))
    return {"don": (o["head"][0] + A.OLD2NEW[0], o["head"][1] + A.DY_SEAT)}


# ---- the shots ------------------------------------------------------------------------------------------------------
def s01():
    return dict(cam=S.CAMS_V3["W"][0], state=K1_STATE, behind=[], draw=sprawl,
                marks={"pam": (348, MID, 0.62)}, pam_look=(0.8, 0.3), pam_face="stare",
                hands="don: quiet, quiet; " + PAM2,
                note="0:00 the open: Don asleep across the throne (K1's sprawl, the ticket on the crown); Pam, after "
                "hours, dusts the throne and then him with the same strokes, like furniture (the duster: hands step)")


def s31():
    def draw(k):
        guard(k, 196, MID, flip=True, seed=1610)
        guard(k, 76, F + 4, duck=DUCK_DOOR, clip=DOOR_CLIP if V3[0] else DOOR)
        return {}
    return dict(cam=CAM_DOOR, state=K1_STATE, behind=[], draw=draw, unlit=V3[0],
                hands=NOPAM,
                note="the glass door: the first guard already in, two fingers parting the blind's slats (hands step); "
                "the second ducks under the lintel, deep (264 under 214)")


GUARD32_X = [526]   # opt-in (CtM 3.2b, the review 17 Dec): the guard a step off the throne
GUARD32_LEAN = [0.0, 0.0]   # opt-in (CtM v42): the guard bows over Don (degrees at the hip, head nod)


def s32():
    def draw(k):
        h = sprawl(k)
        if GUARD32_LEAN[0] or GUARD32_LEAN[1]:
            B.contact(k, GUARD32_X[0], FRONT + 6, 46)
            SIL.guard_lean(k, GUARD32_X[0], FRONT + 6, True, GUARD32_LEAN[0], seed=1610, nod=GUARD32_LEAN[1])
        else:
            guard(k, GUARD32_X[0], FRONT + 6, flip=True, seed=1610)
        return h
    return dict(cam=S.CAMS_V3["W"][0], state=K1_STATE, behind=[], draw=draw,
                hands="don: quiet, quiet; " + NOPAM,
                note="the sweep: a guard stops over the sleeping Don and looks him over like a parcel; Don sleeps on")


def s33():
    def draw(k):
        return {}
    back = lambda k: guard(k, 866, BACK + 2, flip=True, seed=1610)   # behind the desk: drawn with Pam
    return dict(cam=(772, 330, 1.82), state=K1_STATE, behind=[back], draw=draw,
                pam_look=(0.9, -0.6), pam_face="stare",
                hands=PAM2,
                note="the desk end: the first guard walks round into Pam's side of the desk and stands over the coffee machine, "
                "a head above her; Pam, in her own place, looks up at him without a word")


def s34():
    def draw(k):
        guard(k, 736, FRONT + 4, seed=1600)
        return {}
    back = lambda k: guard(k, 856, BACK + 2, flip=True, seed=1610)   # behind the desk: drawn with Pam
    return dict(cam=(790, 262, 2.0), state=K1_STATE, behind=[back], draw=draw,
                pam_look=(0.6, 0.2), pam_face="stare",
                hands=PAM2,
                note="(the action; Pam's reaction is 3.5) at the machine: one knocks on its side with a knuckle, one bends his ear to it; they look at each "
                "other and nod (it looks as if they planted something; hands step)")


def s35():
    return dict(cam=S.CAMS_V3["D"][0], state=dict(K1_STATE, needle="red"), behind=[], draw=lambda k: {},
                pam_look=(0.7, 0.4), pam_face="stare",
                hands=PAM2,
                note="they are gone; Pam wipes the machine where their hands were (the wipe: hands step); it puffs "
                "once, the fuse (E16's needle, E17's opening)")


def s36():
    def draw(k):
        guard(k, 96, MID + 10, seed=1600)
        guard(k, 200, MID + 10, flip=True, seed=1610)
        return {}
    return dict(cam=CAM_DOOR, state=K1_STATE, behind=[], draw=draw, unlit=V3[0],
                hands=NOPAM,
                note="the guards flank the glass door from inside, hands folded: the room is 'clear' for Father")


# ---- v2 (15 Dec, the outside review, Tomas "proceed"): the machine beat by bodies, not eyes (the guards' glasses and
# front-facing rigs carry no gaze). Silhouettes first (bld_office_sil.py, two cold viewers): the bow at the hips I3
# read "peering into it" 2/2; the reach from a step away RC read "slipping something behind it" 1/2 (the other: "only
# touching the side"): a still cannot show a hand going and coming back, so 3.4 is two keys and the motion decides.
import bld_office_sil as SIL

MACH_X = S.MARKS["machine"][0]


NOD33 = [0.0]   # opt-in (CtM v43): the bowed guard's nod at the machine


def s33v2():
    def back(k):
        B.contact(k, 866, BACK + 2, 46)
        SIL.guard_lean(k, 866, BACK + 2, True, -32, nod=NOD33[0])   # I3: bowed over it, face at its top
    return dict(cam=(772, 330, 1.82), state=K1_STATE, behind=[], draw=lambda k: {}, back=back,
                pam_look=(0.9, -0.6), pam_face="stare", hands=PAM2,
                note="the first guard walks round into Pam's side of the desk and bows over the coffee machine, face to "
                "its top, as if reading it (I3); Pam, in her own place, looks up at him without a word")


def unlit(sid, spec_fn, glows_off=False):
    """people out of the moon patch: rv_night.moon_patch (the street light through the glass door on the floor) is drawn
    after the grade, over everything; a guard standing in it went pale below the knee ("half transparent legs",
    outside review 15 Dec). Three renders: the shot as is; with the patch off, with and without its people. Where its
    people are (they differ), the patch-off pixels; elsewhere the shot as is."""
    import numpy as np
    import rv_night as RNI
    import rv_night_bp as RNB
    base = spec_fn()
    base.pop("unlit", None)
    keep = RNI.moon_patch
    keep_g = RNB.glows
    out = {}
    try:
        for key, sp, patch in (("A", dict(base), True), ("N", dict(base), False),
                               ("C", dict(base, draw=lambda k: {}), False)):
            RNI.moon_patch = keep if patch else (lambda *a_, **k_: None)
            if glows_off:                                      # opt-in (board v6): the glows too are drawn over
                RNB.glows = keep_g if patch else (lambda *a_, **k_: [])   # everything (the monitor's on a guard's chest)
            A.SHOTS[sid + key] = (lambda sp_: (lambda: dict(sp_)))(sp)
            A.CAMS[sid + key] = A.CAMS.get(sid, "")
            out[key] = A.still(sid + key)
    finally:
        RNI.moon_patch = keep
        RNB.glows = keep_g
    a, n, c = (np.asarray(out[x][0]).astype(np.int16) for x in "ANC")
    vis = np.abs(n - c).sum(axis=2) > 6
    img = a.copy(); img[vis] = n[vis]
    from PIL import Image as _I
    return _I.fromarray(img.astype(np.uint8)), out["A"][1], out["A"][2]


def composite(sid, spec_fn):
    """a guard behind the desk: three renders. A: drawn in the set's layer (the room's order: the desk and the machine
    in front of him), C: without him, B: drawn with the cast (the night lifts him as a person, evenly; in the set's
    layer he took the room's grade, a hard line across his face at the door's edge). B's pixels are kept where A shows
    him (A differs from C); elsewhere A. The faults are B's."""
    import numpy as np
    base = spec_fn()
    back = base.pop("back")
    lift = base.pop("lift_glows", False)                      # board v6: the front cast out of the glows (unlit)
    specs = {"A": dict(base, behind=list(base["behind"]) + [back]), "C": dict(base),
             "B": dict(base, draw=lambda k: (back(k), base["draw"](k))[1])}
    out = {}
    for key, sp in specs.items():
        A.SHOTS[sid + key] = (lambda sp_: (lambda: dict(sp_)))(sp)
        A.CAMS[sid + key] = A.CAMS.get(sid, "")
        out[key] = unlit(sid + key, (lambda sp_: (lambda: dict(sp_)))(sp), glows_off=True) if lift \
            else A.still(sid + key)
    a, c, b = (np.asarray(out[x][0]).astype(np.int16) for x in "ACB")
    vis = np.abs(a - c).sum(axis=2) > 6
    img = a.copy(); img[vis] = b[vis]
    from PIL import Image as _I
    return _I.fromarray(img.astype(np.uint8)), out["B"][1], out["B"][2]


LIFT_GLOWS = [False]   # opt-in (board v6, 15 Dec): 3.4a/b's front guard out of the monitor's glow
CAM_34 = (815, 300, 1.82)
CAM_34_V3 = (774, 300, 1.80)
BACK_X = [(906, 896)]                        # the back guard's marks in 3.4a / 3.4b (v3: 864 / 858, inside CAM_34_V3)
BLOCK_X = [732]                              # the front guard's mark in 3.4 (v3: 716, square over Pam)
REACH = (MACH_X + 28, S.MARKS["machine"][1] - 60)              # SIL's RC target: behind the machine's back corner


def s34a():
    def back(k):
        bx = BACK_X[0][0]
        B.contact(k, bx, BACK + 2, 46)
        SIL.guard_lean(k, bx, BACK + 2, True, -12, pose=SIL.reach_pose(REACH, bx, BACK + 2, True))

    def draw(k):
        guard(k, BLOCK_X[0], FRONT + 4, seed=1600)             # square in front of Pam: the block is the point
        return {}
    return dict(cam=CAM_34_V3 if V3[0] else CAM_34, state=K1_STATE, behind=[], draw=draw, back=back, hands=PAM2, lift_glows=LIFT_GLOWS[0],
                note="key a: the second guard plants himself square in front of Pam, hands folded (only her eyes "
                "show over his crown: the block is the joke; she is back in 3.5); behind the desk the first one's hand goes behind the machine (RC) and stays a beat")


def s34b():
    def back(k):
        bx = BACK_X[0][1]                                      # the hand back, he settles a step in (frame edge)
        B.contact(k, bx, BACK + 2, 46)
        SIL.guard_lean(k, bx, BACK + 2, True, -6, nod=1.0)   # rig_nod Y; the body still half bowed from 3.4a (the head: no tilt)

    def draw(k):
        B.contact(k, BLOCK_X[0], FRONT + 4, 46)
        SIL.guard_lean(k, BLOCK_X[0], FRONT + 4, False, 0, seed=1600, nod=1.0)
        return {}
    return dict(cam=CAM_34_V3 if V3[0] else CAM_34, state=K1_STATE, behind=[], draw=draw, back=back, hands=PAM2, lift_glows=LIFT_GLOWS[0],
                note="key b: the hand comes back empty, folded again; both nod once (rig_nod, depth Y: the head "
                "drops at the neck, the face slides down under the hair; 0.5 s), nothing else moves")


def puff(k, x, y, r=7.0, a=0.55):
    """one small grey puff (no cartoon effect): three soft discs, the night's grey"""
    c = k.c
    for dx, dy, rr in ((0, 0, 1.0), (-r * 0.9, r * 0.35, 0.75), (r * 0.8, r * 0.45, 0.7)):
        c.set_source_rgba(0.78, 0.79, 0.82, a); c.arc(x + dx, y + dy, r * rr, 0, 6.283); c.fill()


def s35v2():
    def after(k):
        x, y, sc = S.MARKS["machine"]
        puff(k, x - 38 * sc, y - 150 * sc)
        return {}
    return dict(cam=S.CAMS_V3["D"][0], state=dict(K1_STATE, needle="yellow"), behind=[], draw=after,
                pam_look=(0.7, 0.4), pam_face="stare", hands=PAM2,
                note="they are gone; Pam wipes the machine where their hands were (the wipe: hands step). The needle "
                "twitches to yellow and back to green within 0.5 s (E16 opens on green) and it lets out one small grey "
                "puff. Pam wipes on, no reaction")


# ---- v4 (15 Dec, Tomas "darom PAM šluostymą, skiriam tam dėmesio"): the wipe. Silhouettes in bld_wipe.py, two rounds,
# four fresh viewers: round 1 (Secret Santa's bunched rag, a fist with a hanging end, a palm on a flat rag, the bunch on
# the side) read "a cloud, cauliflower, steam, a button" ; round 2 F, a flat kitchen rag on the LID with a corner hanging
# over its front edge under her raised hand, read "wiping the top" 2/2 (E and H, the rag flat on the side, read "a card,
# a note, a tablet" 2/2). Pam steps to 718, beside the machine (at 745 it hid her arm: a floating rag); her arm by the
# kit's two angles solved to the lid (bld_wipe.solve); the rag after the machine (it lies on the lid); the press goes
# round and the corner lags (ph). The puff moved to the lid's right, off the rag.
import bld_wipe as W

WIPE_POSE = {}                               # phase -> the kit's four angles
WIPE_HAND = {}                               # phase -> her wrist (world)
WIPE_PH = [0.25]                             # the phase being drawn


def wipe_setup(phases=(0.0, 0.25, 0.5, 0.75)):
    """solve Pam's arm per phase of the stroke, before any still (the solver draws her many times: done inside a
    still, the hand gate logged every try)"""
    for ph in phases:
        if ph not in WIPE_POSE:
            pose, err = W.solve(W.wrist_at(ph))
            WIPE_POSE[ph] = pose
            WIPE_HAND[ph] = W._hands(pose)[1]
            print("wipe ph %.2f: pose" % ph, pose, "reach error %.1f" % err, "wrist (%.1f, %.1f)" % WIPE_HAND[ph])


def pam_wipe(look=(0.8, -0.2)):
    def draw(k):
        import canon_hands
        import hands_ps as hp_
        S.R.contact(k, W.PAM_X, W.PAM_F, 28)
        side = W.MODE[0] == "side"
        if side:
            look = (0.6, 0.1)                                  # her eyes a little toward the spot (second review)
        with canon_hands.people("quiet", W.SHAPE[0] if side else "quiet"):
            W.pm.pam(k, W.PAM_X, W.PAM_F, W.PAM_S, WIPE_POSE[WIPE_PH[0]], "stare", look=look)
    return draw


def s35v4(ph=0.25):
    WIPE_PH[0] = ph                                            # Pam (the set's layer) is drawn before `after`

    def after(k):
        WIPE_PH[0] = ph
        hand = WIPE_HAND[ph]
        if W.MODE[0] == "side":
            import hands_ps as hp_
            W.rag_press(k, hand, ph)                                  # pressed on the front
            if W.REDRAW[0]:
                hp_.redraw_at(k, hand[0], hand[1])                    # her fingers over it
        else:
            W.rag_drape(k, hand[0] + 6, W.LID_Y + 2, ph, lid=True, rub=False)   # on the lid, over her fingertips
        x, y, sc = S.MARKS["machine"]
        puff(k, x + 26 * sc, y - 172 * sc)
        return {}
    return dict(cam=S.CAMS_V3["D"][0], state=dict(K1_STATE, needle="yellow"), behind=[], draw=after,
                pam_fn=pam_wipe(), hands=("pam: quiet, " + W.SHAPE[0]) if W.MODE[0] == "side" else PAM2,
                patch="hands_3_5_patch.png" if (W.MODE[0] == "side" and ph == 0.25) else None,
                note="they are gone; Pam steps to the machine and wipes its front, short strokes up and down, a "
                "checked rag under her fist (the glass-polisher's cloth hand), its hem and corner lagging; her eyes "
                "a little toward it. The needle twitches to yellow and back to green within 0.5 s and the lid lets out one small "
                "grey puff beside her rag. She wipes on, no reaction")


# ---- 0.1 v2 (15 Dec, Tomas: "dar reikės, kur Pam šluosto galvą Don"): the same checked rag in the same hand as 3.5
# (one prop, one hold, the whole film; it is also Secret Santa's rag on Don's dome); her screen-right arm solved to his
# crown; the hand and the rag are then a Gemini paint on this work frame, as 3.5's.
OPEN_PAM = (300, MID + 12)                   # beside the throne, a step nearer the lens than it (drawn after Don)
DON_CROWN = [(345, 306)]                     # the left side of his dome (his head lies tipped toward her), world
OPEN_POSE = []
OPEN_RAG = [True]                            # False: the base under Gemini's hand (no placeholder rag)


def open_setup():
    if not OPEN_POSE:
        keep = W.PAM_F
        W.PAM_F = OPEN_PAM[1]
        try:
            pose, err = W.solve(DON_CROWN[0], x=OPEN_PAM[0])
            hand = W._hands(pose, x=OPEN_PAM[0])[1]
        finally:
            W.PAM_F = keep
        OPEN_POSE.extend([pose, hand])
        print("open: pose", pose, "reach error %.1f" % err, "wrist (%.1f, %.1f)" % hand)


def s01v2():
    def pam_(k):
        import canon_hands
        S.R.contact(k, OPEN_PAM[0], OPEN_PAM[1], 28)
        with canon_hands.people("quiet", "fist"):
            W.pm.pam(k, OPEN_PAM[0], OPEN_PAM[1], 0.62, OPEN_POSE[0], "stare", look=(0.7, 0.3))

    def draw(k):
        h = sprawl(k)
        pam_(k)                                                  # in front of the throne and Don: her arm is seen
        import hands_ps as hp_
        if OPEN_RAG[0]:
            W.rag_press(k, OPEN_POSE[1], 0.25)                   # the placeholder rag on his dome (Gemini's work frame)
            hp_.redraw_at(k, *OPEN_POSE[1])
        return h
    return dict(cam=(408, 332, 1.8), state=K1_STATE, behind=[], draw=draw, pam_fn=lambda k: None,
                patch=None if OPEN_RAG[0] else "hands_0_1_patch.png",
                hands="don: quiet, quiet; pam: quiet, fist",
                note="0:00 the open: Don asleep across the throne; Pam, after hours, polishes his bald dome with the "
                "checked rag (it squeaks, like furniture). DON, asleep: \"Mm… approved.\" Pam stops for half a "
                "second, then polishes on (lines v3)")


# ---- v5 (15 Dec, Tomas "darom durų gagą su kaktos atspaudu ant stiklo"): the forehead print. The second guard opens
# the glass door with his forehead, hands folded as ever; the print (his forehead and the two lenses) stays on the
# glass at a giant's head height; Pam, on the canon step stool, wipes it with the same rag between the motionless guards.
GLASS_IN = (26, 194, 100, 200)               # the door's glass inside its frame (rv_night_bp.GLASS_DOOR less the frame)
PRINT = (78, 214)                            # the print's middle, world: where his ducked forehead met the glass
CAM_DOOR5 = (122, 350, 2.0)
DOOR_SHIFT = [0]   # board v6 (opt-in): the door camera this many units left (3.6 and 3.6b); 3.6b's paint moves with it
DOOR_ZOOM = [None]   # board v6 (opt-in): the door camera's zoom (3.6 and 3.6b); 3.6b's paint scaled with it about the frame's middle
STOOL_H = 160                                # pm_ps.stool's h: the top 93 units up at 0.62 (the print within her reach)
DOOR_PAM = (14, MID + 14)                    # left of the print: at 58 the print was at her own face (the rag at her cheek)
DOOR_POSE = []
DOOR_BASE = [False]                          # True: the bases under Gemini's paint (no coded print, no placeholder rag)


def forehead_print(k, a=1.0):
    """a greasy print on dark glass: the forehead's oval, the two lenses under it, a smear; no cartoon effect"""
    if DOOR_BASE[0]:
        return face_print(k, a)
    c = k.c
    x, y = PRINT
    c.save()
    c.set_source_rgba(0.82, 0.86, 0.92, 0.38 * a)              # v5b: bigger and a little stronger (at 270 it was a speck)
    c.save(); c.translate(x, y - 9); c.scale(23, 9); c.arc(0, 0, 1, 0, 6.283); c.restore(); c.fill()
    for sx in (-1, 1):
        c.save(); c.translate(x + sx * 12, y + 6); c.scale(10, 6); c.arc(0, 0, 1, 0, 6.283); c.restore(); c.fill()
    c.set_source_rgba(0.88, 0.91, 0.96, 0.50 * a); c.set_line_width(1.1)
    for i in range(5):
        c.move_to(x - 16 + i * 8, y - 14); c.line_to(x - 12 + i * 8, y - 5); c.stroke()
    c.restore()


FACE_PRINT = (114, 232)                      # v5c: where Gemini's 3.6b (G3) put the half-wiped print, world


def face_print(k, a=1.0):
    """the print as Gemini painted it in 3.6b (G3), drawn so 3.6 shows it whole in the same place: the ghost of a big
    face pressed on the glass, the two lenses lighter, a brow line; clipped to the glass"""
    c = k.c
    x, y = FACE_PRINT
    c.save(); c.rectangle(*GLASS_IN); c.clip()
    c.set_source_rgba(0.80, 0.84, 0.90, 0.20 * a)
    c.save(); c.translate(x, y + 4); c.scale(14, 22); c.arc(0, 0, 1, 0, 6.283); c.restore(); c.fill()
    c.set_source_rgba(0.84, 0.87, 0.92, 0.42 * a)
    for sx in (-1, 1):
        c.save(); c.translate(x + sx * 6.5, y); c.scale(5.6, 3.6); c.arc(0, 0, 1, 0, 6.283); c.restore(); c.fill()
    c.set_source_rgba(0.88, 0.91, 0.95, 0.40 * a); c.set_line_width(1.2)
    c.move_to(x - 9, y - 8); c.line_to(x + 9, y - 8); c.stroke()
    c.move_to(x - 1.5, y); c.line_to(x + 1.5, y); c.stroke()
    c.restore()


def door_setup():
    if not DOOR_POSE:
        import pm_ps
        feet = DOOR_PAM[1] - STOOL_H * 0.62
        keep = W.PAM_F
        W.PAM_F = feet
        try:
            pose, err = W.solve((PRINT[0] + 6, PRINT[1] + 8), x=DOOR_PAM[0])
            hand = W._hands(pose, x=DOOR_PAM[0])[1]
        finally:
            W.PAM_F = keep
        DOOR_POSE.extend([pose, hand, feet])
        print("door: pose", pose, "reach error %.1f" % err, "wrist (%.1f, %.1f)" % hand)


def s31a():
    def outside(k):                          # behind the glass (the night darkens him with it): ducked, forehead on it
        c = k.c
        c.save(); c.rectangle(*GLASS_IN); c.clip()
        guard(k, PRINT[0], PRINT[1] + 179, duck=DUCK_DOOR)
        c.restore()

    def draw(k):
        guard(k, 196, MID, flip=True, seed=1610)
        forehead_print(k, 0.6)
        return {}
    return dict(cam=CAM_DOOR, state=K1_STATE, behind=[outside], draw=draw, unlit=True, hands=NOPAM,
                note="key a: outside, ducked, hands folded as ever, the second guard opens the glass door with his "
                "forehead (it leaves a print); inside, the first parts the blind's slats")


DOOR_BACK_X = [198]   # board v6 (opt-in): 190, the back guard's elbow inside the frame (CAST, 3.6 and 3.6b alike)


def door_cam():
    return (CAM_DOOR5[0] - DOOR_SHIFT[0], CAM_DOOR5[1], DOOR_ZOOM[0] or CAM_DOOR5[2])


STOOL_36 = [False]   # opt-in (CtM ledger 129): the step stool already by the door in 3.6, empty (3.6b: Pam on it)


def s36v5():
    def draw(k):
        forehead_print(k)
        if STOOL_36[0]:
            import pm_ps
            S.R.contact(k, DOOR_PAM[0], DOOR_PAM[1], 40)
            pm_ps.stool(k, DOOR_PAM[0], DOOR_PAM[1], 0.62, h=STOOL_H)
        guard(k, DOOR_BACK_X[0], BACK + 4, flip=True, seed=1610)
        guard(k, 166, MID + 10, seed=1600)
        return {}
    return dict(cam=door_cam(), state=K1_STATE, behind=[], draw=draw, unlit=True, hands=NOPAM,
                note="the guards stand beside the glass door, hands folded, the room 'clear'; on the glass, at exactly "
                "their head height, the print of a face and two lenses. Their earpieces crackle; neither moves "
                "(lines v3: sound only)")


def s36b():
    def draw(k):
        import canon_hands
        import hands_ps as hp_
        import pm_ps
        if not DOOR_BASE[0]:
            forehead_print(k, 0.45)                               # half wiped (Gemini's G3 paints it on the base)
        guard(k, DOOR_BACK_X[0], BACK + 4, flip=True, seed=1610)
        guard(k, 166, MID + 10, seed=1600)
        pose, hand, feet = DOOR_POSE
        S.R.contact(k, DOOR_PAM[0], DOOR_PAM[1], 40)
        pm_ps.stool(k, DOOR_PAM[0], DOOR_PAM[1], 0.62, h=STOOL_H)
        with canon_hands.people("quiet", "fist"):
            W.pm.pam(k, DOOR_PAM[0], feet, 0.62, pose, "stare", look=(0.6, -0.4))
        if not DOOR_BASE[0]:
            W.rag_press(k, hand, 0.25, s=0.9)
            hp_.redraw_at(k, *hand)
        return {}
    return dict(cam=door_cam(), patch_dx=DOOR_SHIFT[0] * CAM_DOOR5[2],
                patch_k=(DOOR_ZOOM[0] or CAM_DOOR5[2]) / CAM_DOOR5[2],
                state=K1_STATE, behind=[], draw=draw, unlit=True, hands="pam: quiet, fist",
                patch="hands_3_6b_patch.png" if DOOR_BASE[0] else None,
                note="Pam, on her step stool between the door and the two motionless guards, looks at the print for "
                "half a second, no surprise, and wipes it off the glass with the same rag; nobody looks at anybody "
                "(E16 opens with the glass clean)")


SHOTS_V2 = {"0.1": s01, "3.1": s31, "3.2": s32, "3.3": s33v2, "3.4a": s34a, "3.4b": s34b, "3.5": s35v2, "3.6": s36,
            "K1": A.s11a}
CAMS_V2 = {"3.4a": "D'", "3.4b": "D'"}
ORDER_V2 = [("0.1", 2.0, "office"), ("1.1-1.7", 14.0, "building, scene 1 (bld_blocking v5)"), ("3.1", 1.5, "office"),
            ("3.2", 1.5, "office"), ("3.3", 1.5, "office"), ("3.4a", 1.2, "office"), ("3.4b", 0.8, "office"),
            ("3.5", 1.5, "office"), ("3.6", 1.0, "office"), ("2.1-2.5", 12.0, "building, scene 2 (bld_blocking v5)"),
            ("K1", 1.0, "E16's frame 0")]

SHOTS = {"0.1": s01, "3.1": s31, "3.2": s32, "3.3": s33, "3.4": s34, "3.5": s35, "3.6": s36, "K1": A.s11a}
CAMS = {"0.1": "W", "3.1": "R'", "3.2": "W", "3.3": "E'", "3.4": "D'", "3.5": "D", "3.6": "R'", "K1": "T (E16 1.1a)"}

# the whole film's order: the building's shots from bld_blocking v3 (28 s) cut between the office's
ORDER = [("0.1", 2.0, "office"), ("1.1-1.7", 14.0, "building, scene 1 (bld_blocking v5)"), ("3.1", 1.5, "office"),
         ("3.2", 1.5, "office"), ("3.3", 1.5, "office"), ("3.4", 2.0, "office"), ("3.5", 1.5, "office"),
         ("3.6", 1.0, "office"), ("2.1-2.5", 12.0, "building, scene 2 (bld_blocking v5)"), ("K1", 1.0, "E16's frame 0")]


LOGO_CAM = [False]   # opt-in (CtM ledger 130, Tomas 16 Dec: "biure turi būti logotipas kaip pagal kanoną"): the room
# already has the canon lockup on its wall (bp_set: brand.lockup at (330, 18), height 40, "do not move the logo");
# E16's W camera frames it out (top y 65). True: a W shot's camera this many units up, so the lockup is whole in frame
LOGO_UP = 100   # 58 put the lockup whole in frame but under the app title bar (screen y 20-92; safe from 96)


def _logo_cam(fn):
    def f():
        sp = fn()
        cx, cy, z = sp["cam"]
        if abs(z - 1.8) < 1e-6 and 380 < cx < 480:                 # the throne masters (0.1, 3.2); K1 is E16's frame 0
            sp["cam"] = (cx, cy - LOGO_UP, z)
            sp["patch_dy"] = LOGO_UP * z                           # its Gemini paint moves with the camera
        return sp
    return f


def board(out, shots=None, cams=None, order=None, title="blocking v1"):
    shots = shots or SHOTS; order = order or ORDER
    if LOGO_CAM[0]:
        shots = {sid: (_logo_cam(fn) if sid in ("0.1", "3.2") else fn) for sid, fn in shots.items()}
    cams = dict(CAMS, **(cams or {}))
    for sid, fn in shots.items():
        A.SHOTS[sid] = fn
        A.CAMS[sid] = cams[sid]
    tiles = []
    for sid in shots:
        sp_ = shots[sid]()
        keep_pam = S.pam
        if sp_.get("pam_fn"):
            S.pam = sp_["pam_fn"]
        try:
            res = _one(sid, shots, sp_)
        finally:
            S.pam = keep_pam
        im, faults, note = res
        if sp_.get("patch"):                                   # a Gemini hand cut out with its prop (G6, Tomas 15 Dec)
            pth = os.path.join(CTM, "gemini", sp_["patch"])
            if os.path.exists(pth):
                pa = Image.open(pth).convert("RGBA").resize(im.size, Image.LANCZOS)
                dx = int(round(sp_.get("patch_dx", 0)))           # the camera moved: the paint moves with it
                kz = sp_.get("patch_k", 1.0)
                if abs(kz - 1.0) > 1e-6:                          # the camera zoomed: the paint scales about (270, 480)
                    W_, H_ = im.size
                    big = pa.resize((int(round(W_ * kz)), int(round(H_ * kz))), Image.LANCZOS)
                    sh_ = Image.new("RGBA", im.size, (0, 0, 0, 0))
                    sh_.paste(big, (int(round(270 - 270 * kz)), int(round(480 - 480 * kz)))); pa = sh_
                dy = int(round(sp_.get("patch_dy", 0)))
                if dx or dy:
                    sh_ = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh_.paste(pa, (dx, dy)); pa = sh_
                base = im.convert("RGBA"); base.alpha_composite(pa); im = base.convert("RGB")
        im.save("/tmp/ctm_office_%s.png" % sid)
        tiles.append((sid, im, faults, note))
        print(sid, "faults:", faults or "none")
    return _sheet(out, tiles, cams, order, title)


def _one(sid, shots, sp_):
    if "back" in sp_:
        return composite(sid, shots[sid])
    if sp_.get("unlit"):
        return unlit(sid, shots[sid])
    return A.still(sid)


def _sheet(out, tiles, cams, order, title):
    tw, th = 270, 480
    rows_n = (len(tiles) + 4) // 5 if len(tiles) > 8 else 2
    per = 5 if len(tiles) > 8 else 4
    Sh = Image.new("RGB", (20 + per * (tw + 16), 60 + rows_n * (th + 170)), (246, 244, 238))
    d = ImageDraw.Draw(Sh)
    fb = ImageFont.truetype("DejaVuSans-Bold.ttf", 16); f = ImageFont.truetype("DejaVuSans.ttf", 11)
    d.text((20, 18), "COMING TO THE MEETING · %s · the office" % title + " (E16's canon room, night)", fill=(0, 0, 0), font=fb)
    t = 0.0
    times = {}
    for sid, dur, _ in order:
        times[sid] = (t, t + dur); t += dur
    for i, (sid, im, fl, note) in enumerate(tiles):
        x0 = 20 + (i % per) * (tw + 16); y0 = 50 + (i // per) * (th + 170)
        Sh.paste(im.resize((tw, th), Image.LANCZOS), (x0, y0))
        a, b = times[sid]
        d.text((x0, y0 + th + 6), "%s · %s · %.1f-%.1f s" % (sid, cams[sid], a, b), fill=(0, 0, 0), font=fb)
        for j, ln in enumerate(textwrap.wrap(note, 44)[:6]):
            d.text((x0, y0 + th + 28 + 14 * j), ln, fill=(60, 60, 60), font=f)
        for j, ln in enumerate(textwrap.wrap("; ".join(fl), 44)[:2] or ["gates clear"]):
            d.text((x0, y0 + th + 116 + 14 * j), ln, fill=(170, 30, 30) if fl else (20, 110, 40), font=f)
    Sh.save(out)
    print("wrote", out, "total %.1f s" % t)
    return tiles, times, t, cams, order


def doc(out, tiles, times, total, cams=None, order=None, title="blocking v1"):
    cams = cams or CAMS; order = order or ORDER
    rows = ["# Coming to the Meeting: %s (the office)" % title, "",
            "Generated by `src/bld_office.py`. The office is E16's canon room (`rv_set_bp`, night v2), drawn by E16's "
            "act I machine; the building's shots are `bld_blocking` v5. Hands: rest only (the hands step follows).", "",
            "## The whole film's order", "", "| # | where | time |", "|---|---|---|"]
    t = 0.0
    for sid, dur, where in order:
        rows.append("| %s | %s | %.1f-%.1f s |" % (sid, where, t, t + dur)); t += dur
    rows += ["", "Total %.1f s (the concept's budget ~30 s: the office adds %.1f s to the building's 28)." % (
        total, total - 26.0), "", "## The office's shots", "", "| # | camera | beat | gates |", "|---|---|---|---|"]
    for sid, im, fl, note in tiles:
        rows.append("| %s | %s | %s | %s |" % (sid, cams[sid], note, "; ".join(fl) or "clear"))
    rows += ["", "## Hand jobs for the hands step", "", "| # | who | job | candidate row |", "|---|---|---|---|",
             "| 0.1 | Pam | a feather duster over the throne, then Don | `fist` on the handle, the handle out past the fist |",
             "| 3.1 | guard | two fingers part the blind's slats | new: silhouettes first |",
             "| 3.4 | guard | a knuckle knock on the machine's side | `fist` (knuckles to the side) |",
             "| 3.4 | guard | ear to the machine (no hand at the ear: a hand there reads as a phone call) | posture only |",
             "| 3.5 | Pam | wipes the machine with a cloth | `grab` + the cloth (client_of.shop_rag's drawing as the prop) |",
             "| 3.6 | guards | folded hands | the guards' clasp (Noir 5's `guard_clasp` is the candidate) |",
             "", "## Open", "",
             "- The guards face the lens (the rigs): their eyes cannot turn; the machine beat is carried by the bend and "
             "the nod.",
             "- The deep duck at the glass door (0.80) is a squash: the motion test decides whether it reads as a bow.",
             "- K1 is E16's 1.1a unchanged (the robot's gripper on the lever behind the throne)."]
    with open(out, "w") as fh:
        fh.write("\n".join(rows) + "\n")
    print("wrote", out)


def main(v1=False, v3=False):
    if v1:
        tiles, times, total, cams, order = board(os.path.join(SERIES, "bld_office_v1_board.png"))
        doc(os.path.join(CTM, "coming-to-the-meeting-office-v1.md"), tiles, times, total)
    V3[0] = True; BLOCK_X[0] = 694; BACK_X[0] = (864, 858)
    if v3:
        tiles, times, total, cams, order = board(os.path.join(SERIES, "bld_office_v3_board.png"), SHOTS_V2, CAMS_V2,
                                                 ORDER_V2, "blocking v3")
        doc(os.path.join(CTM, "coming-to-the-meeting-office-v3.md"), tiles, times, total, cams, order, "blocking v3")
    W.MODE[0] = "side"; WIPE_POSE.clear(); WIPE_HAND.clear(); wipe_setup()
    wipe_sheet(os.path.join(SERIES, "bld_wipe_v3_shot_sheet.png"))
    OPEN_RAG[0] = False; open_setup()
    shots4 = dict(SHOTS_V2, **{"0.1": s01v2, "3.5": s35v4})
    door_setup(); DOOR_BASE[0] = True                  # 3.6 and 3.6b: Gemini paints on clean bases (15 Dec, G4 print, G3 hand)
    shots5 = {}
    for sid, fn in shots4.items():
        if sid == "3.1":
            shots5["3.1a"] = s31a; shots5["3.1b"] = fn
        elif sid == "3.6":
            shots5["3.6"] = s36v5; shots5["3.6b"] = s36b
        else:
            shots5[sid] = fn
    order5 = []
    for sid, dur, where in ORDER_V2:
        dur = {"3.2": 1.2, "1.1-1.7": 15.3, "2.1-2.5": 13.2}.get(sid, dur)   # lines v3: the building's new timings;
        if sid == "3.1":                                                       # 3.2 funds 3.6b's look
            order5 += [("3.1a", 0.6, where), ("3.1b", 0.9, where)]
        elif sid == "3.6":
            order5 += [("3.6", 1.0, where), ("3.6b", 1.4, where)]    # lines v3: her half-second look at the print
        else:
            order5.append((sid, dur, where))
    cams5 = dict(CAMS_V2, **{"3.1a": "R'", "3.1b": "R'", "3.6": "R''", "3.6b": "R''"})
    tiles, times, total, cams, order = board(os.path.join(SERIES, "bld_office_v5_board.png"), shots5, cams5, order5,
                                             "blocking v5")
    doc(os.path.join(CTM, "coming-to-the-meeting-office-v5.md"), tiles, times, total, cams, order, "blocking v5")
    return
    tiles, times, total, cams, order = board(os.path.join(SERIES, "bld_office_v4_board.png"), shots4, CAMS_V2,
                                             ORDER_V2, "blocking v4")
    doc(os.path.join(CTM, "coming-to-the-meeting-office-v4.md"), tiles, times, total, cams, order, "blocking v4")


def wipe_test(out):
    """the colour test: the lid (round 2's F, the forearm behind the machine) and the side (the arm seen whole), at the
    same phase, crops at full size and the frame at 270; unnamed copies for the viewers"""
    ims = []
    for mode in ("lid", "side"):
        W.MODE[0] = mode
        WIPE_POSE.clear(); WIPE_HAND.clear()
        wipe_setup((0.25,))
        sid = "3.5t_" + mode
        A.SHOTS[sid] = lambda: s35v4(0.25); A.CAMS[sid] = "D"
        keep = S.pam
        S.pam = pam_wipe()
        try:
            im, faults, note = A.still(sid)
        finally:
            S.pam = keep
        print(sid, "faults:", faults or "none")
        ims.append((mode, im))
        pair = Image.new("RGB", (270 + 10 + 300, 480), (255, 255, 255))
        pair.paste(im.resize((270, 480), Image.LANCZOS), (0, 0)); pair.paste(im.crop((150, 300, 450, 600)), (280, 90))
        pair.save("/tmp/ctm_wipecol_%s.png" % ("P" if mode == "lid" else "Q"))
    W.MODE[0] = "lid"
    sh = Image.new("RGB", (20 + 2 * 600, 520), (246, 244, 238))
    d = ImageDraw.Draw(sh)
    f = ImageFont.truetype("DejaVuSans-Bold.ttf", 13)
    for i, (mode, im) in enumerate(ims):
        x0 = 20 + i * 600
        sh.paste(im.resize((270, 480), Image.LANCZOS), (x0, 30)); sh.paste(im.crop((150, 300, 450, 600)), (x0 + 280, 120))
        d.text((x0, 8), {"lid": "P: the rag on the lid, her forearm behind the machine",
                         "side": "Q: the rag over her hand on the machine's side"}[mode], fill=(0, 0, 0), font=f)
    sh.save(out)
    print("wrote", out)


def wipe_sheet(out, phases=(0.0, 0.25, 0.5, 0.75)):
    """3.5's wipe at four phases of the rub: the full frame at 270, and the hand and rag at full size"""
    ims = []
    for i, ph in enumerate(phases):
        sid = "3.5w%d" % i
        shots = {sid: (lambda ph_: (lambda: s35v4(ph_)))(ph)}
        A.SHOTS[sid] = shots[sid]; A.CAMS[sid] = "D"
        WIPE_PH[0] = ph
        keep = S.pam
        S.pam = pam_wipe()
        try:
            im, faults, note = A.still(sid)
        finally:
            S.pam = keep
        print(sid, "faults:", faults or "none")
        ims.append((ph, im, faults))
    f = ImageFont.truetype("DejaVuSans-Bold.ttf", 13); fs = ImageFont.truetype("DejaVuSans.ttf", 11)
    sh = Image.new("RGB", (20 + 4 * 286, 40 + 480 + 30 + 300 + 30), (246, 244, 238))
    d = ImageDraw.Draw(sh)
    d.text((20, 12), "3.5 the wipe: one turn of the rub at four phases (the press goes round, the corner lags); "
           "below, the hand and the rag at full size", fill=(0, 0, 0), font=f)
    for i, (ph, im, fl) in enumerate(ims):
        x0 = 20 + i * 286
        sh.paste(im.resize((270, 480), Image.LANCZOS), (x0, 40))
        d.text((x0, 526), "ph %.2f  %s" % (ph, "; ".join(fl) or "gates clear"), fill=(0, 0, 0), font=fs)
        sh.paste(im.crop((150, 280, 420, 580)), (x0, 560))
    sh.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
