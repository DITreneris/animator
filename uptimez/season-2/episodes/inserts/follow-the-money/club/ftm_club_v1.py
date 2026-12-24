"""Follow the Money, beats 5/6 at the club (24 Dec): the locked warm club V1 (split/club_s2_v1.render, Gemini Father F1
as the v2 sheet), the TV showing the Vote for Cain ad (the office's still), the left guard left out so the Client can
take that seat (Gemini order FTM-11). Nothing shared is edited: the left guard is skipped through a wrapper here.
  python3 ftm_club_v1.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
S2 = os.path.join(HERE, "..", "..", "..", "..")
STILL = os.path.join(HERE, "..", "office", "tv_still_cain.png")
sys.argv = [sys.argv[0], STILL, "/tmp/ftm_club"]
sys.path.insert(0, os.path.join(S2, "split")); sys.path.insert(0, os.path.join(S2, "..", "src"))
import cv2
import club_s2_v1 as CL
import s2_hands as SH
SH.install(); CL.GEMINI_FATHER[0] = True                  # as the locked v2 sheet: Gemini guards G2, Father F1
orig = CL.dc.guard
n = [0]
def guard(*a, **kw):                                        # V1 draws the left guard first: skip it
    n[0] += 1
    if n[0] == 1:
        return None
    return orig(*a, **kw)
CL.dc.guard = guard
img = CL.render("V1", "warm", cast=True, call=False)
cv2.imwrite(os.path.join(HERE, "club_5_work.png"), img)
print("ok", img.shape)
