# 1.7 on the new set: Father's line on the point still (both guards beside him)
import sys, json
sys.path.insert(0, ".")
import rv_board4_act1  # noqa
import ctm_scenes as CS, bld_talk as T, speech, ctm_big_hands
ctm_big_hands.SOFIA[0] = True; ctm_big_hands.BAG[0] = True; T.INVITE[0] = False
ctm_big_hands.install(); speech.series_look()
src = dict(CS.shot_src("1.7")); fa = [w for w in src["who"] if w[0] == "father"][0]
src["who"] = [("guard", (3.55, 4.45), (3.35, 5.2, 1.8)), ("father", fa[1], (4.0, 3.4, 1.5)), ("guard_f", (3.5, 6.05), (3.35, 5.2, 1.8))]
T.v5_people(True)
try: heads = T.heads_building(src)
finally: T.v5_people(False)
T.src_id[0] = "1.7"
D = "../coming-to-the-meeting/stills/"
text = json.load(open("ctm_voices/takes4.json")).get("1.7_father_b", {}).get("text", "Check for bombs.")
got = T.place(D + "ctm_1.7pc_plain540.png", D + "ctm_1.7nc_talk.png", [("father", text)], heads)
print(text, [(g[0], g[4]) for g in got])
