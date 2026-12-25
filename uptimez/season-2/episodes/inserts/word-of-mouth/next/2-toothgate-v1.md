# Word of Mouth: *Toothgate* · plan v1 (24 Dec 2026)

Paper only. Everything is a proposal unless marked **his**. Replaces `scripts/wom-02-toothgate-script-v1.md` if picked.

## 1. One line, and why now
Ruby interrogates a bagel, live; every question costs its baker a customer, and he is happy: at last he was seen.
**Before it:** *Dr. Otto* leaves a broken tooth and "Friday. Or I sue." **It hands on:** Vale's phone call, so *Crisis Management* has its guest.

## 2. The engine
- **Wants:** Ruby wants a culprit; Benny wants to be noticed. Both succeed: that is the trap. The Client wants his bagel back.
- **Status:** Ruby up, Benny down; he believes he is up. He is not stupid, he is starved of attention.
- **0:01, physical:** a microphone held to a bagel in a guest's armchair; Ruby leans in and waits for its answer.
- **Loop:** Benny throws a bagel for joy; it falls into Ruby's armchair: frame 0.

## 3. Shots (about 26 s)

| # | s | Picture | Line | Asset |
|---|---|---|---|---|
| 1 | 0-2.8 | LIVE. The bagel in the armchair, large, the studio lamp on it. By 0:01 Ruby pushes the microphone at it and leans in. Serious, **eyes on the bagel** | RUBY "Do you regret it?" | `split/studio_downtime_C_v3.png`; body `ruby_R02`, face `ruby_R11`, pupils moved right in code; bagel: `bagel()` in `wom_toothgate_board_v1.py` |
| 2 | 2.8-4.3 | REPLAY, full frame: the Client bites in bliss, **CRACK!**, his tooth stays in the bagel | none | `gemini-orders/s2-wom01/39_client_bagel.png` + **39b** |
| 3 | 4.3-6.6 | half a second of silent bagel; Ruby turns to us, palm up | RUBY "The bagel had no comment." | `ruby_R20` |
| 4 | 6.6-8.8 | pull back: that picture is on a passer-by's phone. Three people walk to the kiosk; Benny waves with his whole arm | none | `set_gemini/exterior/kiosk_ext_02.jpg`; `crowd/hipster`, `green_coat_woman`, `pink_sweater_girl`, walk_R; Benny 09 |
| 5 | 8.8-10.2 | the first looks from phone to bagels, **turns on his heel** and walks out. Benny waves on, at his back | none | hipster walk_R, then walk_L |
| 6 | 10.2-15.2 | LIVE: the victim, cheek swollen. He looks past us, at the bagel | RUBY "How do you feel?" / CLIENT "I want it back." / RUBY "Your tooth?" / CLIENT "My bagel." | **39c**, cropped above the lap |
| 7 | 15.2-17 | the other two turn on the same step. Empty street; Benny's arm comes down | none | walk_L; Benny 09, then 01 |
| 8 | 17-19.2 | he holds up a bagel to check it; it slips: **TOK!** The counter cracks, the bagel does not | none | Benny 06, then 05; bagel and crack in code |
| 9 | 19.2-24 | a phone lights on the counter. Cut to Vale, calm; Benny, hands on his cheeks; Vale | VALE "I saw your bagel." / BENNY "You saw my bagel?!" / VALE "Everyone saw it." | Vale: `location-pack/vale/vale_sting_phone_v1.py`; Benny 15 |
| 10 | 24-25.2 | Benny, happier than ever, throws a bagel up; it leaves the frame | none | Benny 07, his dough replaced by a bagel |
| 11 | 25.2-26.2 | the studio, the armchair empty. A bagel drops in, bounces, stops with the tooth to us; the microphone enters: frame 0 | none | as 1 |

Benny: `characters/new_faces_library/bodies_v2/`. **Better on mute:** the crack is shown; phones explain the exits; people turn instead of just leaving; the stone bagel breaks something.

## 4. The questions, and continuity

**(a) Can it stand alone before *Otto*?** Yes, with shot 2. Without it a viewer meets an unexplained tooth. It needs only **39b and 39c**, not the finished film. If *Otto* is out first, shot 2 still works as a one-second reminder.

**Missing to finish #1 *Otto*:**
1. Gemini 39a-39d: no result is in the repo, only the four attachments.
2. Tomas's yes to rough v1 (25.8 s, held stills, 720p).
3. Animation: lips for four speakers, blinks, Otto's arm and drill, the slide of the tooth; then sound check, 1080 master, cover.

All seven voice takes exist (`voices01/`). 39d asks for a clean sheet and cotton in his mouth, but v4 has plaster on him and he speaks twice: drop the cotton, add the plaster in code.

**(b) E05's ceiling: no clash with *Toothgate*** (no Otto, no ceiling here). With #1 there is a seam: there Otto drills, the ceiling falls and he looks up (`wom-01-otto-script-v4.md:10`); in E05 it falls again and he blames the explosion (**his**, 24 Dec). It works if the first fall leaves him puzzled and the TV replay gives him a culprit. Keep #1's Otto baffled, never guilty; open E05 with crack 1 already there; he connects drill and ceiling only in *At Three*.

**(c) "Hungry."** Right idea, one word, too fast. Shot 6 keeps it and gives him two short lines with a pause: he is the victim, and he defends the criminal.

**(d) Benny's voice:** C, `im_nicola` (Tomas, 24 Dec 09:46). Superseded: Audition "You saw my bagel?!" and "Nobody found me.": **A `am_santa`** 1.0 (no use found in the repo), **B `bm_fable`** 0.95 (auditioned, not cast), **C `bm_lewis`** 1.05 (heard only blended into Mom). Picked from the repo's use, not by ear.

**Contradictions found**

| Where | Clash | Fix |
|---|---|---|
| `wom-02-toothgate-script-v1.md:22` "Need: nothing new" | 39b/39c not back; no Benny pose has a phone at his ear or taps a bagel | shots 8 and 9 avoid both poses |
| same, `:23` "the queue is back by E07" | `wom-03-crisis-management-script-v1.md:3` puts Benny's crisis between E07 and E08 | the queue returns by E11 (`g8-ai-bagel-chain-v1.md:57`) |
| Tomas, 23 Dec (memory): #1 reuses E04's office shot of "Sell him." | `wom-01-otto-script-v4.md:12` has him say it by phone from the chair | decision 2 |
| `wom_toothgate_board_v1.py:21` strap at y 1500 | the description zone starts at 1440 | captions at 1310, as `ruby-tv/tv_kit.py` |
| same, `:72` the Client's hands folded over his lap | the brief's hand rule | crop, or 39c |

**Also:** the FIND sticker must be on Benny's sign (after E04). E08's "Nobody found me." still holds: seen is not found. Ledger: nobody searches (S1); Ruby stays professional with the Client (S6); no Zoe, no Cain in the street.

## 5. Assets
- **Have:** the studio, Ruby, kiosk, walkers, Benny, Vale's phone and mouths, Ruby's and Vale's voices, the Client's recipe (`e01_voices.py`).
- **Need, Gemini:** 39b and 39c as already written, one attachment each. Nothing new.
- **Need, code:** REPLAY frame, phone pull-back, U-turn, counter crack, bagel fall; a phone lying on the counter and the sticker (each a prop sheet first).
- **Need, faces:** mouths for Benny and the Client.
- **Voices:** Ruby `af_sarah`, Vale `bm_george`, Benny open.

## 6. Risks
1. **The exits read as chance**, not as Ruby's doing. Test: shots 3-7 as stills, no sound, three cold viewers: "Why did they leave?" Pass 3/3.
2. **The falling bagel reads as a new scene**, not Benny's throw. Test: shots 10, 11, 1 as a 4 s loop: "Where did it come from?" Pass 2/3; else cut straight from the throw to frame 0.

## 7. Decisions for Tomas
1. **Release:** A) *Toothgate* may go before *Otto*, with shot 2; B) wait for *Otto*. **A:** two pictures unlock it instead of four plus a whole film.
2. **"Sell him." in #1:** A) E04's office shot, his 23 Dec pick; B) from the chair, as v4. **A:** 39d falls away; it needs E04's shot finished first.
3. **Client beat:** A) "I want it back." / "Your tooth?" / "My bagel."; B) "How do you feel?" / "Hungry." **A:** no one-word line, and he sides with Benny.

## 8. Effort: M
Stills and both tests can start now with the sketched cheek and tooth. Animation is blocked by 39b and 39c.

## 9. Revision (24 Dec, 09:18)
Decision 1 falls away. Order 39 is written and its four attachments are ready; 39b and 39c are needed here anyway, 39a and 39d finish *Dr. Otto*, whose voices and rough cut exist. Run all four in one sitting, finish *Dr. Otto* first, then this film. Shot 2 stays, as a one-second reminder. A stand-alone *Toothgate* is the fallback if 39a or 39d fails.
