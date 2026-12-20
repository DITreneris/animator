"""r2/r3: the warped clock. Frame 0 follows the last frame without a jump."""
import unittest
import numpy as np
from edit import COUNT,cue
from loopback import clocks,zoom,REACT_AT,REACT,HOLD,LENGTH,TOTAL,PRE
from episode import stage,picture,picture_e

def pixels(sf):
    return np.frombuffer(bytes(sf.get_data()),np.uint8).reshape(1920,1080,4).astype(int)

class Loop(unittest.TestCase):
    def test_clocks(self):
        self.assertEqual(TOTAL,cue(COUNT))
        self.assertEqual(clocks(REACT_AT-1)[:3],(REACT_AT-1,REACT_AT-1,None))
        self.assertEqual(clocks(REACT_AT)[2],'react')
        self.assertEqual(clocks(HOLD+REACT)[2],'reset')
        self.assertEqual(clocks(HOLD+REACT+LENGTH)[:3],(HOLD,PRE,None))
        b,u,_,_=clocks(TOTAL)
        self.assertEqual((b-630,u),(0,0))       # one step past the end is cue 0 on every floor
        self.assertEqual(zoom(0),1);self.assertEqual(zoom(TOTAL-1),1)
        self.assertEqual(zoom(HOLD+REACT),1)    # the reset is played in the wide shot

    def test_seam_is_frame_zero(self):
        bg=stage()
        d=np.abs(pixels(picture(TOTAL,bg))-pixels(picture(0,bg))).max()
        self.assertLessEqual(d,4)
        self.assertGreater(np.abs(pixels(picture(TOTAL-1,bg))-pixels(picture(0,bg))).max(),4)  # the check bites

    def test_before_the_take_is_untouched(self):
        bg=stage()
        for w in (0,262,540):
            self.assertEqual(np.abs(pixels(picture(w,bg))-pixels(picture_e(w,bg))).max(),0)
