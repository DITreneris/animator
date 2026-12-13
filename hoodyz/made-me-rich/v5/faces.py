"""My AI Made Me Rich v5: Hoody's faces for this film, reused from the series (13 Dec, after the G4 audits).

The kit's faces are built from parts: (eyes, (left brow, right brow), mouth). Films register new combinations at run time and the
kit stays as it is. Comfort Zone (loaded through cast.py) already adds realise, disbelief, resent, doubt, forced, the 'grit' mouth
and the 'set' brow; the lines below register the others this film uses, copied from the films that made them.
Arc (G4 audit 2): greed > confidence > disappointment > hope > shock > outrage > resignation.

Run:  python3 faces.py   -> faces/mmr5_faces.png
"""
import os, sys, cairo
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import cast as C                                        # loads comfort-zone/stage_v9 (its faces and parts)
from cast import CV
import scene as SC
from frame0 import INK, hx, rr, fs
K = CV.K
sys.path.insert(0, os.path.join(HERE, '..', '..'))
import faces_lib                                         # the series faces library (13 Dec): opt-in, kit.py untouched

# shot -> (face, from, why)
ARC = [
    ('1', 'shock', 'kit (pick 1A)', 'frame 0: the tug'),
    ('1', 'strain', 'Remove the Bottleneck', 'alt. frame 0: he pulls back'),
    ('1b', 'hopeful', 'kit', '"Trust me."'),
    ('2-3', 'greedy', 'faces_lib', 'the $1,000,000: dollar eyes'),
    ('3', 'realise', 'Comfort Zone (cold 2/2)', 'left hanging'),
    ('4', 'doubt', 'Comfort Zone', 'his empty palm'),
    ('5', 'sheepish', 'kit', 'begging, grateful'),
    ('6', 'disbelief', 'Comfort Zone (cold 2/2)', 'the robot, rich, in the car'),
    ('8', 'hopeful', 'kit', 'cup held up'),
    ('8', 'aghast', 'Make It Original', 'the coin taken'),
    ('11', 'resent', 'Comfort Zone (cold 2/2)', 'it goes off with the women'),
    ('13', 'happy', 'kit', 'the $100 lands'),
    ('14', 'deflated', 'faces_lib', 'the pinch: deflated (G4.1, was bitter)'),
]

def sheet():
    cw, ch, pad, cols = 300, 380, 20, 5; rows = (len(ARC) + cols - 1) // cols
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, cols * (cw + pad) + pad, rows * (ch + pad) + 90); c = cairo.Context(S)
    c.set_source_rgb(*hx('ece6dc')); c.paint()
    SC.text(c, "HOODY'S FACES FOR THIS FILM: reused from the series (kit untouched)", S.get_width() / 2, 40, 30, INK)
    for i, (shot, face, src, why) in enumerate(ARC):
        X = pad + (i % cols) * (cw + pad); Y = 80 + (i // cols) * (ch + pad)
        rr(c, X, Y, cw, ch, 16); fs(c, hx('fffaf2'), 3)
        K.hoodyz_head(c, X + cw / 2, Y + 160, .82, era='young', expr=face, blink=False, gaze=0)
        c.save(); c.translate(X + cw - 60, Y + 64); K.hoodyz_head(c, 0, 0, .82 * 270 / 1080 * 1.6, era='young', expr=face, blink=False); c.restore()
        SC.text(c, '%s  %s' % (shot, face.upper()), X + cw / 2, Y + 288, 26, INK)
        SC.text(c, why, X + cw / 2, Y + 322, 17, hx('374151')); SC.text(c, src, X + cw / 2, Y + 350, 15, hx('6b7280'))
    os.makedirs('faces', exist_ok=True); S.write_to_png('faces/mmr5_faces.png')

if __name__ == '__main__':
    sheet(); print('ok')
