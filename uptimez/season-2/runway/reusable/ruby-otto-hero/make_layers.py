"""Ruby and Dr. Otto from Tomas's Gemini picture (ruby-tv/01-otto/film/ad/hero.png) as two clean figures on clear ground: the cut and the repairs are ad_shots.py's own.
python3 make_layers.py <season-2> <uptimez repo> <work dir>"""
import sys, os
HERE_OUT = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, HERE_OUT + '../../../ruby-tv/01-otto/film')
from film import *
import ad_shots as A
for n, q in (('ruby_palm.png', A.RH), ('ruby_palm_no_mouth.png', A.RB), ('otto_arms_crossed.png', A.OH)): cv2.imwrite(HERE_OUT + n, q)
