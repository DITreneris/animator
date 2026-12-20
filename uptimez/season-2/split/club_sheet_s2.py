"""Season 2 set sheet for the lock: Father's club with the TV, V1 (club_s2_v1; Tomas 20 Dec "good" after the v1b polish).
One sheet per state (warm before E12, noir from E12), the same set_sheets_s2 layout as the hall and the cabinet: clean set,
marks + TV frame, cast on the marks, dead zones, feed size. The TV frame is taken from club_s2_v1.TV_OUT (the club's dark
room defeats set_sheets_s2's dark-bezel measure).
  python3 club_sheet_s2.py <ruby still png> <out dir> [v2]
v2 (20 Dec, Tomas "taip"): the Gemini hands (s2_hands: guards G2, Father F1 body and hands), glasses moved to 330/360."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
STILL, OUT = sys.argv[1], sys.argv[2]
V = "v2" if len(sys.argv) > 3 and sys.argv[3] == "v2" else "v1"
sys.argv = sys.argv[:3]
sys.path.insert(0, HERE)
import club_s2_v1 as CL                                    # imports rv_poses first, then split_s2_v1 (CE.setup)
import set_sheets_s2 as SS
import cv2

tx, ty, tw = CL.TV_OUT
TV = (tx * 2, ty * 2, (tx + tw) * 2, int(round((ty + (tw - 14) * 9 / 16 + 14) * 2)))
SS.bezel = lambda img: TV

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if V == "v2":
        import s2_hands as SH
        SH.install(); CL.GEMINI_FATHER[0] = True
    end = CL.studio_end(CL.render("V1", "noir"))                  # both ends of the call, as club_s2_v1's main
    end_png = os.path.join(OUT, "club_s2_call_studio_end.png"); cv2.imwrite(end_png, end)
    CL.SP.STILL = end_png
    (g1x, _, _), (g2x, _, _) = CL.GUARDS["V1"]
    marks = {"Father": (CL.FATHER[0] * 2, CL.TABLE_Y * 2 - 30), "guard L": (g1x * 2, CL.TABLE_Y * 2 - 30),
             "guard R": (g2x * 2, CL.TABLE_Y * 2 - 30)}
    rows = ["Frame units 540x960 at 2x. Set B of the season-2 location pack (Father's club): burgundy room, three downlights,"
            " the paired red neon, the buttoned velvet bench (client_ps colours), the table with brass trim and panels.",
            "TV outer frame (frame units): x 70-470, top 125, hung on two rods over the booth; the picture is the call: "
            "Ruby's studio with Father on her set screen, both under LIVE CALL.",
            "Marks on the table edge (frame x, feet, scale): 1 Father (262, 792, 0.86; the table hides him below the waist) "
            "· 2 guard L (92, 800, 0.70) · 3 guard R (404, 800, 0.70, mirrored)",
            "Props: the brass lamp (186, table 690), two glasses (%s). Faces in y 960-1200 at 1080, clear of the rail." %
            ("330, 360" if V == "v2" else "262, 344")]
    if V == "v2":
        rows.append("Hands (v2): Gemini cut-outs in the rigs' coordinates: guards G2 folded (ctm_big_hands), Father F1 "
                    "body and folded hands with the ring (s2_hands.father_cut; the rig's head stays).")
    for st, title, extra in (
            ("warm", "SEASON 2 · CLUB with TV, V1, WARM (Father's club, before E12) · sheet %s for the lock" % V,
             "Warm: the room lit, a second red neon strip on the bench top."),
            ("noir", "SEASON 2 · CLUB with TV, V1, NOIR (PAM-CAT, from E12; D24, D26) · sheet %s for the lock" % V,
             "Noir: PAM-CAT neon at 75 %, the TV's cold cone (0.18, soft, ends at the brows), the lamp's warm glow 0.30, haze.")):
        SS.sheet(title, CL.render("V1", st, cast=False), CL.render("V1", st), marks, rows + [extra],
                 os.path.join(OUT, f"set_s2_club_{st}_sheet_{V}.png"))
    print("wrote", OUT)
