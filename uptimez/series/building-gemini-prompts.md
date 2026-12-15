# The UptimeZ building: Gemini prompts (15 Dec)

Tomas generates the reference pictures in Gemini; the set is then drawn from them in the series' kit (`src/bld_set.py`).
Attach the style reference `building-style-ref-e16-2.1.png` (an E16 still: the series' flat cut-out look, NIGHT v6)
to every prompt. Decided (S1–S3): UptimeZ on the top floor; a modest 5–6 storey office block on a street corner; the
name only on a plate by the street door. S4 (the neighbours) is decided from these pictures.

## 1. Bird's eye, night (do this first: it fixes the block)

```
Use the attached picture only as the STYLE: the same flat paper cut-out cartoon look, thick dark-brown outlines,
simple flat colours with one soft shadow, the same cool blue night palette. Do not copy its room or its people.

Draw a vertical 9:16 picture, a high bird's-eye view looking down at a city street corner at night.
On the corner: a modest 6-storey office building, plain and slightly old, flat roof with a small roof box for the lift
machinery. All windows dark except the TOP floor, which is lit warm yellow (one office still working late).
The street door on the ground floor has a small lit plate beside it; no other words or logos anywhere.
Around it: the neighbouring buildings, each clearly different in colour and material from the office building
(for example a low red-brick shop with an awning, a taller grey block, a small all-night café across the street
with a lit window). Two crossing streets, pavements, a couple of street lamps with pools of light, one parked
dark car near the door. No people. No text except the small plate by the door.
```

## 2. Big shot (establishing), night

```
Same style rule: use the attached picture only as the STYLE (flat paper cut-out cartoon, thick dark-brown outlines,
flat colours, cool blue night palette). Do not copy its room or its people.

Draw a vertical 9:16 picture: the same modest 6-storey office building on the street corner seen from across the
street at night, the whole building in frame from pavement to roof, slightly low camera. All windows dark except the
TOP floor, lit warm yellow. The glass street door on the ground floor, a small lit name plate beside it (the plate's
text: UPTIMEZ), no other words or logos. The neighbours left and right each in their own colour and material,
partly cut by the frame edges. A street lamp in the foreground, one parked dark car. No people.
```

## 3. The other shots, from the base frame (15 Dec)

The base frame is ours: `bld_birdseye_v1_night.png` / `_day.png` (drawn by `src/bld_set.py`). Attach it to every
prompt below **as the building's reference** (the same block, colours, windows, roof terrace), and the E16 still
`building-style-ref-e16-2.1.png` as the style. Start every prompt with:

```
Use the first attached picture as THE BUILDING (same 6-storey corner office block, its colours, its window grid, the
lit glass band of the top floor, the roof terrace with deck, railing, planters, tables and string lights, the lift's
machine box, the glass double street doors with the small lit name plate, the red-brick shop with the striped awning
on its left, the tall grey block behind with narrow vertical window strips, the teal café DOWNTIME across the corner with its cream
cup sign, big lit window, two pendant lamps and a door at its right end). Use the
second attached picture only as the STYLE (flat paper cut-out cartoon, thick dark-brown outlines, flat colours, cool
blue night palette). Vertical 9:16. No people. No text except UPTIMEZ on the plate by the door and DOWNTIME on the café.
```

Then one of these:

| Shot | Add after the common start |
|---|---|
| **Big shot** (establishing) | `From across the street at pavement level, slightly low camera: the whole building from pavement to roof railing in frame, the top floor lit warm, the street door and its plate, the car at the kerb with its lights on, the street lamp in the foreground.` |
| **Street shot** | `Eye level from the opposite pavement: the ground floor and the first two floors, the glass double doors centred, the plate lit, the red-brick shop's awning at the left edge, the car at the kerb.` |
| **Medium** (the entrance) | `The entrance close: the glass double doors under their small canopy, the step, the lit plate reading UPTIMEZ beside them, an intercom panel, the lobby's light through the glass.` |
| **Details** | `Four separate close-ups in one 2x2 sheet: the UPTIMEZ plate, the door handle, the intercom with its buttons, one lit top-floor window seen from outside.` |
| **Lobby** | `Inside the ground floor lobby at night: the glass street doors behind the camera's left, a simple floor, a potted plant, and the lift doors front-on at the back wall, a floor display over them (1 to 6), one call button.` |
| **Lift doors** | `The lift doors front-on in the lobby, four states in a 2x2 sheet: shut, half open, open (the lit empty car inside), closing; the floor display over them.` |
| **Lift car** | `Inside the lift car, the camera at the back wall looking at the closed doors: the button panel at the right, the floor display over the doors, a handrail, a mirror on the side wall; room for three people.` |
| **Top-floor landing** | `The top-floor landing: the lift doors on the left, the office's glass door on the right (dark glass, the office beyond), a tall window at the end with the city at night through it.` |
| **DOWNTIME** (the café) | `The café DOWNTIME front-on from across the street at eye level, night: its teal front, the cream cup and DOWNTIME on the fascia, the big lit window with two pendant lamps and a small round table with two chairs, the door at the right with a lit glass panel; the UptimeZ building across the street behind it with its lit top floor.` |
| **Roof terrace** | `The roof terrace at night from the stair door: the wooden deck, the railing, the planters, the two round tables with folded umbrellas, the string lights on, the city's roofs around.` |
