"""Layer IDs, composition order, links and path-only exports."""
import re
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from s02_locations import VIEWS
from s02_locations.vector import svg, SVG
from s02_locations.motion import frame_at


class VectorTests(unittest.TestCase):
    def test_editable_svg(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in VIEWS:
                with self.subTest(view=name):
                    shot = frame_at(name, .83)
                    dst = Path(tmp)/(name+".svg")
                    svg(shot,dst)
                    doc = ET.parse(dst).getroot()
                    self.assertFalse(list(doc.iter(f"{{{SVG}}}image")))
                    ids = [node.get("id") for node in doc.iter() if node.get("id")]
                    self.assertEqual(len(ids),len(set(ids)))
                    for ref in re.findall(r"url\(#([^)]+)\)", dst.read_text("utf-8")):
                        self.assertIn(ref,ids)
                    self.assertEqual([g.get("id") for g in doc.findall(f"{{{SVG}}}g")],
                                     shot.order)
                    self.assertEqual(doc.get("width"),f"{shot.spec.size[0]*2}px")


if __name__ == "__main__":
    unittest.main()
