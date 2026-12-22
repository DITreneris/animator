# Season 2 · The eyes plan v1 (21 Dec 2026)

**Why.** The E04 twist proof (`episodes/04-first-contract/e04_twist_proof_v1.py`, cold test 21 Dec, two viewers) read
3-3.5 of 5 beats. The beat that failed is the device itself: **"he saw it"**. Both viewers: "I can't confirm he is
looking at her"; "frames 6 and 7 are the same, his reaction never lands". D66 says his face doesn't move. So his
**eyes** must.

**Measured cause.** Father's pupils travel `dh_cast.LOOK_GAIN = 4` rig units inside an eye 10 wide, under a lid that
covers its top half (`FATHER_LID` 9.5). In the reaction framing (camera A, Father s 0.28): 1 unit = 1.79 px at 1080,
so the look moves the pupil **7 px at 1080, about 2 px in the feed**. Nothing reads. Precedent: *Office Noir 5*
raised it to 6.5 for one shot (`on5_board_b05.py`).

## 1. The rule: the face holds, the eyes travel

Every reaction through the glass (D51) is three eye states, with the face (brows, mouth) unchanged:

| State | What the eyes do | Why |
|---|---|---|
| **ON** | on the action, in the action's screen direction (§2) | ties him to what we just saw |
| **TO** | to the consequence: the thing the twist is about (the puddle, the blank sheet, the portrait, the screen) | proves he understood, not only looked |
| **BACK** | back to the person, held; one slow blink allowed | the verdict: this is the "face doesn't move" beat |

A reaction is at least two drawings (ON → TO, or ON → BACK) and never two identical ones. A blink is a lid
change, not a face change.

## 2. Screen direction (one for the whole season)

In shot 1 (the hall) the action is **screen left of the office glass**; in shot 2 (camera A at the glass) the
action is **off screen left, in front of the glass**. So ON looks **screen left and a little down**; TO looks
**down left** (things fall to the floor or sit on a desk). Every twist that uses the glass keeps this; a twist that
needs the other side flips both shots.

## 3. Readability numbers (gate, measured on the drawn frame)

| Check | Pass |
|---|---|
| pupil centre off the eye centre | ≥ 40 % of the eye's half-width, ≥ 4 px on the 270 px tile |
| eye white visible on the side away from the look | yes, ≥ 3 px at 270 |
| lid for a look beat | raised to show the pupil whole (Father's `FATHER_LID` opt-in), the face's line kept |
| two reaction drawings | pupil positions differ ≥ 4 px at 270 |

Father: `LOOK_GAIN` 6.5 and the lid at ~7 meet the first two (to measure). The Client, Pam and Sofía are measured
the same way before their library rows are drawn. Opt-in only: films already approved don't change.

## 4. The link shot (the second fix from the cold test)

A cold viewer must see watcher and watched together once. Each twist has **one over-the-shoulder frame**: camera A,
the watched person's back and hair soft in the foreground screen left (cut by the frame edge), the watcher behind
the glass, his eyes ON her. It replaces neither shot; it sits between them (or is shot 2's first drawing).

## 5. Per twist

| Ep | Watcher | Watched | ON | TO (the consequence) | BACK / verdict | Set |
|---|---|---|---|---|---|---|
| 04 | Father | Sofía's spoon flick | Sofía | the coffee splash on the floor | Sofía, slow blink: no hire | hall + glass |
| 06 | the Client | Sofía hands the sheet back blank | Sofía | the blank page in Don's hand | Sofía: he keeps it | hall + glass |
| 09 | Father | Don plays Father, bows, selfie with his promo standee (D92) | Don | the standee | Don: the keys (E10) | hall + glass |
| 11 | Sofía | Father's LIVE CALL gives Ruby orders | the screen | Father's hand / the call band | Father; she says nothing | club (not glass): same three states, the action screen right |
| 14 | Pam | the Client shadowboxes at the TV | the Client | the TV | the Client: she bets (E16) | V1 + hall |
| 15 | Sofía | Ruby's live smile cools | Ruby | Ruby's face off camera | Ruby: silence | CEO office V1 |
| 07 | Father (no twist; D92: watchers only where the look leads to a decision) | Pam's finger on the laptop | the action | — | he taps it himself | hall + glass |

## 6. What the reaction library becomes (D59 revised)

Per watcher: **the face set × three eye states**, not four faces. Father: hard, low, brow (one face move, kept rare)
× ON / TO / BACK + blink. The Client: 4 faces × ON / TO / BACK. Pam and Sofía: one "I saw it" face each × ON / TO /
BACK. Drawn at the locked framing (`reaction_glass_v2.py`), measured by §3.

## 7. Order of work

1. **Eye test sheet**: Father at camera A, three variants side by side at 270 px: (a) pupils only, gain 6.5; (b) gain
   6.5 + lid raised; (c) (b) + head turned 4° toward the action. Two cold viewers: "where is he looking, and at what?"
2. **E04 proof v2** with the picked variant: ON → link shot → TO → BACK, plus the cold-test fixes (the splash from
   the cup's rim at the flick, bigger, no dashed line; the flick below the shoulder). Three cold viewers.
3. If 4 of 5: write the eye states into the reaction library rows (§6) and the hand-off to E05-E15.

## 8. After the eye tests (21 Dec)

- **Test v1** (`eyes_test_v1.py`, variants 0 / a / b / c): in the two-shot (camera A) no variant reaches the 4 px
  gate on the 270 px tile (max ~3.3 px: the eye is too small at that size). Close up, a, b and c all read; **b**
  (pupils travel 6.5, lid up) is clearest. c (head turned) leaves a seam at the collar: dropped. TO hardly differs
  from ON (the lid hides the vertical).
- **Tomas on v1:** "DAD tarsi kabo viršuje": the mark put his head against the raised blinds' bar (~200) with the
  feet free above the sill. **Test v2** (`eyes_test_v2.py`): marks lowered to head 238 (24 units of air), feet behind
  the sill. Close-up C: 5.5-6.6 px, passes.
- **Decided:** the reaction is the watcher's **single close-up through the glass (C)**; the two-shot (W) is for the
  situation and E05/E07. Eyes variant b.
- **Outside review (pasted 21 Dec), triaged:** taken: C 15 % closer; more vertical travel with white kept under the
  pupil (Father C TO touches the lower lid); the Client's iris darker and the blinds' lines lighter, opt-in, this
  framing only; saccades of 2 frames, no ease. Not taken: whites brighter (already pure white); outlines darker
  (one ink for the series); **Father's brow in BACK** (D66: his face doesn't move; lids only); **the Client
  nervous** (canon: not an idiot; D63: he understands and later hands her the throne): his reaction is "he got it".
  Father: no blink.

## 9. The E04 motion tests (21 Dec): the device is a cut, not the eyes

| Test | Change | "He saw it" (3 cold viewers) |
|---|---|---|
| v1 (`e04_motion_test_v1.py`) | close-up, pupil gain 6.5 | implied 3/3; his ON/BACK read as looking RIGHT: the pupil left the white and merged with the outline |
| v2 (`e04_motion_test_v2.py`) | pupil kept inside the white (travel 3.2), camera z 12, hands (his canon ring) out of frame | yes 1/3: each viewer read a different direction; ON and BACK, one drawing, read as two |
| v3 (`e04_motion_test_v3.py`) | **the eyeline cut: him (ON) -> what he sees through the glass -> him (BACK)**; the coffee a stream | **3/3**: "the cut order says so"; whose situation: "his, he goes from not seeing to knowing" |
| v4 (`e04_motion_test_v4.py`) | v3's shared faults fixed: the eyeline shows the floor only (his office is behind her: no front view of her), a short low arc, the hall camera closer | not re-tested (Tomas: "sutvarkom, commit and push") |

**Season rule (replaces §6's library-first plan):** every twist through the glass is **three shots**: the watcher's
close-up through the glass (ON) -> **his eyeline: what he sees, framed by the window** (the consequence: TO) -> the
watcher's close-up (BACK, held). The eyes only confirm direction; the cut carries "he saw it". The reaction
library becomes: per watcher, ON and BACK close-ups (eyes variant b, pupils inside the white); per twist, one
eyeline shot. The eyeline is framed from where the watcher stands: never a view the watcher can't have.
**The eyeline holds the consequence AND a piece of the person** (Tomas 21 Dec: "gali likti truputis jos, vieno
objekto neužteks"): never one object alone. The thing the twist is about (the splash, the blank page, the portrait,
the screen) plus enough of the one who did it to know her: a sleeve and the spoon, a hand on the sheet, the back of a
head. Her face is not needed, and not shown when the watcher couldn't see it.

## 10. The cut's canon: ACTION -> NOTICE -> EVIDENCE -> JUDGMENT (outside review of v4, 21 Dec; v5)

`e04_motion_test_v5.py`, 4.5 s, hard cuts, no camera moves, no sound effect on his reaction, silence after the splash:
ACTION (wide: she does it) -> NOTICE (his close-up: on her, then the pupils drop to the consequence in 4 frames, a
held beat) -> EVIDENCE (his eyeline through the window, 0.8 s: the consequence centred, a piece of her framed on
purpose) -> JUDGMENT (his close-up: still down, the pupils back to her in 4 frames, then the upper lids 12 % lower and
held). The second close-up is never a copy of the first. Lids only: D66 (brows and mouth still).
**v5 cold test (21 Dec, 3 viewers): PASS.** "He saw it" 3/3 ("his pupils drop to the floor, we get the insert, then
his eyes come back up to her"); the change in him 3/3 (the lids: "he's quietly writing her off"); whose situation:
his 3/3. Shared notes: (1) two of three read his first close-up's pupils as pointing RIGHT; the drawn frame has both
pupils LEFT with a band of white (checked on the pixels): at the 270 px tile the eye is ~8 px and the viewers' read
is unreliable there, so the direction is checked by a person on a phone; (2) the hand and spoon in the eyeline enter
from the edge and read "a loose hand" (2/3): show more of her arm or her shoulder in the next eyeline; (3) the
coffee's cause (the spoon striking the cup) isn't seen (2/3).
