# Word of Mouth: *The Wrong Floor*, the finale · plan v1 (24 Dec 2026)

> **Superseded in part by `5-the-wrong-floor-v2.md`** (his pick, 24 Dec 09:40: both secrets in the finale). Continuity, asset paths and voices below still hold.

Paper only. **His** = Tomas said it; all else is a proposal. `CtM` = *Coming to the Meeting*, `BB` = *The Big Bang*; E16 to E18 are season 2's. `arc v2` = `WM/concepts/wom-series-arc-concept-v2.md`, `ledger` = `season-2/secrets-ledger-v1.md`. Paths from `uptimez/`; `WM/` = `season-2/episodes/inserts/word-of-mouth/`, `CH/` = `season-2/characters/`.

## 1. One line, and why now
**The sixth floor blows up; on the fifth, right under it, the man it was meant for goes on waving.**
**Before:** *The Fifth Floor* tells us whose daughter Zoe is. **Hands on:** nothing. It closes the arc and the house's question: why is it falling down?

**Why kill him then and pay him now? "It missed, so now he pays."** In pictures: smoke above, Cain waving below; the bag itself is in "Follow the Money". Cain says yes to everyone (the ad), so his yes to Father was worth nothing. Killing was the cheap way; the bag in *Follow the Money* is what the miss cost.

## 2. Wants, status, first joke, loop
- Father wants it done quietly. Cain wants to be seen. Zoe wants men in suits to leave her father alone.
- **Status:** the man who controls everything was beaten by a waitress who did not look up from her phone.
- **0:01, physical:** the window above Cain blows out; soot drops into his hair; he keeps waving.
- **Loop:** Vale cuts the evidence, and his screen is back on Cain waving, before the blast: frame 0.

## 3. Shots, 25.2 s (revised 24 Dec, 09:18: 13 shots -> 11)

Out: the bag at Father's shoes with "Now we pay him." and the two held pictures from *Coming to the Meeting*. Three times and places in one short were too many. Why he pays now is already said in "Follow the Money" (his lines "Talk to him." "Be polite."): after a bomb, "polite" is the joke. The guard's sunglasses with the 6 carry the jump back on their own.

| # | s | Picture | Line | Asset |
|---|---|---|---|---|
| 1 | 2.4 | Outside, day. Cain in his purple bathrobe at a 5th-floor window, waving at the street. At 0.4 s the pane right above him blows; soot into the hair. He waves on | none | wall and pane: `src/bb_ext101.py`, `bb_establish.blown_pane` (new close camera); Cain **NEW** (N1) |
| 2 | 2.4 | Roof, BB's last picture, framed on Father alone, smoke behind | FATHER "Rest in peace." | `src/bb_terrace102.py`; `src/bb_voices/takes/10.2_father_C.wav` |
| 3 | 1.8 | **The reveal.** Over the rail, straight down: the black hole pouring smoke, and in the window under it Cain, smiling up, waving | CAIN "Yes!" | code as 1; **NEW** (N1, second pose); `WM/voices_cain/yes2.wav` |
| 4 | 2.4 | Father; behind him a guard, hands folded, the smoke rising | GUARD "Clear." | Father: T0 in `src/tr_set.py`; guard and clasp: `coming-to-the-meeting/gemini/guard_clasp_cut.png`; `src/ctm_voices/3.6_guard_A.wav` |
| 5 | 3.8 | Close on Father. His lids go down. A pause between the two lines | FATHER "I said..." / **"Five."** (his) | as 4; new takes |
| 6 | 1.4 | The guard's sunglasses, very close: a lit **6** in each lens | none | code on the guard's head |
| 7 | 4.0 | Earlier, by day: the lobby. Zoe waits for the lift, cup and phone; the guard leans over her. She does not look up | GUARD "Cain. Which floor?" / ZOE "Six." | lobby: `src/bld_rooms.py`; guard: his bow in CtM 3.2b (`GUARD32_LEAN`); Zoe **NEW** (N2) |
| 8 | 1.6 | He goes. Her eyes come up; the thick straight eyebrows, her father's | none | N2, head cells |
| 9 | 1.6 | In the lift her finger lights the **5** (his ending, her finger) | none | `coming-to-the-meeting/gemini/press_2_3b_clean_gemini.jpg`, Sofía painted out; finger **NEW** (N3) |
| 10 | 2.8 | That picture is on Vale's machine. He looks at the 5, then at his cracked ceiling. A click: it is cut out | VALE "One floor." (pause) "Nobody saw that." | `WM/wom_edit_machine.py`, `WM/wom_star_cut_v2.py` (hand, falling film) |
| 11 | 1.0 | His screen: Cain waving, the 6th still whole = frame 0 | none | shot 1 |

**The strongest single picture on mute is 3:** cause, target and mistake in one frame, no word needed.

## The middle film, merged: *The Fifth Floor* (about 28 s, outline)
Two old films become one; nothing is thrown away. *The Fifth Floor* gives the ribbon, *At Three* the watch. "He hires Vale" is dropped, because the finished ad already did it. *The Photo*'s scandal gives the reason: Cain needs a happy family portrait.

1. **0:01:** giant scissors. Cain cuts a ribbon across the crack in his flat; the crack runs on, plaster falls into his hair and is gone. Smile.
2. Vale lines up Cain, Suzan and the boy under the empty gold frame. Dust ruins every shot. The boy plays on.
3. Vale phones downstairs. Otto, drill up: "At three. Always at three." Vale: "Good. We wait."
4. The watch: three. Drill, dust, all brush it off. The watch: **five**. Dust again. Otto shows two empty hands. Everybody looks **up**. It is not Otto.
5. A key turns. Zoe walks in with a cup. Cain shakes her hand like a voter's: "And you are?" She waits. **"Your daughter."** (S15's open line.)
6. He turns his smile to the camera: "Yes!" The flash. Now the picture is whole: four people, two with the same eyebrows. Suzan holds Zoe's hand.
7. Vale looks at it, reaches for his CUT button, and does not press. Dust on the frame; Cain takes up his scissors: frame 0.

**Why here and not in the finale:** once we know who she is, "Six." reads at once as a daughter's lie. Two reveals in 29 s would explain each other.
**Order:** *The Photo* → *The Fifth Floor* → *The Wrong Floor*.

## 4. Continuity

| Found | Where | Fix |
|---|---|---|
| "A hand behind the machine." The last cut (v49, read from its code; no video here) shows more: a box pushed in, a red light, the lid shut | arc v2:53; ledger:26; against `coming-to-the-meeting-ledger.md`:205, `src/ctm_animatic.py`:566 | never replay that clip; not shown at all |
| **Father was on the 6th himself** and ordered "Check for bombs." So nobody took a wrong lift | `coming-to-the-meeting-blocking-v3.md`:22; `src/ctm_voices.py`:118 | two jobs, one trip: check six, deliver to five. The mistake was made earlier, by asking (7) |
| "He presses 6": no finished shot has a guard press it | arc v2:39 | dropped |
| His calm chair "proves he did not know"; but his chair moves farther off and he looks away | arc v2:54; `the-big-bang-script-v6.md`:60, 91 | prove nothing; he backs away from a screaming machine |
| The Client stands beside him at "Rest in peace." | same script:117 | he is out of frame in 2 and gone before 4 (S14) |
| "Not by anyone's plan to kill" | `STORYLINE.md`:155 | add: except in *Word of Mouth* (D103) |
| Lobby board: 5 DENTIST, 2 YOGA | `src/bld_rooms.py`:319 | leave the board (an optional layer) off |
| The boy: "They got the wrong floor." | `politician-family-v1.md`:10 | keep unused: it would spoil 3 |
| Cain learns the truth in the finale | ledger:26 | proposal: only Vale does; Cain just waves |
| "E18: PAID: DAD" | arc v2:57 | I found it in no other season file, only in the project's memory: write it down |
| Two S14 rows | ledger:26, 55 | renumber one |
| *The Photo* reads "Five." as a second attempt, after the scandal, and sits after *The Fifth Floor* | `4-the-photo-v1.md`, section 4 | here "Five." is said on the day of the blast; swap the two films |

**Zoe never knows what was in the box.** She sends every man in a suit to six.

## 5. Assets
**Need, Gemini (2 attachments at most each):**
- N1: Cain in the bathrobe, waist up, waving: from the front, and from above looking up. Attach SOT v2.
- N2: Zoe standing, cup and phone, plus three heads: eyes down, mouth half open, eyes up. Attach `CH/npc_walkers/waitress/sheet_32a_picked.jpg`.
- N3: her hand pressing 5 on the lift panel. Attach the panel and her sheet.
- The middle film: the flat (order 42a, open), the family portrait, the handshake.

**Voices (Kokoro):** Father, series voice B (`am_onyx` + `bm_george`); guard, A (`am_michael`, 4 semitones down); Vale `bm_george`; Cain `am_michael`; Otto `am_puck`. **Zoe: not chosen.**

## 6. Risks
1. **"Five." is not understood.** Test: stills 3, 5, 6 to three cold viewers: "who was it for?" If they miss it, the 5th window gets a painted 5.
2. **The jump back in time (6, 7) is lost.** Test: stills 6 to 9, "when is this?" If it fails, 7 to 9 sit on Vale's screen from the start.

## 7. Decisions for Tomas
1. **Why the wrong floor?** **A (recommended):** Zoe said "Six."; her secret comes out one film earlier, and the last finger on the 5 is hers. B: both secrets in the finale. A: the lie reads without explanation.
2. ***The Fifth Floor* and *At Three*:** **A (recommended)** one film; B both folded into the finale. A: the ribbon, the watch and the daughter all stay, and the finale stays short.
3. **Release:** **A (recommended)** after E18, as the season's last word; B before E17. A: E16 and E17 are one live night in two parts, and nothing should stand between them.

## 8. Effort
Finale **M**, the middle film **L** (revised: a new flat, five people, a portrait). Blocked by decision 1, Zoe's voice, N1 to N3 and the flat (42a).
