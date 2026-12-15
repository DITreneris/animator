# Coming to the Meeting: lines plan v2 (detailed, for Tomas to approve, 15 Dec)

Tomas's picks on v1: **A "Mm… approved."**, **B "Hi, I'm on the li—"**, **C "After you." / "I know."**; D he asked to
see in a detailed plan before deciding ("reikia paruošti man planą, detalų replikų, aš patvirtinsiu"). Nothing is
recorded, placed or cut until he approves this page (CLAUDE.md: an unanswered question is not a licence).

## The lines, in film order

| # | Shot | Time in film | Speaker → to whom | Line | Delivery | Length | In frame | Bubble | Voice |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1 | 0:00.6–0:01.8 | Don, asleep, to no one | **"Mm… approved."** | a sleepy mumble, eyes shut, the head rocking under Pam's rag; flat, content, the "approved" slurred | ~1.1 s | Don, Pam | `above`: empty wall over the throne, under the portrait (no face either side of his scalp, so not `overhead`); 2 rows | Don `am_onyx`, speed 0.85, dry |
| 2 | 1.1 | 0:02.1–0:02.8 | Sofía → the intercom | **"Hi, I'm on the li—"** | bright, polite, the invitation up; cut mid-word by the glass leaf hitting her (the slam is the line's end) | ~0.7 s | Sofía, then the guard and Father | `side`: the street beside her face, away from the leaf; **the bubble goes with the leaf** (it is behind it when the leaf pins her) | Sofía (`sound_bc.sofia`, low and flat), speed 1.05 |
| 3 | 1.3 → 1.4a | 0:05.7–0:07.0 | Father → Sofía, as she steps for the lift behind him | **"My men go in first."** | calm, not looking at her, eyes on the display (E12's line; never funny on purpose) | ~1.3 s | Father, Sofía, the guards | `side` of Father's face, the wall right of the lift (A2) | Father voice B (`dh_voices`, as 12–16) |
| 4 | 1.4b | 0:09.0–0:09.8 | Father → Sofía | **"See you soon."** | the same calm; the doors close on the last word | ~0.8 s | Father; Sofía's shoulder (A3 over her shoulder) | `side`, the lift's steel beside his face; the doors close over the box after the line | Father voice B |
| 5 | 2.3c | 0:32.6–0:33.3 | the Client → Sofía, the fingers withdrawn from 6 | **"After you."** | courteous, low, the smallest nod with it | ~0.7 s | the Client, Sofía | `side` of the Client's face (B3: the car's back wall) | the Client `am_fenrir` −4 semitones |
| 6 | 2.3c | 0:33.5–0:34.0 | Sofía → the Client | **"I know."** | flat, not unkind; she presses 6 on the word | ~0.5 s | Sofía, the Client | `side` of Sofía's face, the opposite side to his (two boxes, no crossing tails) | Sofía, speed 1.0 |

**Six lines, 5.1 s of speech in 39 s**, spread over the film: 0:00, 0:02, 0:06, 0:09, 0:33. Scene 3 (16–26 s) stays
silent on purpose: the guards are canon-silent, Pam's silence is her pick.

## The open slot D and two more if it is still too quiet

| Slot | Shot | Options | My recommendation |
|---|---|---|---|
| **D** | 1.5 Sofía alone jabs the call button (0:12–0:14) | (a) silent: three clicks and the display's slow climb; (b) **"Of course."** under her breath, on the third jab; (c) to the display, deadpan: **"Six."** | **(a) silent.** The film has just had two lines in 4 s; the jabs read alone, and a word here explains them. If the film still feels quiet after the sound pass, (b) |
| **E** | 2.4 both jam in the 1.1 m doorway (0:35) | (a) silent; (b) **both, at once: "Excuse me."** (two bubbles, one frame) | (b) only if A–C are not enough: a status joke in two words, and it pays C ("After you." / "I know.": now neither yields) |
| **F** | scene 3 (the guards) | an earpiece crackle under 3.3 or 3.6, no words | sound only: canon keeps the guards silent; a voice from the earpiece would be a third party the film does not have |

## Timing changes the lines need

| Shot | Now | With the lines | Why |
|---|---|---|---|
| 0.1 | 2.0 s | 2.0 s | the mumble fits under the polish |
| 1.1 | 1.5 s | 1.5 s | the line ends at the slam (0:01 stays physical: the slam lands at 0:02.8 of the film = 0:00.8 into scene 1) |
| 1.3 | 2.0 s | 2.0 s | "My men go in first." starts in 1.3's last 0.3 s and ends in 1.4a |
| 1.4b | 2.5 s | 2.5 s | — |
| 2.3c | 1.5 s | **2.2 s** (+0.7) | two lines and her press; 2.3a 1.5 → 1.2 s (−0.3) |
| total | 39.0 s | **39.4 s** | (with E: +0.6 s in 2.4) |

## What a mute viewer gets without them

Every beat still reads: the door pins her (1), the lift is full and she is left (3, 4), the fingers meet and he yields
(5, 6). The lines add a second joke each: his reflex even asleep (1), her cut-off politeness (2), the courtesy answered
with status (5, 6). None is needed to follow the film.

## After approval

1. `src/ctm_voices.py` on `rv_voices`'s pattern: the takes (Kokoro, dry), Whisper on each line inside the mix, three
   windows, the lone words ("Six.", "I know.") checked with the line before as context.
2. The bubbles on the boards at their places (`speech.draw`, `speech_gate.check` with the frame's signs, props and hands
   as `avoid`), building v6 and office v6.
3. The timing changes above into `bld_blocking` and `bld_office`.
