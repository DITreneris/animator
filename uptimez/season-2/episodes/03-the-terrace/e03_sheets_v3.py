"""E03 board v3 and the Gemini orders v2.   python3 e03_sheets_v3.py board|orders"""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cairo
from e03_sheets_v2 import T, wrapped, img
OUT = "/home/claude/ag/out/e03"; FR = OUT + "/frames_v3/"; G = os.path.join(HERE, "set_gemini", "1_pour")
S = [("1a", G + "/A.png", .7, "P", "The cameraman, LIVE. She pours past his glass"), ("1b", G + "/B.png", .5, "P", "Push in: the same pour"), ("1c", G + "/C_fixed.png", .5, "P", "The splash"), ("1d", G + "/D.png", .5, "P", "He sees it"), ("1e", G + "/C_fixed.png", .3, "P", "He smiles again: it is Ruby"),
     ("2a", "2a", 1.0, "1", "Sofia: the contract, closed"), ("2b", "2b", 2.0, "1", "Open in front of him. He looks at Ruby"), ("3a", "3a", 2.0, "1", "Ruby lays the card. RUBY: I have a friend."), ("3b", "3b", 1.0, "1", "He pushes the contract aside"), ("3c", "3c", 1.5, "2", "The card in both hands. Sofia looks at it"),
     ("4", "4", 2.5, "3", "The spoon up, the napkin ALREADY out"), ("5a", "5a", 1.0, "L", "The tap"), ("5b", "5b", 1.0, "P", "The wine. The smile stays, only the eyes widen"), ("5c", "5c", 1.0, "P", "Father sees it LIVE"), ("6a", "6a", 2.0, "3", "LIVE OFF: her face cools, nobody sees"), ("6b", "6b", 1.0, "P", "The napkin, too early. She knows"),
     ("7a", "7a", 1.5, "4", "LIVE ON: the smile. She dabs"), ("7b", "7b", 2.0, "4", "The napkin goes back. RUBY: How thoughtful."), ("7c", "7c", 1.0, "4", "She presses it into the palm"), ("8a", "8a", 1.5, "5", "It wrings out onto the white cuff"), ("8b", "8b", 1.5, "5", "Sofia's smile holds"),
     ("9a", "9a1", .8, "P", "Again, dress soaked"), ("9a", "9a2", 1.2, "P", "Again, all over his hand"), ("9b", "9b", 2.0, "P", "Back to the first picture: the loop")]
COL = dict(P=((.12, .50, .30), "HIS PAINTING"), L=((.10, .40, .60), "LIBRARY"))


def board():
    n, w, g, top, cap = 6, 420, 26, 124, 112; rows = -(-len(S) // n); h = int(w * 16 / 9); W = n * (w + g) + g; H = top + rows * (h + cap) + 10; s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_source_rgb(.96, .95, .92); c.paint(); t = 0.0
    T(c, g, 52, "E03 The Terrace: board v3 (stills)", 34, 1); T(c, g, 90, "30.0 s, a loop. Green = Tomas's painting, or cut from it. Blue = library cuts. Magenta GEMINI 1-5 = our work frame, waits for that order (final picture comes from the paint).", 21)
    for i, (id_, f, d, src, what) in enumerate(S):
        x, y = g + (i % n) * (w + g), top + (i // n) * (h + cap); img(c, f if f[0] == "/" else FR + f + ".png", x, y, w); col, lab = COL.get(src, ((.80, .06, .50), "GEMINI " + src))
        c.select_font_face("Inter", 0, 1); c.set_font_size(18); tw = c.text_extents(lab).width + 18; c.rectangle(x + w - tw, y, tw, 30); c.set_source_rgb(*col); c.fill(); T(c, x + w - tw + 9, y + 21, lab, 18, 1, (1, 1, 1)); T(c, x, y + h + 28, id_, 24, 1, (.72, .06, .16)); T(c, x + 50, y + h + 28, "%.1f s   +%.1f s" % (t, d), 20, 1); wrapped(c, x, y + h + 54, what, 18, w, 22); t += d
    assert abs(t - 30) < 1e-6, t; s.write_to_png(OUT + "/e03_board_v3.png"); print(W, H, t)


KEEP = "Keep everything else unchanged: faces, hair, clothes, table, sky, city lights, camera and framing."
LOOK = "Same flat cartoon, smooth thick dark-brown outlines, flat colours. No badge, no words, no logo, no extra hand."
ORD = [("1_three_at_table", "3a", "A", "Edit the first image. " + KEEP + " Redraw the arms and hands cleanly, in the poses they already have, and make the blonde woman as crisp and smooth as the other two (same face, same suit).\n1. Blonde woman, left: her arm in the dark sleeve with a white cuff lies over the table, palm open and up, offering the contract. Dark-red nails.\n2. Red-haired woman: one hand rests on the table, gold watch on that wrist. Her other hand lays the small white card down with two fingers. Red nails. The teal scarf picture on the card stays visible.\n3. Man: both thick hands rest on the table, white cuffs, his watch on the right wrist of the picture.\nThe contract is clean. The empty glass stands in front of him, the dark wine stain stays on the cloth.\nHands and lines like in the second image."),
       ("2_card_two_hands", "3c", "A", "Edit the first image. " + KEEP + " Change only the man and the blonde woman's eyes.\nMan: his elbows stay on the table; his two thick hands hold the small white card by its left and right edges, thumbs in front, carefully, like a treasure. He looks down at the card and smiles. The teal scarf picture stays visible.\nBlonde woman: no smile, she looks at the card. Make her as crisp and smooth as the others.\nHands and lines like in the second image."),
       ("3_spoon_and_napkin", "4", "S", "Edit the first image. " + KEEP + " Redraw only the blonde woman, clean and smooth, in the pose she already has: elbow on the table, one hand holds a small silver spoon upright; the other arm reaches to the right and holds a white napkin by its corner, already unfolded. Dark sleeves, white cuffs, dark-red nails, a thin gold bracelet only on the spoon hand. A sly look to the right.\nThe three glasses: do not move or add any.\nHands like in the second image."),
       ("4_napkin_goes_back", "7b", "B", "Edit the first image. " + KEEP + " Redraw only two arms and hands, in the places where they are now.\n1. Blonde woman: dark sleeve, white cuff, her hand open, palm up, on the table. Dark-red nails.\n2. Red-haired woman: her bare arm comes down from the short sleeve, gold watch on the wrist, and presses a wet, crumpled white napkin full of purple-red wine stains into that palm. Red nails.\nThe napkin touches both hands. One drop of wine falls. The contract stays clean. Make the blonde woman as crisp as the red-haired one.\nHands like in the second image."),
       ("5_wrung_napkin", "8b", "C", "Edit the first image. " + KEEP + " Redraw only the blonde woman and what she holds, in the pose she already has: elbow on the table, forearm up, her slim hand closed tight round a wet white napkin. Crumpled white corners stick out above the fist, longer folds hang below; purple-red wine stains spread from where it is squeezed. Thin drips fall ONLY from the napkin's corners. Her fingers are clean, no wound. The white cuff has one spreading purple-red stain. Dark-red nails. She smiles politely and looks at it.\nIt must read as wine from a napkin, not as blood.\nHands like in the second image.")]


def orders():
    from PIL import Image
    import e03_board_v3 as V, e03_cast as K
    D = OUT + "/gemini_orders_v2/"; shutil.rmtree(D, ignore_errors=True); V.f3a(False); V.f7b(False); cuts = os.path.join(HERE, "..", "..", "gemini-orders", "s2-hands-cut")
    ims = []
    for n, b in (("W3_spoon", (90, 860, 330, 1230)), ("W7_napkin", (40, 1340, 330, 1780))):
        a = Image.open(os.path.join(cuts, n + ".png")).crop(b); a = a.resize((round(a.width * 620 / a.height), 620), Image.LANCZOS); g = Image.new("RGB", a.size, (212, 212, 216)); g.paste(a, (0, 0), a); ims.append(g)
    sh = Image.new("RGB", (sum(i.width for i in ims) + 60, 660), (212, 212, 216)); x = 20
    for i in ims: sh.paste(i, (x, 20)); x += i.width + 20
    R = dict(A=G + "/A.png", B=OUT + "/gemini_orders/2_give_napkin/ref.png", C=OUT + "/gemini_orders/4_fist_cuff/ref.png")
    for name, f, r, t in ORD:
        os.makedirs(D + name); shutil.copy(FR + f + ".png", D + name + "/work.png"); (sh.save(D + name + "/ref.png") if r == "S" else shutil.copy(R[r], D + name + "/ref.png")); open(D + name + "/prompt.txt", "w").write(t + "\n" + LOOK + "\n")
    V.f3a(); V.f7b(); print(os.listdir(D))


if __name__ == "__main__": globals()[sys.argv[1]]()
