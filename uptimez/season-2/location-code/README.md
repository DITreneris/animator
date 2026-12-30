# UptimeZ Inc. — On the House

**Season 2 location code · v1.0.0**

Open [the set board](previews/Locations.png) or the silent 16-second motion test (`Location_Tests.mp4`, not in git). All six locations are drawn from editable Python paths. The previews can be deleted without affecting rendering.

## Use the artwork now

- `previews/plates/` contains 12 clean portrait shots at 1080 × 1920 and a 920 × 580 programme image. The programme fits the existing office TV.
- `layers/<view>/` contains an editable SVG, full-canvas PNGs and a `stack.json` manifest. The SVG has named Inkscape layers and empty groups where the actors go. Each folder shows one useful state of the shot. The café stack includes the fully extended panel.
- Import the PNGs at the same origin. Stack the numbers in ascending order, with 00 at the back. The manifest's `order` interleaves those layers with the `slots` for characters. Each `marks` entry uses logical coordinates. Multiply by 2 to place a point on the supplied PNGs.
- `s02_locations/` contains the renderer. `examples/` contains a sale alignment check, the stack exporter and a working example for the animator repository.

## Run locally

Use Python 3.10+ and PyCairo. Stills, PNG layers, SVGs, the set board and tests need no other Python package. MP4 export also needs FFmpeg with libx264. Run the following in the unzipped directory.

### Ubuntu or WSL

```bash
sudo apt-get install python3-cairo ffmpeg
/usr/bin/python3 -m s02_locations list
/usr/bin/python3 -m s02_locations render cafe --set panel=.5 --set lunch=1 -o build/cafe.png
/usr/bin/python3 -m unittest -v
```

With a virtual environment, install `requirements.txt` using that environment's Python. Building PyCairo from source on Ubuntu can also require `libcairo2-dev`, `pkg-config` and `python3-dev`. Use the same interpreter for every command below. Running from the project root needs no package install once PyCairo is available.

### Windows with Python

```powershell
py -m pip install -r requirements.txt
py -m s02_locations render club_door --set release=.5 --set door=.25 -o build/door.png
py -m unittest -v
```

If you prefer an installed module, `python -m pip install .` adds the `uptimez-locations` command. The source ZIP contains the preview media and examples.

## Render commands

```bash
python -m s02_locations list
python -m s02_locations inspect game --at 1
python -m s02_locations gallery -o build/clean
python -m s02_locations render cafe --set panel=1 --set lunch=1 --hide light -o build/studio.png
python -m s02_locations render club_door --set release=.3 --only rope -o build/rope.png
python -m s02_locations render cell --hide bars -o build/bench.png
python -m s02_locations layers game --at 1 -o build/game
python -m s02_locations animate convertible --frames 120 -o build/drive.mp4
python -m s02_locations reel -o build/reel.mp4
python examples/registered_sale.py
python examples/export_stacks.py build/layers
```

Use a new output directory for each variant. PNG and SVG exports replace matching filenames. The manifest lists the current stack. `--scale .5` gives a phone-size check, `--scale 1` gives logical resolution, and the default `--scale 2` draws natively at twice that resolution. For MP4 the dimensions must be even. Use scale 1 or 2 for the wide feed.

## Shot controls

Values range from 0 to 1. Switches turn on at 0.5. For a cue from the preview use `--at .4` or any other fraction. A manual `--set` wins over the cue. The example curves and sequence durations are in `motion.py`. Each frame is independent and can be rendered out of order.

| Location | View | Controls and staging |
| --- | --- | --- |
| DOWNTIME | `cafe` | `panel` rolls the sunrise in from the right. `lunch` switches on the mug and fries. `day` changes the street palette. Furniture stays fixed. |
| DOWNTIME | `cafe_sale` | Service counter. The three sales share `contract`, `unroll` and `blind`. Turn on the contract to use its tail. |
| DOWNTIME | `broadcast` | Separate 460 × 290 camera. `fry_height` lifts the fry into shot. Insert the presenter rigs in the provided slot. |
| Bagels | `kiosk` | Exterior with a removable bagel sign. The letters use paths. |
| Bagels | `bagel_sale` | E02 contract. Contacts are at (264, 475) for the handshake and (280, 530) for signing. |
| Club entrance | `club_door` | `release` carries the clasp to the left post. `door` swings both leaves inward. Place the manager in `doorway` behind the rope or in `pavement` in front. |
| Club | `club_room` | Entry right, booth left, foreground felt. Put someone crossing behind the table in `aisle`. |
| Club | `club_sale` | E13 repeats the counter marks with a green surface and a new buyer. |
| Club | `booth` | `print_mark` adds the guest-side stain. `interview` adds the glass and CV. Run `lift` first and `drop` second. |
| Club | `game` | `stake` shows the dish and key. `key_lift` raises the key. `play` adds both chips and the mug. Animate `blue` and then `purple`. The latter carries the mug to (260, 609). |
| Cell | `cell` | `slide=0` is shut. Put eyes at (270, 350) and match the lever reach to (386, 642). The grate paints after the seated actor. |
| Convertible | `curb` | `leave` drives the red two-seater off screen right. Tyres rotate with displacement. |
| Convertible | `convertible` | `distance` controls the receding street. `steer=.5` centres the wheel. `coffee` adds the mug. `day` selects daylight. Body and hands have separate slots. |

## Draw in an episode

```python
from s02_locations import stage

shot = stage("club_door", door=.55, release=.8)
print(shot.marks["clasp"])
shot.render().write_to_png("door.png")
shot.render(only=["posts", "rope"]).write_to_png("foreground.png")
```

For direct composition, `shot.draw(k, actors={"doorway": draw_manager})` accepts a raw `cairo.Context` or a UptimeZ `kit.Ctx`. The callback receives the raw context and a copy of the current marks. Its coordinates use the shot's logical canvas. The stage saves and restores the transform, clip, path and drawing style around callbacks. Add only the actor parts meant for that slot.

## UptimeZ integration

The package is additive. Put its parent on `PYTHONPATH` or copy only the `s02_locations` package directory into `uptimez/src/`. The standalone path never imports the existing films. To exercise the adapter in the project's Python environment, run the following command.

```bash
python examples/animator_bridge.py /path/to/animator/uptimez/src build/bridge
```

The example imports the local checkout's modules for Father, Don, the mug, the booth and the TV. It uses the project dependencies including Pillow, NumPy and SciPy. It initializes the existing hand setup in its own process. For an already initialized episode use `Project(initialize=False)` from `s02_locations.project` and pass that object to `stage(..., project=project)`. The adapter calls `client_ps.booth_room`, `client_ps.handprint`, `client_ps.table` and `da_cups.mug` directly. Native prop rendering can differ slightly from the portable previews.

The large display stays in *First Search*. Call `on_air(k, "4.5", actors=...)` or `on_air(k, "8.2", actors=...)` after the existing screen and before its foreground props. The feed clips to the original 460 × 290 image at (40, 300) or (40, 260). The adapter leaves the bezel untouched. The test suite checks those bounds.

## Scope and verification

The source reference is [DITreneris/animator at 9e24e55](https://github.com/DITreneris/animator/tree/9e24e5521a5689407d6d2245f4bab84bec546de1/uptimez/season-2). The designs follow the revised Season 2 location audit. The original film modules and cast assets stay in that checkout.

This is a set library. Its silent reel isolates the moving scenery and props. There are no actors in the standalone renders. The positions for people are starting marks for blocking. The chip game, car and mobile studio are proposed staging. Final acting, grip checks, episode lighting and sound belong to the episode builds.

Validation covered all 13 views, named vector layers, PNG compositing, fixed sale contacts, rope length, seat sightlines, the existing TV inserts, the 480-frame cue list and deterministic replay. Tested with Python 3.13 and PyCairo 1.27 on Linux.
