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

## 3. Later (after Tomas picks the block from 1–2)

Street shot (eye level), medium (the entrance), details (the plate, the door handle, the intercom, the lit window),
the lobby, the lift doors outside and inside, the lift car, the top-floor landing with its tall window onto the city.
Each gets its own prompt built from the picked block.
