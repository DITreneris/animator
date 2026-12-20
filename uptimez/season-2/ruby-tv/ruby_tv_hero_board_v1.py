"""GOOD MORNING, RUBY! — HERO SAVES TWO (the prequel TV story, 19 Dec grill). Board v1: one still per beat, before any
render. Ruby's shots are our rig + the library (WIDE, as cut v2); the Pam shots are placeholders for Tomas's AI clips,
the interview with Ruby's hand and mic laid in from the library (R02).
Run: python3 ruby_tv_hero_board_v1.py <dir with v1..v4.mp4> <out dir>"""
import sys, os, cv2, numpy as np, cairo
import ruby_tv_hero_lib as L
from ruby_tv_hero_lib import *
L.SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

BEATS = []
blast = src_frame("v4", 0.9)
CR_MISS = "DON, CEO  ·  LAST SEEN NEAR THE COFFEE MACHINE  ·  DON, CEO  ·  LAST SEEN NEAR"
BEATS.append(("1 0:00-0:02 Ruby: smile, the blast on the screen", over(ruby_wide("R06", screen_layer("blast", blast)), graphics(""))))
BEATS.append(("2a 0:02-0:04 v1 the coffee machine blows", over(src_full("v1", 2.3), graphics("UPTIMEZ HQ · 6TH FLOOR"))))
BEATS.append(("2b 0:04-0:07 v4 the wide, as footage", over(src_full("v4", 1.6), graphics("THE MOMENT OF THE BLAST"))))
BEATS.append(("3 0:07-0:09 v2 Pam, extinguisher", over(src_full("v2", 1.2), graphics("STAFF RESPONDS"))))
BEATS.append(("4 0:09-0:12 NEW (AI): Pam leads them out", over(placeholder("TO GENERATE: PAM LEADS", [
    "Pam first, extinguisher blasting a path", "through the smoke; Father and the Client", "follow her, coughing, toward camera.",
    "Faces x < 470 (540 scale), y < 720."], src_full("v3", 1.0)), graphics("HERO SAVES TWO"))))
BEATS.append(("5 0:12-0:14 v3 Father and the Client walk out", over(src_full("v3", 2.2), graphics("THE INVESTOR AND THE CLIENT: SAFE"))))
BEATS.append(("6 0:14-0:18 NEW (AI) Pam + Ruby's mic", over(interview(src_full("v2", 1.2)),
                                                          graphics("\u201cSOME BLOW UP. OTHERS PUT OUT FIRES.\u201d", quote=True))))
miss = screen_layer("missing")
BEATS.append(("7a 0:18-0:19 Ruby: FAKE EMPATHY, Don MISSING", over(ruby_wide("R01", miss, face="empathy"),
                                                                 graphics("", band="SADLY...", crawl=CR_MISS))))
BEATS.append(("7b 0:19-0:21 ...and the smile is back", over(ruby_wide("R01", miss), graphics("", band="AND NOW: WEATHER!", crawl=CR_MISS))))
BEATS.append(("8a 0:21-0:23 \"See you on Good Morning, Ruby!\"", over(ruby_wide("R09"), graphics("SEE YOU ON GOOD MORNING, RUBY!", band="GOOD MORNING, RUBY!"))))
BEATS.append(("8b 0:23-0:24 LIVE off: OFF AIR, lipstick", over(ruby_wide("R16", live=False), graphics("", band="GOOD MORNING, RUBY!", live=False))))

for i, (lab, img) in enumerate(BEATS):
    cv2.imwrite(f"{OUT}/hero_{i:02d}.png", img)
cols, tw, th = 4, 324, 576
rows = (len(BEATS) + cols - 1) // cols
board = np.full((90 + rows * (th + 64), cols * (tw + 16) + 16, 3), 245, np.uint8)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, board.shape[1], board.shape[0]); c = cairo.Context(s)
font(c, 40, "Lilita One", 0); c.set_source_rgb(*INK); c.move_to(16, 56)
c.show_text("GOOD MORNING, RUBY! — HERO SAVES TWO · board v1 · ~24 s")
for i, (lab, img) in enumerate(BEATS):
    r, q = divmod(i, cols); x, y = 16 + q * (tw + 16), 90 + r * (th + 64)
    board[y:y + th, x:x + tw] = cv2.resize(img, (tw, th), interpolation=cv2.INTER_AREA)
    font(c, 15, "Inter", 1); c.move_to(x, y + th + 24)
    words, ln, yy = lab.split(" "), "", y + th + 24
    for wd in words:
        if c.text_extents(ln + wd).width > tw and ln:
            c.move_to(x, yy); c.show_text(ln); ln, yy = "", yy + 20
        ln += wd + " "
    c.move_to(x, yy); c.show_text(ln)
board = over(board, bgra(s, board.shape[1], board.shape[0]))
cv2.imwrite(f"{OUT}/ruby_tv_hero_board_v1.png", board)
print("ok", len(BEATS))
