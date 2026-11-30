# Office Noir 5: the talking board. Lessons to apply (v1, 29 Nov)

Collected from `../docs/lessons.md` (line numbers as of 29 Nov), `uptimez/CLAUDE.md`, the canon repo and Noir 2–4's files, before any frame is drawn. Nothing below is built yet.

## Decided already (Tomas, 29 Nov)

- The talking board is a fixed stop: sketch frames cut to the real takes, shown to two or three people with sound, one question: "what's funny at the end?"
- Narration A; the length stays 79.0 s until the board shows where it drags.
- Script v4 is the plan; `on5_timing_v1.json` is the timing.

## One change to the order (found while collecting)

Process v2 put the talking board (2.5) before the look sheets (3). Two lessons say that cannot hold for new looks:

- **line 690 (rule 86):** a new view of a character goes on a sheet beside the old one before it goes into a film. Noir 3's v1 was "drawn from nothing and put straight into the animatic" (line 685); Tomas: "1/10", and all of it was thrown away.
- **lines 748 and 764 (rules 129, 145):** a stand-in pose is not a shot; it survives to the rough cut because the line carries it.

So: **the three new looks get a sheet first** (Mom as agent and as granny; Santa Don; the cop with the beard), then the board is drawn with real rigs. Sets may stay sketch-level on the board. Process v2's table should read: 3a new looks → 2.5 talking board → 3b sets and props.

## What "sketch-level" means here

| Part | On the talking board | Why |
|---|---|---|
| Cast | the real rigs at series scale (`fs_set4.HOME`: Don 0.60, Sofía 0.47, Pam 0.50), in the shot's key pose | rule 86; Don tallest and widest (canon) |
| New looks | from their approved sheets only | rule 86 |
| Sets | existing ones as built (`alley_on5`, `on4_street`, `on4_club`); new places as flat planes with **one light each** and a lit wall behind every figure | lines 611, 614 (rules 47, 50) |
| Hands | the row from `office-noir-5-hand-jobs-v1.md`; pending rows drawn after their silhouette test, until then the hand is `quiet` and the prop is shown beside it with a note on the frame | rules page, section 0 |
| Motion | none: one key frame per shot; two where a gag has two states (the pop 1.1/1.2, the swap 5.4, the three swings 5.10, the topple 5.6/5.7) | line 893 (rule 217) |
| Words | narration as typewriter cards at the top (`on3_animatic._card`); spoken lines as bubbles through `speech.draw`, checked by `speech_gate.check` | lines 568, 610 (rules 33, 46); CLAUDE.md G5 |
| Sound | the nine takes at their times; only the sounds a joke needs: the umbrella's pop, the trumpet and its dive, the cap's pop, the whistle that stops the music, the keys' jingle, rain | process v2, rule 6 |

## Rules for the frames

| Source | Rule | For this board |
|---|---|---|
| line 760 (rule 141) | the 0:01 joke is a gate | frames 1.1 and 1.2 are drawn first and looked at alone: agent, pop, granny |
| lines 524, 714 (rules 20, 101) | a turn is an action, not a glance | Father's eyes (5.7, 5.10) are the only glances kept; each has a hold and a head that does not move, and each is a direct question for the viewers |
| line 620 | reactions face their target | Sofía to Mom on the run; Don to Father in 6.7; nobody to the lens except Pam's wink |
| line 618 (rule 51) | test the whole board | two cold agents on the full sheet with the loop question, as well as the people with sound |
| line 719 (rule 106) | direct questions after the open prompt | the eleven questions of script v4 |
| line 629 (rule 62) | the blocking test | the interrogation (6.1–6.7): where the chair, the lamp, the booth and Father are, before its frames are drawn |
| line 458 | measured lines set the timeline | already done: `on5_timing_v1.json` |
| CLAUDE.md G3 | faces and story props out of the dead zones (y > 720; x > 470 between y 380 and 860) | the keys, the glasses, the phone, the cap, the coin |
| CLAUDE.md | stills as PNG before any render; six frames opened at full size | the board sheet goes to Tomas before it is cut to the takes |
| canon | no prop over a face | the beard below the mouth; the umbrella off Mom's face outside the switch |

## Reuse

| What | File |
|---|---|
| Mom's noir rig | `src/mom_on.py`, `src/mom_on3.py` (Noir 1 and 3) |
| Sofía, the shadow figures | `src/noir2_cast.py` |
| Pam-Cat, Don the cop, the club's cast | `src/on4_cast.py` |
| The Client, Father | `src/cast_on3.py`, Noir 4's booth cast (`on4_scenes` P) |
| Cards, bubbles | `on3_animatic._card`, `src/speech.py`, `src/speech_gate.py` |
| The cut to the takes | `on4_voices._mp4`'s pattern, with frames in place of text cards |

## Order of work

1. This sheet to Tomas.
2. Look sheets, each as a PNG beside the existing look at one scale: Mom (agent, granny, the switch); Santa Don; the cop with the beard.
3. Frames 1.1 and 1.2 alone (the 0:01 gate), as PNG.
4. The blocking sheet for the interrogation.
5. The whole board as a sheet (PNG) to Tomas; two cold agents.
6. The cut to the takes: the talking board, to Tomas for his two or three people.
