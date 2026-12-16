import sys, os
sys.path.insert(0, "."); os.chdir(".")
import rv_board4_act1  # noqa
import ctm_scenes as CS
import bld_talk as T
import speech
speech.series_look()
import ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False
# measured on the plain stills at 540 (16 Dec, ledger 135): head centre and radius
T.NAMES.update({"guard": "GUARD", "guard_b": "GUARD", "pam": "PAM"})
T.OFFICE_HEADS.update({"3.6": {"guard": (350, 300, 58), "guard_b": (395, 210, 55)},
                       "3.6b": {"pam": (98, 228, 50), "guard": (895 - 545, 300, 58)},
                       "K1": {"don": (160, 255, 62)}, "K1a": {"don": (230, 262, 66)}})
T.AVOID.update({"3.6": [(232, 233, 292, 313)],                 # the print as drawn (looked at 3x)
                "K1a": [(215, 125, 355, 205)],                 # the forehead print on the glass: the story prop
                "3.6b": [(225, 225, 300, 305)],                # the rag and the print
                "K1": [(160, 90, 335, 175)]})                  # REVIEW TOMORROW
T.SIDE.update({("3.6", "guard"): lambda h: [(380, 250, 540, 420)]})
T.EAR_SAFE["guard"] = 0.69          # his mouth at y 340 (looked at 3x), the head's middle at 300   # his right cheek carries the earpiece coil
T.EAR_SAFE["don"] = 0.85            # K1a: his tilted mouth at y 318 (looked at 3x); the eyes at 267-310
NEW = [("1.5", [("sofia", "Charming. In a historical sense.")]),
       ("2.2", [("client", "Going up?"), ("sofia", "Professionally, yes.")]),
       ("2.5", [("sofia", "He's expecting you."), ("client", "Is he awake?")]),
       ("3.6", [("guard", "Clear.")]),
       ("3.6b", [("pam", "Not anymore.")]),
       ("K1a", [("don", "Move tomorrow to Friday.")])]
out = []
for sid, lines in NEW:
    plain = "/tmp/ctm_scenes/%s_plain.png" % sid
    if sid in T.OFFICE_HEADS:
        heads = T.heads_office(sid)
    else:
        T.v5_people(True)
        try:
            heads = T.heads_building(CS.shot_src(sid))
        finally:
            T.v5_people(False)
    T.src_id[0] = sid
    dst = "/tmp/bub5_%s.png" % sid
    got = T.place(plain, dst, lines, heads)
    for who, text, box, tip, f in got:
        print(sid, who, repr(text), "box", box, "tip", tip, "FAULT" if f else "ok", f or "")
    out.append((sid, dst if not any(g[4] for g in got) else plain, got))
from PIL import Image, ImageDraw
W = Image.new("RGB", (len(out) * 545, 1000), "white"); d = ImageDraw.Draw(W)
for i, (sid, p, got) in enumerate(out):
    W.paste(Image.open(p).convert("RGB").resize((540, 960)), (i * 545, 0))
    d.text((i * 545 + 6, 966), sid + ("  " + "; ".join(str(g[4]) for g in got if g[4]) if any(g[4] for g in got) else "  clear"), fill=(0, 0, 0))
W.save("/tmp/bub5_sheet.png")
