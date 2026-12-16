"""One representative state per view, with a matching compositing manifest."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from s02_locations import VIEWS
from s02_locations.export import layers
from s02_locations.motion import frame_at

TIMES = {
    "cafe": 1, "broadcast": .5, "bagel_sale": 1, "cafe_sale": 1,
    "club_sale": 1, "club_door": 0, "booth": .58, "game": 1,
    "convertible": .12, "cell": 1,
}


def export(folder):
    for name in VIEWS:
        layers(frame_at(name, TIMES.get(name, 0)), folder/name)


if __name__ == "__main__":
    export(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("build/layers"))
