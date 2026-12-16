# Coming to the Meeting: lines and beats v3 (approved, 15 Dec)

v2 plus the outside director's review (8/10), triaged; Tomas: "darom tai, su kuo sutinkam". Kept as he picked:
"Hi, I'm on the li—" (B), "My men go in first." and "See you soon." (Father; the review's "Security first." and "See
you upstairs." would have dropped E12's callback). Not taken: the display going backwards (1.6 arrives on 6), a
sideways head tilt (it read as an eye roll on Father, 2/2), "Please." for Sofía (she has just said "I know."), cutting
the film while they are stuck (it would lose 2.5, the Client under Don's portrait, and the hand-off into E16).

## The lines (8, ~23 words)

| # | Shot | Time | Speaker → to whom | Line | Delivery | In frame | Bubble | Voice |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.1 | 0:00.6 | Don, asleep | **"Mm… approved."** | a sleepy mumble, content; Pam's rag squeaks on | Don, Pam | `above` (the wall over the throne) | Don `am_onyx` 0.85 |
| 2 | 1.1 | 0:02.1 | Sofía → the intercom | **"Hi, I'm on the li—"** | bright, polite; cut by the glass leaf's slam | Sofía, then the guard, Father | `side`, goes with the leaf | Sofía (`sound_bc.sofia`) 1.05 |
| 3 | 1.3 → 1.4a | 0:04.8 | Father → Sofía | **"My men go in first."** | calm, eyes on the display | Father, Sofía, guards | `side` of Father | Father voice B |
| 4 | 1.4b | 0:08.3 | Father → Sofía | **"See you soon."** | the same calm; the doors close on "soon" | Father, Sofía's shoulder | `side`, the doors close over it | Father voice B |
| 5 | 2.3c | 0:32.9 | the Client → Sofía | **"After you."** | courteous, low, a small nod | both | `side` of the Client | `am_fenrir` −4 st |
| 6 | 2.3c | 0:33.7 | Sofía → the Client | **"I know."** | flat; presses 6 on the word without breaking his look | both | `side` of Sofía, the other side | Sofía 1.0 |
| 7 | 2.4 | 0:36.0 | the Client, stuck in the doorway | **"After you."** | the same courtesy, a touch tighter | both | as 5 | as 5 |
| 8 | 2.4 | 0:36.7 | Sofía, stuck | **"I know."** | the same; neither moves (the rule of three: the third time is the joke) | both | as 6 | as 6 |

Times are in the film's v3 order (below). Scene 3 stays wordless: the guards are canon-silent, Pam's silence is her pick.

## The beats added (no words)

| Shot | Beat | Cost |
|---|---|---|
| 0.1 | Pam stops for half a second at "approved", then polishes on | timing only |
| 1.5 | click, click, CLICK (the third held a beat longer); her professional smile (`tight`, Sofía's own face); the display stalls on 5 and only after the third press goes on to 6 | the display state (board: 5); the face at animation |
| 3.3, 3.6 | the guards' earpieces crackle; neither moves | sound only |
| 3.6b | Pam looks at the print for half a second, no surprise, then wipes | +0.4 s |
| 2.4 | both step out, jam, stop, make room, step again, jam again; then lines 7–8 | +0.8 s |

Not possible with the rigs as they are, so not promised: Don's smile growing in his sleep (his sleep face has no
smile state), Sofía's one raised eyebrow (her faces: `tight` is the professional smile).

## Sound (the pass after the takes)

the rag's squeak on Don's dome (0.1) · the glass leaf's heavy slam on "li—" (1.1) · the intercom's buzz · the doors'
bump on the guard's shoulder (1.4a) · three dry clicks, the third longer (1.5) · the lift's pleasant ding, indifferent
(1.6, 2.4) · the forehead's soft thud on the glass (3.1a) · earpiece static (3.3, 3.6) · the knuckle knock (3.4a) · the
machine's puff and the needle's tick (3.5) · the rag's squeak on glass (3.6b) · shoe squeaks in the jam (2.4) · then
sudden silence on 2.5 · Don's snore into K1 (E16's night hum). No boings, no laugh track, no comedy music.

## Timing (v3)

| Part | Shots | Length |
|---|---|---|
| open | 0.1 | 2.0 s |
| building 1 | 1.1 1.5 · 1.2 1.6 (−0.4) · 1.3 2.0 · 1.4a 2.0 · 1.4b 2.5 · 1.5 2.0 · 1.6 1.7 (−0.3) · 1.7 2.0 | 15.3 s |
| office | 3.1a 0.6 · 3.1b 0.9 · 3.2 1.2 (−0.3) · 3.3 1.5 · 3.4a 1.2 · 3.4b 0.8 · 3.5 1.5 · 3.6 1.0 · 3.6b 1.4 (+0.4) | 10.1 s |
| building 2 | 2.1 2.0 · 2.2 1.5 · 2.3a 1.2 (−0.3) · 2.3b 1.5 · 2.3c 2.2 (+0.7) · 2.4 2.8 (+0.8) · 2.5 2.0 | 13.2 s |
| close | K1 | 1.0 s |
| **total** | | **41.6 s** |

A correction: the office order counted the first building part as 14 s; it was 16 s (blocking v3), so the film was
~41 s, not 39, before these changes. To come back to ~38 s, the candidates are 1.3 (2.0 → 1.5), 1.4b (2.5 → 2.0),
2.1 (2.0 → 1.5), 3.3 (1.5 → 1.2): Tomas's call.

## Next

`src/ctm_voices.py` (the takes, dry; Whisper inside the mix, three windows; "I know." checked with the line before),
then the bubbles on the boards at their places with `speech_gate`, then the sound pass.
