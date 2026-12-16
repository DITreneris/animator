"""Usage from the package root:
python examples/animator_bridge.py /path/to/animator/uptimez/src output/check
Run separately from pinned films. The host supplies its own rigs and hands setup.
"""
import argparse
from pathlib import Path
import sys
import cairo


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("src", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    if not (args.src/"kit.py").is_file():
        parser.error("Pass the existing uptimez/src directory.")
    sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(args.src.resolve())]
    from s02_locations import stage
    from s02_locations.project import Project, on_air
    import kit
    import fs_set
    import dh_cast
    import don_ps
    import canon_enforce
    args.out.mkdir(parents=True, exist_ok=True)
    project = Project()
    canon_enforce.require()

    def father(c, marks):
        # The existing Pick a Side 4.3 scale, before the table occludes him.
        dh_cast.father(project.ctx(c), marks["father"][0], 930, .62/.52*1.15,
                       face="hard", look=(.6,.5))

    def presenter(c, marks):
        x, y = marks["don"]
        don_ps.don(project.ctx(c), x, y+302*1.5, 1.5, pose="stand", look=(-.55,0))

    shots = [
        ("interview", "booth", dict(interview=1, print_mark=1), {"seated": father}),
        ("coaster", "game", dict(stake=1, play=1, purple=1, blue=1), {}),
        ("lunch", "cafe", dict(lunch=1, panel=.5), {}),
        ("leaving", "convertible", dict(coffee=1, distance=.4), {}),
    ]
    for stem, view, controls, actors in shots:
        frame = stage(view, project=project, **controls)
        frame.render(actors=actors).write_to_png(str(args.out/(stem+".png")))

    # No extra TV shape. First Search owns the monitor and its frame.
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    surface.set_device_scale(2, 2)
    c = cairo.Context(surface)
    c.set_source_rgb(*kit.WALL)
    c.paint()
    k = project.ctx(c)
    fs_set.screen(k, "query", 40, 300, 460, 290, cursor=False)
    on_air(k, "4.5", actors={"presenters": presenter}, fry_height=.9)
    surface.write_to_png(str(args.out/"first_search_45.png"))


if __name__ == "__main__":
    main()
