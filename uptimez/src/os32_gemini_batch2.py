"""One Star v32, stage 3, Gemini batch 2 (Tomas 21 Dec 18:54, "darom toliau"): the work frames, refs and prompts for
the rest of the hand table's NEW rows (os32_hands_table): the phones (OS-D1, D5, D8, P3, C6), the printout in two
hands (OS-D7 OTS, OS-C2), the torn piece (OS-C4, OS-C5), Sofía's clipboard (OS-S1, OS-S2), Pam's phone face down
(OS-P4). Same method as batch 1 (os32_gemini_work): our rig and room, the pose's arms drawn by the rig with canon
hands as the guide, the prop drawn by us; Gemini paints only the hands. Tomas runs them in his Chrome (from my side
the image tool does not send, 21 Dec 17:40); each package is a work frame, one ref, a short prompt.

  python3 os32_gemini_batch2.py           -> gemini32/batch2/<id>_work.png, _prompt.txt, refs; batch2_sheet.png, .zip
"""
import math
import os
import sys

import cairo
import kit
from PIL import Image, ImageDraw

import os32_gemini_work as G

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "customer-success", "gemini32", "batch2")
PHONE_DARK = (0.13, 0.14, 0.17)
SCREEN = (0.55, 0.78, 0.95)
PAPER = (0.98, 0.97, 0.93)


# ---------------------------------------------------------------------------------------------------------- props
def phone(c, x, y, a=0.0, h=26, face=True):
    """an upright phone, the centre at x, y, turned a: a dark body, a light screen (face) or its plain back"""
    w = h * 0.52
    c.save(); c.translate(x, y); c.rotate(a)
    r = w * 0.18
    c.new_sub_path()
    c.arc(-w / 2 + r, -h / 2 + r, r, math.pi, 1.5 * math.pi); c.arc(w / 2 - r, -h / 2 + r, r, 1.5 * math.pi, 0)
    c.arc(w / 2 - r, h / 2 - r, r, 0, 0.5 * math.pi); c.arc(-w / 2 + r, h / 2 - r, r, 0.5 * math.pi, math.pi)
    c.close_path()
    c.set_source_rgb(*PHONE_DARK); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(1.4); c.stroke()
    if face:
        c.rectangle(-w / 2 + 1.6, -h / 2 + 2.6, w - 3.2, h - 5.2); c.set_source_rgb(*SCREEN); c.fill()
    c.restore()


def sheet(c, x0, y0, x1, y1, a=0.0, face=None):
    """the printout: white paper, the blue print band of os32_printout, a fold line.
    face (opt-in, stop 3, Tomas 21 Dec 20:53/20:57): "front" / "back" = the one AI site plan prop (os32_siteplan.flat)"""
    import os32_printout as PO
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w, h = x1 - x0, y1 - y0
    if face:                                       # the one prop (os32_siteplan, A4): front portrait, back landscape
        import os32_siteplan as SP
        SP.flat(c, cx, cy, w, face, a=a, landscape=(face == "back"), bold=True)
        return
    c.save(); c.translate(cx, cy); c.rotate(a)
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*PAPER); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(1.4); c.stroke()
    c.rectangle(-w / 2 + w * 0.12, -h / 2 + h * 0.18, w * 0.76, h * 0.42); c.set_source_rgb(*PO.PRINT_BLUE); c.fill()
    c.set_source_rgba(*kit.INK, 0.35); c.set_line_width(0.8)
    c.move_to(-w / 2, h * 0.05); c.line_to(w / 2, h * 0.05); c.stroke()
    c.restore()


def _hands(o):
    """the rig's two hand points, screen-left first"""
    return sorted(o["hands"], key=lambda h: h[0])


def p_phone_right(k, o):                       # one phone in the screen-right hand, upright, the screen to us
    hx, hy = _hands(o)[1]; phone(k.c, hx, hy - 6, -0.08)


def p_phone_above(k, o):                       # Pam's rig hand is drawn by her rig (no redraw): the phone sits
    hx, hy = _hands(o)[1]; phone(k.c, hx, hy - 15, -0.08)   # above it, its foot in the palm, so the guide hand shows


def p_phone_left(k, o):
    hx, hy = _hands(o)[0]; phone(k.c, hx, hy - 6, 0.08)


def p_phone_out(k, o):                         # held out toward the other person: the screen to us, tilted
    hx, hy = _hands(o)[1]; phone(k.c, hx + 4, hy - 8, 0.25)


def p_phone_left_out(k, o):                    # 5.1 (22 Dec 10:06 "taip"): held out toward Pam on his left, screen to us
    hx, hy = _hands(o)[0]; phone(k.c, hx - 4, hy - 8, -0.25)


def p_phone_two(k, o):                         # both hands round one phone at the chest
    (lx, ly), (rx, ry) = _hands(o); phone(k.c, (lx + rx) / 2, (ly + ry) / 2 - 8, 0.0, h=28)


def p_phone_chest(k, o):                       # 6.1 (grill 22 Dec): at his chest, its back to us (he reads and types)
    hx, hy = _hands(o)[1]; phone(k.c, hx - 2, hy - 8, -0.12, face=False)


def p_phone_down(k, o):                        # face down on the desk under the screen-left palm
    hx, hy = _hands(o)[0]; phone(k.c, hx, hy + 2, 1.45, face=False)


def _sheet_box(o, top):
    """the sheet's box in world units: A4 (os32_siteplan); held by its top corners (portrait, hanging) or by its
    lower edge (landscape, so it stays under his chin)"""
    import os32_siteplan as SP
    (lx, ly), (rx, ry) = _hands(o)
    my = (ly + ry) / 2
    w = rx - lx - 6
    h = w * SP.A4 if top else w / SP.A4
    return (lx + 3, my - 3, rx - 3, my - 3 + h) if top else (lx + 3, my + 3 - h, rx - 3, my + 3)


def p_sheet_top(k, o):                         # held up by its top corners: the hands at the top edge
    sheet(k.c, *_sheet_box(o, True), face="front")   # narrower than the hands: wrists show


def p_sheet_flag(k, o, w=62.0):                # 3.3 (Tomas 10:31 "daryk", option 2): held up high in ONE hand by its
    import os32_siteplan as SP                 # top corner, like a flag; the other arm down
    (lx, ly), (rx, ry) = _hands(o)
    hx, hy = (lx, ly) if ly < ry else (rx, ry)
    side = -1 if hx < (lx + rx) / 2 else 1      # the sheet hangs outward, off his face
    x0 = hx - 3 if side > 0 else hx + 3 - w
    sheet(k.c, x0, hy - 3, x0 + w, hy - 3 + w * SP.A4, face="front")


def p_sheet_low(k, o):                         # held by its lower edge: the sheet stands above the hands
    sheet(k.c, *_sheet_box(o, False), face="back")


_WHOLE = []


def p_piece(k, o, which=1, dy=-14, wide=20.0):  # the torn piece with the 7 (os32_printout.piece7) at the pinch,
    import os32_printout as PO, os32_props as PR  # cut from the same plan (A6), scaled to ~20 world units across
    if not _WHOLE:
        s_, c_, k_ = PR._surf(); _WHOLE.append(PO.plan_a6(k_, PR.HI)); _WHOLE.append(s_)
    hole = PO.tear7_frame()
    w = max(p[0] for p in hole) - min(p[0] for p in hole)
    hx, hy = _hands(o)[which]
    PO.piece7(k, _WHOLE[0], hx, hy + dy, wide / w, 0.0, face="seven")   # Tomas "1", 21 Dec


def p_piece_pocket(k, o):
    p_piece(k, o, 1, -10)


def p_clip_under(k, o):                        # the clipboard under her screen-right arm, against her side
    (rx, ry) = _hands(o)[1]
    c = k.c
    c.save(); c.translate(rx - 6, ry - 40); c.rotate(0.12)
    c.rectangle(-9, -24, 18, 48); c.set_source_rgb(0.62, 0.45, 0.28); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(1.3); c.stroke()
    c.rectangle(-7, -20, 14, 40); c.set_source_rgb(*PAPER); c.fill()
    c.restore()


def p_clip_show(k, o):                         # 6.5 (review 22 Dec 1e): the clipboard held out at chest height in her
    import math                                   # screen-right hand, its page to us: a big star and 1/5 (the post's own)
    (rx, ry) = _hands(o)[1]
    c = k.c
    c.save(); c.translate(rx + 4, ry - 14); c.rotate(-0.10)
    c.rectangle(-15, -24, 30, 44); c.set_source_rgb(0.62, 0.45, 0.28); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(1.3); c.stroke()
    c.rectangle(-12.5, -19, 25, 36); c.set_source_rgb(*PAPER); c.fill()
    c.rectangle(-5, -26, 10, 5); c.set_source_rgb(0.72, 0.72, 0.75); c.fill_preserve()
    c.set_source_rgb(*kit.INK); c.set_line_width(0.9); c.stroke()
    pts = []
    for i in range(10):                           # the star
        r = 6.5 if i % 2 == 0 else 2.7
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((r * math.cos(a), -8 + r * math.sin(a)))
    c.move_to(*pts[0]); [c.line_to(*p_) for p_ in pts[1:]]; c.close_path()
    c.set_source_rgb(1.0, 0.75, 0.0); c.fill_preserve(); c.set_source_rgb(*kit.INK); c.set_line_width(0.8); c.stroke()
    kit.text(kit.Ctx(c, 0), "1/5", 0, 9, 10, kit.INK, bold=True)
    c.restore()


# ---------------------------------------------------------------------------------------------------------- poses
# refs (Tomas 21 Dec 19:00, "mes daug client buvom padare su gemini"): the Client's printout, card and held-out rows
# take the canon's pair sheet H (library_v2, the Client and Don handing things over): H1 a sheet held at the chest,
# H3 Don holding a sheet, (19:02 "ar visus patikrinom kanonus": the whole library read, docs/cast-pose-library-v1.md)
# Don's phones take E4 (his own hands on two phones; the sheet's title band cropped), Sofía A14 (the clipboard)
# and A16 (a thing under her arm); Pam and the Client have no phone cell: D1 and H7 stay.
# H7 a small card held out by its corner; C5 takes D11 (a hand raised by the head; H9 is Don's hand).
SHORT = ("Edit this cartoon image. Change only {pr} hands: {what} Keep {pr} arms, sleeves, cuffs, face, body, the "
         "{prop}, the other people, the room, the style and the framing exactly as they are. {hands_t} The second attached "
         "picture is only a reference for the hands' shape and size. Flat paper cut-out style, thick dark-brown "
         "outlines, no shading.")
HANDS_SHORT = {"don": "Ordinary male office hands, fingers of four lengths, short plain nails.",
               "pam": "Practical women's hands, slim strong fingers, short unpainted nails.",
               "client": "Big heavy working man's hands, thick fingers, short nails, the gold watch on his wrist.",
               "sofia": "Slim elegant women's hands, fingers of four lengths, short neat nails."}

B2 = {
    "OS-D1": dict(cut_r=24, on_top=True, prop_first=True, who="don", mark="don", others=["robot"], pose=(-8, 0, 48, 118), face="neutral",
                  prop=p_phone_right, job="phone_grip", prop_name="phone",
                  ref=("don_gemini/library_v1/don_library_E_ceo.png", 4, "don_E4_ref.png", 64),
                  what=("the hand on the right of the image holds the phone upright at his chest, palm behind it, the "
                        "thumb over its near edge, the fingertips round the far edge, never on the screen; the other "
                        "hand hangs relaxed by his thigh.")),
    "OS-D5": None,                              # = OS-D1 (2.1: the same phone at his chest, the other hanging)
    "OS-D8": dict(on_top=True, prop_first=True, who="don", mark="don", others=["robot"], pose=(-12, 105, 12, -105), face="shock",
                  prop=p_phone_two, job="phone_grip", prop_name="phone",
                  ref=("don_gemini/library_v1/don_library_E_ceo.png", 4, "don_E4_ref.png", 64),
                  what=("both hands clutch the one phone at his chest, the fingers wrapped round its sides and back, "
                        "the thumbs on its edges, the screen toward us and not covered.")),
    "OS-D7": dict(who="don", mark="don_present", others=[], pose=(-55, 120, 55, -120), face="neutral",
                  prop=p_sheet_top, job="board_two", prop_name="printout", on_top=True, prop_first=True,
                  ref=("pairs_gemini/library_v2/client_don_library_H_handover.png", 3, "don_H3_ref.png"),
                  what=("both hands hold the printout up by its two top corners, thumbs in front on the paper, the "
                        "fingers behind it, the wrists showing above the corners.")),
    "OS-D7b": dict(who="don", mark="don_present", others=[], pose=(-8, 0, 150, 40), face="neutral", pad_r=48,
                   prop=p_sheet_flag, job="board_two", prop_name="printout", on_top=True, prop_first=True,
                   ref=("pairs_gemini/library_v2/client_don_library_H_handover.png", 3, "don_H3_ref.png"),
                   what=("one hand holds the printout up high beside his head like a flag, pinching its top corner, "
                         "thumb in front on the paper; the other arm hangs relaxed at his side.")),
                   # 3.3 (review 2, Tomas 10:30 "darom"): "Recovered." presented like an award
    "OS-C2": dict(who="client", mark="client", others=[], pose=(-15, 75, 15, -75), face="plain",
                  prop=p_sheet_low, job="clutch", prop_name="printout", on_top=True, prop_first=True,
                  ref=("pairs_gemini/library_v2/client_don_library_H_handover.png", 1, "client_H1_ref.png"),
                  what=("both hands hold the printout by its lower edge, thumbs in front on the paper, the thick "
                        "fingers behind, the sheet standing above his hands.")),
    "OS-C4": dict(who="client", mark="client", others=[], pose=(-8, 0, 25, 25), face="plain",
                  prop=p_piece_pocket, job="pinch", prop_name="torn paper piece",
                  ref=("pairs_gemini/library_v2/client_don_library_H_handover.png", 7, "client_H7_ref.png"),
                  what=("the hand on the right of the image comes out of his trouser pocket pinching the small torn "
                        "piece of blue paper between thumb and index, the other fingers curled; the other hand "
                        "hangs relaxed.")),
    "OS-C5": dict(who="client", mark="client", others=[], pose=(-8, 0, 140, 50), face="plain",
                  prop=p_piece, job="clutch", prop_name="torn paper piece",
                  ref=("client_gemini/library_v1/client_library_D_basic.png", 11, "client_D11_ref.png"),
                  what=("the raised hand holds the small torn piece of blue paper up beside his head, pinched by its "
                        "lower corner between thumb and index, the 7 on it clear; the other hand hangs relaxed.")),
    "OS-P3": dict(who="pam", mark="pam_door", others=["client_stop"], pose=(-8, 0, 40, 120), face="neutral",
                  prop=p_phone_above, job="phone_grip", prop_name="phone", frame_h=0.85,
                  ref=("pam_gemini/library_v1/pam_library_D_basic.png", 1, "pam_D1_ref.png"),
                  what=("her hand on the right of the image holds the phone upright at her chest, palm behind it, the "
                        "thumb over its edge, fingertips round the other edge, never on the screen; the other hand "
                        "hangs relaxed.")),
    "OS-C6": dict(on_top=True, prop_first=True, who="client", mark="client_stop", others=["pam_door"], pose=(-8, 0, 60, 60), face="plain",
                  prop=p_phone_out, job="phone_grip", prop_name="phone",
                  ref=("pairs_gemini/library_v2/client_don_library_H_handover.png", 7, "client_H7_ref.png"),
                  what=("his hand on the right of the image holds his phone out in front of him, the screen toward us, "
                        "palm behind, thumb on the edge; the other hand hangs relaxed.")),
    "OS-C7": dict(on_top=True, prop_first=True, prop_in_cut=True, cut_r=30, who="client", mark="client_stop", others=[], pose=(-8, 0, 15, -120),
                  face="plain", prop=p_phone_chest, job="phone_grip", prop_name="phone",
                  ref=("pairs_gemini/library_v2/client_don_library_H_handover.png", 7, "client_H7_ref.png"),
                  what=("his hand on the right of the image holds his phone at his chest, its back toward us, his "
                        "fingers round the back of the phone and his thumb over its top edge as if typing on the "
                        "screen he looks at; the other hand hangs relaxed.")),   # 6.1 (grill 22 Dec 06:31)
    "OS-C8": dict(who="client", mark="client_stop", others=[], pose=(-8, 0, 8, 0), face="plain", prop_name="jacket",
                  job="quiet", ref=("pairs_gemini/library_v2/client_don_library_H_handover.png", 7, "client_H7_ref.png"),
                  what=("both his hands hang relaxed at his sides, a small gap from his body, the thick fingers loosely "
                        "curled, the thumbs forward, no fists.")),   # 4.4 (22 Dec 06:39): K1 read badly in PAM_ROBOT
    "OS-P2b": dict(who="pam", mark="pam_door", others=["client_stop"], pose=(12, 80, 8, 0), face="neutral",
                   prop_name="cardigan", job="point", frame_h=0.85,
                   ref=("pam_gemini/library_v1/pam_library_D_basic.png", 7, "pam_D7_ref.png"),
                   what=("the hand on the LEFT of the image, across her body at her waist, points ONE straight index finger at the big man's jacket "
                         "pocket, the other fingers curled, the thumb over them; her other hand hangs relaxed.")),
                   # 4.2b (review 22 Dec, Tomas "daryk"): the corner is in his jacket pocket on the far side, not
                   # his trousers on the near side (OS-P2 pointed there, its finger hidden behind his arm)
    "OS-C6b": dict(on_top=True, prop_first=True, prop_in_cut=True, cut_r=30, who="client", mark="client_stop",
                   others=["pam_door"], pose=(-20, -110, 8, 0), face="warm", prop=p_phone_left_out, job="phone_grip",
                   prop_name="phone",
                   ref=("pairs_gemini/library_v2/client_don_library_H_handover.png", 7, "client_H7_ref.png"),
                   what=("his hand on the left of the image holds his phone out toward the woman at chest height, the "
                         "screen toward us, palm behind, thumb on the edge; the other hand hangs relaxed.")),
                   # 5.1 (22 Dec 10:06): OS-C6 held it out to the right, away from Pam and off the frame
    "OS-C6c": dict(on_top=True, prop_first=True, prop_in_cut=True, cut_r=30, who="client", mark="client_stop",
                   others=["pam_door"], pose=(-20, -110, 35, 60), face="warm", prop=p_phone_left_out, job="palm",
                   prop_name="phone",
                   ref=("client_gemini/library_v1/client_library_D_basic.png", 8, "client_D8_ref.png"),
                   what=("his hand on the left of the image holds his phone out toward the woman at chest height, the "
                         "screen toward us, palm behind, thumb on the edge; his other hand, on the right of the image, "
                         "is open and offered palm UP at waist height, the fingers together and pointing out to the "
                         "right, the thumb up, as in the reference picture: 'your number, please'.")),
                   # 5.1 V33 (grill 23 Dec, Tomas "darom"): his free hand asks, from his pose library D8
    # V33 gestures from the pose libraries D (grill 23 Dec; Tomas 09:57 "proceed"): pose to pose, one Gemini job each
    "OS-C8f": dict(who="client", mark="client_stop", others=[], pose=(-35, 110, 35, -110), face="plain", prop_name="jacket",
                   job="quiet", ref=("client_gemini/library_v1/client_library_D_basic.png", 2, "client_D2_ref.png"),
                   what=("his two hands meet in front of his belly: the fingers of one hand wrapped round the other "
                         "hand's fist, impatient, as in the reference picture.")),        # 4.1 "Wait."
    "OS-C8k": dict(who="client", mark="client_stop", others=[], pose=(-8, 0, -5, -60), face="plain", prop_name="jacket",
                   job="quiet", ref=("client_gemini/library_v1/client_library_D_basic.png", 3, "client_D3_ref.png"),
                   what=("his hand on the right of the image goes INTO his jacket pocket at the hip: we see only the "
                         "back of the hand and the wrist with the gold watch going in at the pocket's opening, the "
                         "fingers hidden inside; his other hand hangs relaxed.")),       # 4.2b "Check your pocket."
    "OS-C8h": dict(who="client", mark="client_stop", others=[], pose=(-8, 0, -20, -100), face="plain", prop_name="jacket",
                   job="palm", ref=("client_gemini/library_v1/client_library_D_basic.png", 9, "client_D9_ref.png"),
                   what=("his hand on the right of the image lies flat on his chest, palm on his shirt, the fingers "
                         "together and pointing across his chest ('me?'), as in the reference picture; his other "
                         "hand hangs relaxed.")),                                         # 4.4 "...by a human."
    "OS-D1p": dict(half_from=("right", "OS-D1"), skin_only_left=196, cut_r=24, on_top=True, prop_first=True, who="don", mark="don", others=["robot"],
                   pose=(-35, -60, 48, 118), face="neutral", prop=p_phone_right, job="palm", prop_name="phone",
                   ref=("don_gemini/library_v1/don_library_D_basic.png", 8, "don_D8_ref.png"),
                   what=("the hand on the right of the image holds the phone upright at his chest, palm behind it, the "
                         "thumb over its near edge; his other hand, on the left of the image, is open and offered "
                         "palm UP toward the small robot, the fingers together, the thumb up, as in the reference "
                         "picture ('together').")),                                       # 2.1 "Let's fix this together."
    "OS-P5": dict(who="pam", mark="pam_door", others=[], pose=(-8, 0, 8, 0), face="neutral", prop_name="cardigan",
                  job="quiet", frame_h=0.85,
                  ref=("pam_gemini/library_v1/pam_library_D_basic.png", 1, "pam_D1_ref.png"),
                  what=("both her hands hang relaxed at her sides, loosely half-closed, the fingers slightly curled, "
                        "the thumbs forward, no fists.")),
                  # 22 Dec 10:58 (Tomas: "Pam liko blogos rankos"): 4.4, 5.2a, 6.3, 6.3b-b drew her rig's hands
    "OS-P4": None,                              # 6.3i: an insert of the desk top (os32_desk_insert), not this rig frame
    "_OS-P4": dict(who="pam", mark="pam", others=[], pose=(-35, -60, 8, 0), face="neutral",
                  prop=p_phone_down, job="palm", prop_name="phone face down",
                  ref=("pam_gemini/library_v1/pam_library_D_basic.png", 16, "pam_D16_ref.png"),
                  what=("her hand on the left of the image lies flat on the back of the phone, face down on the desk, "
                        "the fingers together; the other hand hangs relaxed.")),
    "OS-S1": dict(who="sofia", mark="sofia", others=[], pose="hold", face="smile",
                  prop=None, job="clutch", prop_name="clipboard",
                  ref=("sofia_gemini/library_v1/sofia_library_A_phone_docs.png", 14, "sofia_A14_ref.png"),
                  what=("the hand on the left of the image holds the clipboard at her hip, fingers round its edge, "
                        "the thumb in front; the other hand hangs relaxed.")),
    "OS-S2": dict(who="sofia", mark="sofia", others=[], pose="low", face="smile", tablet=None,
                  prop=p_clip_under, job="quiet", prop_name="clipboard",
                  ref=("sofia_gemini/library_v1/sofia_library_A_phone_docs.png", 16, "sofia_A16_ref.png"),
                  what=("both hands hang relaxed at her sides, the clipboard pressed under her arm on the right of the "
                        "image.")),
    "OS-S3": dict(face_clear=(470, 880, 200, 160), on_top=True, prop_first=True, prop_in_cut=True, cut_r=48, who="sofia", mark="sofia", others=[],
                  pose=(-8, 0, 40, 115), face="deadpan", tablet=None, prop=p_clip_show, job="clutch",
                  prop_name="clipboard", frame_h=0.6,
                  ref=("sofia_gemini/library_v1/sofia_library_A_phone_docs.png", 14, "sofia_A14_ref.png"),
                  what=("the hand on the right of the image holds the clipboard out at chest height by its right edge, "
                        "fingers behind it and the thumb on its front, its page with the star and 1/5 toward us; the "
                        "other hand hangs relaxed.")),   # 6.5 (review 22 Dec 1e, Tomas "darom"): she shows the result
}


def _rig(who, k, x, feet, sc, p):
    if who == "sofia":
        import sofia_cs
        pose = p["pose"]
        if isinstance(pose, tuple):                     # opt-in (22 Dec, OS-S3): arm angles as a pose of its own
            import sofia_ss, sofia_bc, sofia_ob
            name = "os32_%d_%d_%d_%d" % pose
            for mod in (sofia_ob, sofia_bc, sofia_ss):   # each layer of sofia_cs reads its own POSES
                mod.POSES.setdefault(name, pose)
            p = dict(p, pose=name)
        if p.get("mouth"):                              # opt-in (22 Dec, lip sync): the rig's own talking mouth
            import sofia_ss
            sofia_ss.MOUTH_ERASE[0] = (26, 14)          # her closed lips are wider than the talking mouth's skin
            try:
                return sofia_cs.sofia(k, x, feet, sc, p["pose"], p.get("face", "smile"), badge=False,
                                      tablet_kind=p.get("tablet", "auto"), mouth=p["mouth"])
            finally:
                sofia_ss.MOUTH_ERASE[0] = (19, 10)
        return sofia_cs.sofia(k, x, feet, sc, p["pose"], p.get("face", "smile"), badge=False,
                              tablet_kind=p.get("tablet", "auto"))
    return G._rig_orig(who, k, x, feet, sc, p)


def install():
    if not hasattr(G, "_rig_orig"):
        G._rig_orig = G._rig
        G._rig = _rig
    G.HANDS_SHORT = HANDS_SHORT
    for pid, p in B2.items():
        if p is None or pid.startswith("_"):
            continue
        pr = "her" if p["who"] in ("pam", "sofia") else "his"
        p = dict(p)
        p["keep"] = "the %s, " % p["prop_name"]
        p["pose_text"] = ("Do NOT move or bend %s arms: each hand goes exactly where that arm ends now. %s Use the "
                          "attached %s only for the hands' shape and size; keep everything else from %s_work.png."
                          % (pr, p["what"][0].upper() + p["what"][1:], p["ref"][2], pid))
        p["short"] = SHORT.format(pr=pr, what=p["what"], prop=p["prop_name"], hands_t=HANDS_SHORT[p["who"]])
        G.POSES[pid] = p


def build():
    import canon_enforce
    canon_enforce.setup(edition="2026-12-13")
    install()
    os.makedirs(OUT, exist_ok=True)
    made = []
    for pid, p in B2.items():
        if p is None or pid.startswith("_"):
            continue
        if p["who"] not in G.LOOKS:
            G.LOOKS[p["who"]] = (("the woman with long blonde hair, red lips, gold triangle earrings and a wine-red blazer and dress"), HANDS_SHORT["sofia"])
            G.SLEEVES[p["who"]] = "Her blazer sleeves end at the wrist: keep them; the hand starts at the cuff."
            G.PRON[p["who"]] = ("her", "Her")
        wp, rp, tp = G.work(pid, OUT)
        open(os.path.join(OUT, "%s_prompt_short.txt" % pid), "w").write(G.POSES[pid]["short"] + "\n")
        made.append((pid, wp))
    W = 270
    sh = Image.new("RGB", (W * 6, 500 * 2), "white"); d = ImageDraw.Draw(sh)
    for i, (pid, wp) in enumerate(made):
        im = Image.open(wp).convert("RGB").resize((W, 480))
        sh.paste(im, (W * (i % 6), 500 * (i // 6))); d.text((W * (i % 6) + 4, 500 * (i // 6) + 482), pid, fill=(0, 0, 0))
    sh.save(os.path.join(OUT, "batch2_sheet.png"))
    return made


if __name__ == "__main__":
    print(build())


def clean_sheet(pid, outdir, pad=4):
    """stop 3 (21 Dec): the sheet under the hands is ours (sheet(face=...)); in the cut keep only Gemini's skin and the
    ink round it (holes filled) inside the sheet's box, so Gemini's own white sheet does not cover ours"""
    import numpy as np
    from PIL import Image
    from scipy import ndimage
    install()
    p = G.POSES[pid]
    _, o = G.work(pid, outdir, hands=False)
    cx, cy, z = p.get("cam") or p["_cam"]
    x0, y0, x1, y1 = _sheet_box(o, p["prop"] is p_sheet_top)
    fr = lambda wx, wy: (int((270 + (wx - cx) * z) * G.HI), int((480 + (wy - cy) * z) * G.HI))
    (fx0, fy0), (fx1, fy1) = fr(x0, y0), fr(x1, y1)
    path = os.path.join(outdir, "%s_cut.png" % pid)
    c = np.asarray(Image.open(path).convert("RGBA")).copy()
    g = c[..., :3].astype(int)
    skin = (g[..., 0] > 200) & (g[..., 1] > 150) & (g[..., 2] > 110) & (g[..., 0] - g[..., 2] > 45)
    dark = g.max(axis=2) < 110
    keep = ndimage.binary_fill_holes(ndimage.binary_dilation(skin, iterations=6) & (ndimage.binary_dilation(skin, iterations=1) | dark))
    reg = np.zeros(keep.shape, bool)
    q = pad * G.HI
    reg[max(0, fy0 - q):fy1 + q, max(0, fx0 - q):fx1 + q] = True
    a = c[..., 3].astype(float); a[reg & ~keep] = 0
    c[..., 3] = ndimage.gaussian_filter(a, 0.8).astype(np.uint8)
    Image.fromarray(c, "RGBA").save(path)
    base, _ = G.work(pid, outdir, hands=False)
    im = Image.frombuffer("RGBA", (540 * G.HI, 960 * G.HI), bytes(base.get_data()), "raw", "BGRA", 0, 1).convert("RGBA")
    im.alpha_composite(Image.fromarray(c, "RGBA"))
    im.convert("RGB").save(os.path.join(outdir, "%s_check.png" % pid))
    return path
