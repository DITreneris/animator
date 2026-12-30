# Ruby TV: the next three films (v1)

> **30 Dec: *Mom Is Leaving* is finished** ([release](07-mom-leaving/mom-leaving-release.md)), with guards who carry her out, not as in §2, which is history. Only film 2, *But.*, is still a proposal.

> *The Debate* is now made in its own chat from another concept, with the money bag (Tomas, 27 Dec; branch `uptimez-s2-ruby-tv-debate`). It is finished too; §4 here is history.

Paper only. **Every title, line and beat here is a proposal** unless it says **his** (Tomas's pick). Nothing is drawn yet; the pictures named were looked at.
Paths start at `uptimez/season-2/`. `R/` = `runway/reusable/`. `[MG]` = in `R/ruby-mom/`, on main since 27 Dec. `[P]` = Project doc, folder `claude/`.

**Order proposed:** 1 *Mom Is Leaving* → 2 *But.* → 3 *The Debate*.

## 1. What is already said

| What | State | Source |
|---|---|---|
| *The Debate* | his: later, first Dad and the club ad. **Both are finished, so its turn has come.** A ten-frame draft board exists | memory `word-of-mouth`; `ruby-tv/02-suzan/film/ruby_tv_next_boards_v1.py`, `debate()` |
| *Now the Weather*, *Nothing* | draft boards, same file; never picked. The README lists them as next | `ruby-tv/README.md` |
| Mom's gags (microphone, kisses, handshake, walk-out) | his: for the second half of the season, not looped, take the reusables and do not reopen them | `[P] ruby-tv-mom-alpha-planas-v1.md`; `[MG] R/ruby-mom/` |
| Mom holds viewers | his hypothesis, maybe a comedy line of her own; one film proves nothing, 2-3 are needed | same |
| Ruby holds the microphone out | his: keep it as a reusable gag for live interviews. No finished film uses the cut-off version | `R/ruby-mic/README.md` |
| Ruby asks and never listens to the answer | his (D46) | `season-2-concept-v4.md`; memory `season-2` |
| "Come on my show. Bring your problems." | his line in *The Next Table*; it leads to *The Debate* | `[P] kaimyninis-staliukas-scenarijus-v1.md` |
| Suzan leaves Mike after the elections, the suitcase walk is ready | his. Whether the season has a vote is **open** | `R/suzan-walk/`; `[P] word-of-mouth-penki-filmai-v2.md`, pick 5 |
| "We'll be right back." | cut from *Lost Count*, kept for another Ruby TV film. E02 closes on it too | `ruby-tv/03-dad/README.md` |
| Ruby's own version of the terrace | in work elsewhere: not touched | `[P] trys-agentai-kiti-filmai-v1.md` |

**The format, read from the five finished films:** 18-30 s; one place that never leaves the broadcast; LIVE lamp; captions, no bubbles; 6-12 short lines; one rule the viewer learns by the second beat and then waits for; the last beat explains or needs frame 0.
**Mechanisms spent:** the smile that won't turn off (01), the lamp (02), losing count, and the guest taking the microphone to ask back (03), the palm on the lens (04), the screen that contradicts the speaker (05), the guest talking on without sound (*Be My Guest*).

## 2. Film 1: *Mom Is Leaving* (20.5 s)

**Mechanism:** Mom says goodbye and does not go; each goodbye is followed by one more thing.
**Who wants what:** Ruby wants to end the show, Mom wants to be sure she eats.
**Without sound:** the armchair is empty, Ruby melts, the same armchair is full. Everyone has stood in a hallway with a mother like this.
**0:01:** Mom marches out, Ruby collapses with relief, and at 0.9 Mom is back in the chair as if she never moved. A hard cut: her way back is never shown.

| s | Picture | Line |
|---|---|---|
| 0.0 | Mom mid-step, leaving. 0.5: Ruby sags, hand on her forehead (take 08) | MOM I'm leaving. |
| 0.9 | Mom sits there, sweet (04). Ruby jumps (07) | MOM One more thing. |
| 2.7 | the two of them; the microphone goes to Mom | MOM Are you eating? |
| 4.0 | Ruby on camera, the smile | RUBY Of course. |
| 5.0 | Mom, arms crossed (06) | MOM You're not. |
| 6.4 | goodbye two: hearts there and back (12, 11, 10, 9) | RUBY Goodbye! |
| 8.6 | the chair is empty. Ruby to us, fast | RUBY We'll be right... |
| 9.8 | Mom is back. Ruby's smile stays, her eyes go to the chair | MOM Take a coat. |
| 11.4 | goodbye three: the handshake. Ruby shakes; Mom keeps the hand and leans in (18, 17) | MOM Call your mother. |
| 13.8 | Ruby stops smiling for the camera; a small real look | |
| 14.8 | LIVE is dark. Ruby stands, phone at her ear (R17) | RUBY Hi, Mom. Yes. I'm eating. |
| 17.6 | the studio: now **Ruby's** chair is empty. Mom alone, offended | MOM She didn't say goodbye. |
| 19.8 | Mom gets up (15) → 0.0 | |

**Loop:** she stands up because she is offended, and frame 0 is that walk-out. A narrative loop with a hard cut: say so in its README, not "seamless".
**The turn:** the one who cannot leave stays; the one who had to stay has gone. And Mom won.
**Have:**
- `[MG] R/ruby-mom/`: `gags.py` (`isejimas`, `buciniai`, `rankos`), cut-outs 01-18, `studio_empty.png`, sheet.
- `ruby-tv/05-alpha/film/film.py`: lips for Mom and Ruby on these same takes; `film/set/`.
- `characters/ruby_library/ruby_R17.png` (the call); another way for that beat: `characters/ruby_library/runway/ruby_phone_lipstick.webm`.
- `R/live-captions/`.

**New Gemini pictures: 0.** If the 14.8 cut looks like another show, **one**: "Ruby stands beside her armchair in this studio, a phone at her right ear, the other hand on her hip, the small smile of someone being told off by her mother." Attachments: the work frame with R17's own hand in place + take 04 (chair, line, light).
**Season:** released in the second half (his rule for these gags), E10-E13, no plot. **Must not show:** S13 (what Mom saw: she says nothing about money), S6 (no question about a boyfriend).
**Retention:** Mom is there from frame 0, at the length of *Every Alpha Male Has a Mom* (20.5 s) and with no Don and no season 1 shots. So it asks a cleaner question: does **Mom** hold them, or Don being fussed over? Compare the average percentage viewed after the same number of days, and the share left at 0:03. *What Door?* (20.7 s, no Mom) is the control. Three films still prove nothing alone; no copy of a joke, or the test measures the repeat.
**Risks**
1. The hard cut may read as an editing fault. Test 0.0-2.7 s first on cold viewers. Cure: Ruby's jump must come one beat after the cut, not with it.
2. The angry Mom (06, 15, 16) has a rounder head than the calm one: never both inside one shot.
3. Four of his approved gags become parts of a film. He ruled the *bloopers* not looped; this film loops, the reel stays as it is.
4. "Goodbye!" must be Ruby's third try in the viewer's mind: the empty chair has to stay at least 0.8 s.

## 3. Film 2: *But.* (19 s)

**Mechanism:** Ruby asks people about her show and takes the microphone away at the word "but".
**Who wants what:** they want to finish the sentence, she wants the first half.
**Without sound:** a mouth opens, the microphone leaves, the guest follows it and falls out of the picture. The rule is clear after two guests.
**0:01:** Benny is already talking. The microphone whips away at 0.5, he leans after it and drops out of frame; his hat hangs in the air for one beat, then follows.

| s | Picture | Line |
|---|---|---|
| 0.0 | the arm is out, Benny mid-sentence; whip, lean, gone, hat | BENNY I love your show, but... |
| 1.6 | Ruby to us, microphone at her mouth | RUBY He loves my show! |
| 3.2 | Dr. Otto; whip; his grin tips out the same way, stiff as a board | OTTO Beautiful smile, but... |
| 5.0 | Ruby | RUBY He loves my smile! |
| 6.4 | Flora; she sees it coming and talks faster; whip; two flowers stay in the air | FLORA I watch it every day, but... |
| 8.2 | Ruby, blissful | RUBY Every day! |
| 9.6 | the arm goes out again. Dad. He looks at the microphone, then at her | |
| 11.2 | nobody speaks. Her smile starts to ache; the microphone goes a little nearer | |
| 13.0 | Ruby takes it back, radiant | RUBY See? No but! |
| 15.0 | the two of them. Dad had only been thinking | DAD But. |
| 16.6 | Ruby, frozen smile; the eyes go to him, then to us | |
| 18.0 | she throws the arm out the other way → Benny, 0.0 | |

**Loop:** she needs a better opinion, so she asks again from the start. Dad's look must hold: he is not joking (canon: never funny on purpose).
**Have:**
- `R/ruby-mic/` (arm out, any guest height; heads measured for Otto and Benny; `hold` shorter than the line = "cut off", listed there as an idea) and `R/ruby-talk/` for her own lines. The hand rule there and in lesson 316 holds: the arm is out or the clip is used.
- Guests: `characters/new_faces_library/bodies_v2/benny_01-08.jpg`, `otto_01-08.jpg`, `flora_01-08.jpg`; faces in `new_faces_library/<name>/`.
- Dad: `ruby-tv/03-dad/gemini/dad_one_take.jpg` and `work/film.py` (eyes, brow).
- Place: `split/studio_downtime_C_v3.png`, a plain window behind them. **Not the kiosk:** *Toothgate* has Ruby and Benny there.

**New Gemini pictures: 1.** Dad standing in the studio, waist up, hands at rest, looking straight ahead: every Dad we use on air sits behind a table. Attachments: the work frame with his hands in place + `dad_one_take.jpg`. The falls are the finished figures turned and dropped in code; no new hands.
**Season:** free, best E05-E09: Flora and Otto are known by then, Father still calm. Before *Toothgate* or well after it: there Benny is frightened of Ruby. **Must not show:** S12 and S13 (nobody says who pays; Dad's "But." is about nothing).
**Risks**
1. Three guests with one gag is a template inside the film. Each fall must differ (follows, tips, races). If two of them look alike on the board, cut Flora: 17 s.
2. On mute the word "but" lives in the caption. The picture must work with captions covered: test that first.
3. Dad's "But." is one word (his rule: one word passes too fast). The silence before it and 1.6 s after it carry it.
4. Four voices in 19 s, more than any film so far. Flora has no picked voice.
5. Next to *Be My Guest*: there the guest loses his sound, here his microphone. Do not add empty captions.

## 4. Film 3: *The Debate* (22 s)

**Mechanism:** two candidates, one man: his suit is blue from one side and red from the other, so he only has to turn round to disagree with himself.
**Who wants what:** Ruby wants a fight for the ratings, Mike wants every vote.
**Without sound:** two boxes and never two people. The costume does the joke, and it is already his.
**0:01:** Mike waves in the blue box, walks out across the gold bar and is in the red box, red, waving. The blue box is empty.

| s | Picture | Line |
|---|---|---|
| 0.0 | blue box: he waves himself out, crosses at 0.6, arrives red | |
| 1.6 | Ruby, cue cards | RUBY Two candidates! |
| 3.2 | Mike in blue; the red box is empty | RUBY Will you fix the ceiling? BLUE Yes. |
| 6.0 | he turns, two steps, now red | RUBY Will you leave it alone? RED Yes. |
| 8.8 | Ruby, delighted | RUBY They hate each other! |
| 10.6 | the wide | RUBY Now shake hands. |
| 12.2 | he offers a hand, runs round to take it, nobody there; again, faster; his hair arrives a beat after him | |
| 16.0 | stuck on the bar, a hand out to each side, half blue, half red | |
| 17.4 | Ruby | RUBY Finally! A compromise! |
| 19.2 | the wide | RUBY Who won? CAIN Yes. |
| 21.0 | he turns and walks into the blue box → 0.0 | |

**Changed from the draft board, with reasons:** the BLUE CORNER / RED CORNER plates are out (no new cards in the studio, and the colour says it); the 9,999 → 10,000 counter is out (a second joke; the record already belongs to Suzan's film); the last question gives his only word a reason.
**Loop:** a walk through the bar that never ends: this one can be truly seamless.
**Have:** `characters/politician/` (`smile_R_01-06`, `smile_L_01-06`, `turn_01-08`: colours and turns are right as drawn); `ruby-tv/02-suzan/film/gemini/45e_empty_hands.jpg` (hands out to both sides, the 16.0 beat, on green); `ruby_tv_next_boards_v1.py` (`split`, `put`); `characters/ruby_library/ruby_R03.png`, `ruby_R04.png`; `episodes/inserts/word-of-mouth/voices_cain/yes1.wav`.
**New Gemini pictures: 1.** Mike from the side, blue side to us, right hand offered for a handshake, leaning in. The other side is a second picture only if the mirrored one with the colours swapped in code fails. Attachments: the work frame + `politician/smile_R_01.png`.
**Season:** after *Follow the Money* and *The Next Table* (she invites him there), before *The Official Photo* (before E10): after the scandal it is another film. **Must not show:** S13 (no bag, no money question), S15 (no word on children), the bomb (the ceiling is only a ceiling; no floor number).
**Risks**
1. Without the plates cold viewers may take him for twins. The empty box must be in every wide. If the test fails, the plates come back.
2. "Yes." is one word three times: it is his running word, so the pauses do the work.
3. It waits for two films in work elsewhere. Paper and the one picture can be ready; the release cannot be first.
4. Politics: he belongs to no party, no flags, no real names.

## 5. Dropped or put off

| Idea | Why |
|---|---|
| *Now the Weather* | cute: the sun slides down, then a list of floors with one joke each. It needs four sets, and "Thunder at three" points at the bomb, which Ruby never learns |
| *Nothing* (Dad on the empty bagel) | the joke is spoken, the picture is a price going up. It belongs to AI-6 of the bagel chain, E13-E14, after films not made yet |
| Suzan leaves, live | the best one in reserve: Ruby reports "Never stronger!" while Suzan passes behind her with the suitcase, again and again. The walk is ready in both directions. **Blocked** until he decides whether there is a vote; it would also be a second Cain film in a row |
| Mom takes the microphone and runs the show | Dad did it in *Lost Count* |

## 6. Only Tomas can pick

1. **When Mom's film comes out.** A: made now, released in the second half, as he ruled. B: released soon, so the test of the hypothesis has a second number earlier. C: made after *The Debate*.
2. **How *But.* ends.** A: Dad's "But." (as above). B: Dad says nothing at all and Ruby thanks him. C: another last guest.
3. **The ceiling question in *The Debate*.** A: keep it, it ties into the house's falling ceilings. B: taxes. C: he writes the pair himself.

## 7. Ranking

| # | Film | New pictures | Why there |
|---|---|---|---|
| 1 | *Mom Is Leaving* | 0 | the art, the acting and the lips exist; the most familiar situation; the second number for the hypothesis; the ending is felt, not only clever |
| 2 | *But.* | 1 | the strongest first second and Ruby's own fault as a machine; but four voices, and it stands or falls on three different falls |
| 3 | *The Debate* | 1 | the cleanest picture of the three and the only truly seamless loop; waits for *The Next Table* |

If the 2.7 s cut test of film 1 fails twice, start with film 2: do not rescue the cut with an explaining line.
