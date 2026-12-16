# Season 2 locations (proposals, 16 Dec 2026)

Three folders beside the concept. They are proposals for review. They do not clear a **missing** row in [`season-2-assets-v1.md`](season-2-assets-v1.md), and nothing here is an approved set page. Concept v2 stays the story lock.

## Which folder to open

| Folder | Story it follows | What it is |
|---|---|---|
| [`location-pack/`](location-pack/) | Concept v2. Episode titles match the v2 board (The First Contract through Approved). Pinned to animator `9e24e55`. | Start here. Staging briefs, floor plans, concept stills, the coaster timing, camera checks. |
| [`location-code/`](location-code/) | The same revised location audit, same pin `9e24e55`. | Cairo set library, v1.0.0. Thirteen views: café, the repeated sale, club door, club room, booth, the coaster table, cell, curb, convertible. Run commands from this folder. |
| [`location-kit/`](location-kit/) | The earlier raffle outline, pinned to animator `12737b1`. Its episode CSV (Family Entrance, Priority Service, the valet draw) is not the v2 board. | Geometry only: club plan, ticket fit, the shared plate. Garage, stage and prize-reveal concepts stay here as the pass that v2 left out. |

`location-pack/reference/earlier_club_door.png` is the same file as `location-kit/concepts/01_club_door.png`. Both copies stay so each pack's own paths still open.

The code package does not import the existing films. `location-code/examples/animator_bridge.py` is the optional check against `uptimez/src`. Do not copy `s02_locations` into `uptimez/src` until a set page is approved.

## Not in git

From 24 Nov the repo ignores new `*.mp4` files. These two review films stayed out:

- `location-code/previews/Location_Tests.mp4` — silent scenery reel. Rebuild from `location-code` with `python -m s02_locations reel -o build/reel.mp4`.
- `location-pack/UptimeZ_S02_The_Coaster.mp4` — the five-second chip gag with actors. The stills in `location-pack/stills/` and the frame table in `location-pack/README.md` are the committed record. `location-pack/tests/club_study.py` can film it again against a local `uptimez/src`.

Plates, layer PNGs and concept renders are committed. They are the pictures a compositor stacks, and the Python can redraw the plates.
