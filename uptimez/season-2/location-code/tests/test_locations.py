"""unittest only. No checkout or FFmpeg required for these checks."""
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path
import cairo
from s02_locations import VIEWS, draw, stage
from s02_locations.entry import rope_points
from s02_locations.export import layers
from s02_locations.motion import frame_at, REEL, sequence
from s02_locations.project import on_air


def pixels(surface):
    surface.flush()
    return bytes(surface.get_data())


def alpha(image, x, y):
    i = y*image.get_stride()+x*4
    return image.get_data()[i+(3 if sys.byteorder == "little" else 0)]


class LocationTests(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(len(VIEWS), 13)
        self.assertEqual({s.group for s in VIEWS.values()},
                         {"downtime","bagels","club","entrance","cell","convertible"})

    def test_native_dimensions(self):
        for name in VIEWS:
            with self.subTest(view=name):
                im = stage(name).render()
                expected = (920,580) if name=="broadcast" else (1080,1920)
                self.assertEqual((im.get_width(),im.get_height()), expected)
                self.assertEqual(im.get_device_scale(), (2.,2.))

    def test_opaque_masters(self):
        offset = 3 if sys.byteorder == "little" else 0
        for name in VIEWS:
            with self.subTest(view=name):
                im = frame_at(name,.66).render(.5)
                self.assertEqual(set(pixels(im)[offset::4]), {255})

    def test_sales_have_identical_registration_and_art(self):
        a,b,c = [stage(x+"_sale", contract=1, unroll=.7) for x in ("bagel","cafe","club")]
        self.assertEqual(a.marks, b.marks)
        self.assertEqual(b.marks, c.marks)
        self.assertEqual(a.marks["handshake"], (264,475))
        self.assertEqual(len({pixels(s.render(.5,only=["paper","pen"])) for s in (a,b,c)}),1)
        self.assertEqual(len({pixels(s.render(.5)) for s in (a,b,c)}),3)

    def test_flat_moves_without_furniture_drift(self):
        empty = stage("cafe", panel=0, lunch=1)
        full = stage("cafe", panel=1, lunch=1)
        self.assertEqual(empty.marks["mug"], full.marks["mug"])
        self.assertEqual(pixels(empty.render(1)), pixels(full.render(1,hide=["flat","light"])))
        self.assertGreater(empty.marks["panel_corner"][0], 540)

    def test_rope_length_and_posts(self):
        for i in range(31):
            pts = rope_points(i/30)
            self.assertAlmostEqual(sum(math.dist(p,q) for p,q in zip(pts,pts[1:])),379,3)
            self.assertLess(max(y for x,y in pts), 723)
        locked = stage("club_door")
        released = stage("club_door",door=1,release=1)
        self.assertEqual(pixels(locked.render(1, only="posts")),
                         pixels(released.render(1, only="posts")))
        self.assertLess(released.marks["clasp"][0],120)

    def test_chip_and_mug_land_together(self):
        for i in range(31):
            f = frame_at("game",i/30)
            self.assertEqual(f.marks["mug"],f.marks["purple"])
        self.assertEqual(f.marks["purple"],f.marks["target"])
        self.assertEqual(f.marks["blue"], (187,609))
        self.assertEqual(f.marks["dish"], (264,441))

    def test_cell_gap_and_occlusion(self):
        im = stage("cell").render(1, only="bars")
        for pt in ((225,350), (315,350), (386,642)):
            self.assertEqual(alpha(im,*pt),0)
        self.assertEqual(alpha(im,207,350),255)

    def test_driver_stays_registered(self):
        a,b = (stage("convertible",distance=d,coffee=1) for d in (0,1))
        self.assertEqual(pixels(a.render(1,hide="street")), pixels(b.render(1,hide="street")))
        self.assertNotEqual(pixels(a.render(.5)),pixels(b.render(.5)))
        self.assertLess(a.marks["mug"][0], a.marks["driver"][0])

    def test_existing_tv_bounds(self):
        for shot,top in (("4.5",300),("8.2",260)):
            im = cairo.ImageSurface(cairo.FORMAT_ARGB32,540,960)
            on_air(cairo.Context(im),shot)
            for x,y in [(39,top),(500,top),(200,top-1),(200,top+290)]:
                self.assertEqual(alpha(im,x,y),0)
            for x,y in [(40,top),(499,top+289)]:
                self.assertEqual(alpha(im,x,y),255)

    def test_callbacks_and_drawing_state(self):
        im = cairo.ImageSurface(cairo.FORMAT_ARGB32,540,960)
        c = cairo.Context(im)
        c.translate(5,9)
        c.set_line_width(13)
        c.move_to(21,3)
        seen = []
        def actor(context, marks):
            seen.append(marks["eyes"])
            context.set_line_width(4)
            context.translate(7,3)
        draw(c, "cell", actors={"seated":actor})
        self.assertEqual(seen,[(270,350)])
        self.assertEqual(c.get_line_width(),13)
        self.assertEqual(c.user_to_device(0,0),(5,9))
        self.assertEqual(c.get_current_point(),(21,3))

    def test_export_stack(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = frame_at("game",.6)
            layers(f,tmp,scale=.5)
            data = json.loads((Path(tmp)/"stack.json").read_text())
            self.assertEqual(data["order"],f.order)
            self.assertEqual(list(data["files"]),f.layers)
            comp = cairo.ImageSurface(cairo.FORMAT_ARGB32,270,480)
            c = cairo.Context(comp)
            for file in data["files"].values():
                layer = cairo.ImageSurface.create_from_png(str(Path(tmp)/file))
                c.set_source_surface(layer,0,0)
                c.paint()
            a,b = pixels(comp),pixels(f.render(.5))
            self.assertLess(sum(abs(x-y) for x,y in zip(a,b))/len(a),.12)

    def test_bad_arguments(self):
        for val in (-.1,1.1,float("nan"),float("inf"),"1"):
            with self.assertRaises(ValueError):
                stage("cafe",panel=val)
        with self.assertRaises(ValueError):
            stage("game", bluee=0)
        with self.assertRaises(ValueError):
            stage("club_door").render(only="typo")
        with self.assertRaises(ValueError):
            stage("cell").render(actors={"typo":lambda c,p:None})

    def test_seek_and_replay(self):
        for name in VIEWS:
            wanted=pixels(frame_at(name,.45).render(.5))
            frame_at(name,.98).render(.5)
            self.assertEqual(wanted,pixels(frame_at(name,.45).render(.5)))

    def test_reel_controls(self):
        frames = list(sequence(REEL))
        self.assertEqual(len(frames),480)
        for name, t in frames:
            f = frame_at(name,t)
            self.assertEqual(f.spec.size,(540,960))
            self.assertEqual(len(f.order),len(set(f.order)))


if __name__ == "__main__":
    unittest.main()
