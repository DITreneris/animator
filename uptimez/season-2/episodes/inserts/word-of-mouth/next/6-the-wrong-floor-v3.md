# Word of Mouth: *The Wrong Floor*, the finale · film plan v3 (26 Dec 2026)

Paper only. **His** = Tomas said it. All else is a **proposal**. Replaces the shot tables of `5-the-wrong-floor-v1.md` and `-v2.md`. Paths from `uptimez/`; **WM/** = `season-2/episodes/inserts/word-of-mouth/`, **POL/** = `season-2/characters/politician/`, **CtM** = *Coming to the Meeting*, **BB** = *The Big Bang* (season 1, episode 17).

## 1. One line
**The bomb missed because the one person the guard asked for the way was his target's daughter.**

**Why now.** After E18 everybody has been paid, jailed or crowned. One question is left: why is this house falling down?
**Three words tell it:** "Five." asks why it blew up on six. "Six." shows who sent it there. "Your daughter." says why she did.
**Father pays Cain later because the bomb missed.** Killing him failed, so buying him is what is left. That is why, in *Follow the Money*, he orders "Be polite.".

## 2. What canon says, and how the reveal fits

| Fact | Source | Here |
|---|---|---|
| The machine on the **6th** floor blows up, by day; one 6th-floor pane is gone | `the-big-bang/the-big-bang-script-v6.md`, 8.1, 10.1; picture `the-big-bang/runway/ext101/still_10_1_zoom.png` | shots 1, 3: the same pane |
| In the room: Don, Father, the Client, Pam, Sofía, the robot. Mom is not in it | same script, header and 2.1-9.5 | nobody added |
| Father sits in that room, moves his stool farther off, and is looking away when it blows | 3.2-3.3, 7.3; ledger, 21 Dec "scoot" | he does not know his own box is there. It fits; it does not prove it |
| The Client pulls him out | 9.4-9.4b | Father nearly died of his own order. Never said |
| On the roof the Client stands beside him at "Rest in peace." | 10.2; `the-big-bang/gemini/t0_smoke16_13.png` | shot 2 is framed on Father alone; the guard comes **after** the Client has left |
| The official cause: the unpaid $80 repair and Don's late approval | `STORYLINE.md`, rows 16, 17 and "Decided" | still what everybody believes. The box was in the same machine |
| "Not by anyone's plan to kill" | `STORYLINE.md`, "Decided" | overruled for the viewer by D103 (his, 23 Dec), only in this film |
| **When it was planted:** the night before. A guard puts a small box into the coffee machine | CtM 3.4a: ledger rows 179-181, `src/ctm_animatic.py` `v25_setup`; later versions build on it | not shown again. Shot 7 is **that evening**, not by day (v1 and v2 said day) |
| Who planted it: a guard of Father's. Who ordered it: Father | D103; `season-2/secrets-ledger-v1.md`, S16 | same guard, same order |
| Father rode to the 6th with both guards and said "Check for bombs." | `src/ctm_voices.py`, `1.7_father_b`; CtM ledger 172, 183 | he feared other people's bombs while his own was in the lift. He never saw which door his man used it behind |
| A guard answers "Clear." | `src/ctm_voices.py`, `3.6_guard` | shot 4: the same word, the same take |
| The ledger says the box was left "behind the machine" | S16; arc concept v2 | the picture shows it going **into** the machine; the ledger wants one word changed |
| Don is alive again in season 2 | `STORYLINE.md`, season 2; `season-2/episodes/01-breaking/e01-breaking-concept-v3.md` (fire escape, backup) | nobody died of "Six." This is what keeps it a comedy |

**No clash with the chain of command:** two jobs, one lift ride. Father: the office on six. The guard: a box for five. He had asked downstairs and been told six, so for him both jobs were on one floor.

## 3. Who is where after E18

| Who | Where | Source |
|---|---|---|
| The Client | in a cell, arrested on air | `STORYLINE.md` 18; D21 |
| Sofía | on the throne, ivory suit | D80; `STORYLINE.md` 18 |
| Pam | gone, in the car she won | same |
| Don | back in his vest (D80). His place after E18 is not written | concept v4 |
| Ruby | reported the arrest with the LIVE smile | S6, G2 |
| Father | not written. So he appears here **only on the day of the blast** | `STORYLINE.md`, open questions |
| Benny | at his kiosk, never paid | *Dr. Otto* |
| Mr. Vale | 2nd floor, cracked ceiling, his machine | arc v2 |
| Cain | 5th floor. Won the election, he is the mayor (D107) | none |
| Suzan | may have left: Mike's wife goes after the elections (his, 24 Dec, project memory). **She is not in the finale; both readings hold** | - |
| Zoe | waitress at DOWNTIME, across the street | `est_wide_work.png`; S15 |

`season-2-plan-v4.md` stops at how to make the episodes; it says nothing about the state after E18.

## 4. Protect list
1. Cain waves on under the hole meant for him.
2. "I said..." / "Five."
3. She does not look up: "Six."
4. The strip fits the cut portrait. The answer is a picture first, a line second.
5. Vale cuts her out **for nothing**: the movement he sold in *A Star for You*.

## 5. Shots, 28.8 s

| # | s | Size | Picture and action | Line | Who sees what | Asset |
|---|---|---|---|---|---|---|
| 1 | 2.2 | M, outside, day | Cain in his purple bathrobe at a 5th-floor window, waving at the street. **At 0.5 s the pane above him blows out**: glass and soot, no fire on anybody. Soot into the hair. He waves on | none | he sees only his public | wall and pane in code after `src/bb_ext101.py`; Cain **NEW** (N1) |
| 2 | 2.0 | M, roof | Father alone, smoke behind him | FATHER "Rest in peace." | he looks at the city, not down | `src/bb_terrace102.py`; `src/bb_voices/takes/10.2_father_C.wav` |
| 3 | 1.8 | WS, outside | The black hole smoking; right under it Cain, delighted | CAIN "Yes!" | Father's eyes have gone down | shot 1, pulled back; `WM/voices_cain/yes2.wav` |
| 4 | 1.6 | 2-shot, roof | A guard steps in behind Father, hands folded. On the terrace table: the green club bag, shut | GUARD "Clear." | the guard sees only his boss | `src/tr_set.py`; `coming-to-the-meeting/gemini/guard_clasp_cut.png`; `src/ctm_voices/3.6_guard_A.wav`; bag `season-2/props/bag_sheet_v3.py`, state 1 |
| 5 | 3.6 | CU Father | His lids go down. A long pause between the lines | FATHER "I said..." / **"Five."** (his) | the viewer looks from him to the bag | as 4 |
| 6 | 1.2 | ECU | The guard's sunglasses: a lit **6** in each lens | none | it dawns on him | code on the guard's head |
| 7 | 3.6 | 2-shot, lobby, **the evening before** | The 6 in the lenses becomes the lift's display behind him. He bows down to a waitress. His hands are empty. She does not turn her head; only her eyes slide | GUARD "Cain. Which floor?" / ZOE "Six." | she sees a big man who wants her father. **No box** | lobby `src/bld_rooms.py`, evening light; bow `GUARD32_LEAN` in `src/bld_office.py`; Zoe: front figure and head 3 of `season-2/characters/npc_walkers/waitress/sheet_32a_picked.jpg` |
| 8 | 1.6 | CU Zoe | The doors shut on him. Her eyes come front; the thick straight brows. Over the lift **5** lights up for her | none | only we see her floor | her head 1; display: code, as in `coming-to-the-meeting/stills/ctm_1.5b_plain.png` |
| 9 | 3.4 | 2-shot, the flat, today | Cain throws out his hand like at a rally. She puts a strip of photograph into it. **He shakes the strip**, beaming | CAIN "And you are?" | he looks at the lens, not at her | flat 42a; **NEW** (N2) |
| 10 | 2.4 | insert, CU | The strip slides against the cut edge of the portrait. It fits. The teal lock gets a face: hers | ZOE **"Your daughter."** | he has to look now | portrait and strip from *The Fifth Floor*; her face from the sheet, head 2; all code |
| 11 | 1.4 | CU both | Two faces, one pair of eyebrows. **His smile goes out** | none | he sees her | SOT v2 heads 1 and 6 (`POL/SOT_politician_v2.png`); her head 1 |
| 12 | 3.2 | Vale at the machine | That picture is on his screen. He looks at the ceiling, at her. CUT. The piece with her on it jumps out and falls | VALE "Nobody saw that." (pause) **"On the house."** | only he and we know | "btn" in `WM/wom_star_cut_v2.py`; `WM/wom_edit_machine.py` |
| 13 | 0.8 | his screen | The reel closes up: Cain waving, the pane above him still whole = frame 0 | none | nobody will ever ask | shot 1 |

**First joke, physical:** the window over his head blows out at 0.5 s and he waves on.
**First frame:** Cain waving, both windows whole. **Last frame:** the same picture inside Vale's screen, the camera going into it. The loop **is** the cover-up: what Vale leaves on the reel is the innocent wave.

**Where Vale's pictures come from:** Cain films himself. The flat has two cameras on stands (`flat_work_v1.png`), and Vale cuts his campaign. The lobby piece is the house's own camera. **Father on the roof is never on the machine:** Vale hears "Six." and "Your daughter.", never "Five." He understands that she saved her father, not who sent the man.
**Zoe** never knows what was in the box. She sends every man in a dark suit to six.

**Why Father pays, without a line:** the shut green bag on the table in shots 4 and 5. It is the bag of E02 and *Follow the Money*. Miss the bag and nothing is lost.

## 6. Lines and voices

| Speaker | Voice | Line | Status |
|---|---|---|---|
| Father | "Rest in peace." is a finished take. For "I said..." / "Five.": **A (recommended)** Tomas records them, as he recorded Father for *Follow the Money* · B the series' Kokoro Father | "Five." | his |
| Guard | `am_michael`, 4 semitones down, as "Clear." | "Cain. Which floor?" | proposal |
| Cain | `am_michael` | "Yes!" (take exists) · "And you are?" | S15, open line |
| Zoe | **not chosen** | "Six." · "Your daughter." | closed core; the voice is his ear's |
| Vale | `bm_george` | see below | proposal |

**Vale's last line, pick:**
- **A (recommended)** "Nobody saw that." … "On the house." The arc's small question is *who pays for this one?* Here nobody does. It is also the season's title, and the house is what fell.
- **B** "Nobody saw that." alone. Drier; the free favour is then only in the picture.
- **C** "One floor." … "One girl." Closer to the plot, further from him.

All bubbles; nothing here is on air.

**Sound:** the bang ends at once into street noise; the smoke is quiet. The CUT click has its picture. No gag needs the ear.

## 7. Rules for the dark part
No mechanics: no box, no wire, no clock, nobody arming anything. The word "bomb" is never spoken, nor in title, cover or description. No blood, no body, no fire on a person. The blast is a window and soot in a hairdo. Cain has no party, country, flag or slogan beyond **YES.**; no real person's look or name.

## 8. The lighter ending, if it plays too dark
**"It's six."** The guard did not mishear a floor; he mistook the word for an **hour**.

| # | s | Picture | Line |
|---|---|---|---|
| 1-4 | 7.6 | as above | as above |
| 5 | 3.4 | Father, lids down | "I said..." / "Five." |
| 6L | 2.4 | the guard turns his wrist, looks at a very big watch, and is sincere | GUARD "It's six." |
| 7L | 1.6 | Father shuts his eyes. Behind him one more puff of smoke | none |
| 8L-10L | 5.8 | cut to the flat: the handshake, the strip, the portrait | "And you are?" / "Your daughter." |
| 11-13 | 5.4 | as above; Vale cuts her out because it is private | "Nobody saw that." … "On the house." |

26.2 s. Nobody sends a man anywhere, so no girl stands near the crime. It leans on Father's own "I arrive at five." (*Daddy's Home*) and on the watch of *The Fifth Floor*. **Price:** she no longer saves him, the two secrets lie side by side, and "Six." is lost. Shots 6 to 8 are the only ones that differ, so both versions can be cut from one set of pictures plus the guard's wrist (Gemini).
**Decide by test, not by taste:** three cold viewers of version A. If two use a word like "terrorist", or do not smile at shot 1, take the lighter one.

## 9. The bagel sale at the end of the season (his: zoomed, 25 Dec)
I read `season-2/runway/reusable/bagel-sale/bagel_sale_zoom.webm`: 97 frames; the push is done by about frame 45; Benny's palm stays out to the end, clear of the button column.

**A (recommended): its own tag, *On the House*, about 8 s, between E18 and this film.** No words.

| s | Picture | Asset |
|---|---|---|
| 0-4.0 | the whole zoom take: the Client lifts the bagel (0:01), eats; Benny's empty palm opens, closes, opens | `bagel_sale_zoom.webm`, 0-96 |
| 4.0-6.4 | **match cut on the palm:** the same gesture, but now it is the Client's hand, out through cell bars. Open, closed, open | palm: cell 8 of `season-2/gemini-orders/s2-cast-sheets/23a_client_D_basic.png` (VISITOR badge off); closed hand: the same sheet; bars and wall: code |
| 6.4-8.0 | a small plate slides under it: no bagel, a bill. **BAGEL · UNPAID**. His fingers close on the paper; on the close we cut to frame 0, his hand closing on the bagel | plate, bill: code; the closing hand on paper **NEW** (N4) or the clip's own hand, frames 0-10 |

It pays the season's title and "He never pays for anything." (BB), with the man who took bagels for free. Benny is not gloating: he only gets his palm back. **0 credits.**
**B:** the same 4 s inside E18, as a memory in the cell. Cheaper, but E18 already has three payoffs (D76).
**Not inside this finale:** 13 shots, two times and two secrets are full.
Quality: the README warns that past the push the 720 take goes soft. Do not zoom further.

## 10. Dead zones
Cain's window x 200-800, y 700-1250; the blown pane above it y 260-640, whole under the top bar. Father and guard left of x 940. The 6s in the lenses y 600-900. The lift display y 420-520. Zoe's face y 500-950. The seam of strip and portrait in the middle. CUT button and falling film above y 1440.

## 11. Reuse and Missing
**Reuse:** BB wall, roof, smoke, take 10.2; CtM lobby, display, bow, clasp, "Clear."; Zoe's sheet; SOT v2; the flat; the cut portrait; Vale's machine and falling film; bag; "Yes!".

| # | Missing | Who | Cost |
|---|---|---|---|
| N1 | Cain in the bathrobe, waist up, one hand waving. The SOT's bathrobe figure is stiff and his arms hang | Gemini; attach SOT v2 + work frame | free |
| N2 | Cain and Zoe, waist up, both holding one paper strip like a handshake | Gemini; attach the flat with two placed figures, and one picture of both sheets | free |
| 42a | the flat | Gemini, order written | free |
| N4 | the Client's hand closing on a bill (tag, optional) | Gemini | free |
| N5 | the guard's wrist with a big watch (**lighter version only**) | Gemini | free |
| - | Zoe's voice; Father's two lines | Kokoro audition; Tomas | free |
| - | optional: N1 as a living wave | Runway, 4 s | 128 credits |

**0 credits without the option.** Zoe pressing the button and Cain seen from above (v1, v2) are gone: two orders saved.

## 12. Clashes
- **Ledger S16** (the bomb; it was S14 until 26 Dec) lets the politician learn it in the finale. Here he learns only that he has a daughter. **S15** pays here; its third state, "the whole one in her hand", becomes the strip in her hand.
- **He sits right above it.** On the 5th the box would have gone off under Father's own chair. True, funny, and never said: one more turn is too much.
- **The boy's "They got the wrong floor."** (`season-2/characters/politician-family-v1.md`) must stay unused before this film.
- **The lobby board** says 5 DENTIST and 2 YOGA (`src/bld_rooms.py`): an optional layer, leave it off.
- *Follow the Money* (branch `uptimez-s2-act-1`): "Talk to him." is cut and "Meet him." has become "Visit him."; "Be polite." stands. Older pages quote the old lines. Zoe's picture there exists (`work/05_zoe_photo_picked.png`) but she moved to the next film.
- **The falling strip of film** was *A Star for You*'s ending, and *The Official Photo* wants it too. It should be saved for here: this is the shot that turns it round.
- **Two drawing styles in shot 7:** the guard is a flat rig, Zoe a Gemini drawing. Test one still first.

## 13. Tests and weak spots
1. Stills 3, 5, 7, 10 to three cold viewers: "Who was it for? Why did it miss? Who is she?" Pass: 2 of 3 on all three. If the jump back in shot 7 is lost, dim it and keep the lit 6 through the cut.
2. **"Six." may look cruel:** she sends a man to other people. Empty hands in shot 7 carry this.
3. **The strip needs *The Fifth Floor*.** Alone it still reads as a torn photo that fits, but weaker.
4. 13 shots. If long, 4 goes first, then 8 joins 7.

## 14. Picks for Tomas
1. **Ending:** **A** "Six." · B the lighter "It's six.". **A**, unless the test fails: it is his closed core and the only version where the daughter saves him.
2. **Vale's last line:** A / B / C. **A.**
3. **The bagel:** **A** its own 8 s tag after E18 · B inside E18. **A.**

**Effort M.** Blocked by *The Fifth Floor*'s portrait, 42a, N1, N2 and Zoe's voice.

---

# The map: what is planted, where it pays

"Done" = finished film. Films on paper follow the v1 pages of 24 Dec; the pages being rewritten today may move a detail.

| # | Film | State, slot | Plants | Pays |
|---|---|---|---|---|
| 0 | *Get Me This Client* | done, before E03 | the crack; the lump on Vale's shoulder; "He is." (who pays) | - |
| - | *Vote for Cain* | done | he says yes to everyone; Suzan's hand ignored; fire he does not notice | - |
| - | *A Star for You* | done | the CUT button hides a woman's truth, for money; "I'll return the favor." | Suzan's tired face |
| - | *Be My Guest* | done, after E04 | Dad pays; the button that silences | #0: Vale gets Don |
| 1 | *Dr. Otto* | done, E04-E05 | the free bagel; the tooth in it; "Fix it by Friday." / "Or I sue."; the ceiling; the tooth statuette | #0's falling ceiling: the drill (half the answer) |
| ~ | *Follow the Money* (neighbour, after E03) | in work | the bag to Cain; "Be polite."; the bag's lion | - |
| ~ | *How to Be a Politician's Wife* (Ruby TV 2) | done | the packed suitcase; "He never shakes mine." | *A Star for You*'s "star" |
| 2 | *Toothgate* | paper, E05-E06 | Benny ruined; Vale's call | the tooth in the bagel |
| 3 | *Crisis Management* | paper, E06-E07 | three steps; a **5** on Vale's phone; Cain's worse problem | Benny's call; the lump |
| 4 | *BAGELS* | script, after E08 | Benny's ad | Benny's ruin: his way back |
| 5 | *The Official Photo* | paper, before E10 | Cain ruined on air; Ruby keeps the footage | the bag; the three steps |
| 6 | *The Fifth Floor* | paper, E14-E15 | the teal lock; the strip in her fist; **five** | the scandal (why a portrait); the watch; Otto cleared for five o'clock |
| tag | *On the House* | paper, after E18 | - | the free bagel; Benny's palm; "He never pays for anything." |
| 7 | *The Wrong Floor* | paper, after E18 | nothing | who the crack is from; the 5; the lock and the strip; the same brows; the hand he never shook for family; "Be polite."; the CUT button; "who pays?" → "On the house." |

**Plants with no payoff yet**

| Plant | From | Cheapest payoff (proposal) |
|---|---|---|
| "Fix it by Friday." / "Or I sue." | *Dr. Otto* | closed off screen: the tooth was done, his teeth are whole from E06 (`cross-check-v1.md`, row 4). The ceiling stays open |
| the Client's broken tooth | *Dr. Otto*, *Toothgate* | paid by the bagel in *Toothgate*; mended off screen |
| "I'll return the favor." | *A Star for You* | Ruby keeps the footage of Cain off air, once, for Vale: end of *The Official Photo* |
| Ruby's blackmail of the Client | his, 24 Dec; no film page | a film of its own or cut it. He may never learn it is she (S6) |
| Ruby's footage of the handover | *The Official Photo* | E18, with the arrest |
| Zoe's clip with 0 views | his, 24 Dec; its place is open | after the finale's cut the counter goes to 1: Vale watched it. Only if *The Official Photo* shows the 0 |
| Suzan's packed suitcase; she leaves | Ruby TV 2; his, 24 Dec | `season-2/runway/reusable/suzan-walk/` already walks: 2 s, anywhere after *The Fifth Floor* |
| the boy, who saw the men in the lift | politician page | keep unused, or a last look after the finale |
| Vale's tooth statuette | *Dr. Otto* | stands on his desk in the finale; the cut film lands on it |
| who won the election | *Vote for Cain* | Cain; he is the mayor by now (Tomas, 27 Dec, D107) |
| the house itself: nobody repairs it | #0 on | deliberate. It stays open, like the $80 |

**The older films** *Flora*, *Golden Lion*, *Found.* and *Lucky Cat* have scripts and rows in `STORYLINE.md`, but are not in his order of 26 Dec. Their thread, the envelope that grows from film to film, has no place on this map until he says whether they are made.
