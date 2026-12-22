# Dr. Otto's practice: set grill v1 (22 Dec, Tomas /grill-me)

| # | Decision | Pick | What it changes |
|---|---|---|---|
| 1 | Floor | **Ground floor of the UptimeZ building**, the door off the existing *Coming to the Meeting* lobby beside the lift | lobby, lift and street reused (D93); R5: a thump on the 6th floor (UptimeZ) still makes the drill jump five floors down — the exaggeration is the joke |
| 2 | Rooms | **Front room** (reception desk one side, waiting chairs the other) **+ surgery** | two new sets, not three; who waits and who books in one frame |
| 3 | Reception | **One new face: the assistant = the receptionist** (the ponytailed assistant of the POV sheet, cell 3, gets a face) | one new library (heads, bodies, hands) for two jobs; D61 |
| 4 | The patient | Reclined chair in the plate; **a big blue sheet from neck to knees; swap only the head (Gemini faces) and the shoes** | any cast member can be the patient without a body drawing |
| 5 | TV | **Ceiling-mounted above the chair** | Otto, screen and patient in one frame; the screen shows from the patient's mouth POV; Otto turns and talks to it, no hand through the TV (D78) |

Open on purpose: the assistant's name and look (her order comes after this); the front room's door sign (a tooth + DENTIST,
one word, as the season map says); what is on the waiting-room wall.
First step: three work frames (the surgery wide with chair, sheet and ceiling TV; the front room; the lobby with Otto's door)
→ Gemini repaint orders, as the kiosk was done.

## Outside review (22 Dec) → v2 work frames
Taken: dental chair silhouette (round head rest, arm rest), bigger lamp on a jointed arm, spittoon + suction hoses, a
soft body-shaped sheet, the TV's ceiling plate, a shorter reception counter, a bigger DENTIST plate, the TV screen as its
own layer (`work/dentist_v2_tv_screen_corners_1080.json`, corners at 1080x1920 for each surgery plate).
Refused: brown outlines (canon ink), wall posters/logos with words (D81, lesson 162), six more angles now (built per
episode's shot list, G2b). Already done: patient POV (`otto_pov`, insert K6), patient as a composited state, TV = Ruby.
Gag layers for a later grill (opt-in, G1; none drawn): candy jar on the counter, a giant tooth model, an X-ray
lightbox with swappable films, one oversized instrument on the tray.
The shared lobby draws byte-identical with the hook list empty (md5 25f98ca7… before and after).

## Comedy grill (22 Dec, Tomas /grill-me)

| # | Decision | Pick | What it changes |
|---|---|---|---|
| C1 | The set's engine | **A ceiling crack over the chair that grows with every THUMP** (a layer, 3 states: E05 → E13 → E16) + the lamp swings | R5 reads as "the third time" on mute; the picture loops, the damage advances |
| C2 | Don's FIND sticker | **Framed on the surgery wall beside the diploma, right under the crack** (from E06 on; in E05 it is only pressed on his waistcoat) | "paid them" and "they wreck my ceiling" in one frame; a THUMP can tilt the frame |
| C3 | Reception gag | **A candy jar on the counter** (opt-in layer) | rhymes with *On the House* and K5 (the CEO takes what isn't offered): the Client takes a handful; a dentist handing out sweets |
| C4 | The ceiling TV | **Ruby's show with Don pitching FIND whenever Otto's room is on screen** (the AI-3/AI-6 content; in E05, before Don is on the show, Ruby's crawl FIRST MENTION) | cause and effect in one frame: Don triumphs on screen while the ceiling cracks |

Not taken: giant tooth model, X-ray lightbox, oversized instrument (none has a job in an episode yet).
First step of the work: the surgery plate (27c/27d2) with the crack in its three states, the framed sticker and the TV
showing a Ruby/Don still, as one sheet of stills; and the candy jar on the front room once 27b is back.

### Props added (22 Dec, Tomas)
A wordless waiting-room poster (a cartoon tooth with Otto's too-white grin and sparkle, thumbs up; replaces the abstract
picture over the chairs: the "Trust me. I'm a dentist." joke without words, D81), the giant tooth model (on the surgery
counter; a THUMP knocks it over), big scary extraction forceps (on the tray). Prop sheets: Gemini order 28.

### The TV, changed (22 Dec, Tomas: "tiesų, įžiūrimą, patogų žiūrėti, reusable")
Decision 5 amended: the surgery's TV is **the season TV** (`split/s2_tv.py`: the office TV of `split_s2_v1.tv`, front-on,
the season's TV-in-frame rule: outer frame 73 % of the width, centred, top 13 %), **hung on two rods from the ceiling over
the chair**. Gemini's tilted TV is painted out of the plates (`clear_old_tv`). Its picture: `tv/tv_ruby_mention.png`
(E05: Ruby R06 in a gold panel over the studio set, crawl UPTIMEZ: FIRST MENTION); Ruby with Don for E13/E16 is still to
make. The crack now sits on the ceiling between the rods, above the TV (the TV hangs from the cracking ceiling).
Open: crack 3 (E16) reaches into the platforms' top bar (y < 96 at 540): show it in the R5 plate's tilt-up or accept it
as set dressing.

### Front room props (layout preview `front_room_props_v1.py` on the 27b work frame)
The wordless tooth poster over the waiting chairs (the abstract picture removed from 27b's work frame and order), the
tooth clock (x_tooth_clock) on the back wall left of the surgery door (the waiting has a clock: lesson, a prop with a
job), the candy jar on the counter's far end, clear of the monitor.

### 22 Dec, Gemini 27b and 29 back
27b front room: 99 % of the work frame's edges matched; `gemini/27b_front_room.jpg`. Props on it by `front_room_props_v1.py`
(poster, tooth clock, candy jar; `build(base, jar_state)` takes full/half/empty). 29: Ruby interviews Don (Don as in the
S2 cast: bald, the curl, headset, navy waistcoat; no badge); `tv/tv_ruby_don.png` with the crawl WANT TO BE FOUND? (his E05
line) — the TV picture for E13/E16; E05 keeps FIRST MENTION. The crawl's wording per episode is open.
Overview: `work/dentist_v2_overview.jpg`.
