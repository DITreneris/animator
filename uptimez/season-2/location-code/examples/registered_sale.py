"""Check three matching contact points in three different locations."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from s02_locations import stage


def guides(c, marks):
    # Replace this registration overlay with the approved hand rig.
    c.set_source_rgb(.95,.12,.17)
    c.set_line_width(3)
    for name in ("handshake", "signature"):
        x, y = marks[name]
        c.move_to(x-11, y)
        c.line_to(x+11, y)
        c.move_to(x,y-11)
        c.line_to(x,y+11)
        c.stroke()


if __name__ == "__main__":
    out = Path("build/sales")
    out.mkdir(exist_ok=True, parents=True)
    for shop in ("bagel", "cafe", "club"):
        frame = stage(shop+"_sale", contract=1, unroll=.6)
        image = frame.render(actors={"hands": guides})
        image.write_to_png(str(out/(shop+".png")))
