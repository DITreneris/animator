"""One Star v32 (review 22 Dec, point 4, Tomas "tvarkom nekeisdam eiluciu ir trukmes"): the clue. From his entrance
(R1) to "Check your pocket." a blue corner of the torn piece (os32_printout.piece7, face "seven", the same prop as 4.3)
sticks out of his jacket's side pocket on the right of the frame (where 4.3a pulls it from): Don and the robot miss it,
Pam sees it. Tomas 22 Dec 08:20 "imam 1": in those shots he stands in OS-C8 (both hands hanging), not K1, whose forearm
covers that pocket.

Opt-in: ON[0] (default False) makes os32_stop3._person add it after the Client's rig; nothing else changes.
"""
import math

ON = [False]
OFF = (50.0, -209.0)       # world units at scale 1 from (x, feet): the top of the jacket pocket's flap (OS-C8_work)
WIDE = 20.0                # the piece's width, as 4.3's p_piece
ANGLE = -0.55              # tipped, its top-left corner up out of the pocket
SHOW = 7.0                 # how far (world units at scale 1) the corner rises above the pocket's mouth


def draw(k, x, feet, s):
    import os32_printout as PO
    import os32_gemini_batch2 as B
    if not B._WHOLE:
        import os32_props as PR
        s_, c_, k_ = PR._surf(); B._WHOLE.append(PO.plan_a6(k_, PR.HI)); B._WHOLE.append(s_)
    hole = PO.tear7_frame()
    w = max(p[0] for p in hole) - min(p[0] for p in hole)
    px, py = x + OFF[0] * s, feet + OFF[1] * s
    c = k.c
    c.save()
    c.rectangle(px - 40 * s, py - 40 * s, 80 * s, 40 * s)      # only what is above the flap shows
    c.clip()
    PO.piece7(k, B._WHOLE[0], px + 4 * s, py + (WIDE * 0.5 - SHOW) * s, WIDE * s / w, ANGLE, face="seven")
    c.restore()
