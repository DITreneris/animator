# Coming to the Meeting: where we are (working page, replaced at each stop)

**1 Jan 2027.** Stage: the gates audit of v49 and the fix process (Tomas: "tvarkom, sukurk procesą", then "darom").
The process, its finish line and its steps: the Visualizer project doc `claude/coming-to-the-meeting-tvarkymas-procesas-v1.md`.
The record of every step is the ledger (`coming-to-the-meeting-ledger.md`). Branch: `uptimez-coming-to-the-meeting-v2`
from main `1199fb69` (the first branch was merged in PR 274 on 19 Dec).

## G0 Series check (written 1 Jan; it had not been)

| Question | Answer in this film | Seen in the picture |
|---|---|---|
| What the hero wants | Sofía wants to walk into the meeting at Father's side, as somebody who counts (she carries the invitation) | 1.1pre, 1.2n: she is with Father at the door and in the lobby |
| The helper takes it | Father's own men take her place: "My men go in first.", the lift fills, "See you soon." | 1.2n–1.4b |
| Ironic surface | Everyone is perfectly polite ("After you.", "See you soon.", the bow); the guards sweep for a bomb and leave the machine smoking | 1.4b, 2.2b–2.3c, 3.1–3.6c |
| One iconic image | The guard flings the street door open for Father and pins Sofía behind the glass | 1.1 |
| Someone who matters sees him fail | The Client arrives as she waits alone at the lift and rides up with her as an equal | 2.1a–2.3c |

## Protect list (concept section 5; P5 added 1 Jan, Tomas's pick)

| # | Must read (two cold viewers, no sound) |
|---|---|
| P1 | Father leaves Sofía outside: no room, his men first |
| P2 | Sofía and the Client: banter with a flirt and a distance, she keeps him at arm's length (reworded 1 Jan, Tomas) |
| P3 | The bodyguards did something to the coffee machine |
| P4 | Pam stayed; Don sleeps; the meeting is coming to him |
| P5 | Sofía knows who he is: she names him "the Client", and they compete for the lift (Tomas, 1 Jan) |

## Known faults (v49, measured 1 Jan with origin/main's `tools/animation_check.py`)

| # | Fault | Where | Fix step |
|---|---|---|---|
| K1 | Held paintings without life: 60 % of frames still, acting 23 % (40 needed), 13 of 26 shots "nobody moves" | 1.1pre, 1.1, 1.3, 1.4b, 1.5b, 1.5, 1.7, 3.2b, 2.2b, 2.3b, 2.3c, 3.6b, 2.5, K1a | 2 |
| K2 | Keys joined without registration or timing: pose snaps | 1.3 (11.77, 12.03, 12.30 s), 2.3b (35.30), 1.7 (24.03) | 3 |
| K3 | A painted figure bent by code (M5) | 3.2b 26 %; look at 2.1a, 1.6, 3.6b | 3 |
| K4 | Mouths on a 12 fps grid: 17 of 18 lines under 60 % | every line | 4 |
| K5 | "Not anymore." bubble too near the left edge | 3.6b, 42.2 s | 5 |
| K6 | The UPTIMEZ plate under the button rail and at the edge | 1.1, 5.9 s | 5 |
| K7 | Undeclared events read as jumps: bubble pop-ins, the LED | 3.47, 4.87, 42.23 s | 6 (declared) |
| K8 | File: 540, no BT.709, −21.7 LUFS, peak −0.7 dB | the delivered file | 8 |
| K9 | Don's name card still on him | 0.1 | waits for Tomas's Gemini paint (three code tries failed) |
| K10 | Main changed files this film shares: `bld_rooms.py`, `client_ps.py`, `dh_cast.py` | checked 1 Jan: v49 redrawn on main, all 1507 frames identical (PSNR inf) | closed |
| K12 | "Mm… boom." bubble over Don's face (speech bubbles never cover a face) | 3.2b, 26.7–29.2 s | 5 |
| K11 | G4 not run since v25: done 1 Jan on v49 (ledger 236), P2 reworded | the story | closed |

Kept as Tomas picked them: 3.1a/3.1b three keys cut without in-betweens ("B", 16 Dec; declared as cuts); K1 the 0.4 s
hold on E16's frame 0 (declared `--hold K1`); the lift display 1–6 inside the top bar (17 Dec); Sofía at the bench in 2.5 as she is (1 Jan: viewers asked staff or guest, Tomas "paliekam").

## Numbers to beat (v49)

Stillness per shot (share of frames under 0.15 mean change at 270×480): 0.1 60, 1.1pre 87, 1.1 83, 1.2n 54, 1.3 89,
1.4b 97, 1.5b 87, 1.5 89, 2.1a 20, 1.6 0, 1.7 94, 3.1a 88, 3.1b 92, 3.2b 90, 2.2b 5, 2.2c 86, 3.3b 73, 2.3b 94, 2.3c 26,
3.4a 0, 3.6 58, 3.6b 38, 3.6c 41, 2.5 75, K1a 87, K1 100; the film 60 % (29.9 s of 50.2 s).
