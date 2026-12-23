# Brief for the six "Word of Mouth" episode concepts (22 Dec)

You are writing episode concepts for **Word of Mouth**, a spin-off inside UptimeZ season 2 ("On the House"): Ruby (TV
morning-show host) and Mr. Vale (ad man, her friend) turn one local business after another into money. Tomas (the
creator) wants six concepts, and he wants them **not templated: the cold opens and the cuts must move** — each episode
must open and cut differently, while keeping the format.

## Read first (all paths under /home/claude/repo/uptimez/)
- `CLAUDE.md` (series rules, gates G0–G6, canon in five lines) and `STORYLINE.md` (canon).
- `season-2/season-2-concept-v4.md` (the season, decisions D1–D93; read D24, D39, D41, D61, D64, D74, D81, D85–D93).
- `season-2/characters/new-faces-v1.md`, `season-2/characters/new-faces-season-map-v1.md` (Benny the baker, Dr. Otto
  the dentist, Flora the florist, Mr. Vale; R1–R6).
- `season-2/episodes/act-1-concepts-index-v2.md` (where E01–E09 stand).
- `season-2/episodes/inserts/word-of-mouth/word-of-mouth-spinoff-v1.md` (the FORMAT, decisions F1–F6),
  `word-of-mouth-concept-v2.md` and `word-of-mouth-script-v1.md` (episode 1, Otto, already scripted: the model).
- `season-2/location-pack/dentist/dentist-set-grill-v1.md` (Otto's set and gags).

## The format (decided by Tomas; keep it)
- F1: one 8-beat skeleton every time, a new target: Ruby tries the product → calls Vale → the deal → the ad on Ruby's
  show → a victim swallows the ad → pays a physical price → "Sell him/her." to Don → the envelope between Ruby and
  Vale, **thicker every episode**. F6: beat 0 = Vale's podcast sting ("Today's sponsor:" + the target's sign), 1.5–2 s.
- F2: the victim rotates, each through their own weakness: the Client (in love with Ruby), Sofía (naive about ads, but
  sharp at work: never fakes a record), Pam (can be talked round), Don (greedy), etc. Other cast: Mom, Father, the robot.
- F3: order: 1 Otto (between E04 and E05) → 2 Flora (before E06) → 3 Benny (before E08, the Premium sale) → 4 Golden
  Lion (Father's club, Act II) → 5 UptimeZ itself → 6 Pam-Cat (after Don renames the club).
- F4: the Client always gives Don the order "Sell him/her." F5: the Client learns of the target from the ad on TV.
- ~28–30 s, 9:16, works on mute, first physical joke by 0:01, the sparkle (✨, one "ting") is the signature effect.

## The anti-template rule (Tomas's ask — the point of this job)
The skeleton is the *story*; the *execution* must change every episode. For each concept, choose and name:
1. **The cold open device** (what the first 1–2 s look like): never the same as another episode's. Ideas to draw from:
   a match cut from the last episode's envelope, opening inside the product (POV), opening on the victim's price first
   and rewinding, opening mid-ad, opening on the sponsor card falling, a split-screen race, a single long push, a
   freeze-frame "how did we get here", a sound-led open in black, etc. Episode 1's open is "the sparkle blinds Otto".
2. **The cutting device** (how scenes join): match cuts, whip pans, the sparkle as a wipe, J-cuts by sound, a single
   continuous move, a phone-screen frame that zooms out to the next scene, split screens, smash cuts, etc.
   Episode 1 cuts plainly scene to scene: do not repeat that.
3. **How the beats are bent**: at least one beat compressed, merged or turned (e.g. the deal happens on air; the victim
   is shown first; Vale calls Ruby instead), so no two episodes read beat-for-beat the same. Say which beat you bend.
4. **The physical price** and **the envelope's variation** (it is thicker each time; how is it handed over this time?).

## Canon points to respect or flag (do not silently break)
- D74: Ruby secretly takes orders from Father (S12). The Golden Lion episode must not reveal it outright before E11.
- D87: once Don runs the club (from ~E10), Don's sale tags pass to Sofía. F4 says the Client orders Don: for episodes
  5 and 6 say who actually makes the sale and flag the conflict for Tomas.
- D81: no badges; shop signs are one picture + one word (FLOWERS, BAGELS, DENTIST). No real brands.
- The robot is technically true in every statement. Don is sincere. Father is calm, never funny on purpose.
- Load rule: one A gag and at most one B per episode.
- Reuse first (D93): name existing sets/props/modules you use; anything new names two uses.

## Output (one file per concept, English, markdown)
`season-2/episodes/inserts/word-of-mouth/concepts/wom-0N-<target>-concept-v1.md`, each with:
1. Title, place in the season, target, victim + weakness, the physical price, the envelope variation.
2. Logline (2 sentences). 3. G0 check (wants, mechanism, iconic image, status, 0:01 physical joke, loop).
4. **Variety card**: cold open device / cutting device / bent beat / what is new versus every other WoM episode.
5. Beat table (~30 s): #, seconds, picture (action → reaction), the device used at the cut.
6. Proposed lines only, marked ▸ (none are picked; keep it working on mute).
7. Reuse table (sets, props, modules) and what is new. 8. Canon flags and open questions for Tomas.
Keep each file under ~150 lines. Do not build, render or commit anything. Do not edit any other file.
