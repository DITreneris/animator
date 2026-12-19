# Coming to the Meeting: lines v5 (draft, 16 Dec)

v4's lines plus the dialogue grill of 16 Dec (ledger 134). The outside audit asked for more words: the film had
24.5 s with nothing said (11.3–35.8 s). Tomas: "čia nėra nebylus kinas"; the guard may speak; Don gets a closing line;
v4's lines stay as they are.

**Not taken:** "Into elevators?" / "Into everything." (Tomas: out), "You haven't read it." / "Even better." (it would
replace "Mm… approved.", E16's bridge), "I'll call you flat— back." (explains the slam), "He commissioned that?" (says
what the frame shows), "Anything suspicious?" / "The coffee." (too many words for a silent guard), "We have handles,
gentlemen." (the same spot as "Clear."; it names the gag).

## The lines (14, about 47 words)

New lines in bold numbers. Take lengths are the picked takes (`src/ctm_voices/takes2.json`); Tomas picks by ear from
`ctm_voices_audition_v2.mp4`.

| # | Shot | Who → to whom | Line | Delivery | Take (s) | Shot now → needs |
|---|---|---|---|---|---|---|
| 1 | 0.1 | Don, asleep | "Mm… approved." | as v4; after the zoom out (0.55 s) | 1.44 | 2.0 → 2.15 (frame 0 held 0.4 s) |
| 2 | 1.1pre | Sofía → intercom | "Hi, I'm on the li—" | as v4 | 0.90 | — |
| 3 | 1.4a | Father → Sofía | "My men go in first." | as v4 | 2.22 | — |
| 4 | 1.4b | Father → Sofía | "See you soon." | as v4 | 1.74 | — |
| **5** | 1.5 | Sofía, alone | "Charming. In a historical sense." | dry, to herself, after the doors shut on Father | 2.00 | 2.0 → 2.5 |
| **6** | 3.6 | a guard | "Clear." | flat, final, eyes front, under his own forehead print | 0.71 | 1.0 → 1.8 (with Pam bringing the stool) |
| **7** | 3.6b | Pam → the guards | "Not anymore." | on the stool, rag up; tired, not angry | 1.04 | 1.4 → 1.5 |
| **8** | 2.2 | the Client → Sofía | "Going up?" | polite; both stopped at the lift door at once | 0.79 | 1.2 → 2.4 |
| **9** | 2.2 | Sofía → the Client | "Professionally, yes." | flat, dead serious | 1.26 | (as 8) |
| 10 | 2.4b | the Client | "After you." | as v4 | 0.74 | — |
| 11 | 2.4b | Sofía | "I know." | as v4 | — | — |
| **12** | 2.5 | Sofía → the Client | "He's expecting you." | cool, under Don's portrait | 0.98 | 2.5 → 3.0 |
| **13** | 2.5 | the Client → Sofía | "Is he awake?" | even, a real question; the cut to the sleeping Don answers it | 0.86 | (as 12) |
| **14** | K1 | Don, asleep | "Move tomorrow to Friday." | a content mumble; in the loop "Mm… approved." answers it | 1.90 | 2.0 → 2.3 |

Estimated length: 41.7 s (animatic v5) → about 45.4 s. The longest stretch without a word: about 12 s (from
"Charming." to "Clear.": the office's first half stays wordless).

## Voices

The series' voices as in v4 (Don `am_onyx`, Father voice B, Sofía `sound_bc.sofia`, the Client am_fenrir four
semitones down). Pam is E16's (`rv_voices.take` PAM, `bf_emma`, en-gb): the same office, the next scene. The guard is
a new voice, three candidates for Tomas's ear: A `am_michael` −4 semitones (deep, flat), B `bm_daniel` −3 (British,
clipped), C `am_echo`+`am_onyx` −5 (the lowest). All 24 takes heard 3/3 by Whisper.

## Bubbles

Each new line gets its place from `docs/rules-bubbles.md` before it is drawn (the row named first), checked with
`speech_gate` and looked at at full size and 270 px. Lines go where both speakers are in frame (lesson 266): 8–9 and
12–13 are two-shots; 6 and 7 are in the door shots with the guards and Pam in frame; 14 is K1.

## Order of work

1. Tomas picks the takes by ear (the guard's voice first).
2. The bubble places sheet (one still per new line), his word.
3. The Gemini keys (1.1 the leaf meets her; 3.6 Pam brings the stool and steps up), laid in when the paints come back.
4. The timing (`ctm_scenes.py` lines, `ctm_timing.json`), then animatic v6.
