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
- Open: the sticker's look (E04's own is not drawn yet; whichever is drawn first is used in both). Benny's voice: not chosen.
