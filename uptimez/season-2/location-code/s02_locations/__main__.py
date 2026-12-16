"""Run from the unzipped directory with python -m s02_locations."""
import argparse
import json
from pathlib import Path
from .core import VIEWS, FPS, stage
from .export import gallery, layers, film, board
from .motion import frame_at


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="action", required=True)
    subs.add_parser("list", help="show shot IDs and controls")
    for action, help_text in [
        ("render", "draw a single PNG"),
        ("layers", "export layered SVG, PNG layers and stack.json"),
        ("inspect", "print marks, controls, slots and draw order as JSON"),
        ("animate", "write a single motion study to MP4"),
        ("gallery", "render all default plates plus a board and a manifest"),
        ("board", "render the 16-panel review board"),
        ("reel", "write the full portrait movement test to MP4")
    ]:
        p = subs.add_parser(action, help=help_text)
        if action in ("render", "layers", "animate", "inspect"):
            p.add_argument("view", choices=sorted(VIEWS))
            p.add_argument("--set", dest="params", metavar="NAME=VALUE", action="append",
                           default=[], help="repeat for multiple controls, values in [0,1]")
        if action in ("render", "layers", "inspect"):
            p.add_argument("--at", type=float, help="sample the example motion at 0..1")
        if action == "render":
            p.add_argument("--only", action="append", help="include one layer, repeatable")
            p.add_argument("--hide", action="append", default=[], help="omit one layer, repeatable")
        if action == "animate":
            p.add_argument("--frames", type=int, default=FPS*3)
        if action != "inspect":
            p.add_argument("-o", "--out", type=Path, required=True)
            p.add_argument("--project", action="store_true", help="use animator modules on PYTHONPATH")
        if action not in ("inspect", "board"):
            p.add_argument("--scale", type=float, choices=(.5, 1, 2, 3, 4), default=2)
    a = parser.parse_args()
    if a.action == "list":
        for key, spec in VIEWS.items():
            settings = " ".join(f"{n}={v}" for n, v in spec.defaults.items())
            print(f"{key:14} {spec.size[0]}x{spec.size[1]}  {settings}")
        return
    try:
        project = None
        if getattr(a, "project", False):
            from .project import Project
            project = Project()
        params = {}
        for pair in getattr(a, "params", []):
            k, val = pair.split("=", 1)
            params[k] = float(val)
        if hasattr(a,"out"):
            a.out.parent.mkdir(parents=True, exist_ok=True)
        if a.action == "reel":
            film(a.out, scale=a.scale, project=project)
        elif a.action == "animate":
            if a.frames < 2:
                raise ValueError("--frames must be at least 2")
            stage(a.view, **params)
            film(a.out, [(a.view,a.frames)], a.scale, project, params)
        elif a.action == "gallery":
            gallery(a.out, a.scale, project)
        elif a.action == "board":
            board(a.out, project)
        else:
            if a.at is not None and not 0 <= a.at <= 1:
                raise ValueError("--at must be in [0,1]")
            frame = (stage(a.view, project=project, **params) if a.at is None
                     else frame_at(a.view, a.at, project, params))
            if a.action == "inspect":
                print(json.dumps(frame.info(), ensure_ascii=False, indent=2))
                return
            if a.action == "layers":
                layers(frame, a.out, a.scale)
            else:
                surface = frame.render(a.scale, only=a.only, hide=a.hide)
                surface.write_to_png(str(a.out))
        print(a.out)
    except (ValueError, RuntimeError, ImportError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
