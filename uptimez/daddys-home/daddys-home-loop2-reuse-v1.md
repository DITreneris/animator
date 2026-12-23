# Daddy's Home, loop 2 "find my money": what loop 1 already solved (v1, 23 Dec)

Loop 1 is closed at v10 (46.9 s, 1080). This page is the start of loop 2: use these first, draw new only what is in the last list. Loop 2 shots are named as in `daddys-home-script-v2.md`; the 540 test cut and the board are from 22 Dec.

## Taken as it is

| Job | Where | Loop 2 shots |
|---|---|---|
| The office, daylight, the throne, 9:16 cameras | `src/dh_office.py` (`room`, `CAMS`) | every shot in the room |
| People onto their marks, hands by shot | `src/dh_loop1.py` (`frame`, `SETUP`, `OFF`) | the pattern for a `dh_loop2.py` |
| Gemini hands on the rigs | `src/dh_gem_hands.py`, `gem_hands/` | Don, Mom, Sofía, Pam; Father's two tablet hands |
| Don's 90 faces, Mom's 80 faces and hands | `src/dh_don_faces.py`; uptimez libraries | the zip, "I didn't steal anything!", the freeze |
| Bubbles | `src/dh_loop1_say.py` (`PLACE`, `CHECKS`) | every line |
| Bow, front walk, blow, round sleeves, lips, the robot's mouth | `src/acting.py` (uptimez `docs/acting-v1.md`) | below |
| Joining, sound, one gain, the 540 and 1080 files | `src/dh_loop1_v2.py` (`Cut`, `sound`, `join`; `ceil` starts and the assert) | the whole loop |
| Runway takes over our own drawing | uptimez `src/gags.py`, `docs/gags-library-v1.md` | only if a gag is bought |

## Where the new acting could go (Claude's draft, Tomas has not picked)

| Shot | Old film (from the script, not yet checked on the frames) | With `acting.py` |
|---|---|---|
| 9.1b, 9.2 the guards step apart | two boards slide | `rocked` a half step each, one two drawings late |
| 9.2' Father's one slow step | he slides | `rocked`, slower than `WALK`, no arm swing: he is calm |
| 9.4, 9.4' "Approved.", Don sinks | the arm only | Don's body goes down with the smile; the thumb stays up |
| 9.5, 9.5' "Welcome... majority shareholder." | the smile stands still | `loud` into the robot's `talk` |
| 10.1–10.4a' Father's three lines | the "talk" face | `code` with `iwry_mouths` on his own rig (his close-up in loop 1: `dh_loop1_talk.father_mouth`) |
| 8.3 Mom zips him up | sleeve and fist | `squashed` on Don as the zip stops |
| 10.5b–10.6d Don hides the price tag | poses swapped | wind-up and overshoot on each throw; the hip leads |

## Before the first video (lesson 310)

1. A table of all lines and what moves each mouth. No empty cell.
2. A table of all held things and the painted hand that grips each one, looked at in pairs at full size.
3. Everyone who works or arrives: does the hip move?
4. Does the story need time to pass? Show it.
5. The first and last drawing of every shot on one sheet.
6. The first joke by 0:01, physical (loop 2: Don's jump).

## Not solved yet

- Frame 0, the price tag, and the push-in on FOUND that must land on it exactly.
- Father and the two guards in the office's own light and scale, at the glass door.
- The robot's viewfinder view (green box, FOUND) in the canon room.
- Gemini hands: Father standing, the guards in `guard_clasp`, Don's shaking thumb, Don's palms at the crown.
