# *The Official Photo* · plan v2 (26 Dec 2026)

Paper only. Replaces `4-the-photo-v1.md` if picked. **His** = Tomas said it, with the date. Everything else, every line included, is a **proposal**. Paths are from `uptimez/season-2/`; **WoM** = `episodes/inserts/word-of-mouth/`. **FtM** = `episodes/inserts/follow-the-money/`, which is **not in this working copy**: it is on the branch `origin/uptimez-s2-act-1`. I opened its pictures from there.

## 1. One line, and why now
**Vale repairs a photo that shows no face; every repair proves more, until the only way out is a new official photo, and it is the same photo.**

- **Slot:** after *Crisis Management* and *BAGELS*, before *The Fifth Floor* and E10.
- **Left open before:** *Crisis Management* ends "Did anyone see him?" / "Yes!". *The Next Table* (script, waits for his "tinka") lets Ruby see a banknote, but no proof.
- **His (24 Dec):** Zoe photographs Cain and the bag; her clip gets 0 views; she sells it to Ruby; Mr. Vale handles the political crisis.
- **Handed on:** a scandal, so Cain needs a happy family portrait (*The Fifth Floor*).

## 2. The photo already exists (new since v1)
v1 ordered Cain's back from Gemini. **Not needed:** `FtM/work/04b_kiosk_picked.jpg` is exactly this picture. Checked at full size:

| Must | Found | Do |
|---|---|---|
| no face | back of the head, ear, cheek and the tip of a brow; no eye, no mouth | keep; crop so that the brow tip is under the grain |
| **no lion** | **the club's gold lion is on the bag, large and sharp** | **paint it out in code (flat green), in this film and in every shot of Zoe's photo.** Never show 04b as it is |
| no name | the VOTE FOR CAIN poster, with his printed face, stands on the left | crop to x 560-1240, y 960-2170 of 1449 x 2576: he and the bag stay whole, the poster is out |
| the crime | one hundred sticks out of the bag | keep; it is the note from *Crisis Management* |

The joke is already in it: no face, but the suit is half red, half blue, and the hair is a silver wave. The viewer knows him at once.

## 3. Not to be repeated from *A Star for You*
There: his hand on CUT, a close-up of falling film, Suzan's tired face replaced by her smile, the loop through the screen, a split call with Ruby. **The cut wins there.**
Here: no CUT close-up, no falling film, no call, no way through a screen. The camera stays **on the photo**; repairs land on it as paper patches with tape. **Every repair loses.** The machine is only furniture. From *Be My Guest*: no button, no price.

## 4. The engine
- **Wants:** Vale wants nobody to be recognised. **Cain wants to be recognised**: he is a politician, and he is on TV.
- **Mechanism:** each patch removes one doubt.
- **Status:** Vale: expert, then beaten by his own patches, then the photographer of the evidence. Cain: happier with every version.

**Protect list:** 1. the same back on the TV and in the room, by 0:01 · 2. the grin on the back of the head · 3. the glowing hole in the shape of a bag · 4. the question answered by the picture: YES. · 5. the official photo is the first photo.

## 5. Shots (about 30 s)

| # | s | Size, picture, action | Line | Who sees what | Asset |
|---|---|---|---|---|---|
| 1 | 0-2.6 | **Vale's room. High up, the TV: the photo, strap WHO IS HE? Below it, large, the same back in the flesh.** At 0:00.8 he whips round and beams at us | none | Cain sees himself on TV, proud. We see it is him | room `WoM/wom_star_cut_v1.py`; photo sec. 2; his back = head and shoulders of 04b; front: SOT v2, head 1; one smear frame between, code |
| 2 | 2.6-5.4 | Two-shot at the table: Vale studies the photo and relaxes. Cain leans in | VALE "No face." (pause) "No crisis." | Vale sees a stranger | `vale`, `vale_mid`; machine `WoM/wom_edit_machine.py`; Cain waist up, `characters/politician/turn_03.png` with the SOT head |
| 3 | 5.4-8.6 | Cain's smile stays, his brows sink | CAIN "But nobody knows it's me." / VALE "Step one. Be sorry." | Cain sees a missed chance | as 2; brows from SOT head 5 |
| 4 | 8.6-10.0 | **Full screen, the photo.** *Slap*: a paper patch with Cain's only face lands on the back of the head: the huge campaign grin | none | | face SOT v2, head 1; patch, tape: code |
| 5 | 10.0-12.6 | ON AIR: a man with his back to us, grinning at us from the back of his head. The strap flips: OH. HIM. | RUBY (off) "Oh." (pause) "It's him." | The whole town | `ruby-tv/tv_kit.py`, strap moved to y 1310 |
| 6 | 12.6-14.6 | Vale, flat. Cain beside him with the same grin | VALE "Not *that* happy." | | as 2 |
| 7 | 14.6-17.6 | The photo. The bag is cut out along its edge and drops away. **A white hole in the exact shape of a bag, the note's corner too; its light falls on his trousers.** Strap: WHAT WAS THAT? | VALE (off) "Step two. No comment." | Everybody sees the bag better than before | 04b's bag outline, code |
| 8 | 17.6-20.4 | A patch lands over the hole: a card from his own campaign, **YES.** | VALE (off) "Step three." (pause) "An opportunity." | Vale sees an ad | the word and colours of the ad, `WoM/wom_cain_ad_v7.py` |
| 9 | 20.4-23.0 | ON AIR, held. The strap flips: **DID HE TAKE THE MONEY?** Above it the grin and the card: **YES.** | none | | code |
| 10 | 23.0-25.0 | Vale does not move. Cain nods, delighted | VALE "New photo." (pause) "An official one." | Vale gives up on repair | as 2 |
| 11 | 25.0-28.6 | **Benny's kiosk, seen through a viewfinder.** Cain faces us beside the VOTE FOR CAIN poster, the grin, his bag at his feet. The frame closes in: the poster is out. **He turns his back.** | VALE (off) "Less poster." (pause) "Less face." | Vale sees safety. We see the first photo being made | place: 04b with Cain replaced by `FtM/work/02_plate.png` (same camera, no Cain); front `turn_03.png`, then `turn_06.png`, then 04b |
| 12 | 28.6-30.0 | Flash. White. **The photo, exactly.** The strap flips in: WHO IS HE? The TV shrinks into the room and the back is under it | none | | = 1 |

**If it runs long:** shot 6, then "But nobody knows it's me.".

## 6. Frame 0, last frame, loop
- **Frame 0:** the TV with the photo and WHO IS HE?; below it the same red and blue back and silver wave, the same size on both sides of the cut. Held 0.4 s.
- **Last frame:** the same; the strap has just settled.
- **Loop (recommended): the new photo.** The last repair makes the first evidence. It goes forward and pays the title. Second time round the viewer asks which one Ruby is showing.
- **Alternative: the peel.** Vale pulls the patches off one by one, on screen. VALE "The first one was better." Cain steps up to the TV to admire it, and his back stands under his back. No kiosk shot, about 2 s shorter; but it undoes instead of going on, close to the rewind the brief forbids.

## 7. Two openings
- **A (recommended): the two backs** (above). A physical turn, one picture, no reading needed: that man is this man.
- **B: the note that will not stay in.** Zoe's clip in a phone frame, no Zoe: the closed bag stands by his shoe. At 0:00.6 the note pops out; his shoe pushes the bag; it pops out again. Under it: **0 views**. Cut: the same clip on Ruby's show, WHO IS HE? B tells where the photo comes from. Costs about 2 s, and a shoe that moves (code, the foot only).

**Why it matters:** in *Follow the Money* v2 (24 Dec) Tomas moved the kiosk and Zoe out, to "the next episode". So **the shooting, the 0 views and the sale are now in no film.** v1's "stays at the end of *Follow the Money*" is out of date. Either B, or a separate insert from pictures that exist (`FtM/work/05_zoe_photo_picked.png`). The film itself is understood without it.

## 8. Lines to pick

| Place | A (recommended) | B | C | Why A |
|---|---|---|---|---|
| 2 | "No face." / "No crisis." | "No face." / "Easy." | "That could be anyone." | A cliché again, like *Crisis Management*; two short lines with a pause (his rule) |
| 3, Cain | "But nobody knows it's me." | "Can they see my hair?" | none, only the brows | It gives him a want against Vale's |
| 10 | "New photo." / "An official one." | "We start again." | "The first one was better." | It says the title and starts the loop |

**Voices:** Vale `bm_george`, Cain `am_michael`, Ruby `af_sarah` (**his**). New takes: Vale 9, Cain 1, Ruby 1; code, free. Rooms and the kiosk in bubbles; on air only the strap. "(off)" lines get a card with the name, in empty wall.

## 9. Sound
Ruby's show sting for each strap, a paper slap, a hum from the hole, silence under YES., a shutter. All four jokes are pictures.

## 10. Dead zones
`tv_kit.strap` stands at y 1580, under the description: move to y 1310-1420, left of x 940. The photo is vertical: full screen it fills the frame; in the wide TV of Vale's room it stands with blurred sides. Grin at y 400-700. The bag stands low in the photo, so shift the crop until hole and YES. sit at y 1000-1290, left of x 900. WHO IS HE? on the room's TV must read at 270 px, else three times larger letters and no show logo.

## 11. Canon
- **S13:** the public sees a man and a bag, then learns he is Cain. Never whose money, never the club, never the Client. No lion. Ruby knows only that there was money.
- **S15:** Zoe is not shown and not named; opening B shows only a phone frame. Nobody asks who took it. "A source" is all Ruby may ever say.
- **S6, S12:** the Client is not in this film. The blackmail (**his**, 24 Dec) stays out; whoever writes it must keep Ruby anonymous to the Client.
- **D104, his (23 Dec):** Cain is both red and blue. No party, flag, country or real politician; his own long face, a purple tie. Do not use `WoM/gemini_cain/43_e_rally.jpg` or `43_e_rally_clean.jpg` here: both still show stars and striped bunting.
- **After it:** five versions are on air, so no photo of him proves anything. That is why he is still free in *The Fifth Floor* (**proposal**; not said in the film).

## 12. Reuse
**Takes:** the picture and plate of *Follow the Money*, the Star room, the machine, SOT v2, turn cells, the TV kit, the ad's YES.
**Gives back:** the photo without the lion (Zoe's sale, the blackmail, E18); paper patches; a viewfinder frame; a hole in any shape.

## 13. Missing

| What | Who | Cost |
|---|---|---|
| Bring `04b_kiosk_picked.jpg` and `02_plate.png` from `origin/uptimez-s2-act-1` | whoever builds, on Tomas's word (a git step) | free |
| lion out, crop, hole, patches, three straps, viewfinder, smear | code | free |
| Cain waist up at Vale's table: the turn cells are 640 x 740, so his body must be scaled up | code first; if it is soft, **Gemini**, one picture: "the man, waist up, hands at his sides, facing us", attach SOT v2 | free, else one picture |

**Runway: none.** No new hands. **v1's order N1 falls away.**

## 14. Clashes
- *A Star for You*: same room and man; section 3 holds them apart.
- *Crisis Management*: the three steps in the same order; "Not *that* happy." answers "Not *that* sorry.".
- The Client's back and Zoe's footage of the handover are **not** used here; they belong to the blackmail.
- *The Fifth Floor* also has a photo session. There dust ruins it; here it works too well. Do not use a viewfinder there.

## 15. How the first film sets this one up
"Did anyone see him?" "Yes!" → WHO IS HE? · the lonely hundred → the note in the bag · the hole in the shape of Vale, which saved him → the hole in the shape of a bag, which convicts · three steps taught → three steps tried.

## 16. Risks, with a test
1. **The grin reads as a man facing us.** Test: still 5, three cold viewers: "Which way is he standing?" Else: a torn paper edge and tape round the face, larger.
2. **The new photo is not understood as the first one.** Test: shots 10-12 and 1 as one clip: "Which photo is on TV?" Pass 2 of 3. Else use the peel.
3. **YES. is not read as the answer.** Test still 9 at 270 px with the app overlay.

## 17. Picks for Tomas
**Picked 26 Dec 08:22:** the lion is painted out.
1. **Opening:** A the two backs / B the note and 0 views. **A**: a face turn beats reading; the sale gets its own insert.
2. **Loop:** A the new photo is the old one / B Vale peels the patches off. **A**: it pays the title and goes forward.
3. **Zoe's 0 views and the sale:** A a separate insert from finished pictures / B opening B here. **A**: this film stays at 30 s.
