# Rules: speech bubbles (27 Nov 2026)

This page wins when `docs/lessons.md` or an episode lessons file disagrees. An episode does not get its own bubble file. A new place for a box is a new row here, written before any episode draws it.

The numbers live in `uptimez/src/speech_gate.py` and `uptimez/src/speech.py`. A review that quotes pixels on a 1920×1080 frame is talking about device pixels. Divide by 2 before comparing them with this page. The drawer works in 960×540 (16:9) or 540×960 (9:16).

## Read this

- **One drawer for a new episode.** `speech.draw`. The check is `speech_gate.check`.
- **One look for a new episode (9 Dec 2026, Tomas):** call `speech.series_look()` once before drawing: a person's line size 30, rows up to `MAX_W` 300, the robot in bold `kit.MONO` 26 on its tinted bubble (One Star v15 onward). An episode does not pick its own size or robot style. The bare defaults (26 / 24 / 220, white) are only for the films that shipped with them.
- **Films already shipped** keep the drawer they shipped with: `bc_sb.bubble`, `kit.bubble`, `fs_animatic.speech`, `xmas_bubbles`. Do not point them at `speech.draw`.
- **Do not write another bubble module, another tail length, or another `TAIL_K` table.** A new module already passed its own check and looked worse (lesson 203).
- **The tail is how the viewer knows who speaks.** A name on the box is only for someone who is off the frame.
- **No wall beside the mouth: move the camera.** Do not shrink the type, do not stack the line into a column, and do not stretch the tail.
- **Where to look, including the 27 Nov web pass:** [`bubbles-where-to-check.md`](bubbles-where-to-check.md). That page is a map. This page still wins.

## The picture

[`uptimez/the-blueprint/rough_work/canon/bp_canon_sheet_v1.png`](../uptimez/the-blueprint/rough_work/canon/bp_canon_sheet_v1.png) is the picture of the place table, drawn 27 Nov from the locked room. Open it the way you open the hand sheet. The full frames and the joint crops are in the same folder. If the picture and this page disagree, this page wins.

What that run drew:

- `side` — Sofía, "Oh...". The tip is on cheek skin above the earring. The earring hangs below the tail.
- `overhead` — Don, "Approved.", the tail on the scalp.
- antenna — the robot, "Zero results.", mono size 24, the tip on the antenna glow.
- `card` — Mom, "Young man.", in empty wall on this still.
- `reframe` — PUSH, no bubble. The label is the measured 98 px gap.
- `above` — no balloon. The mouth is 53 px under the hair crown. The tail max is 20.

`bp_canon_side_fail.png` and `bp_canon_card_fail.png` are the earlier check: the tip in the gold, and the card on the Client's hair at box `(30, 32, 233, 110)`. `speech.py` and `speech_gate.py` were not edited. The locked stills were unchanged.

`bp_canon_check.py` writes the sheet only when all six panels pass. It refuses a tail or a box on the earring, a card that is not wall or that covers Sofía, Don, or the robot including the hair above the disc, and a person line that does not fit at size 26 in at most 3 rows. The antenna stays at mono 24. A run that fails writes nothing, and a missing `*_fail.png` is not copied.

## Places

Name the place, then draw it. If the place is not here, stop.

| Place | When | The tail |
|---|---|---|
| `side` | Clear wall beside the face, level with the mouth | 10–20 px past the box. The tip lands on the cheek's outline, on skin, on the side facing the box. Never on the mouth, over the eyes, on hair, or on an earring, glasses, a headset, or a curl drawn on that outline. When an earring hangs on that outline, the tip sits on the cheek above it, so the earring hangs below the tail |
| `reframe` | No such wall, because another face, a prop, or the frame edge is there | No bubble until the camera has made the wall. Best Candidate moved twelve shots and no lines |
| `overhead` | Bare scalp (Don) or the robot's antenna, and a face sits on each side of the speaker | The tail touches the scalp or the antenna. A gap reads as pointing at the wall |
| `above` | Opt-in `speech.TOP_FIRST`, and only with `above` set to a point in empty wall. At most two rows. The camera has come down to make that room. The box clears the hair, the eyes, and every sign. Unavailable when the mouth is more than 20 px under the hair crown | Still 10–20 px, and the tip is still on the cheek. This is not a box on the hair |
| `below` | (21 Dec, Tomas, S2 E01: "nuleisk burbulus po veidais") Video, not live: no wall beside the face, and the chest under the chin is clear of hands, signs and other faces. Opt-in `speech.draw(..., below=True)` | 10–20 px. The box under the face, its top edge facing up; the tip on the chin's skin, under the mouth. At most two rows. The box stays off the hands, the nameplate, every other face, the rail, and above the bottom dead zone (y ≤ 720 at 540×960) |
| `strap` | (21 Dec, Tomas, S2 E01) Live only (the broadcast, the studio, the call): never over the video world. No wall beside any face in a crowded wide (the studio two-shot, the office line-up) and the shot cannot be reframed with the art we have | No tail. The line in the show's caption strap (HERO SAVES TWO: cream, a red bar, Inter bold 44 at 1080, Tomas 21 Dec), at most two rows, under the faces and above the bottom quarter (y ≤ 1440 at 1080), off the rail. The speaker's name before the line (`FATHER: Good photo.`) unless the speaker is the host of the show on screen. The speaker's mouth moves (lip sync) |
| `card` | The speaker is actually off the frame | No tail. The card quotes the line, prints the name, and sits in empty wall. It does not cover another head, including hair outside the face circle |
| `shout` | A line shouted on an entrance or an announcement (Don's "Secret Santa! HR-approved!"), one per beat. **New row, 14 Dec** (Tomas: "geltona sauksma padarom nauja eilute") | The places of `side` / `overhead` / `reframe` and their tail: 10–20 px past the box, the tip on the cheek's skin at mouth height. Drawn by `speech.draw(..., shout=True)`: the yellow spiked box (`xmas_bubbles.shout`'s yellow `(1.0, 0.93, 0.45)`), the spikes inside the box the gate checks, and the tail is one of the spikes, one closed outline. `xmas_bubbles.shout` drew the tail as a second wedge across the spikes: a notch cut into the outline (Secret Santa v14 board v1, 9.5 s). Check: `speech_gate.check(..., fill=speech.SHOUT_FILL)` |
| `pitch` | (23 Dec, Tomas "proceed", S2 E04, the Sales Bubble) Video, not live. A PICTURE of what the speaker promises, right after his spoken line, in the wall his `side` or `overhead` place would use (never in the gap between two faces, lesson 253). The box is measured once and held still for the whole picture (at most four states, at most 3.2 s), white fill, the series stroke, drawn by `speech._paint` with no rows and the picture clipped inside (`season-2/split/s2_sales_bubble.py`). No money. Words: none, except one small inner line in the queue state when the episode's grill picked it (E04: "Did you hear about UptimeZ?", 23 Dec). It ends by popping into a held prop; gone one drawing after the pop | As the speaker's place: `side` (10–20 px to the cheek at mouth height) or `overhead` (the tip touches the bare scalp) |

Anyone with hair or a hat gets `side` or `reframe`. A box above a head with a tail pointing down gets read as pointing at whatever is behind it (lesson 174). `above` exists so a line can sit in empty wall when both sides are taken. It does not license a box on hair.

A tight two-shot does not put the box in the gap between the two faces (lesson 253). That gap is the joke.

## The drawing

Measured in user space. At 1920×1080 the same length is twice as many pixels.

| | User space | On a 1920 frame |
|---|---|---|
| Type | Lilita One (`kit.FONT`), size 30 with `series_look()` (bare default 26, shipped films only) | 60 px |
| Robot type | `kit.MONO`, size 24. Tint `(0.90, 0.96, 1.0)` only while `speech.ROBOT` is on | 48 px |
| Widest row | `speech.MAX_W` 220 | 440 px |
| Rows | A line that needs more than 3 rows is in the wrong place. Move the camera or use `above` | |
| Fill | White `(1, 1, 1)` | |
| Ink | `kit.INK` `(0.16, 0.11, 0.09)` | |
| Box stroke | 2.2 | 4.4 px |
| Tail stroke | 2.0. The tail is its own triangle, `[(edge, tip−11), tip, (edge, tip+11)]`, not a hole cut out of the box | |
| Shadow | 3.5 px across, 4 px down, black at 22% | |
| Corners | The four corners of the cut | |
| Tail length | 10–20. The drawer aims at 15 | 20–40 px |
| Safe, 9:16 | `(18, 96, 522, 820)`, and off the button rail `(470, 380, 540, 860)` | |
| Safe, 16:9 | `SAFE_16X9` `(24, 24, 936, 516)`. There is no top bar to duck under | |

The Offer set size 30, mono 28, and `MAX_W` 300 for itself; One Star v15 and Pick a Side then used 30 / bold mono 26 / tint. From 9 Dec 2026 that is the series look for every new film, through `speech.series_look()`. The bare defaults stay 26 / 24 / 220, so every earlier film rebuilds the same bytes.

Aim at the head and the mouth the rig drew in that frame. An audit head (feet minus a drop) can sit on the coat. On Blueprint shot 02, Sofía's drawn head is `sofia_fs.HY` and the charm mouth is 33 local units under the head centre.

The box is measured once per picture and held still. Only the tail follows the mouth. The bubble is on from the first syllable and gone one drawing after the last word. One exception (lesson 309): a sentence the action cuts in half keeps its first bubble until the second half comes. Pass signs, story props, and hands as `avoid`. On 9:16, pass `speech_gate.RAIL` in `avoid` as well: the drawer's second pass may cross a sign.

When the figure is moved by a transform outside its rig (a lean, a push), the tail's tip gets the same move, and the tip's height stays inside the box's: above or below it no tail is painted (lesson 326, `ps_talk10.py`, "Invite her.").

## Before drawing

1. Name the place from the table.
2. Measure the wall beside the mouth, in user pixels, against the other heads as they were drawn.
3. Measure the mouth under the hair crown. More than 20 px and `above` is not available on that camera. On Blueprint PUSH, Sofía's mouth is 53 px under the crown.
4. If that wall cannot hold the line in at most three rows at the film's size (30 and `MAX_W` 300 with `series_look()`), the place is `reframe`. It is not a smaller size. `draw()` will lower the size toward 15 when no wall fits. Read the size it painted. Under the film's size, or more than three rows, is that squeeze. Do not ship it.
5. One still, full size, and a crop of the joint between the box and the tail, before any render. In that crop the tip is on skin.
6. `speech_gate.check` on the pixels. A check that reads the coordinates the drawer just returned does not count. A clear gate is not a pass while the tip sits on a prop on the cheek, a named card sits on hair outside the face circle, or the painted size is under 26. Those three have no plant in `speech_gate` yet. `bp_canon_check.py` refuses them on the canon sheet. The PNG is the check.
7. Gate B0, every line has a bubble (2 Jan 2027, Tomas: "visi burbulai turi buti"). Before every render, count the lines the sound speaks and the bubbles the film draws. Each spoken line has a bubble, or a dated "no bubble" that Tomas gave for that line. Anything else stops the render, and "waits for his pick" counts as missing. `speech_gate` only sees bubbles that are drawn, so it passed E06 with five of eleven lines bare: two parked "for his pick" for days, one dropped with no note. Build the mouth gate's `--voice` list from the same lines, not by hand. E06's hand list had lost the two lines Don says walking. The pattern is `bubbles_e06.coverage(LINES)`, called at the top of the render in `animatic_v16.py` (branch `uptimez-s2-e06-board`). Plant a missing line once and see the render stop.
8. A walking, bald speaker (E06 k03 and k13): the box is held from the line's first drawing over the path his head takes. The tail goes down to bare scalp beside his curl, and the tip stays about 15 px under the box while his walk bobs the head. When he walks out past the box's edge, the line's last frames go without.
9. A box never reaches below y 720 at 540, where the app writes its caption, whatever `speech_gate.SAFE` allows (its y1 is 820). When the mouth sits too low for a side box to stay above that line, the place is `reframe`: E06 k09 moved its camera 80 px down.

## What a review may not change by itself

These were offered on 27 Nov against `the-blueprint/rough_work/act_mouth/bp_mouth_02_v2.png` and declined. They become a row on this page only after Tomas picks them.

- Nunito Sans or Inter in place of Lilita One.
- A corner radius, a warm paper fill, or a thinner stroke, as a new series skin.
- A tail outside 10–20 user pixels.
- A box on Sofía's hair. Tomas, the same day: a bubble cannot cover the head.
- A new bubble module.

That still is the squeeze this page forbids. Shot 02 on PUSH has about 91 user pixels between her cheek and Don's head. The box was narrowed to about 88 and the type dropped to 13, so the line became five rows between the two faces. The series width, 220, was already inside the 320–480 device pixels that review asked for. The tail, 15 user pixels, is 30 px on the 1920 frame, inside the 22–35 px that review asked for. The fault was the place, not a missing skin.
