# The Big Bang: the lines plan v2 (for testing)

UptimeZ Inc. · episode 17 · 16 Dec · process v1, between P2 (S1 passed) and P3. Asked by Tomas during the dialogue
grill: *"Paruošk detalų replikų planą su pasiūlymais .md testavimui, kad surastume, kaip vystosi scenarijus."*

**v2 (16 Dec, 20:20):** an outside dialogue audit triaged in the chat (OK: "Almost done.", "Watch me, Dad.", one variable per set, Whisper for intelligibility only, Q6 marks not cuts, two laugh questions); **D18 reopened by Tomas and closed on his original: the Client's "I will kill him."** (the frame is threat → epitaph again; the season 2 arrest is at the end of season 2, not a concern for E17). v1 kept as the record.

**What this is:** every line slot of script v2, plus the empty slots where a line could go, with the proposals to
test and how the test is run. **It is not a script version.** Nothing here changes `bb_scenes.py` until Tomas picks;
the picks become script v3 (budget 3 of 4).

**Closed, not tested against** (they stay, tested only as the control): **"I will kill him."** (D18, Tomas 16 Dec
20:22, his original from v4 §9; replaces "He's finished."), "He never pays for anything." (D16), Pam silent and "Rest in peace." kept (v2, Tomas
confirmed), the robot's line word for word all three times (v2).

Source of times: `src/bb_scenes.py` v2 (word-count estimate, 2.6 words/s). The takes (P3) replace them.

## 1. The voices (the series' own, no auditions unless a test asks for one)

| Who | Voice | Where it comes from | Note |
|---|---|---|---|
| Don | `am_onyx` | `sound_bc.don`, E16 `rv_voices7.py` | three takes A/B/C at 0.90 / 0.96 / 1.02 |
| Father | voice B | `dh_voices.FATHER`, 12–16 | calm, never funny on purpose |
| The Client | `am_fenrir` −4, read flat | `sound_ob.client_line`, E13 `of_voices.py` | a small pause after his full stop (E13 v4, Tomas) |
| The robot | voice B | `sound_bc.robot`, E14–16 | one take, no speed; watch the filter tail (E16: "Yes." heard as "Yes, sir": trimmed) |
| Sofía | low and flat | `sound_bc.sofia`, E14 | only if a test gives her a line |

All dry (no room, no echo). Every take heard inside the mix with silence after it, word by word (CLAUDE.md).

## 2. The nine lines of script v2

| # | Shot · time | Who · in frame | Line | Its job | Delivery (for the take) | Whisper / ear risk | Proposals to test |
|---|---|---|---|---|---|---|---|
| L1 | 1.3 · 0:02.3 · T0 | **Client** · both men at the rail ✓ | **"I will kill him."** | the threat; "Rest in peace." (L9) answers it and closes the frame | flat, almost bored, a man stating a plan; to the paper, not to Father; no "I'll" (the full "I will") | "kill" vs "kiss": check in the mix; give Whisper no context | **closed (control)** |
| L2 | 1.3 · 0:03.5 · T0 | **Father** · both ✓ | "He never pays for anything." | the $80; Father's verdict on his son | not looking at the Client; level, no weight on any word | "anything" clipped at the cut: 0.1 s of air after it | **closed (control)** |
| L3 | 2.3 · 0:12.0 · T | **Robot** · robot, Don, Client ✓ | "Human approval required." | #1 of 3: normal procedure | polite, chime before | the filter tail after "required" (E16 lesson) | **word for word (closed)** |
| L4 | 5.1 · 0:23.0 · E | **Client** · Client, machine; robot enters 5.2 | "Unplug it." | asks for the one fix; he stops at the tape | flat order, not a shout; he is used to being obeyed | a two-word line alone: "Unplug it" heard as "On plug it"? Give the line before as context | **L4-a** "Unplug it." (v2, kept) · reserve: "Just unplug it.", "Pull the plug." (telegraphs the death); not in the first round |
| L5 | 5.2 · 0:25.1 · E | **Robot** · robot at the socket, Client at the tape ✓ | "Human approval required." | #2 of 3: procedure blocks survival | **identical** to L3 | as L3 | **word for word (closed)** |
| L6 | 5.3 · 0:27.0 · T | **Don** · Don, the page; the Client off frame | "I'm reading." | P1/P2: the approver won't approve | not looking up, one finger raised; mild, almost proud | "I'm" swallowed: test A/B/C speeds | **L6-a "Almost done."** (the audit's pick: a promise the next shot breaks, he goes back to page one) · **L6-b "I read these now."** (canon: E16's "Approved." unread) · L6-c "I'm reading." (v2, control). Rejected: "I'm reading it.", "One moment. I'm reading." |
| L7 | 7.1 · 0:34.8 · B1 | **Don** · alone at the machine ✓ | "I've finished." | his last words; with L6-a "Almost done." a small arc (almost → finished → the bang) | pleased with himself, for Father; then the pen | "I've" heard as "I" | kept; only the delivery is tested: proud vs quiet |
| L8 | 9.5 · 0:49.8 · T | **Robot** · robot, empty throne ✓ | "Human approval required." | #3 of 3: procedure without a human (the review's best punchline) | **identical** to L3 and L5; a beat of silence before | as L3 | **word for word (closed)** |
| L9 | 10.2 · 0:54.3 · T0 | **Father** · both men ✓ | "Rest in peace." | the last line; then the seam | not looking at the smoke; no sadness, no irony | "peace" vs "piece": harmless | **kept (control)**; L9-b "There goes eighty dollars." **only if Tomas reopens it** (see §5) |

Lesson 266 (lines go where both speakers are in the frame): L1, L2, L5, L9 have both; L3 and L4 address the robot,
in frame or entering; L6 answers the Client off frame (allowed: the line is Don's own action, the raised finger).

## 3. Where the film is silent, and where a line could go

The speech map of v2: **0:02–0:05** two lines · **0:12** one · **0:23–0:28** three · **0:35** one · **0:50** one ·
**0:54** one. Two long silences: **0:12 → 0:23** (11 s: the reading, the chair, the card) and **0:35 → 0:50**
(15 s: the bang and the aftermath, silent on purpose). The budget allows **one more line** (9 of 10).

| Slot | Shot · time | Who | Proposal | What it buys | What it costs | Recommendation |
|---|---|---|---|---|---|---|
| E1 | 2.1 · ~0:08 · W | **Don**, to Father, before he tears the tape | **"Watch me, Dad."** (v2: "me", not "this": he wants to be seen, not the act) | **who Father is, for a new viewer** (the "He" in L1/L2 gets its answer 5 s later); P1 said once, at the start | Don gets 3 lines; the tape tear becomes a show he announces (it was a quiet show) | **test first**: it answers the standalone gap without touching D18 |
| E2 | 4.1 · ~0:20 · R | **Sofía**, card up, to the robot | "Does HR count?" (the audit; "I'm HR." rejected) — **kept for season 2, not in E17**: the budget goes to E1 | her want in words; the robot's turn-away becomes a rejection | her joke is visual (the card in the ruins); words may weaken it | test as the second option |
| E3 | 9.1 · ~0:44 · W | **Sofía**, sooty, card still up | "I'm in charge now." | her want paid off in the ruins | writes on the iconic image (9.1); breaks the silent aftermath | do not test unless E1 and E2 both fail |
| E4 | 5.4 · ~0:29 · T | **the Client**, as Don turns back to page one | "Sign it." | the pressure in words; P2 louder | the turn-back is the protect beat (the review: "do not rush it"); a line over it rushes it | do not test |
| E5 | 7.3 · ~0:37 · L | **Father**, looking away | — | — | — | stays silent: his not-looking is the beat |

## 4. The test

Each set is the full v2 with **one** change over the set before it (one variable at a time). **V0 is the new
control: v2 with "I will kill him."**

| Set | Change | Lines |
|---|---|---|
| **V0** | v2 + L1 "I will kill him." | 9 |
| **V1** | V0 + E1 "Watch me, Dad." | 10 |
| **V2** | V1 + L6-a "Almost done." | 10 |
| **V3** | V1 + L6-b "I read these now." | 10 |

**Stage A: paper test (cold agents, before any take).** Each set as a text strip: the picture column and the lines
only, no notes, no protect list, no character sheet. Three fresh agents per set (12 in all), none has seen the
series files. Questions, the same for every set:

| Q | Asks | What it measures | Pass |
|---|---|---|---|
| Q1 | Who is the old man to Don? | standalone (the review's 5.5) | V0 likely fails; a set passes at 2/3 "his father" |
| Q2 | Why does nobody pull the plug? | P2 and the socket staging | 2/3 name the approval or the tape |
| Q3 | Why does the Client take the old man out, and not help Pam? | P10 | 2/3 "money / he needs him" |
| Q4 | What does Don want? | P1 | 2/3 "his father to see him" |
| Q5 | Retell it in five beats | G4 | 4/5 beats |
| Q6 | Which line would you cut? | dead lines | a line named by 2/3 is **marked** for a look, not cut: it may set up a later beat |
| Q7 | When does the first roof scene happen: before the rest, after, or can't tell? | the frame's chronology with the threat in it | 2/3 "before" |
| Q8 | Which line is the funniest? | comedy, not only clarity | reported, no pass mark |

**Stage B: the radio test (temp takes, after Stage A picks a set).** Kokoro takes of the winning set and of V0, laid
on the 2.6 words/s timing over black with the shot number only: 2 fresh agents per version get the Whisper text of
the mix and the shot list, and answer Q1–Q4 again. This is where L4, L6 and L7's delivery is chosen (A/B/C speed,
proud vs quiet).

**Stage C: people (P4, the talking board).** The picked set on the board, sound on, 2–3 people who do not know
UptimeZ. Q1, Q3, Q5 and Q7 again, plus **at which exact moment did you first laugh?** and **which moment would you show somebody else?** (the Shorts question). Whisper is used for intelligibility only; timing and deadpan are judged with sound and picture If Tomas reopens L9, the board carries both endings here,
half the people each.

## 5. Not in the test unless Tomas says so

- **L9 "There goes eighty dollars."** (the outside review's pick, 9.5/10 there). For: the seam becomes a joke (he
  says it, frame 0 he throws the $80). Against: Father is never funny on purpose (canon); "Rest in peace." rhymes
  with "He's finished.". Kept on Tomas's word (v2): tested only if he reopens it, and then on people (Stage C), not
  on agents.
- **"He's finished."** for L1: superseded by Tomas's "I will kill him." (D18 reopened 16 Dec). E1 answers who
  Father is.

## 6. What comes out

A table per set: Q1–Q6 scores, the lines named for cuts, the delivery picks. Tomas picks the set → script v3 in
`bb_scenes.py` (3 of 4) → the P3 takes of the picked lines only → S2.
