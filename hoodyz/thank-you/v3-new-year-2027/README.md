# Thank You v3: New Year 2027

15.8 s, 1080x1920, 30 fps, a seamless loop. `../v2` is imported and untouched; the sound is v2's mix script with two changes (`audio.py`).

**What changed (Tomas's picks, 31 Dec 2026):**
- The bar reads HAPPY 2027 (v2: HIS THANKS).
- 3:12 AM is New Year's night: HAPPY NEW YEAR 2027 replaces 10 YEARS AGO, with fireworks and confetti in this shot only.
- The toaster wears a party hat in every shot, from frame 0: ten years later it still has it on.
- The rewind runs 2037, 2027, 2024 (2032 dropped after both reviews), 2037 held 7 of its 15 frames.
- The picture is converted with the BT.709 matrix it is tagged with (v2 was converted with BT.601).

**The new acting (31 Dec, second pass, `film2.py`):**
- Hoody: 15 faces from the series library (`faces_lib.py`) with takes, gaze, tilt, blinks and lips from the takes' loudness. The stubble is gone, as in the newer films.
- His arms: v2 drew him with none in "Phew.", "Except..." and "...Thank you?". Now hand on heart, hands down then clasped, praying palms, a fist at the hip in the toaster shot, fingers on the laptop's lid. Gestures from `made-me-rich/v6/gemini_hands/library_v1`, drawn in the film's style.
- The toaster (`toaster2.py`): Tomas's Gemini design redrawn flat: a kitchen toaster in 2027, a war machine in 2037, its toast still burnt, with red cracks.
- HARV talks, his shades go up on his head in the turn; the robots' eyes act.

**The staging (31 Dec, Tomas: "raise the title, then the robots do not stand on the toaster"):** the bar is 82 % and up at y 158-278 (it was 218-364), and A, B, C, G, I and K are laid out again in screen px, in rows that do not touch:
bar, bubble, robots and HARV (y 545-960), Hoody and the toaster (y 860-1460). `check.py` measures the toaster against every robot, HARV and Hoody's face on every frame (limit 2 %, measured 0).
The bar is above the series' text limit (y 210) because Tomas asked for it up. E: Hoody and the laptop 28 % bigger, one hand goes up and slaps SEND on every card. The list says 3 x Thank you!, 3:12 AM, FLAGGED.

**After two outside reviews (31 Dec, with Tomas's own note "lighter colours for a phone"):**
- A billboard JAN 1, 2037 stands in every wide city shot, from frame 0. The sets are lighter (mean 0.28 to 0.38, pixels under 0.2 from 62 % to 16 %); the cast's colours are untouched.
- The three messages: THANK YOU! / THANKS, KING! / LOVE YOU, AI! with a heart, in bigger type. The toast stands out of the slots in every war shot. HARV's name shows in every shot (fists at the hips; on the list it is the clip).
- The left robot's ray goes down on its own side. No loose hands in "Phew." and "Except...": fists at the hips.
- Sound: Tomas's own take "You useless toaster!" is compressed and louder, "I remember." +1.2 dB, a room tone at -50 dB so nothing is digital zero.
- Not done: TOO LATE. at the end (the review itself advises against it).

**Legs (31 Dec, Tomas, /grill-me: "A": Hoody on legs, the robots fly; the toaster keeps its own):** Hoody stands in every wide city shot (rules-legs row `stand`: the series' jeans and shoes, shortened); his feet stay where the shot puts them, the body moves over them, and he changes place in two small steps (I, K).
The robots and HARV hover on a jet, so HARV's walking legs no longer come and go. The ground is up at y 1400 with contact shadows. "Phew." and "...Thank you?": the hoodie runs on to the frame's edge, with its pocket. 3:12 AM: he stands behind the table.

**Lips and faces (31 Dec, Tomas: "lip sync, look in the repo; terrible expressions, we have better examples"):** `faces4.py`. The mouths followed loudness only, which docs/rules-lipsync.md allows for background characters alone.
Now `align.py` measures when each sound is said (E05's method, Kokoro's durations laid on the take) -> `phones.json`; each sound picks a shape (M C E A O U F, plus S: teeth together, T: tongue), 2 frames ahead of the voice, shut on m b p.
Hoody's faces are the made-me-rich v4 sheet's eyes, brows and mouths on the canon head; the shout is Photo Booth's idea. The right-hand robot speaks with sound bars on its screen.
Checked with tools/mouth_grid.py; motion_gate M3: 5 of the 7 lines with a mouth pass 60 %; "He always said thank you." has 55 %, "I remember." 57 %.

**A third review (31 Dec):** the word DELETE is whole on every ray (a grip under it, the arm behind it); the list has two lines and air round them; the sweat sits on his hair; a push on each year card (motion_gate now passes E: 73 %, longest action 0.33 s).
Not done, on purpose: the 1.3 s turn at the end is not cut (Tomas's loop); the insult stays on New Year's night.

**The video is not in git** (`.gitignore`, 24 Nov: rendered videos stay local). `./build.sh` makes `thank_you_2027.mp4` again; the released file is with Tomas.

**Files:** `film.py` (the New Year changes, old faces), `film2.py` (the released film), `toaster2.py`, `toaster_faces/order.py` (the Gemini order), `check.py`, `build.sh` (everything), `cover.png`.

**Gates (31 Dec):** check.py, loop_gate.py and qa.py pass, speech recognition included (8 of 8 lines, 100 %); animation_check.py F3 (TikTok and Shorts zones) finds no real text covered; motion_gate.py: silence passes, acting 72 % of the film (40 needed).
F3 now reports a text "CT" at 14.80 s under the buttons: it is HARV's shades read as letters, there is no text there.
Still FAIL: the two card cuts inside E reported as jumps, and E's longest action, 0.20 s (0.25 needed; each card lasts 0.5 s).
Cold viewers (before the staging pass): both read every beat, all four gestures, and that it is the same toaster. Both said 2037 passes fast.
