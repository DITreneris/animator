# Word of Mouth #2: *Toothgate* · plan v2 (26 Dec 2026)

**Superseded in story by `2-toothgate-v3.md`** (Tomas, 26 Dec 08:30).

Paper only. Replaces `2-toothgate-v1.md`. **His** = Tomas said it, with the date. Everything else, every line included, is a **proposal**.
Paths start at `uptimez/season-2/`; **WoM** = `episodes/inserts/word-of-mouth/`. Times are estimates until the voices are recorded.

## 1. One line, and why now
**Ruby interrogates a bagel, live; everything she does makes it look guiltier, until it runs; and its baker has never been so happy.**

- **Left open by *Dr. Otto*:** the Client took a bagel, never paid, broke a tooth on it. The tooth stands in the bagel. Otto is famous from Ruby's ad.
- **Hands on to *Crisis Management*:** Vale tells Benny he has a crisis. Benny takes it as a present.
- **Slot (his, 26 Dec):** after *Dr. Otto*, before *Crisis Management*; between E05 and E06.

## 2. The engine
- **Mechanism, one:** Ruby treats a thing as a criminal, and by pure accident the thing behaves like one. It is silent. It sweats. It runs. It goes home.
- **Wants:** Ruby wants a culprit. Benny wants to be seen. They want the same picture on the screen, and that picture ruins him.
- **Status:** Ruby up, then she loses her suspect on air. Benny down in fact, up in his own eyes. The Client is the victim, and he is on the bagel's side.
- **Benny is not stupid.** He is starved of attention. In E04 his phone showed him 0 RESULTS; now the same phone shows his bagel. He proudly holds it out to his own queue, **and that is why they leave.**
- **The thief is the victim.** The replay shows the Client not paying, with Benny's palm out. Nobody in the film notices. No line says it.

## 3. From the tooth to Ruby: who gives her the bagel?
The finished *Dr. Otto* stops showing the bagel after shot 4d (checked in `WoM/wom_01_cut_v2.py`, shots 4-7, and in the pictures 39c and 39d). E05's script, release text and working process never mention this bagel or the Client's tooth (the only tooth there is the seal on the contract). So the way is free.

| | Way | For | Against |
|---|---|---|---|
| **A (recommended)** | **Dr. Otto.** The Client brought the bagel to the surgery with the tooth in it. Otto gives it to Ruby: his face is already in her ad, and he has just learned in E05 what being mentioned is worth | uses his new fame; no new scene; explains why the tooth is not back in the mouth | shown only by a tag, so some viewers miss it. The film works without knowing it |
| B | Benny picked it up and sent it himself | fits his hunger | he would know at once; "You saw my bagel?!" dies |
| C | The Client gave it to her | shortest | he wants it back; and it brings his love for Ruby into the plot (S6) |

**How A is shown:** a paper tag on the bagel with a tooth icon (a flat drawing of `location-pack/dentist/props/tooth_model.png`; not `poster_tooth.png`, which has a face) and one word, **EVIDENCE**. No name, no line, no Otto on screen.

**The Client and Ruby (S6):** she is only a voice in his shot, polite, with her LIVE smile before and after. He looks towards her first, softly, with the swollen cheek; then his eyes slide to the bagel and stay. He learns nothing. Nobody is off air near him.
**"Fix it by Friday":** his cheek is swollen here, so the film plays before that Friday. From E06 on his teeth are whole: Otto got it done, off screen, as every existing drawing of E06-E10 shows him. Nobody says "Friday" again; what nobody ever fixes is the ceiling (`cross-check-v1.md`, row 4).

## 4. Protect list
1. The microphone waiting for the bagel's answer (0:01).
2. Benny scares off his own queue with his own phone.
3. "Your tooth?" / "My bagel."
4. The bagel runs away and comes home.
5. "I have a crisis!", said like a man who won a prize.

## 5. Shots (opening A, loop A; about 30 s)
Asset words: *rig* = `runway/reusable/ruby-mic/ruby_mic.py`. *Bagel* = order 48a, or for now `bagel()` in `WoM/wom_toothgate_board_v1.py`. Benny's faces: `characters/new_faces_library/benny/NN.png`. LIVE lines are captions at y 1310 (`cap()` in `ruby-tv/tv_kit.py`), others are bubbles with tails.

| # | s | Size | Picture and action | Line | Who sees what | Asset |
|---|---|---|---|---|---|---|
| 1 | 0-1.3 | close | The armchair. In it, alone, the bagel, the tooth standing in the bite, the tag. Held 0.4 s. **By 0:01 a hand with a microphone shoots in and stops at the hole.** It waits | none | we meet the suspect | right armchair of `split/studio_downtime_C_v3.png`; *rig*, extend, her face still out of frame |
| 2 | 1.3-3.6 | two-shot | Ruby on the left, straight arm, eyes on the bagel. She asks. **Nothing happens.** She leans 2 % closer | RUBY "Do you regret it?" | Ruby at the bagel; the bagel at nobody | *rig*, hold; wall screen: TOOTHGATE |
| 3 | 3.6-5.3 | medium | Ruby to us, stop palm, wide eyes | RUBY "The bagel had no comment." | Ruby at us | `characters/ruby_library/ruby_R20.png` |
| 4 | 5.3-7.5 | medium | **That very picture is now on Benny's phone.** He holds the phone out to his queue, beaming | BENNY "That's my bagel!" | Benny at his customers; they at the screen | `episodes/04-first-contract/set/set_gemini/benny_self/35_benny_self_fixed.png`; screen swapped; face 11 instead of the sad one |
| 5 | 7.5-8.9 | wide | Three in the queue. The first looks at the phone, at the glass case, **turns on his heel** and goes. Benny waves after him with the whole arm | none | the other two watch him go | `.../exterior/kiosk_ext_02.jpg`; `characters/npc_walkers/crowd/hipster`, `green_coat_woman`, `gym_guy`; `bodies_v2/benny_09-16.jpg` cell 9 |
| 6 | 8.9-11.1 | full frame, tag REPLAY | From above: the Client takes the bagel, eats; Benny's palm stays out. Cut: **CRACK!** The tooth stays in the bagel, *ting* | none | we alone notice that he does not pay | `runway/reusable/bagel-sale/bagel_sale.webm` frames 8-44, **the wide one**; `gemini-orders/s2-wom01/back/39b_client_crack_A.jpg`, then `39b_client_crack_B.jpg` |
| 7 | 11.1-15.3 | split, LIVE | Above, the victim, cheek red and swollen. Below, the bagel in its chair with the microphone. He looks up to her, then **down at the bagel**, and stays there. On "My bagel." the good eye goes soft | RUBY (off) "How do you feel?" / CLIENT "I want it back." / RUBY "Your tooth?" / CLIENT "My bagel." | the Client at the bagel; Ruby unseen | `39c_5_hope.jpg`, `39c_4_one_eye.jpg`, cropped above the lap; pupils by `WoM/wom_01_alive.py` |
| 8 | 15.3-17.0 | two-shot | Ruby lifts one finger. **The studio lamp turns its head by itself** and hits the bagel with hard white light. The glaze begins to run; a sesame seed slides down like a drop | RUBY "Is that sweat?" | Ruby at the bagel | `ruby_R05`, cut from its wall; pupils moved right; the lamp is painted in the studio picture, tilted in code |
| 9 | 17.0-18.3 | close, low | On its own wet glaze the bagel slides off the seat, lands on its edge, stands for a moment... **and rolls out of the picture.** The mugs hop | none | nobody, for half a second | chair and table from studio C; bagel in code |
| 10 | 18.3-19.3 | medium close | Ruby, the microphone at an empty chair behind her. Shock, then joy: this is news | RUBY "He's running!" | Ruby after him, then us | `ruby_R25` for 8 frames, then `ruby_R05` |
| 11 | 19.3-21.8 | wide | The street. The bagel rolls in from the left. The last two see it coming, **turn and run**. Benny waves. The bagel hits the kiosk, **TOK!**, hops up and spins on the counter like a coin until it lies down | none | the two at the bagel; Benny at them | `kiosk_ext_02.jpg`; walkers' `walk_L` frames at double speed, then `walk_R`; star burst from the v1 board |
| 12 | 21.8-22.7 | medium | Benny, alone, eyes shut, his bagel at his moustache: home again. The phone lights up on the counter: VALE | none | Benny at nothing, blissful | `characters/new_faces_library/bodies/benny_F_bagels.jpg` cell 10, its bagel swapped, the steam removed |
| 13 | 22.7-24.0 | medium | Mr. Vale on the phone. Behind him his TV: an empty armchair, LIVE | VALE "Benny. I saw your bagel." | Vale at us | `location-pack/vale/vale_sting_phone_v1.py` |
| 14 | 24.0-25.4 | medium close | Both hands on his cheeks, eyes round | BENNY "You saw my bagel?!" | Benny at the phone, then us | `bodies_v2/benny_09-16.jpg` cell 15; phone on the counter by code |
| 15 | 25.4-27.6 | medium close | Vale, nearer. A pause between the two lines. One corner of the mouth goes up: he smells money | VALE "Everybody did." (pause) "You have a crisis." | Vale at us | as 13; his closed mouth (`vale`), one corner raised in code |
| 16 | 27.6-29.4 | medium | Benny takes it in. Silence, 8 frames. Then the happiest face of the season; the bagel flies up and out of the frame | BENNY "I have a crisis!" | Benny up, after the bagel | face 21, then 12; `bodies_v2/benny_01-08.jpg` cell 7, the dough ring and its lines removed |
| 17 | 29.4-30.2 | close | The empty armchair. **The bagel drops in from above**, bounces once, turns the tooth to us, stops: frame 0 | none | we do | as 1 |

**No news panel twice in a row:** Ruby's head-on shots are 3 and 10 only, each followed by the street or an action. The call (13-16) is the only talk block: four short cuts, two rooms, and Benny's body grows each time.
**If it runs over 30 s:** cut 12 first, then 2's lean. Never 5 or 11.

**First frame:** cream armchair on the red carpet, straight on; the bagel upright in the middle, about 500 px across, bite and tooth at the upper right, tag hanging down; centre at about x 540, y 850. No text, nothing scaling in.
**Last frame:** the same picture, the bagel at rest, no microphone yet. Not a rewind: it is the same bagel Benny has just thrown, coming down on the other side.

## 6. Three openings (each by 0:01, readable with no sound)

| | Opening | Picture at 0:01 | Good | Bad |
|---|---|---|---|---|
| **A (recommended)** | **The question** | a hand rams a microphone at a bagel in an armchair and waits | it is the film's one idea in one frame; the rig exists; new in the series | needs the microphone to be big |
| B | **The escape first** | the street at dusk; two adults run from a rolling bagel | the biggest movement | we do not know why they run, and the order must be turned round: 11 first, the call before the lamp, "He's running!" as the end. Fits only loop B |
| C | **The mugshot** | a height chart. FLASH: the bagel from the front, a ring. FLASH: from the side, a plain flat loaf | the quickest laugh, all code, a good cover | starts on a drawing, not on people; Ruby comes only at 2 s |

A, because the rule asks for one physical action by 0:01 and A alone also shows who asks and who is silent. C can be used on the cover whatever he picks.

## 7. Two loops
- **A (recommended): the throw.** Benny throws the bagel up for joy; it falls into Ruby's armchair. Joy causes the next interrogation. The cause is in the picture.
- **B: the second escape.** Benny puts both thumbs up (`bodies/benny_F_bagels.jpg` cell 11). Behind him the bagel tips off the counter and rolls out to the right. In the studio it rolls in from the left, hops into the armchair, stops. The criminal turns himself in. No thrown hand needed, but it repeats 9 and 11.

Neither is the loop of *Be My Guest* or *Dr. Otto*, where the camera goes into a screen.

## 8. Lines

| Line | Speaker, voice | State |
|---|---|---|
| "Do you regret it?" | Ruby, `af_sarah` | **A:** a question about feelings; no knowledge needed. **B** "Who do you work for?" **C** "Where were you at lunch?" |
| "The bagel had no comment." | Ruby | proposal, from v1 |
| "That's my bagel!" | Benny, `im_nicola` (his, 24 Dec) | **A:** says why he shows the phone. **B** "Look! That's me!" **C** no line, only the phone |
| "How do you feel?" / "I want it back." / "Your tooth?" / "My bagel." | Ruby; the Client, voice as in *Dr. Otto* (`client_line` through `episodes/01-breaking/e01_voices.py`) | **A:** four short lines with pauses (his rule, 24 Dec: one word goes too fast). **B** "How do you feel?" / "Hungry. Very hungry." |
| "Is that sweat?" / "He's running!" | Ruby | proposals |
| "Benny. I saw your bagel." / "You saw my bagel?!" / "Everybody did." | Vale, `bm_george`; Benny | from v1; he says the name because they met in *Be My Guest* |
| "You have a crisis." / "I have a crisis!" | Vale; Benny | **A:** the hook and the joke in one. **B** "You need me." / "Somebody needs me!" **C** "Don't be sorry yet." (leads into Step one, but nobody laughs) |

**Check by ear:** "He's running!" / "You have a crisis." in the final mix. Lips: Ruby `ruby-tv/01-otto/film/lips.py`; Vale's three painted mouths; the Client `episodes/02-risen/e02_lips.py`, as in *Dr. Otto*. **Benny's mouths** are built from his faces 15, 21, 22, 11, 24.

## 9. Sound
Support only; every joke is in the picture. Show theme low under LIVE. Lamp click, one drip, rolling on carpet, then on stone. TOK (kiosk), a coin spinning down. The music stops for 8 frames before "I have a crisis!" and runs through the seam. Dry voices.

## 10. Hands

| Shot | Hand | Comes from | State |
|---|---|---|---|
| 1, 2 | Ruby holds the microphone out | *rig* (hand from a Gemini picture) | HAVE |
| 3 | Ruby, stop palm and microphone | `ruby_R20` | HAVE |
| 4 | Benny holds the phone; palm on his chest | `35_benny_self_fixed.png` | HAVE; only screen and face change |
| 5, 11 | Benny waves | `bodies_v2/benny_09-16.jpg` cell 9 | HAVE |
| 5, 11 | the walkers, a phone in hand | `crowd/<name>/walk_L`, `walk_R`, both drawn | HAVE |
| 6 | the Client takes, bites; Benny's palm | the clip; 39b A, B | HAVE |
| 7 | the Client's hand on his cheek | 39c, pictures 4 and 5 | HAVE; the other hand is cropped off |
| 7 | the microphone below, no arm | *rig*, only hand and microphone in frame | HAVE |
| 8, 10 | Ruby, one finger up | `ruby_R05` | HAVE |
| 10 | Ruby, both hands on her mouth | `ruby_R25` | HAVE |
| 12 | Benny holds the bagel at his face | `bodies/benny_F_bagels.jpg` cell 10 | HAVE; the bagel goes **under** his fingers |
| 13, 15 | Vale, phone at his ear | `location-pack/vale/gemini/people/31b_vale_moves_A.jpg` cell 3 | HAVE |
| 14 | Benny, hands on his cheeks | `bodies_v2/benny_09-16.jpg` cell 15 | HAVE |
| 16 | Benny, both hands thrown up | `bodies_v2/benny_01-08.jpg` cell 7 | HAVE |

**No hand has to be ordered.** Nobody touches the lamp: that is the joke, and it saves a hand.
Not used: Benny 5, 12, 14, 16 (12 and 16 fold the arms over the body); `bodies/benny_W_walk.jpg` cell 13, the phone at his ear (profile, small head, no mouths).

## 11. What the pictures say (opened 26 Dec)
- **39b and 39c are back and good**, so v1's block is gone. The bagel in 39b is orange, with light seeds, a bite with pale crumb and one tooth with two roots. The code bagel is flatter and simpler: next to 39b it will look like another bagel.
- **The studio lamp** stands right of the guest's chair. On the v1 board its head is under the top bar (about y 100-560 there). Move the camera so that the head sits below y 240 and left of x 940, or shot 8 fails.
- **The *rig*** looks and reaches to the right, so the guest is always the right armchair. Its README warns that a low guest gets the microphone past her sleeve: lift the chair, not the arm.
- **Real scale:** a bagel is under half of Ruby's head. In a two-shot it would be about 150 px. That is why frame 0 is a close-up and 2 is cut tight. Do not blow the bagel up in the two-shot.
- **35_benny_self_fixed:** in 1080x1920 the phone is at about x 400-640, y 610-1010, his face at x 670-850, y 740-960: clear of the zones. The face is sad and must be replaced; the head is a little tilted, test the patch first.
- **The sale clip** has Pam and Sofía in the queue. That is right: they were there in *Dr. Otto*.
- **The walkers** have their eyes on their phones in every frame, also when they run in 11. Good for 5, weak for 11: the turn, the speed and a hop at the bagel must carry the fright. If test 2 fails there, order one frightened walker.
- **Kiosk wide:** Benny's face is small there. In 5 and 11 only the wave and the running have to read.

**Zones:** faces and the bagel stay in y 240-1440 and left of x 940 for y 760-1720. In 7 the split line is at about y 900, the caption at 1310-1400. In 11 the walkers' feet and the rolling bagel must stay above y 1440: raise the camera compared with the v1 board (feet at 1540).

## 12. Reuse
Studio C; *rig*; Ruby R05, R20, R25; `ruby-tv/tv_kit.py` (header, LIVE, captions); the sale clip; 39b, 39c; kiosk 02; three walkers; Benny's sheets and faces; the FIND sticker code in `WoM/wom_don_podcast_benny_v6.py` (`st`); Vale's phone; `WoM/wom_01_alive.py` for pupils, blinks, tilts; Vale's living room as his sting uses it.

## 13. Missing, with cost

| What | Who | Cost |
|---|---|---|
| **48a** the bagel in four positions, painted like the others | Tomas, Gemini, one attachment (appendix) | free of credits; one sitting |
| The tag, phone lying on the counter, TOOTHGATE on the wall screen, REPLAY tag, height chart (only for C) | code; the tag and the lying phone go on a prop sheet first | free |
| Bagel: roll, slide, spin, drop; glaze running; lamp turning | code | free |
| Benny's mouth set; the face patch on picture 35 | code from his library | free |
| Voices: Ruby 6 lines, Benny 3, the Client 2, Vale 3 | Kokoro | free |
| Runway | not needed | 0 credits |

The film can go to stills with the code bagel while 48a is pending.

## 14. Clashes, checked

| Where | Clash | Fix here |
|---|---|---|
| v1, shot 8 | the counter cracks, but E06, E08 and *BAGELS* use the clean kiosk picture | no crack. TOK, a hop, nothing broken |
| v1, section 4 | "no Benny pose has a phone at his ear" | one exists (section 10), still not useful |
| `runway/reusable/bagel-sale/README.md` | the zoomed version is kept for the end of the season (his, 25 Dec) | only the wide file, no push-in |
| `3-crisis-management-v1.md`, shot 1 | Benny opens wet-eyed and sorry; we leave him overjoyed | **for that film:** he is sorry with enthusiasm, to stay on the show. One face change |
| `WoM/scripts/wom-02-toothgate-script-v1.md` | the queue is back by E07 | struck: back after *BAGELS*, see below |
| E08 "Nobody found me." | he was on TV | holds: seen is not found. FIND still says 0 |
| S1, S6, S13, S15 | no search is run; Ruby stays professional; no money bag; no Zoe, no Cain in the street | clear |
| E10: the Client empties the dome | the dome must be full | it is never touched here |
| `episodes/running-gags/invisible-customer-v1.md` | people pass Benny without looking | here three look at last, and leave: the same gag, turned round |

**Benny works normally again:** nothing at the kiosk breaks, nothing is closed, no sign comes down. The FIND sticker stays on his sign (E04). **No queue at the kiosk from here to *BAGELS*;** Mom's twelve bagels there break the spell, and E10 has its queue (`cross-check-v1.md`, row 6). One lone customer in between is fine: **Father in E07**, who already stands there paying in cash (`kiosk-pay-library/front_solo/`): a man who is not afraid of a tooth. No line needed.

## 15. Tests before the board is locked (stills, no sound, fresh viewers)
1. Shots 3, 4, 5: "Why did the man leave?" Pass: 3 of 3 name the phone or the bagel.
2. Shots 8, 9, 10: "What happened to the bagel?" Pass: 3 of 3 say it ran or rolled away.
3. Shots 13-16: "Is the baker happy or sad, and why?" Pass: 2 of 3.
4. 16, 17, 1: "Where did the bagel come from?" Pass: 2 of 3; if not, loop B.

**Effort M.** Order: 48a and voices, prop sheet, stills of 1, 4, 7, 8, 11, his word, then the rough cut.

## 16. Picks for Tomas
**Picked 26 Dec 08:22: 1 A, 2 A, 3 A.** Also: the club's lion is painted out of Zoe's photo (A). First stills: `wom_02_stills_v1.py`, props `wom_02_props_v1.py`; the code bagel now matches 39b, so order 48a is only needed if he wants it painted.
1. **Opening:** A the question / B the escape first / C the mugshot. **A.**
2. **Who gave Ruby the bagel:** A Dr. Otto, shown by the tag / B Benny / C the Client. **A.**
3. **The end:** A "You have a crisis." / "I have a crisis!" and the throw / B the second escape, with the same lines. **A.**

---

## Appendix: Gemini order 48a, the bagel
Number 48 is the next free one (44 and 45 are Ruby TV's) in `gemini-orders/` today; change it if another film takes it first.
New Gemini chat. Attach **one** file: `gemini-orders/s2-wom01/back/39b_client_crack_A.jpg`. Square, 1:1. Two takes, keep both. Save as `48a_bagel_A.png`, `48a_bagel_B.png` in a new folder `gemini-orders/s2-wom05/`.

> Draw only the bitten bagel from the attached picture, large and clean, four times on one square sheet, two rows of two, the same distance apart. Leave out the man, his hand and the kiosk. The background is one plain flat mid-green colour with no shadow on it and no lines between the drawings.
>
> It is the same bagel every time: a round golden orange ring with small pale sesame seeds, a small round hole in the middle, and one bite taken out of the upper right edge. The inside of the bite is pale cream crumb. Exactly one white human molar is stuck in the bite. The crown of the tooth stands up out of the crumb and has two soft bumps on top. The tooth has two short roots, and their tips are pressed into the crumb. The tooth is about one fifth of the bagel's width and the same size in all four drawings.
>
> Top left: the bagel stands upright and faces us directly, a full ring; the hole is fully visible and you can see through it.
> Top right: the same bagel stands upright, turned halfway to the side, so the ring looks like a narrow oval and the thickness of its edge is visible; the tooth is still visible at the top.
> Bottom left: the same bagel stands upright, seen exactly from its edge, as a narrow upright shape with rounded ends; the hole cannot be seen; the tooth sticks out at the top.
> Bottom right: the same bagel lies flat on its back, seen from slightly above, as a wide flat oval with the hole visible; the tooth points upward.
>
> Flat cartoon style as in the attached picture: thick, even, very dark brown outlines, flat colours, one simple lighter shape for the shine. No hands, no face or eyes on the bagel, no plate, no blood, no words, no numbers, no logo, no effect lines.

**Check when it comes back:** one bite and one tooth in every drawing, the bite in the same place; the green shows through the hole at the top left; no shadow on the ground. For shot 9 the glaze is run in code on the top left drawing.
