# Word of Mouth: how the six episodes get made (process v1, 22 Dec)

> **Status 26 Dec: mostly history.** This was the plan for six films on one eight-beat skeleton. Five films are finished and none of them was made that
> way: see [`README.md`](README.md). The order of the next films is in [`next/README.md`](next/README.md), the story in
> [`concepts/wom-series-arc-concept-v2.md`](concepts/wom-series-arc-concept-v2.md). The way of working is `uptimez/series/production-process.md`.

| Section | Today |
|---|---|
| 1 | updated 26 Dec |
| 2, 3, 6 | **hold for #2-#6 only.** *Dr. Otto* (#1) was filmed from `scripts/wom-01-otto-script-v7.md`: no sting, no star wipe, no envelope, no sweet |
| 4 | holds: K1-K3 became D100, D97 and D101 |
| 5 | history, except the table of shared parts (updated) |
| 7 | holds |
| 8 | Tomas's picks: closed. Row 5 is still open for #2-#6 |

## 1. Where it stands

| Part | State (26 Dec) |
|---|---|
| Format, concepts, grill | done (F1-F6, W1-W7, G1-G6); the skeleton is loosened: Tomas wants no templated films |
| #1 *Dr. Otto* | finished, from script v7 |
| #3 *BAGELS* | script v1, stays after E08 in the order |
| #2 *Flora*, #4 *Golden Lion*, #5 *Found.*, #6 *Lucky Cat* | scripts v1, proposals; Vale's other clients, no date |
| Lines of #2-#6 | not picked: `wom-lines-v1.md` |
| Hands and rooms of #2-#6 | counted: `wom-orders-v1.md` (its #1 row is history) |

`wom_scenes.py` is the one source of the six v1 scripts, the lines and the orders. `wom_build.py` checks it and writes the pages; run it after a change, never
edit the pages. `wom_build.py validate` plants 12 faults and catches all 12 (run again 26 Dec). Its #1 is the old 18-shot script, not the film. It checks the
plan, not the drawings. Line times are estimates (2.6 words a second).

## 2. The six at a glance

| # | Place | Victim | 0:01 | Cuts by | Price | Ruby and the envelope |
|---|---|---|---|---|---|---|
| 1 Dr. Otto | E04 → E05 | the Client | Otto blinded by the smile | the star as an iris | the CRACK | tucks it away unseen |
| 2 Flora | E05 → E06 | Sofía | the rose bends back | match cuts on a shape | the sneeze | keeps it, returns the flowers |
| 3 BAGELS | E08 → Don Sells #3 | Mom | Vale pushes the baker's hand out | sound first | twelve bagels on one arm | peeks in |
| 4 GOLDEN LION | E09 → E10 | Don | the bill hits the shoe | whips, left = the past | pinned by his bill | counts it |
| 5 Found. | E11 → E12 | Pam | Pam's hand gives Vale his mic | backing out of a screen | cheek on the sticker | leaves her mic behind |
| 6 Lucky Cat | E12 → E13 | Ruby and Vale | the sponsor's card falls | one move, then a freeze | the cat falls on them | can't take it |

The last column is the series' own story: trust, taste, suspicion, counting, sacrifice, trap. The envelope grows and
their ease shrinks.

## 3. What the scripts change in the concepts, and why

| # | Concept said | Script does | Why |
|---|---|---|---|
| C1 | #3, #5, #6: the first joke came after the 1.8 s sting (about 2.8 s, 3.5 s, and a dust brush) | **the first joke happens inside the sting**, and plants the episode's own ending | the 0:01 rule. G2's limit is untouched: only #1 and #4 have a cold open |
| C2 | #1: every scene ends in a full white frame | **the star shape opens onto the next scene**; no white frame | white flashes read as a fault (lessons 114 and 157) |
| C3 | #1: opens on black, sound first | **a dark-blue surgery with both people readable** | frame 0 must be a complete picture, and no gag rests on sound |
| C4 | #4: the rewind sits between the price and the sting | price → sting → rewind | keeps the cold open at 1.2 s (G2) |
| C5 | #5: four passers-by with a lost dog, shoe, keys, frame | **Flora, Otto and Benny with an empty pot, case and tray** | no invented crowd; the three are Word of Mouth's own first customers |
| C6 | #5: Ruby leaves her mic on the table | **she stands it in her coffee** | it explains why the mic is in a mug the next time |
| C7 | #6: the cat falls indoors, then lights up outside over Pam | **Pam comes back for her mug and the fallen cat lights over all three** | one sign can't be in two places. It lights, dies and lights with Pam, so the rule reads on mute |
| C8 | #2: Sofía stands in the "Sell her." shot | **she is out of the frame**; the Client shows the FLOWERS tag first | "her" can only be Flora |

## 4. Clashes with the season plan

| # | Clash | Recommended |
|---|---|---|
| K1 | **#3 and the AI bagel chain's AI-1 are the same scene:** Vale sells Benny an ad, both after E08 | **#3 becomes AI-1.** "The hole is the best part" is already the seed of AI-2, the empty dome. One insert fewer |
| K2 | #4 comes after The Ad, where Vale replaces Ruby with AI Ruby for $99. They can't be carefree partners afterwards | Kept in place and used: in #4 she counts the money for the first time, and her sparkle comes late |
| K3 | #5: Ruby and Vale see 0 RESULTS, so they learn that FIND finds nothing (S1). The ledger gives that to Pam, Sofía and the robot | Accept and add a ledger row: they know from #5 and stay quiet because it pays |
| K4 | #6: the neon over the bench is E12's and must hang in E13 | The cat that falls is a second sign, over the door; hung again by E13 |
| K5 | #5's sale by Sofía sits next to her three Sofía Sells inserts | It doesn't count as one of the three; her sheet stays at 0 |
| K7 | More from the canon review (the dome, E10's rope, Mom's count, STORYLINE's missing people) | see `wom-canon-review-v1.md` |
| K6 | #4 hints that Father knows Ruby before the E11 reveal | Keep the look at the phone: nobody in the story notices. If a cold viewer says "they work together", cut to a plain nod |

## 5. The order of work

### Step A: once for all six
1. **Tomas: scripts and lines** (stop 1), all six together, because the lines share one rhythm.
2. **Voices** (stop 2): only Flora has none yet (26 Dec); the others are in `README.md`. The real take lengths replace the estimates in `wom_scenes.py`.
3. **Shared parts, each a still sheet first:**

| Part | Used in | Exists? |
|---|---|---|
| Vale's sting with a slot for the gag and a card per sponsor | all | rough v1 (`wom_sting_v1.py`), used in no finished film. *Be My Guest* opens the podcast its own way (`wom_guest_cut_v7.py`) |
| DOWNTIME's table | #1, #3, #4, #5 | yes: `location-pack/art/02_Downtime.png`; the studio panel moves out of frame |
| The envelope in six thicknesses, and its hand-off | all | no: one prop sheet |
| Handshake sheet | #1, #3, #6 | no: one Gemini order |
| Vale: phone at his ear, the shoulder brush | #1–#6 | **yes**: *Get Me This Client* (`wom_00_cut_v5.py`) |
| The Client on the phone, "Sell him." | #2, #4, #5 | in the dentist's chair only: *Dr. Otto* 6e (`wom_01_cut_v2.py`); standing: no |
| Split picture, office TV, sparkle | #1–#6 | yes |

4. **Clean the badges** off the Client, Pam and Don sheets (orders 22–24) before any of their shots.

### Step B: episode by episode, in story order
(History: #1, the pilot, is finished without the sting and the table.)

| Stage | Output | Pass | Stop |
|---|---|---|---|
| B1 Orders | Gemini paints from `wom-orders-v1.md`, one work frame per request, the rig's hands drawn in | hand unchanged elsewhere, badge-free | — |
| B2 Layouts | one still per shot at full size and 270 px | faces and props out of the app's zones; every person whole; no empty three-quarters | **Tomas: "tinka"** |
| B3 Motion test | the one risky moment (section 6) | cold viewers | — |
| B4 Board + mute test | all stills in order | 4 of the script's 5 beats, two viewers | — |
| B5 Animation → rough cut with sound | the film at 540 | hands, bubbles, mouths, seam, mix: each its own check | **Tomas** |
| B6 Master, cover, close | 1080, cover, lessons; the next episode starts from them | full QA | **Tomas** |

While #1 is in B5, #2's orders and layouts can start. #5 and #6 wait for the E11 and E12 sets.

**Budgets:** scripts 3 versions, layouts 2, motion test 3, film 4, two outside reviews. The same moment misread after two
fixes: change the cut, not the drawing.

## 6. The one risky moment in each film

| # | Test | Question to a cold viewer | If it fails |
|---|---|---|---|
| 1 | the star opening from smile to scene, twice | "How did we get to the next place?" | plain cuts, the star only on the smiles |
| 2 | the sneeze, bouquet to bare stems | "What happened to the flowers?" | a longer twitch before it, more petals on the Client |
| 3 | the stack at 2, 6, 12 bagels and the door | "Why does she turn sideways?" | one lean, then straight to the full arm |
| 4 | bill → sting → three whips left | "Is this before or after?" | the office clock runs backwards in the whip |
| 5 | the glass: kiss and cheek | "Who did the work? Who got the thanks?" | the sticker moves lower, so her face shows beside it |
| 6 | Pam near: lit; away: dark; back: lit | "What switches the cat on?" | hold each state longer and cut the Bigger beat |

#6 also needs one rail plate (door, bar, booth) built in depth layers. If the rail looks like sliding cardboard, use three
fixed frames and hide the joins behind a pillar.

## 7. Lessons applied (`docs/lessons.md`)

| Lesson | Line | Where |
|---|---|---|
| Frame 0 is the thumbnail, never a flash | 326 | #1 opening, every frame 0 |
| A white flash reads as a broken frame | 730, 782 | C2 |
| Never invent a cast for a crowd | 1061 | C5 |
| A match cut matches the shot, not a point | 1592 | #2, every join |
| A whip blur can erase the action | 1140 | #4: the shoe and the bill are never inside a blur |
| A rewind keeps the episode's palette | 446 | #4: burgundy whips, no glitch colours |
| A hold is a pause | 1183 | #6: the freeze is 0.8 s, not longer |
| A cold open reads only if its object never leaves the hand | 1252 | #4: the bill runs from Don's folder |
| A cause needs a shape, a duration and a trace | 1652 | #6: the light going out; #2: the petals |

## 8. Tomas's picks (22 Dec, /grill-me)

| # | Decision | Pick |
|---|---|---|
| 1 | #3 and AI-1 | one film (D100) |
| 2 | The first joke in #3, #5, #6 | inside Vale's opening, by 0.9 s |
| 3 | Ruby and Vale after #5 | they know FIND finds nothing and stay quiet (D101) |
| 4 | The last image of #6 | Pam comes back for her mug and the fallen cat lights up; freeze |
| 5 | The lines | **open for #2-#6: Tomas marks `wom-lines-v1.md` himself.** No voices before that; stills don't wait. #1's are closed (script v7) |

Settled by existing rules, not asked: the queue in #5 is Flora, Otto and Benny (use the characters we have; no invented
crowd). Ruby's bright teeth are a one-off sparkle; her rig doesn't change.


## Library first (Tomas, 27 Dec)
Before a pose, hand or arm is drawn or taken from a rig: look in the pose libraries (`characters/ruby_library`, `ruby_library_v2`, the other cast libraries) and tell Tomas what was found. On every still check that each hand belongs to its arm: a hand at one's own mouth has its palm to oneself, its back to the viewer. A whole arm with its hand may be mirrored (it becomes the other arm); a hand turned over on its own arm may not (animator lessons 316, 317). Look in `runway/reusable/` too: Ruby talking is there as a moving take (`ruby-talk`).

## A story prop's path (Tomas, 27 Dec)
Before the stills, write one line for each story prop: where it is, what moves it, where it is next, and what stays changed after it. *Toothgate*: whole bagel, he pulls, CRACK, the tooth in the bagel, the gap in his teeth to the end.
