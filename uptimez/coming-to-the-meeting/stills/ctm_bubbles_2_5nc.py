# 2.5 on the new set: Sofía's line on the palm still (the Client at y 4.42)
import sys
sys.path.insert(0, ".")
import rv_board4_act1  # noqa
import ctm_scenes as CS, bld_talk as T, speech, ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False
ctm_big_hands.install(); speech.series_look()
src = dict(CS.shot_src("2.5"))
src["who"] = [("client", (w[1][0], 4.42), w[2]) if w[0] == "client" else w for w in src["who"]]
T.v5_people(True)
try: heads = T.heads_building(src)
finally: T.v5_people(False)
T.AVOID.update({"2.5": [(195, 460, 345, 497), (230, 595, 380, 650)]})   # the DON, FOUNDER plate; her palm
T.src_id[0] = "2.5"; speech.MAX_W[0] = 215
D = "../coming-to-the-meeting/stills/"
got = T.place(D + "ctm_2.5nc_palm540.png", D + "ctm_2.5nc_talk1.png", [("sofia", "He's expecting you.")], heads)
print([(g[0], g[4]) for g in got])
got = T.place(D + "ctm_2.5nc_palm540.png", D + "ctm_2.5nc_talk.png", [("sofia", "He's expecting you."), ("client", "Is he awake?")], heads)
print([(g[0], g[4]) for g in got])
