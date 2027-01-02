"""The season's locked hall (layout D) from its own code, without the TV and without the plant -> hall_clean.png"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import where as WH
import sys; sys.argv = ["x", (WH.E + "hall.png"), "/tmp"]; sys.path.insert(0, (WH.REPO + "uptimez/season-2/split"))
import split_s2_v1 as S, cv2
S.tv = lambda *a, **k: None; S.bs._ficus = lambda k: None
cv2.imwrite((WH.E + "hall_clean.png"), S.render((165, 254.2, 1.75), (57.7, 58.3, 214.6), []))
