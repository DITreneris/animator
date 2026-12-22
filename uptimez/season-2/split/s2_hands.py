"""Season 2 sets: the Gemini hands (Tomas 20 Dec: "nepatinka rankos client, don, visų veikėjų, sargybinių ir dad ... turime
aibę gemini prikurtą"). One switch for the split sets; opt-in, so the locked v1 sheets still draw as approved.
Job-table rows (uptimez docs/rules-hands-and-phones.md, branch hands-rows-guard-client-s2, 20 Dec):
  the bodyguard's folded hands    guard_clasp_cut.png  (Gemini G2, Coming to the Meeting)   dh_cast.guard, GUARD_POSE
  the Client hanging + pocket     client_hands_cut.png (Gemini K1, Coming to the Meeting)   client_ob.client, "stand"
Both through ctm_big_hands.install(): the rig draws without hands, the cut-out is painted in the rig's own coordinates.
Father's hands at the club table: no Gemini paint yet; father_work() writes the work frame and the guide for one."""
import os
import cairo
import numpy as np

ON = [False]


def install():
    import ctm_big_hands as BH
    BH.install()
    ON[0] = True


def client(k, x, feet, s, face="confident", look=(0, 0)):
    """the Client in his pre-E16 look (client_ob, Coming to the Meeting), pose "stand": the Gemini hands when ON"""
    import bld_staging as ST
    import client_ob as co
    keep = ST.CANON_PEOPLE[0]
    ST.CANON_PEOPLE[0] = True
    try:
        ST._canon_draw(lambda: co.client(k, x, feet, s, pose="stand", face=face, look=look))
    finally:
        ST.CANON_PEOPLE[0] = keep


FATHER_AT = (540, 2150, 3.4)          # the work frame: x, feet, scale at 1080x1920 (his head and the table big)
TABLE_AT = 1748                       # the table's top edge: at the club's ratio ((690 - 482) / (0.86 * 360) = 0.672 of him)


def father_work(out_dir):
    """Gemini work frame for Father's hands on the club table: the club's velvet and table, Father drawn without
    hands (kit.HAND and hands_ps.draw off), and a guide with the two hand zones marked."""
    import kit
    import dh_cast as dc
    import client_ps as cps
    import ctm_big_hands as BH
    W, H = 1080, 1920
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); k = kit.Ctx(c, 0)
    c.set_source_rgb(*cps.VELVET); c.paint()
    c.set_source_rgb(*cps.VELVET_D); c.set_line_width(6)
    for xx in range(90, W, 180):
        c.move_to(xx, 0); c.line_to(xx, TABLE_AT); c.stroke()
    with BH.no_hands():
        dc.father(k, FATHER_AT[0], FATHER_AT[1], FATHER_AT[2], face="hard", look=(0, 0))
    kit.rect(k, -20, TABLE_AT, W + 40, 48, cps.TABLE, 4501, shadow=False, lw=4)
    c.set_source_rgb(*cps.TABLE_D); c.rectangle(-20, TABLE_AT + 48, W + 40, H); c.fill()
    c.set_source_rgb(0.72, 0.55, 0.20); c.rectangle(-20, TABLE_AT + 48, W + 40, 6); c.fill()
    s.flush()
    os.makedirs(out_dir, exist_ok=True)
    work = os.path.join(out_dir, "father_hands_work.png"); s.write_to_png(work)
    g = cairo.ImageSurface.create_from_png(work); gc = cairo.Context(g)
    gc.set_source_rgba(0.1, 0.9, 0.3, 0.9); gc.set_line_width(8); gc.set_dash([24, 14])
    gc.rectangle(230, TABLE_AT - 210, 620, 290); gc.stroke()                     # both hands, on the table top
    gc.select_font_face("Sans", 0, 1); gc.set_font_size(40); gc.set_source_rgba(0.1, 0.9, 0.3, 1)
    gc.move_to(240, TABLE_AT + 140); gc.show_text("HANDS HERE: folded on the table")
    guide = os.path.join(out_dir, "father_hands_guide.png"); g.write_to_png(guide)
    return work, guide


PROMPT_FATHER = """Edit this image. Keep EVERYTHING exactly as it is (the man's face, grey hair, burgundy velvet suit,
gold chain, the velvet wall, the table, the colours, the thick dark outlines, the flat cartoon style, the framing).
Add ONLY his two hands, resting on the table top in front of his chest, inside the green dashed box of the guide:
his fingers loosely interlaced, the thumbs on top, the forearms coming out of his velvet sleeves and lying on the
table's edge. Big, heavy, older man's hands (he is a calm night-club owner), skin the same tone as his face, short clean
nails, one gold signet ring on the right ring finger. Same flat cut-out cartoon style with the same thick dark
outline as the rest of the picture, no shading beyond what his face has. No other change, no text, no green box."""


# ---- Father's hands: Gemini paint F1 (20 Dec, on father_hands_work.png with PROMPT_FATHER) ----
GEM = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gemini")
FATHER_CUT = os.path.join(GEM, "father_hands_cut.png")
CUT_TOP, CHIN_Y = 1236, 1322          # the cut starts at the shoulders' tops; above the chin line, skin stays the rig's


def father_cut(src=os.path.join(GEM, "father_hands_gemini_F1.jpg")):
    """Gemini kept his head and the table where they were (head band differs 0.6 %) but widened the suit and redrew the
    sleeves, so the cut-out is his whole body from the shoulders down: the rig's silhouette OR what Gemini changed,
    holes filled; skin above the chin line left out (the rig's face stays, it blinks and talks); below the table's top
    only what Gemini changed (the hands over the edge)."""
    import cv2
    import kit
    import dh_cast as dc
    import ctm_big_hands as BH
    W, H = 1080, 1920
    work = cv2.imread(os.path.join(GEM, "father_hands_work.png"))
    g = cv2.resize(cv2.imread(src), (W, H), interpolation=cv2.INTER_AREA)
    d = (cv2.absdiff(g, work).max(2) > 40).astype(np.uint8)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    with BH.no_hands():
        dc.father(kit.Ctx(c, 0), FATHER_AT[0], FATHER_AT[1], FATHER_AT[2], face="hard", look=(0, 0))
    rig = (np.ndarray((H, W, 4), np.uint8, s.get_data())[..., 3] > 0).astype(np.uint8)
    m = np.zeros((H, W), np.uint8)
    body = np.maximum(rig, d)
    m[CUT_TOP:TABLE_AT] = body[CUT_TOP:TABLE_AT]
    m[TABLE_AT:TABLE_AT + 70] = d[TABLE_AT:TABLE_AT + 70]
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    m = np.zeros_like(m); cv2.drawContours(m, cs, -1, 1, -1)                  # holes filled
    hsv = cv2.cvtColor(g, cv2.COLOR_BGR2HSV)
    skin = (hsv[..., 0] > 5) & (hsv[..., 0] < 25) & (hsv[..., 1] > 40) & (hsv[..., 2] > 170)
    m[:CHIN_Y][skin[:CHIN_Y]] = 0                                             # his chin/neck skin stays the rig's
    # the wall: every light region joined to the frame's top or sides (his outline closes the suit off), and every dark
    # groove joined to the top; both leave the mask (the suit's burgundy is too near the velvet for a colour key)
    light = (g.astype(np.int16).max(2) >= 75).astype(np.uint8)
    n, lab = cv2.connectedComponents(light, connectivity=4)
    edge = set(np.unique(lab[0])) | set(np.unique(lab[:TABLE_AT, 0])) | set(np.unique(lab[:TABLE_AT, -1]))
    m[np.isin(lab, [e for e in edge if e != 0]) & light.astype(bool)] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((1, 13), np.uint8))       # the wall's thin dark grooves go
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cs = [cc for cc in cs if cv2.contourArea(cc) > 2000]
    keep = np.zeros_like(m); cv2.drawContours(keep, cs, -1, 1, -1); m &= keep
    m[TABLE_AT:][~d.astype(bool)[TABLE_AT:]] = 0
    hand = cv2.dilate((skin | (g.astype(np.int16).max(2) < 75)).astype(np.uint8) & d, np.ones((9, 9), np.uint8))
    hand_core = cv2.dilate(skin.astype(np.uint8), np.ones((15, 15), np.uint8))
    m[TABLE_AT:][~(hand & hand_core).astype(bool)[TABLE_AT:]] = 0                 # below the edge: the fingers only
    a = cv2.GaussianBlur(m.astype(np.float32) * 255, (5, 5), 0).astype(np.uint8)
    out = np.dstack([g, a]); cv2.imwrite(FATHER_CUT, out)
    return FATHER_CUT


_FC = {}


def paste_father(k, x, feet, s, below_table=False):
    """the cut-out in the rig's own coordinates (as ctm_big_hands._paste); below_table: only the fingers over the
    table's edge, laid again after the table is drawn"""
    if "s" not in _FC:
        _FC["s"] = cairo.ImageSurface.create_from_png(FATHER_CUT)
    c = k.c
    c.save()
    c.translate(x, feet); c.scale(s / FATHER_AT[2], s / FATHER_AT[2]); c.translate(-FATHER_AT[0], -FATHER_AT[1])
    if below_table:
        c.rectangle(0, TABLE_AT, 1080, 200); c.clip()
    c.set_source_surface(_FC["s"], 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint()
    c.restore()
