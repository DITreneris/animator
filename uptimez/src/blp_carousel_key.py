"""Runway key for the carousel (Tomas 22 Dec: "Pam suka Dad"): Father in the throne, Pam's hand on its arm, green ground, 16:9. The tag is blank: its words are ours, laid on after.
python3 blp_carousel_key.py <canon> <out.png>"""
import sys
CAN, OUT = sys.argv[1:3]; sys.argv = ["x", CAN, "x", "none"]
import blp_carousel as C, blp_board as B, cairo, cv2, kit, numpy as np
Z = 3.35; s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080); c = cairo.Context(s); c.set_source_rgb(0, 1, 0); c.paint(); c.scale(Z, Z); k = kit.Ctx(c, 0)
B.SHADOW[0] = False; X, F, S = 1920 / Z / 2 - 42, 1015 / Z, .60
C.seat(k, "dad", X, F, S, 0.0); c.set_source_rgb(1.0, .965, .902); c.rectangle(X - 57.5, F - 222, 52, 22.3); c.fill()
C.pam_push(k, X + 141, F + 4, 1.0)
s.flush(); cv2.imwrite(OUT, np.ndarray((1080, 1920, 4), np.uint8, s.get_data())[..., :3])
