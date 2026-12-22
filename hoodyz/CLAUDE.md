# Hoodyz (ME + MY AI): series rules

These rules apply to the episodes in this folder only, not to the rest of the repo.

## Cast

- **Hoody**: navy hoodie; his flaw grows into behaviour. His lines are Tomas's recordings (Kokoro am_puck only as a placeholder).
- **MY AI**: his cheerful companion robot, a perfectionist director with an irritable side in small doses; never a villain. Its antenna is its mood gauge.
- **Eva**: tech lover, charmed by competence, sharp and amused; walks the dog. Voice Kokoro af_heart.
- **The cat**: the recurring runner. **HARV**: strict, professorial, the AI Hoody trained; the recurring antagonist, not the bad guy.
- The series signature is the label switch in the title bar (HIS DATE → ITS DATE, HIS TRIP → ITS TRIP); pop it big for half a second. **Tomas decides per episode:** Thank You v2 keeps one label (HIS THANKS) for the whole film.

## Gates (run them in order; use the `animation-episode-gates` skill)

1. **Series check before any stills:** what Hoody wants, MY AI takes it, an ironic surface, one iconic image, someone who matters watching him fail. Two weak answers: back to premises.
2. **Protect list:** the five things that make the episode, in the concept doc. Check every audit cut against it.
3. **Shot list before key poses:** an action shot and a reaction shot per beat, with size and eyelines. Every story turn is a physical action, never a glance. **Every prop gets a timeline** in the shot list: the shots it is in and its place ("card: shots 11-15, at 640/1714"). Re-derive it whenever the order of events or the loop changes.
4. **Compose for the 9:16 frame:** faces just under the title bar, a foreground layer, eyelines that meet, one real wide early, signs readable at 270 px. Check every shot **at full size (432 px wide or more), never as thumbnails**:
   - **Nothing covers a face or a body,** and nobody is cut in half by the frame edge.
   - **One size rule:** Hoody and Eva are the same height, and MY AI is 0.6 of it. Only distance from the camera changes size, for everyone in that plane together.
   - **Held props sit in the hands:** compute the hand positions (`hand_at`) and put the handle, guitar or rose there. If the pose can't reach, change the pose.
   - **No floating limbs:** a hand comes out of a sleeve, and the sleeve out of the body or the frame edge. A close-up holding a guitar shows the arms.
   - **Props measured on every frame, not looked at:** wrap the prop's draw call, render the whole film and print its position per shot; compare with the prop timeline. A shot that draws its own copy of a prop is how they drift.
   - **The apps' dead zones** (Reels, TikTok and Shorts combined, at 1080×1920): every text box inside **x 60-960, y 210-1600**, measured on every frame including a bubble's pop and anything drawn under the camera's push; keep the story above ~1700 px and anchor a push-in at the ground line. Each episode registers its text boxes and runs a safe-zone gate (see `thank-you/v2/safe.py`). **The gate covers every frame of the film,** not the shot it was written for, and draws TikTok's and Shorts' own UI boxes on one frame per shot (`photo-booth/deadzones.py`; its `safe.py` saw 37 of 498 frames, lesson 292).
   - **Speech tails:** one style per film; the speaker is named in the shot list, never picked by the builder; a tail ends beside the speaker's face (Hoody: 20 px beside the ear at mouth height; robots: from the side to the face screen, never via the antenna), measured per frame; a robot's antenna glows while it talks. Compute the tip from the speaker's rig and pass it through the camera's transform (a push or a pull-back moves the face); crop every bubble at full size and look where the tail ends before any render (Every Failure p9: four of five tails ended on an antenna, a prop or hair, lesson 289).
   - **Text is fitted by measuring** it against its card or plate, with 30 px margins; crop every label at full size to check nothing covers it.
5. **Motion check** (`python3 hoodyz/motion.py film.mp4 cuts.json`): no shot under ~0.8 unless it is a deliberate hold (a deadpan, a reaction held after the gag). A reaction is a take, not a face swap. Everyone breathes. The tool prints mean frame-to-frame change and the longest near-still run, which is measured from the share of pixels that change per frame. A stretch near 0 % that is not one of the film's named holds is dead time, and a montage near 1 % reads as slow (Every Failure, lesson 289).
6. **Cold mute test on every rough** (`cold-viewer-mute-test` skill): two fresh viewers, both get 4 of 5 beats. They are a smoke test: they find faults inside the structure and never replace a structure Tomas chose.
7. **QA that fails the build** (`python3 hoodyz/qa.py film.mp4 FRAMES lines.json`, exits 1 on any miss): 1080×1920, 30 fps, true peak ≤ −1 dBTP after AAC, −14 to −16 LUFS, speech recognition on every line in the mix, BT.709 primaries and transfer tags. If the ASR dependency is missing, the speech check is `SKIP` and the gate still fails unless `QA_ALLOW_SKIP=1` is set for that run. Re-run it after **every** mix change: a louder bed can mask a line. A line that passes at one setting only is not a pass: test the neighbouring values (start ±0.1 s, level ±1 dB) and lock the middle of the passing range. A voice effect is tested per word: short words fail first. Safe zones are measured by the episode's safe-zone gate; the loop seam is diffed (frame 0 against the last frame).
8. **Audit triage:** ok / partial / fail table, what correlates, protect-list check, at most two rounds.
9. **Tomas watches before anything merges.** A PR stays open until he says so; no agent verdict counts as approval.

## Working with Tomas

- "/grill-me": ask numbered decisions with lettered options, recommended first; he answers like "all a". Then build exactly what was picked.
- **Say his idea back in one line** before writing a concept doc on it (who does what): the Untitled doc was first built on the wrong character.
- Critiques get an ok / fail table with evidence and "what correlates".
- No real brands or logos. Never break shipped renders: existing versioned folders (`v1/`, `v2/`…) stay untouched and rebuild byte for byte; from 24 Nov on, new episodes pin versions with immutable `git tag`s (plus opt-in flags on shared kits) rather than duplicating code trees.
- **His choices are the protect list.** An opening, an ending or a loop he picked is not changed on a test's advice; propose it and let him decide.
- **One structural change per round,** shown next to the version before. When a version comes back worse, return to the last good one and fix that, instead of inventing a new one.
- **Polish has a limit:** agree the number of polish iterations with him up front (two worked for Untitled), then stop and hand over.
- **A loop is a gate, not a look:** draw frame 0 and the last frame with one pose function and fail the build unless they match exactly (Remove the Bottleneck: 0.000/255). One cause resets everything (the crate drop: lid, sticker, Hoody, pops), never a flash.
- **Nothing on a set changes colour or flashes without a reason the viewer can read.** A status board that went green and red was read as a glitch; a plain poster that stays the same carried the joke better.
- **Where a line is long, the gag waits for its end.** A new take longer than the old one moves the first pop; check the opening still pays off in the first second, and tell Tomas what it cost.
- **Small cast members reach less:** scale copies down (0.75) and check every reach and carry; redesign the staging (a list on the wall, a hop onto a chair), never stretch an arm. Same size as the series for HARV in every episode.
- **Ear-fix a bad take before asking for a new one:** crop, tempo and compress, then ASR-test each candidate; a clear "-neck" mattered more than the exact tempo.

## Scene integrity (Comfort Zone, lesson 290)
- **One master scene per structure.** A version that changes the structure or the props is a new, whole file. It does not import the previous animatic and rewrite its source at import. Every prop has an anchor, a parent (a medal belongs to a chest, a cup to an armrest, a phone to a whole hand), a scale, a z-order, a contact point and a contact shadow. The camera moves through the scene; props never move per shot.
- **Gates before animation, stills to Tomas after each:** G1 static set without people; G2 contact sheet (seated, held, worn, on the knees); G3 object tests (each transfer: who takes it, from where, to where); G4 camera test with props still; G5 loop test (positions, scale, prop states, bar label). No full render until all pass. A cold mute test reads the story, not the physics: it does not replace these.
- **A prop used at the end is in the shot from the first wide;** one that only appears when needed reads as conjured. Each prop needs a reason inside this episode (no continuity props that the viewer must explain).
- **Freeze the structure during a repair.** Changing the opener while fixing staging doubles both.

## Animation process (Comfort Zone V9, lesson 291)
After the scene gates pass, animate in this order, with a still or a clip to Tomas after each step:
1. **Timing sheet** (`timing_v9.py`): one file owns every frame. Voice takes measured first; 120 BPM, a beat = 15 frames; shots, lines, sfx, the label switch.
2. **Blocking animatic:** the key poses held on their frames, hard cuts, no in-betweens. Tomas must be able to tell every action back.
3. **The hardest moves, one test each** (`motion-test-one-move` skill): its own file, the clip looped 2–3 times, a frame strip, two cold viewers asked what floats, slides or snaps. Physics is computed (gravity, bounce, rolling, a pendulum), not keyed. Three identical misreads: change the gesture.
4. **Full motion:** the film calls the tests on their frames and fills between them; then secondary motion on everyone (breath, blinks, the mouth from the mixed voice clip).
5. **Motion audit** (`motion-polish-round` skill): `motion.py` per half second and the share of moving pixels per screen region. A character or a prop near 0 % is a statue: give it a reaction, never noise.
6. **Sound,** then `qa.py`; every line also at start ±0.1 s and voice ±1 dB. A line that fails: leave one layer out at a time to find what masks it.
7. **At most two polish rounds,** agreed up front; then stop and hand over.

Props that change owner get a **prop sheet** first (`prop-sheet` skill): contrast against the surface they lie on, a silhouette that reads at 270 px, one design and one size in every shot.

A review that asks to undo one of Tomas's picks (the loop, a prop's size, a camera) is answered with the cost and shown to him as a choice; it is never applied.

## Covers (Photo Booth, lesson 292)
- Every Hoodyz cover keeps the series bar (HOODYZ badge, ME + MY AI, the episode's label); the headline never repeats the label. Put the earlier covers side by side before the first sketch; the rest is `docs/rules-covers.md`. There is no repo-local `cover` skill.
- Lip sync reaches only faces that use `op`: test every face a speaker uses while talking (Photo Booth's 'blown' drew a fixed mouth; wrapped in the film, `life.py`).

## Continuity gate (Perfect Date v2.4)
- "QA passes" was claimed while the finale jumped: no gate measured camera scale, character position or arm pose between neighbouring frames, and the cold-viewer test at 4 fps cannot see a 1-frame snap.
- Run `perfect-date/v2/continuity.py video.mp4 --cuts <shot starts>`: per-frame change vs the median. Every spike must be a declared cut or impact; anything else (zoom snap, x snap, arm pose snap, overlay drawn over a character) fails.
- Reused v1 shots (`R.sNN`) draw at their own zoom/pose: when a new shot follows one, ease zoom, position and pose across the join, never snap. Draw dust/FX BEFORE the character, never after.
