# Rules: seamless loops

What this repo has actually solved about loops, gathered from the films that did it: *Every Night at
Midnight* (a one-set 7.5 s loop from generated frames), *The Offer* (a match-cut loop), *Daddy's Home*
(a loop of actions), *Office Noir 2* (a loop through the opening's actor), the Hoodyz shorts (loop
sound, frame 0) and the loop gates in `uptimez/src/of_cut.py` and `tools/stage5_pack.py`.

## Read this

- Before building or re-timing any looping film, GIF or vertical video.
- Before "fixing a seam": §1 says what to measure, and most seam complaints are §0 or §3, not §1.
- If a lesson in [`lessons.md`](lessons.md) is newer than this page, the lesson wins.

Run the gate on every render: `python3 tools/loop_gate.py FILM.mp4 [--subject x0,y0,x1,y1] [--bpm …]`.

## 0. Decide which loop you are making, before any frame

Four kinds work in this repo. They are checked differently, so name the kind in the README first.

1. **Seamless** — the last frame flows into frame 0 as motion. *Every Night at Midnight*: the dancer
   turns one way through the join. Only possible on one set, one continuous action.
2. **Match cut / echo** — the last frame is the same *picture* as frame 0, and frame 0 is the next
   blow. *The Offer* v55: Father's palm on the bonnet → frame 0's fist on the roof. The checked thing
   is the picture, not the pixel difference (`of_cut.py:slap_ok`).
3. **A loop of actions** — the set returns, the people do not. *Daddy's Home*: the second guard slides
   a fresh plan over the burnt one, the lamp goes down, the fist comes up. Checked by masking the
   people and comparing the set (`of_cut.py:loop_diff`).
4. **Narrative** — nothing matches and the repeat is the joke. *I Will Replace You*: Sofía's look, then
   a resigned blink. A narrative loop can beat a seamless one; don't engineer a matched frame when the
   repeat already reads.

**A loop is a state, not a picture.** Every object the film changes must be changed back *on screen*,
as an action. Daddy's Home v12 restored the plan, the lamp and the ash between cuts and 2 of 2 cold
viewers read the join as a jump; v13 showed each reset happening and the join came down to 31 px.

**Know what the film is before fixing it.** *Every Night at Midnight* lost its spin through the front
for three versions while a size drift was being fixed: "I had better three hours ago." Before replacing
a stretch, write down what it does for the story, not only what is wrong with it.

## 1. The seam in the picture

- **Measure the subject, not the frame.** A whole-frame difference of 3.7 passed while the dancer grew
  and shrank. Measure what the eye follows — height, width, the planted point — and look at the seam
  close-up at phone size before rendering anything (`every-night-at-midnight/src/meas.py`,
  gate L2 with `--subject`).
- **Normalise a drawn figure by two measures.** Height alone left the return frames bigger, because
  they are drawn with a wider tutu. Use the geometric mean of two ratios (height × width), smoothed
  over neighbours, anchored at a point that touches the set (the pointe on the box).
- **Report the seam against the film's own motion.** The seam is fine when its step is no bigger than
  the film's busiest step, not when it is small in absolute terms. *Every Night at Midnight* shipped
  at a seam of 6.4 against a median of 4.6. Gate L1 prints seam, median, p80 and worst.
- **Ramps hide a scale change, jumps show it.** The devil's cloak shrinks to the dancer's size over six
  frames; the spin grows 11 % over 1.2 s. The same amounts at a cut read as "she jumps".
- **A loop that pops is usually one element appearing or vanishing,** not the whole picture. Holding
  the character in his closing pose from frame 0 halved the join's difference with no beat changed.
  Check props one by one: each prop gets a timeline (which shots, at what position), measured.
- **A hold is a pause.** Eight copies of the grin read as a freeze at 0:03. Hold with frames that move
  (in-betweens shown slower), or do not hold.
- **In-betweens between two identical poses add standing, not motion.** The 17 smoke in-betweens all
  had the same pose: as frames they stretched a 0.5 s stand to 2 s; as a layer behind a turning dancer
  they became the spiral.
- **A full turn can be made from half of one.** Back → profile → front, mirrored and reversed, gives
  front → other profile → back in the same direction. Check the repo's existing frames before asking
  for new ones — the return already was a pirouette.
- **One layer, one look.** Two kinds of smoke (patchy, then solid) read as a jump even with the dancer
  still. Cut one shape out once and grow it.
- **Optical-flow morphs work for the same pose in two styles, not across a move.** Reject a morph that
  shows two of anything (`src/bridge.py`).
- **New frames need new time.** Five frames added to a stretch without lengthening it gave each 0.07 s
  and read as "everything gets eaten". Lengthen the loop instead (four bars → five).
- **A loop value must not sit at a threshold.** A door drawing its panels below 0.5 open came out at
  0.49998; the join was moved to 0.56 and made exact.
- **For a match cut, the first action must be FINISHED.** v53's phone was still above the roof and
  3 viewers read "it never lands"; v54 lands it with a burst, a thud and the car dipping, so frame 0's
  fist is the second blow.

## 2. The seam in the sound

- **The sound must loop too.** Render the music over three cycles and keep the middle one, so reverb
  tails cross the seam (`src/music.py`: `buf` is 3 × L, the mix is `[L:2L]`, and it prints the sample
  step at the wrap). For cue-based mixes, make `add()` wrap modulo the buffer length
  (`hoodyz/every-failure/audio.py`).
- **Put the accents on bars and move the picture to them.** Build the loop out of whole bars
  (7.5 s = five bars of 3/4 at 120 BPM) and cut where the next pass would start. A riff that fills
  whole bars has no musical join.
- **The loop's sound must not stop dead.** A 1 s fade before the seam left half a second at −48 dB,
  which reads as the end of the film; 0.3 s lets the first sound cut straight in.
- **Never build a gag on sound.** The joke reads in the picture; sound supports it.

## 3. Cycles: anything periodic must divide the loop exactly

Run every repeating element off the frame clock, with a period that divides the frame count.

- *Every Night at Midnight*: 225 frames, a bar of 45 → the spotlight swell is `c % 45`, exactly five
  passes; the dust motes' phases run on `p = c / 225`.
- Breath must fit a whole number of times into the film; no blinks in the first or last half second.
- A walk cycle runs at the film's own frame rate, with the planted foot fixed.
- **Watch this when the length changes.** `every-night-at-midnight/README.md` still says the dust
  repeats "every 6 s" from the six-second version; the code is now 225 frames. When the loop grows,
  re-check every `%` in the render and the README line that quotes it.

## 4. Frame 0

- **Frame 0 is the thumbnail: never a flash, never an empty frame.** Put the readable picture there and
  move the lightning to 0.13 s.
- **Frame 0 is drawn by the same code as frame 1.** A loop's last frame built from an older master gave
  Mom her old hat back. Draw it through the same hooks and diff the two.
- **The first joke lands by 0:01, physically.** *Every Night at Midnight* posts the loop started one bar
  in (`src/social_cut.py`), so the devil's shadow is already rising at frame 0, the mouth opens at
  1.0 s and the teeth close at 3.0 s — inside the three seconds the platforms measure. Rotate picture
  and music by the *same* bar, so the seam does not move and the music still starts on a downbeat.
- **The loop can hold the cause.** The film ends on a slam, so frame 0 is its effect; the raven sits on
  the lamp at the end and dives at 0:00. 3 of 3 viewers tied those together although the frames differ.
- **Text must be gone before the final frame** — a bubble left on the last shot breaks the match — and
  narration sits in the **top** band: the platforms cover roughly the bottom 400 px and the right edge.
- **Escalate the loop object** where there is one: the tower spits out FINAL, not a blank sheet.

## 5. The file

- **Audit the file, not only the picture.** v24 was 86 MB for 7.5 s (91 Mbit/s), had no colour tags,
  an RGB→YUV conversion left at the BT.601 default, and peaked at −0.9 dBFS. None of it showed in a
  frame check. Run ffprobe and a loudness pass before calling a render final.
- Delivery used by both loops here: H.264 High, `-crf 16 -maxrate 14M`, BT.709 tagged (limited range),
  about −14.5 LUFS with the true peak below −1 dBFS.
- **`-shortest` with AAC drops the last video frames** (four, once) — and the last frame is the join.
  Mux without it, then count the frames in the finished file.
- **Export two cuts.** TikTok, Reels and Shorts loop the file themselves: post the single pass. For
  anywhere that does not loop, ship `_x3` (`-stream_loop 2` with the ×3 WAV).
- **No closing card, no bumper.** A static outro or a hard cut into a low-motion card in the last 2 s
  cost −29 % to −38 % of the retention tail (`tools/stage5_pack.py`, gate S5-1).
- **Check the delivered file, not the frames you meant to put in it.** Two rough cuts passed every gate
  while showing an older picture, because the cut read a stale copy of the frames. Pull frames of the
  changed shots out of the encoded file.

## 6. The gate

A rule is a gate, and a gate that cannot fail is not a check.

- `tools/loop_gate.py` runs §1–§5 on a finished file: L1 seam step (the metric from `src/bridge.py`),
  L2 the subject at the join, L3 frame 0, L4 the tail, L5 the sound wrap and whole bars, L6 the file.
- `--validate` rebuilds the film with five planted faults (a frozen card, a flash at frame 0, a jump at
  the seam, a fade into the seam, untagged colour) and fails if any walks through.
- **The gate was wrong twice on its third film, and both were its own excuses.** It measured the
  audio join at the end of AAC's padding (448 silent samples on a 7.5 s loop) and reported a click
  that was not there; it now measures where the film ends. And its planted freeze-frame walked
  through, because on a seamless loop the last frame always matches frame 0; a frozen tail is now
  excused only when the film also opens on that hold. Run `--validate` on every new film, not once.
- **A masked element is an unchecked element.** Daddy's Home's loop check masked the plan as "the burn",
  so a burnt plan at the end against a whole one at frame 0 never failed. Mask only what the film
  deliberately changes, and prove each mask with a planted fault inside the checked band.
- **When the loop's picture changes, the gate and its planted faults move with it.** After the ending
  was rebuilt, a fault outside the checked band was "caught by: NOTHING".
- The judgement the gate cannot make: show the seam close-up and one full-size still, then two or three
  cold viewers on mute, before any full render.

## Checklist before calling a loop done

1. The kind of loop is written down, and the thing it promises is what gets checked.
2. Every object the film changes is changed back on screen, as an action.
3. The subject's size and position measured at the join, and looked at close-up at phone size.
4. Everything periodic divides the frame count exactly.
5. The music is whole bars, rendered ×3 with the middle kept; no fade longer than 0.3 s into the seam.
6. Frame 0 is the thumbnail, drawn by the film's own code, with no text left over.
7. `loop_gate.py` passes, and `--validate` catches all five planted faults.
8. ffprobe and loudness on the delivered file; the frame count counted in it.
9. Two or three cold viewers on mute read the join as a continuation, not a jump.

## Where this was learned

[`lessons.md`](lessons.md) §252 (*Every Night at Midnight*), §240 (*Office Noir 2*, the raven),
§244 and the v54–v58 entries (*The Offer*, the match cut), lessons 74, 113, 143, 183 and 195
(Hoodyz and *Daddy's Home*), the "Openings and loops" section at the top, and the gates in
`uptimez/src/of_cut.py` and `tools/stage5_pack.py`.
