import math
from pathlib import Path
import tempfile
import unittest
import sys
import cairo
import numpy as np
import soundfile as sf
import rig as R


def pose(expr="beaten", seated=False, **kw):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 960)
    c = cairo.Context(s)
    c.scale(.5, .5)
    R.hoody(c, 410, 1250 if seated else 1550, expr, seated=seated, **kw)
    return bytes(s.get_data())


class Acting(unittest.TestCase):
    def test_six_faces_and_two_bodies(self):
        for seated in (True, False):
            poses={pose(e,seated) for e in R.EXPRESSIONS}
            self.assertEqual(len(poses),6)
            for e in R.EXPRESSIONS:
                self.assertNotEqual(pose(e,seated),pose(e,seated,op=.85),e)

    def test_blink_and_gaze_without_moving_body(self):
        for seated in (True, False):
            rest=pose(seated=seated,gaze=-16)
            for alternate in (pose(seated=seated,gaze=12),pose(seated=seated,gaze=-16,blink=True)):
                diff=np.frombuffer(rest,dtype=np.uint8)!=np.frombuffer(alternate,dtype=np.uint8)
                self.assertGreater(np.count_nonzero(diff),50)
                self.assertFalse(diff.reshape(960,540,4)[520:].any())

    def test_original_functions_intact(self):
        ref=(R.K.hoodyz_head,R.P.hoody_standing,R.P.hoody_seated)
        pose(op=.9,blink=True)
        self.assertEqual(ref,(R.K.hoodyz_head,R.P.hoody_standing,R.P.hoody_seated))
        self.assertNotIn("fight",sys.modules)
        with self.assertRaises(ValueError):
            pose("misspelled")

    def test_take_to_controls(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/"test.wav"
            sf.write(path,np.repeat([0.,.04,.2,0.],1600),48000)
            values=R.levels(path)
        self.assertEqual(len(values),4)
        self.assertEqual(values[0]+values[-1],0)
        self.assertTrue(0<values[1]<values[2]<=1)


class Contact(unittest.TestCase):
    def test_hoody_fixed_lengths(self):
        c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32,R.W,R.H))
        sh=(220,970)
        e,h=R.arm(c,sh,(395,1110),hand="grip")
        self.assertAlmostEqual(math.dist(sh,e),118*R.HS)
        self.assertAlmostEqual(math.dist(e,h),112*R.HS)
        self.assertAlmostEqual(math.dist(h,(395,1110)),0)
        for t in ((230,975),(900,970)):
            with self.assertRaises(ValueError):
                R.arm(c,sh,t)

    def test_robot_both_sides(self):
        for q in (-1,1):
            for p in R.A.POSES:
                t=R.A.hand_at(520,1510,R.AS,q,p)
                angles,h=R.robot_reach(520,1510,q,t)
                self.assertLess(math.dist(h,t),.001)
                self.assertLess(math.dist(R.A.hand_at(520,1510,R.AS,q,angles),t),.001)
        for target in ((40,200),(520+72*R.AS,1510-168*R.AS)):
            with self.assertRaises(ValueError):
                R.robot_reach(520,1510,1,target)

    def test_reference_snap_rejected(self):
        # Actual scene-plane wrists at the v4 F458 -> F459 transfer.
        with self.assertRaisesRegex(ValueError,"101.53"):
            R.transfer(((407.388,1221.263),(-70,10)),((540.,1120.),(70,10)))

    def test_common_anchor(self):
        c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32,R.W,R.H))
        # Fixed-length, two-sided contact through five moving samples.
        for i in range(-2,3):
            target=R.A.hand_at(755,1530,R.AS,-1,(60+i,35))
            _,right=R.robot_reach(755,1530,-1,target)
            _,left=R.arm(c,(180,1190),(target[0]-126,target[1]),hand="grip")
            anchor=R.transfer((left,(-63,10)),(right,(63,10)))
            self.assertLess(math.dist(anchor,(target[0]-63,target[1]-10)),.001)
        self.assertAlmostEqual(math.dist(R.center((100,140),(20,0),math.pi/2,2),(100,100)),0)

    def test_unique_prop(self):
        f=R.Props()
        f.place("hero",(100,600))
        with self.assertRaises(ValueError):
            f.place("hero",(100,990))

if __name__=="__main__":
    unittest.main()
