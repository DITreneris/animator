# Word of Mouth: "Be My Guest" · v1 (23 Dec 2026)

Tomas, 18:20: a film about Don and Mr. Vale: how they met, how Vale asked him to his podcast, what happened there. **Everything below is a proposal, every line too.** About 30 s, 9:16. Board: `wom_don_podcast_board_v1.py` (finished assets, no credits).

**Place: E03 → E04.** In #0 Vale wants "the one who pays him"; at E03's dinner the Client gets Vale's card and does not call. So Vale goes through the man he saw on TV. Don is a star since E02 and has not sold anything yet: he is sold to one film before his own first sale (E04). It is also the podcast's first day: the boxes in the lift are the studio.

**Two wants.** Vale wants the name behind Don's money. Don wants to be asked about himself (and to sell FIND). **The mechanism: a raised finger is a bid.** Don lifts a finger whenever he has something to say; Vale takes it as an auctioneer would. One finger, $1,000; an open palm, $5,000. **The picture:** Don, finger up, beaming, under his own price. **Status:** star → guest → sponsor. **0:01, physical:** he lifts a finger to speak, and Vale, not looking, hangs his headphones on it.

| # | Picture | Line | s |
|---|---|---|---|
| 1 | the lift stops at 2; Vale and his boxes. Don lifts a finger: at 0.8 s the headphones hang on it | | 2.0 |
| 2 | Vale looks at him at last | "The bald one." (Ruby's words in #0) | 1.6 |
| 3 | Don, delighted | "You know me!" | 1.2 |
| 4 | Vale | "Be my guest." | 1.4 |
| 5 | Don, a finger again | "For free?" | 1.2 |
| 6 | Vale | "Guests never pay." | 1.8 |
| 7 | the podcast, ON AIR; the screen: Today's guest: DON. His finger goes up; Vale presses a button without looking; **$1,000** appears over Don's head. He does not see it | "It finds everyone!" | 3.0 |
| 8 | Vale, dry | "Can it find me?" | 1.6 |
| 9 | the finger; ding: **$2,000** | "You're right there!" | 2.0 |
| 10 | Don turns round: Today's **sponsor**: UPTIMEZ. He waves it away with an open palm: ding ×5, **$7,000**. Vale looks at the palm | "No, no, no!" | 3.2 |
| 11 | the palm again: **$12,000**. Vale's finger stays on the button | "My boss pays!" | 2.2 |
| 12 | Vale already has the phone at his ear; the crooked smile. Beside him Don has thought of one more thing: the finger; ding, **$13,000** | Vale, to Ruby: "Found him." | 3.0 |
| → | the finger up = frame 0: the finger in the lift, and the headphones land on it | | |

**Sound:** the lift's ding is the auction's ding. Vale's podcast theme (`location-pack/vale/music`), cut on "sponsor".

## Against the canon
- **S1/D101 kept:** Ruby and Vale learn only in #5 that FIND finds nothing. Here nobody searches: "Can it find me?" gets "You're right there!". It plants #5, where Vale's own name gives 0 RESULTS.
- "Found him.": the man FIND never finds is found by asking Don.
- D89 kept: the Client becomes Vale's customer after E09. The bill for $13,000 lies unanswered until then ("He never pays for anything.").
- D81: no badge. D61: no new face. S14, S15: untouched.
- **Clash:** *Golden Lion* (#4, script, not picked) has the same device: Don orders with one finger, two fingers, the whole hand, and gets a bill. One of the two must change; proposal: keep it here, and there he only says "Same as him.".
- *Crisis Management* uses the same button to mute Benny: here it is planted as the money button.
- Vale's boxes: his living room 1 has stood since #0; these are the podcast's.

## Have / need
Have: Don point, calm, worry, shock (`don_seat_cut.py`, from order 29), Vale's mouths, the button hand, the phone, the plates, the voices (`am_onyx`, `bm_george`).
Need for motion: Don's hand on its way (table → finger → palm). One Gemini sheet, then code:

> Attach: `location-pack/dentist/tv/29_ruby_don_gemini.jpg` and `location-pack/vale/gemini/people/31d_otto_table.jpg`. "Keep the bald man with the headset from picture 1 exactly: his face, the one curl of hair, the grey headset, the open navy vest, the white shirt, no badge, no tie. Draw him four times in a 2 × 2 grid in the framing of picture 2: seated behind a wooden table edge, seen from the waist up, turned a little to the left, plain light background, thick dark outlines, flat colours. The same size and place in every cell; only the arm on the left of the picture and the face change. 1: both hands resting on the table, a happy open smile. 2: that arm half raised, the index finger beginning to lift, mouth closed, eager. 3: the index finger straight up beside his head, mouth open, smiling. 4: the open palm with five fingers held up towards the left, eyebrows worried, mouth open. Every hand has exactly four fingers and a thumb. No text, no other people."

## v2 (Tomas, 18:32: "a very unclear sheet, revise"), proposals
Board: `wom_don_podcast_board_v2.py`. **The raised finger as a bid is dropped** (it needed explaining, and *Golden Lion* has it: no clash any more). **New mechanism: a taxi meter, PAY PER WORD, on the desk runs while Don talks.** Vale does not want the money: the bill is there so that Don names the man who pays.
1 lift, boxes marked PODCAST, Don "I was on TV!" · 2 Vale "Be my guest." · 3 podcast, he starts the meter, $0, "Tell me everything." · 4 Don "UptimeZ finds everyone!" $1,000 · 5 "And another thing!" $9,000 · 6 Don sees it, "I'm paying?!" $13,000 · 7 Vale "Who is?" · 8 Don "My boss!" $14,000 · 9 Vale on the phone "Found him."

## v3 (Tomas, 19:04: "maybe $100 per word, and then there must be a scene where Dad covers it; I don't like the first picture's set"), lines are proposals
Board: `wom_don_podcast_board_v3.py`. The rate is on the meter and every word is counted. They meet at Benny's counter, seen from inside the kiosk, the evening street behind them (no lift). Don names his dad, not the Client: D89 (the Client becomes Vale's customer after E09) is untouched, and Vale comes for the Client and meets the money.
1 "I was on TV!" · 2 "Be my guest." · 3 $0 "Tell me everything." · 4 $300 "UptimeZ finds everyone!" · 5 an hour later, $12,600 "And another thing!" · 6 $12,800 "I'm paying?!" · 7 "Who is?" · 8 $13,000 "My dad!" · 9 Father's booth, the bill DON TALKED $13,000: "How much for silence?" · 10 Vale "Double." · 11 Father pays, stone face · 12 OFF AIR, PAID: Don goes on, "And another thing!", Vale's eyes shut.
To check: E04 is Don's first sale at Benny's; here Benny is not in the picture and the two do not meet.

## v4 (Tomas, 19:09: from the podcast Vale phones Ruby and asks if it is 100 a word, she is putting on lipstick with the other hand; 19:10: Father watches the podcast on TV in his room and cannot see what he is paying for). The wording is a proposal
Board: `wom_don_podcast_board_v4.py`, 16 pictures; Ruby's pose `ruby_lipstick.py` (her own approved pictures joined: phone side #0, lipstick arm R16).
1-2 as v3 · 3 Vale on the phone, Don beside him: "Ruby. A hundred a word?" · 4 Ruby, lipstick on her lips: "Mm-hm." · 5 $0 "Tell me everything." · 6 $300 "UptimeZ finds everyone!" · 7 $12,600, Vale into the phone: "Twelve thousand." · 8 Ruby jerks: a line of lipstick across her cheek · 9 $12,800 "I'm paying?!" · 10 "Who is?" · 11 $13,000 "My dad!" · 12 Father's room, the podcast on his TV, the bill: "What am I paying for?" · 13 the TV answers, Don: "And another thing!", $13,300 · 14 Father, his phone on the table: "How much for silence?" · 15 Vale: "Double." · 16 OFF AIR, PAID, Don goes on.
For the film: smooth the joins of Ruby's smear pose (neck, tool edge). Length about 38-40 s; first to go if too long: 2 or 10.

## After the outside audit of v4 (19:34, 8.7/10), proposals until Tomas says "darom"
Pictures: `wom_don_podcast_audit_v5.py`.
- **0:01:** Don raises a finger, Vale drops a bagel on it without a word. **Loop:** the last picture is Don's raised finger, OFF AIR; frame 0 is the same finger at the kiosk. 1-2 together 2.5-3 s.
- The meter clicks once per word. 7: "Twelve-six." for $12,600, with a run of clicks for the hour. The paper bill says $100 PER WORD, no sum: the sum lives on the TV.
- 8: the hand jerks, the eyes open, she listens on and does not notice. 11: panic turns into confidence on "dad".
- Father: lids only (STORYLINE comedy rule 9), no eyebrow twitch.
- After "Double.": SILENCE FEE $26,600 (2 x 13,300), then PAID. Vale presses the button that started the meter: the lamp and all sound go off. No cable: that needs a new hand.
- Target 32-34 s; 30 only if a line goes (first: 10 joined to 9).

## Benny in the opening (Tomas, 23 Dec 19:36: he has already bought from Don, now Vale wants to sell to him too), a proposal
Pictures: `wom_don_podcast_benny_v6.py`. Replaces pictures 1-2; "I was on TV!" goes.
1 (0:00-0:01) Don's finger up, Vale drops a bagel on it · 2 Vale to Benny (the camera is Benny): "You need an ad." · 3 Benny, the FIND sticker on his sign: "He already found me." (then his eyes go to Don: cells 03/04) · 4 Vale turns to Don: "Be my guest."
- **Why it helps:** Vale now has a reason to invite Don: he took his customer. In E04 the audience has seen Benny search for himself and get 0 RESULTS, so his line is a joke Vale does not get: S1/D101 is kept (nobody searches here; Vale and Ruby learn in #5).
- **Place in the season:** after E04, before *Bagels* (#3), where Benny does buy an ad from Vale: here he says no first. The "Benny must not be seen" note in v3 falls.
- Cost: about +2.5 s, so 35-36 s in all; back to 32-34 without "Who is?".
- Open: the sticker's look (E04's own is not drawn yet; whichever is drawn first is used in both). Benny's voice: C, `im_nicola` (Tomas, 24 Dec 09:46).

## v7 (24 Dec, 09:46: Benny's voice is C, `im_nicola`, his pick)
Plan: `next/1-be-my-guest-v1.md`. Board: `wom_don_podcast_board_v7.py`, 18 pictures. New crops keep the meter, the bill and the phone above y 1440. "Who is?", "My dad!" and "Double." are close shots of one person, so no face is cut in half; every number shot is the two-shot. No meter on the desk until "Tell me everything.". Vale's call is two bubbles, "Ruby." and "A hundred a word?". Father's phone shows the gold lips, his lapel tag is painted out. Ruby's smeared pose has its joins redrawn (`smeared()`). Waits for his "tinka"; then voices, a 3.5 s test of Don's motion, a rough cut.

## v8 (24 Dec, after the outside audit of v7, 8.4/10): `wom_don_podcast_board_v8.py`, 21 pictures
Taken: tighter kiosk; Vale's sly face (library 01) on "Be my guest."; one even cut line in the call; two pictures of Don talking while the sum climbs ($5,400, $11,800); rays only at $300 and $12,800; Don thinks before "My dad!"; Father's one brow in the TV answer; no cut television over "How much for silence?"; Vale's faint smile at PAID. Motion notes for the film: one click and one 105-110 % pulse a word; the lipstick hand goes on after her eyes stop.
Not taken: Father's fingers (hands come from Gemini, not code); "Twelve thousand six hundred." (the meter shows it). The meter's place was already the same in 7-9. Open for Tomas: "Who is?" or "Who's paying?" (Vale's own line in #0), and the 0:01 gag (bagel on the finger, or as a monocle).

## v9 (24 Dec 10:22, his picks: "Who is?" stays; 0:01 is the bagel as a monocle)
`wom_don_podcast_board_v9.py`, six pictures that replace 1-4 of v8. Vale flips the bagel from the counter onto Don's near eye; Don never notices. The raised finger stays in frame 0, so the loop needs no new ending. The monocle stays at the kiosk; the studio pictures are unchanged. Voices: `wom_guest_voices.py` -> `voices_guest/` (16 lines, Benny C, Father voice B by `dh_voices`). Whisper: 13 of 16 as written; "Mm-hmm.", "Twelve, six." (heard as "12 6") and "Double." need his ear.

## Rough cut v1 (24 Dec, his "proceed" 11:10): `wom_guest_cut_v1.py`, 32.6 s, voices and lips in `voices_guest/`
Don moves by code: his cut-out is sheared from the table line on every word, mouth from the phonemes, own eyes and blinks. Last picture = frame 0 for Don (same place, same size); Vale's finger goes from the button to the bagel. Theme only in the studio, thin out of Father's TV, dead at OFF AIR. Checks: every bubble inside the zone, -15.5 LUFS, peak -1.7 dB. Not heard by a person, no cold mute test yet.

## Rough cut v2 (24 Dec, after the outside audit of v1, 8.1/10): `wom_guest_cut_v2.py`, 31.6 s
Taken: monocle at 0:00.4 with a wink through the hole; shorter opening; studio people 9 % bigger; ON AIR and DON whole in every crop; Don alone for 0.6 s when he sees $12,600; Father's brow in steps, then a slow blink. Not taken: Don's finger down and mouth shut at the end (it is the joke and the loop), fists and gripping fingers (new Gemini hands), smaller bubbles, cutting Ruby. Already there: a click a word, 0.4 s after "Double.", the cut to silence, the loop.

## Animation round (24 Dec, /grill-me: A, A, A), stills: `wom_guest_board_v3.py`
1. The bill is a till receipt: a cell a word (MY, DAD, AND, ANOTHER, THING), TOTAL $13,300 in the close shot; only Father's eyes follow it (rules-motion 2; it plants E18's long receipt). 2. Don takes a pose per word (point, low palm, high palm): his own open-hand bodies under his own smiling head; back, across, past, settle (rules-motion 1). 3. At the button the words leave his bubble, he goes on with an empty one, it bursts before the loop. Open: ones or twos (test A/B).

## Father's money (24 Dec 14:02, his pick A: money and receipt): `wom_guest_board_v4.py`
His counting cells (`bloopers/dad_money/sheet_v1.jpg`, the season's constant Dad gag) at this film's table, the ring made gold as in this room. A word = a note out of the pack and a cell on the receipt; at the last word the hand stops in the air and one brow goes up; then folded hands, the banded stack, TOTAL $13,300, the phone. No new Gemini. Marionette: kept for E10 (proposal).

## Rough cut v3 (24 Dec 14:09, his "Proceed"): `wom_guest_cut_v3.py`, 32.3 s
In: the receipt and Father's money, a pose a word for Don (faster and faster in the montage), the words falling out of his bubble at the button and the bubble bursting before the loop, breathing, half-shut blinks, the FIND sticker shaking on "He already found me.", a held blow on the bagel and the button. People on twos, camera and blows on ones (rules-motion 5; he had not named A or B). Father looks at the total, then at us; the camera comes in slowly. Music quieter under "I'm paying?!" and "What am I paying for?". Checks: bubbles in the zone, -15.6 LUFS, peak -1.7 dB, longest still 15 frames ("Who is?"). No human listening, no cold mute test.

## Opening rewritten (24 Dec 18:57, his note: it is unclear that Vale invites Don and that Benny is already Don's client; the lines are not acted): `wom_guest_board_v5.py`, `wom_guest_voices_v2.py`
"Benny, you need an ad." / "I already pay him!" (points at Don, then counts money, wink) / Vale looks at Don, no words / "Come on my podcast." (microphone in hand) / "For free?!" / "Be my guest." (sly). "Be my guest." now answers a question, so the $100 a word is a trick. Bodies from the Gemini library, no new ones. "Don" in Benny's voice is heard as "down", so "him" and the finger. Voices: the same picked ones, melody widened (WORLD). Sound sketch: the call starts at 10.4 s (5.7 in v3), so the film would be about 37 s. Waits for his word.

## Rough cut v4 (24 Dec 19:11, his "proceed B"): `wom_guest_cut_v4.py`, 34.5 s
The new opening moves: Benny jabs his finger on "him" and counts coins, Vale turns from Benny to Don, the microphone comes up before the line, Don jumps at "For free?!", the sly smile comes after "guest.". Shorter: Don's montage 57 -> 36 frames, the pauses, the empty bubble. No line cut. Checks: bubbles in the zone, -15.7 LUFS, peak -1.6 dB, no still over 9 frames; Whisper hears the five new lines right. No human listening, no cold mute test.

## Rough cut v5 (24 Dec 19:32, his Runway take): `wom_guest_cut_v5.py`, 34.5 s
Ruby in the call and at $12,600 is the Runway take (`characters/ruby_library/runway/`): paints, blinks, takes the lipstick off and presses her lips on "Mm-hmm."; the hand slips on the sound at $12,600, the camera goes in 16 %. The old stretched drawing is out. Everything else is v4.

## Rough cut v6 (24 Dec 19:39, his lines): `wom_guest_cut_v6.py`, 34.8 s
Ruby's "Mm-hmm." is "Oh, boy!"; Don's "I'm paying?!" is "I am NOT paying!" (the open hand goes up on "not"). Four words instead of two, so $13,000 after it, $13,200 after "My dad!", $13,500 total, silence $27,000. Ruby's line falls where the lipstick is off her lips in the Runway take: her own library mouths over it.

## Rough cut v7 (24 Dec 19:56, his note on the loop and the podcast's opening): `wom_guest_cut_v7.py`, 41 s
After the call: NEXT DAY in the dark studio, the neon WORD OF MOUTH stutters on, "Hello. This is Mr. Vale. Word of Mouth." in the full shot (the neon was in the set, never in the frame before), "Today's guest: Don from UptimeZ." with the wall screen turning to DON / UPTIMEZ and Don's finger up. The loop: the studio slides off like a backdrop, Vale and Don stay where they are, his finger is on the bagel where the button was.

## Rough cut v8 (24 Dec 20:47, his picks A, A): `wom_guest_cut_v8.py`, 41.6 s
Everybody is called by name: "Benny, you need an ad." / "Mr. Vale, I already paid Don!" (a stop palm, then the finger on "Don!") / "Don, come on my podcast.". "Don" in Benny's voice is right now: Kokoro's own letters instead of espeak's. Pauses shorter (count, eye, NEXT DAY, before "Tell me everything."), no line cut.

## Grill on v8 (25 Dec 06:14-06:17) and the polish board: `wom_guest_board_v6.py`
His picks: B the show's opening keeps its lines and gets more movement; A "Twelve grand, Ruby." instead of "Twelve-six."; A the receipt from close up on "And another thing!"; A two cold viewers without sound on v9, before the final 1080. Board: Vale waves on "Hello.", hand on his heart on "Word of Mouth.", microphone and open hand to Don; bubbles under the hands. Don has no picture where he adjusts his microphone. Also to fix: "A hundred a word?" goes before Ruby's "Oh, boy!". Waits for his word.

## Rough cut v9 (25 Dec 06:23, screen "A") and the cold test: `wom_guest_cut_v9.py`, 42.1 s
The studio's screen is the mouth that talks (Vale's, then Don's) and dies with the button. Gestures, "Twelve grand, Ruby.", the receipt from close up. Checks: bubbles in the zone, -15.8 LUFS, peak -1.7 dB, seam clean.
Two cold viewers, stills with bubbles, no sound: PASS. Both told the whole story back (Benny is Don's customer, the "free" trap, Dad pays by the word then double, the mute, the loop). Both, slow: the call 10.7-14 (who is Ruby? "A hundred a word?" means nothing yet) and the greeting 14.7-21. Both, unclear: the teal phone with lips on Dad's table (guessed right). One: the bagel flick is quick; empty bubbles look like an error until OFF AIR; Benny taken for Don at 0:01. Funniest for both: "I am NOT paying!".

## Rough cut v10 (25 Dec 06:40, his pick A on the call): `wom_guest_cut_v10.py`
"Ruby." / "I found a guest." / "Oh, boy!" instead of "A hundred a word?": they are partners at once, the price stays a surprise for the meter. The show's opening stays with "Tell me everything." (his B from the grill; not answered again).

## Rough cut v11 (25 Dec 06:58, his note: the button he presses is gone in later pictures): `wom_guest_cut_v11.py`
The button was drawn only with the pressing hand. Now it is part of the desk in every studio shot, from the phone call on. Same fault found on the meter: it was missing in the close shots (gasp, "Who is?", "My dad!", "Double."); it stays on the desk there, cut by the frame, and counts "My dad!" live ($13,100, $13,200). The bubble "Today's guest" went up so it does not cover the button.

## The loop (25 Dec 07:15, his note: how to make it seamless): `wom_guest_board_v8.py`, stills only
The seam's pictures match (0.31 against a median of 0.39), but the join reads: the wipe is a transition no other cut has, then the picture stands still for about 0.25 s across the seam. Options: A match cut on the second press (kind 2 in rules-loops), B the screen comes back on with the opening and the camera goes in to picture 0 (kind 1). Waiting for his pick.

## Rough cut v12 (25 Dec 07:19, his pick B): `wom_guest_cut_v12.py`
After the silence Vale presses again, the screen comes back on with this film's opening, and the camera goes into it in one move (25 pictures, zoom in equal ratios) until it is picture 0. The first three still pictures are cut: the bagel jumps at 0.1 s. The backdrop wipe is gone.

## Final and covers (25 Dec 07:29: "tinka daryk galutini ir virseli")
Final 1080x1920, 42.4 s, 1273 frames, BT.709: cut v12 in higher quality, nothing changed. The first render was cut short at 918 frames (memory, covers drawn at the same time): count the frames before sending. `cover_guest_v1.py`: A "BE MY GUEST.", B "I'M NOT PAYING!", C "DAD PAYS."; his pick open.
Cover B after the outside audit (25 Dec 07:47): `cover_guest_v2.py`, one receipt wound round him with $27,000, matt wall, the curl clear of the title, and his library palm (four fingers and the thumb) instead of the film cell's three. The film's "worry" and "high" poses still have three fingers and a thumb; told him, his call.

## Final (25 Dec 07:56: cover B yes, the hand A): `wom_guest_cut_v13.py`
v12 with Don's library palm in the "worry" and "high" cells (`wom_guest_hand_v1.py`), turned a little away from Vale's cheek. 1080x1920, 42.4 s, 1273 frames, -15.8 LUFS, peak -1.4 dB, loop gate PASS. Cover: `covers/cover_guest_B_v2.png`, "I'M NOT PAYING!".

### Rebuild
From a clean checkout: `wom_00_ruby_v1.py`, then `wom_00_ruby_v2.py` (they make `board/ruby/`, not committed), then `RW=/tmp/rw E02_CUT=<E02 rough cut v15.mp4> python3 wom_guest_cut_v13.py out.mp4` (a name with "final" in it gives the higher quality). Checked on 25 Dec in a clean copy with `board/` lent to it: every scene's picture is the delivered one. Some scripts name `/home/claude/animator` in full, so the checkout has to be there. Render it alone: drawn beside another job it ran out of memory and left a short file.
