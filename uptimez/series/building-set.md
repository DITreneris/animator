# The UptimeZ building: facade, lobby and lift (v0, plan; nothing drawn yet)

A set for the whole series, not one film (Tomas, 15 Dec: "pasidarom visus, skiriam laiko … naudosim ne vienoje
serijoje"). First used by the prequel *Coming to the Meeting* (`../coming-to-the-meeting/`), then by any episode that
needs the way in or out of the office. The office itself stays the canon room, *The Blueprint* (`src/bp_set.py`,
9:16 through `pt_room`, E16 on `src/rv_set_bp.py`); the front desk v4 (`front-desk-set.md`) stays the room of
episodes 10–15 and is **not** this building's lobby (its glass door is the office's own).

## 1. Places and their shots

| # | Place | Shots to build (9:16) | Its one job |
|---|---|---|---|
| P1 | **The facade** | **bird's eye** (the block from above, the street, the corner), **big shot** (the whole building, establishing), **street shot** (eye level from across the street), **medium** (the entrance and the ground floor), **details** (the door handle, the name plate, the lit window, the intercom) | says *where* and *when* in the first frame (night; the one lit floor is UptimeZ) |
| P2 | **The lobby** | wide (doors from the street to the lift), the lift doors front-on, a reverse from the lift | the way from the street to the lift; who waits for whom |
| P3 | **The lift doors** (one prop) | outside (lobby side) and inside (car side); states: shut, opening, open, closing, the floor display | the "no room for you" gag; the ding |
| P4 | **The lift car** | front-on (doors behind the camera, people facing it), side, the button panel insert, the floor display | two or more people in one box |
| P5 | **The office landing** (top floor) | the lift doors opening onto it; the office's glass door | joins the lift to the canon room (see S1) |

Every place in two looks: **day** (the drawing) and **night** (E16's NIGHT v6 grade over it, `rv_night_bp` /
`rv_night.grade`; locked 15 Dec, not reopened for this series' night scenes).

## 2. Lessons that apply (docs/lessons.md, line numbers)

| Line | Rule | What it means here |
|---|---|---|
| 575 (40) | The setting says the occasion in the first frame | the big shot at night: one lit floor, the rest dark; a clock or not, decided per film |
| 244 | Similar colour and pattern read as the same object | the neighbours get their own colour and texture; no second building with UptimeZ's window grid |
| 162 | Effect words stay off the brand's building | the name plate is the only word on the facade |
| 519 (18), 277 | Compose every shot for 9:16; never crop one wide set; check the 9:16 frame before the board | each shot in §1 is its own composition, drawn as a 9:16 frame, not a crop of one big drawing |
| 628 (61) | Split the set map from the camera map | three sheets per place: the clean set, the top-down camera plan, one blocking sheet |
| 629 (62), 630 (63) | The blocking test; zones the camera visits | the lobby's zones: street door, waiting spot, lift; the camera visits each |
| 631 (64) | Reuse the set | one module draws every place; marks and cameras in one table, like `fs_set4.HOME` and `rv_set_bp.CAMS_V3` |
| 721 (108) | Check the script against the set | the prequel's beats against these places before any pose |
| 744 (125) | Protect story props from the dead zones | the lift doors' gap, the floor display, the machine (in the office) |
| 430 | Check the key action against the frame edge after every camera change | the lift's door edges in every framing |

No real brands or logos (series rule): the name plate reads UPTIMEZ (the company's own name).

## 3. The build order (each step a PNG to Tomas before the next)

1. **P1 bird's eye + big shot**, day and night, clean (no people): it fixes the building's height, its floors, its colours and which floor is UptimeZ. Looked at full size and at 270 px.
2. P1 street, medium, details.
3. P3 lift doors (both sides, all states) and P4 the car.
4. P2 lobby and P5 the landing.
5. The marks and cameras table, the top-down sheets, the set gate's marks.
6. Then the prequel's board on these places.

Code: one module, `src/bld_set.py` (new), drawn with the series kit (`kit.cut`, the paper cut-out style), the canon
room's palette where the building is the same building (the office's glass and wall colours).

## 4. Decided and open (Tomas, 15 Dec)

**Decided:** S1 A (UptimeZ on the top floor; the office's glass door opens onto the lift landing; what reads as the street at night in E16 is the city through the landing's tall window: E16 unchanged), S2 A (a modest 5–6 storey office block on a street corner), S3 A (the name on a plate by the street door only). **S4** (the neighbours): from Tomas's Gemini pictures, prompts in [`building-gemini-prompts.md`](building-gemini-prompts.md).

**The base frame (Tomas, 15 Dec):** v1's composition and look (`building-gemini-birdseye-night-v1.png`: flat, the lit top floor one band, 6 storeys, the building big in frame) with v2's details (`building-gemini-birdseye-night-v2.jpg`: glass double doors and a lit plate, the car with its lights on at the door, the café across the corner, the crossings), **plus a roof terrace** (Tomas: "kad ateityje ten galėtų žmonės bendrauti"): a deck, a railing, tables and chairs, planters, string lights, the lift's machine box with the stair door. Drawn by `src/bld_set.py` (day and night); Tomas generates the other shots in Gemini from it.

**The café across the corner is DOWNTIME** (Tomas, 15 Dec: "adopt cafeteria near"; `building-gemini-cafe-downtime-v1.png`): a one-storey teal shop, a fascia with a cream cup and DOWNTIME (the series' pun on UptimeZ; not a real brand), a big lit window with two pendant lamps and a table, the door with a lit glass panel at its right end. A place for later episodes (Pam's coffee, a meeting off the books).

### The questions as asked

| # | Question | Why it matters |
|---|---|---|
| S1 | **Which floor is UptimeZ on, and what is behind the office's glass door?** A lift means an upper floor; E16's glass door shows "the street at night" (the night cue). Proposal: an upper floor; the glass door opens onto the lift landing (P5), and what reads as the street at night is the city through the landing's tall window | it decides the facade (which window is lit) and P5; E16's stills need no redraw if the glass stays dark with city lights |
| S2 | The building's character: a modest 5–6 storey office block on a street corner (proposal), a glass tower, or an old brick building | the series' tone: a small company pretending to be big |
| S3 | The name on the building: a plate by the street door only (proposal), or a sign on the roof | lesson 162; Don's vanity could want a roof sign the size of a billboard |
| S4 | The neighbours: what stands left and right | lesson 244: their own colours; a coffee shop opposite could serve later episodes |

**The inside places and the rules for every shot (Tomas, 15 Dec: "tvarkom"; his Gemini pictures in `building-gemini-*-v1.png`):**
6 storeys everywhere (the lift reads 1–6; UptimeZ on 6). At night only the top floor, the lobby and the plate are lit; the ground-floor windows are dark. The plate lights up by itself (no lamp over it). The lobby: grey-blue walls, wood slats on its east wall, an orange-brown bench, a plant, a framed picture, two round ceiling lamps, a doormat; no reception desk, no sofa. Through the street doors: what really stands across the street (the dark block, the kerb, the car, the lamp), not the brick shop. No landmark (no TV tower, no spire) in any window: a plain city. The landing: the lift on its west wall, the office's glass double doors on its east wall, the tall window at its north end, a bench by the office doors, plants. The car: the button panel beside the doors (inside, on the doors' right), the mirror on the side wall to the doors' left. Drawn by `src/bld_rooms.py`.

**Later:** a bagel kiosk beside DOWNTIME (Tomas: "beigelių kioską nusimatom ateičiai"; `building-gemini-bagels-v1.png`), not drawn yet.

**Set gags (Tomas's /grill-me on an outside list of ten, 15 Dec; all six picks A):**

| # | Decision | Pick |
|---|---|---|
| G1 | How a gag gets into the building | an **opt-in layer with a job**: the backgrounds stay clean; an episode switches a layer on only where the story uses it, and it reads at 270 px (lesson 59: no plants, clocks or posters without a job; storyline v3.4: corporate words do not read on mute) |
| G2 | The directory in the lobby | **floors 1–5 ordinary tenants, 6 UPTIMEZ GLOBAL HEADQUARTERS** in gold, twice the size: a small company pretending to be big (S1/S2), read by its shape, not its words |
| G3 | A "smart" lift or door | **no**: the display shows floor numbers only; the lift's comedy is physical (late, doors closing on someone, the ding at the wrong moment). The robot stays the only talking AI |
| G4 | A plant with a name (BEN) | **no**: the plant gag stays the canon's office ficus (the leaf that gave up), which can grow physically (more leaves giving up) |
| G5 | Don's portrait | **one big portrait in a gold frame by the office doors** on the landing; after E17 a black ribbon across its corner; in season 2 the ribbon comes off |
| G6 | The rest | **the idea bank** below, drawn only when an episode gives one a job |

**The idea bank (not drawn):** motivational posters that say the opposite of what happens under them; an awards cabinet of awards UptimeZ gave itself; a CLIENT EXPERIENCE CENTRE plaque over the hard bench; a camera watching another camera while the door goes unwatched; DOWNTIME's one barista who remembers everyone's order (season 2: the café as UptimeZ's opposite, never explained).
