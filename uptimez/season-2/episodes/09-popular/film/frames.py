"""Takes Tomas's clips apart into the folders the film reads (not in git): python3 frames.py"""
import cv2, os, where as WH
CLIPS = dict(dc="clips/don_selfie_turn.mp4", jc="clips/guards_leap.mp4", sg="clips/guards_sooty_turn.mp4", burn="clips/cardboard_burns.mp4", g1="clips/guard_points.mp4")
for d, f in list(CLIPS.items()) + [("ht", None)]:
    c = cv2.VideoCapture(WH.E + f if f else WH.UZ + "the-blueprint/rough_work/pic_hands/big_men_gemini/heads_turn_v1/guards_turn.webm"); os.makedirs(WH.E + d, exist_ok=True); i = 0
    while True:
        ok, q = c.read()
        if not ok: break
        i += 1; cv2.imwrite(WH.E + d + ("/h%03d.png" if d == "ht" else "/%03d.png") % i, q)
    print(d, i); assert i == (32 if d == "ht" else 240), (d, i)
