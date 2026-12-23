# E05 *Mentioned*: lessons that apply before any scene is drawn (CLAUDE.md rule 1), 22 Dec 2026

Sources:

- `docs/lessons.md` (line numbers as of `5831e0e8`, the last commit that touched it);
- concept v4: D3, D15, D23, D33 (G1), D36 (L10), D45 / N12, D53, D79, D81, **D88 (2), (3), (6)**; §2 G1; §5 (the hall's
  machine: the TV over the glass door);
- `secrets-ledger-v1.md` S1, S2;
- `split/eyes-plan-v1.md` §5 (row 05/07: the watchers' two-shot and one glance), §8, §9–10;
- `split/split-hall-set-v1.md` (LOCKED), `split/ceo-office-set-v1.md` (LOCKED V1).

Hands, bubbles and legs have their own rules pages (`docs/rules-hands-and-phones.md`, `docs/rules-bubbles.md`,
`docs/rules-legs.md`) and are not repeated here. E05's hand jobs are named against the hands page's rows in the
concept (§ "Hand rows"); the one job with no row there is Don's hand on the neighbour's shoulder.

| Line | Lesson | What it means for E05 |
|---|---|---|
| 760 (141) | The 0:01 joke is a gate, not a hope | Named in the concept: frame 0–30, every mug in the hall jumps, Pam's mustard mug is already at her lips and stays still (G1 plant, D88 (6)). |
| 1252 (271) | A cold open is read only when its object never leaves the hand | Pam's mug stays in her hand, lifted, through the whole first second. Nothing else enters the frame in that second. |
| 1048, 1050 | The loop already held the cause: the film ends on a slam, let the first frame be its effect | The thump that makes the mugs jump at 0:01 is the last thump of the film (the stamp, beat 9). On a first viewing the cause is off screen; the joke (Pam's mug) does not need it. |
| 659 (74) | A strong loop ends on frame 0's exact shot | The last shot cuts back to frame 0's framing (the mugs and Pam), not to a new picture. |
| 819 (183) | A loop is a state: every object the film changes must be changed back on screen | Don keeps MENTIONED on his forehead to the end (N12). Frame 0 must not show Don, or the join reads as a jump. Frame 0 = the mugs and Pam only. Don's clean forehead in beat 2 on a rewatch is the open risk (concept, Open 9). |
| 271 | A narrative loop can beat a seamless one | The fallback if 183 bites: the loop as "again" (Pam's mug up again, never sipped), not a matched frame. |
| 19 | Loop through an action, never split a sentence across the join | No line runs over the seam. The thump is the join. |
| 104 | Cold open on the climax | Not taken as a rewind: E05 has no "earlier" card. The climax's *effect* (the mugs) opens; the climax itself (the forehead) comes at the end. |
| 305 | Small plants are 2–3× bigger and get their own beat | Pam's lifted mug at 0:01, and her mug lowered for the tap (beat 5), are G1's season plant (pays E18). Both read at 270 px: the mug big, mustard, by its handle. |
| 216 | Plants must be readable the first time | The MENTIONED stamp, the counter and Pam's tap are all first uses for the season (E07 and E18 call back to them). Each gets a close at full size once. |
| 592 | Two viewers making the same mistake is a staging fault (they took the stamp for what made the print) | The stamp's cause and effect are shown in one frame: the stamp on the forehead, then lifted, MENTIONED left on the skin. Never a cut from a stamp in the air to a mark. |
| 1740 | An arm in the middle of the frame needs its owner; the robot keeps its own hands (`ss14_stamp_owner`) | The robot holds the stamp with its own rig arm and round hand, the elbow 80–140°. No stray insert arm. When Don takes it, it is a hand-off (270). |
| 1240 (270) | A hand-off reads both ways unless the object leaves to its new owner | The stamp goes from the robot to Don and stays in Don's hand to the end. The robot's arm leaves the frame empty. |
| 187 | Fill the beat after a big stamp | After the forehead thump, no dead 1.5 s: the counter ticks, Don reads it (D79 faces), the watchers glance. |
| 248 | Stamps and props placed in screen space must be checked in every framing | MENTIONED is drawn on Don's head in the head's own transform (128), in every shot after beat 6, close-ups included. |
| 128 | Parent every prop to a body | The forehead mark, the FIND sticker on the neighbour, Pam's mug: each drawn inside its owner's transform, never in canvas coordinates. |
| 247 | A polish pass must not make a beat worse (a HIRED stamp cut in over a face) | The MENTIONED mark sits on the forehead only: brows and eyes stay clear. D79's Gemini faces (57 DIZZY, 99, 101, 98, 47) are painted with the mark already on, or the mark is laid over them in one place. Check every face cell. |
| 673, 726 (78, 110) | Every prop gets a timeline; one prop, one place | One table before the board: the stamp (robot → Don), the mark (from beat 6), the sticker (from beat 4), the contract, Pam's mug (lifted / lowered / lifted). |
| 734 (118) | One text at a time on a screen | The robot's face shows 0 RESULTS (beat 3), later the counter 0 → 1 (beat 7): never both. Ruby's ticker on the hall TV comes after the counter, not over it. |
| 727 (111) | A number that carries the story must read at 270 px | The counter's 0 → 1 is one big dark digit. "MENTIONS" small, the number big. |
| 486 | Characters act; labels don't | The 1 is not told by the counter alone: it happens to a body (MENTIONED on Don's forehead). The number confirms what the body already shows. |
| 660 (75) | A fact-check beats a label | The joke is the stamp the film planted (the robot's), not a caption. No narration card explains the forehead. |
| 593 | The payoff frame needs one thing to read | The forehead payoff is a close on Don with nothing else to read: no TV text, no counter in that frame. |
| 266 | One obvious object beats five small ones | The mugs at 0:01: three or four big mugs in the foreground, not a desk of small cups. |
| 896 (220) | Strips at 216 px can't carry small props | The mugs' jump, the stamp's rubber face and the sticker are judged at 540 too, and sized for the strip. |
| 744 (125) | Protect story props, not only faces | The stamp, the counter, the mugs and the sticker are declared with `of_set.protect()` and kept out of the dead zones. |
| 1834 (303) | LIVE gets captions, VIDEO gets bubbles | Ruby's ticker on the hall TV is LIVE (her show's caption, inside the TV picture only). Don's "Want to be found?" and the robot's line are VIDEO bubbles. The robot's 0 RESULTS and the counter are screen pictures, not lines. |
| 1227 (257) | Two spaces at every place change | The cut from the hall to the watchers (camera A at the office glass, from the hall side, D51) carries the hall as a still state in the glass or by sound; never a second action. |
| 714 (101), 524 (20) | A glance is not a turn; a story turn must be an action | Father's and the Client's one glance (eyes plan §5) carries no story turn: it is the reaction shot to the forehead. Nothing in the plot may hang on it. |
| — eyes plan §8–10 | The two-shot W is for E05/E07 (no twist); the eyes travel inside the white; the eyeline is never a view the watcher can't have | One two-shot through the glass, both watchers, ON (Don) → each other. No NOTICE/EVIDENCE/JUDGMENT cut (that is the twist device; D53: E05 has none). Their ON is Don's forehead, never the robot's 0 RESULTS or Pam's tap (ledger S1, S2: they don't know). |
| 511, 540 (13) | An action shot and a reaction shot per beat, with size and eyeline | Beats 3, 6, 7 have their reaction written (Sofía CU, Don's faces, the watchers). |
| 518 (17) | Reaction shots cost time; don't pay with the setup | If the cut runs long, the setup (the demo's 0 RESULTS) keeps its time; a reaction goes first (Sofía's cameo). |
| 191 | Push in 1.3–1.6× on reaction beats and punchlines | Push on the 0 RESULTS face, on the forehead, on Don reading the TV. |
| 1625, 1005 | Faults come from camera pushes; a move can cut a sign | Check each push at its peak frame: the TV's ticker, the counter, MENTIONED on the forehead whole or out (396). |
| 622 (55) | Catch an entrance mid-step | The neighbour comes through the glass door mid-step, not already standing. |
| 625 (58) | Ask whose thumb it is | Pam's tap and Don's press on the sticker in an insert show their sleeves (her purple, his vest). |
| 842 | A press is a fingertip | Pam's tap on the robot is a fingertip (`point`), never a thumb (a thumb reads "a like"). |
| 626 (59) | Props carry one job | The stamp says MENTIONED and nothing else; the contract is E04's one drawing; no new desk dressing beyond the mugs. |
| 1001 | A gag needs a different last picture than its first | The stamp's first picture: the robot's dry stamp on the page (blank). Last: MENTIONED on Don. |
| 829 (193) | The thing the meaning rests on is too small, cut off or not drawn | The 0 RESULTS face and the forehead are the two things E05 rests on: both in a close, both whole. |
| 767 (148) | A change of place needs its own shot | If the sale moves to the neighbour's shop (Open 3, option c), the shop needs its own establishing beat, which an L episode can't afford. |
| 1805 (300) | The first frame is ours | No Runway in E05 (asset plan). If one is added, it starts from our work frames. |
