# Word of Mouth: *The Photo* (working title) · plan v1 (24 Dec 2026)

Paper only. **His** = Tomas said it; all else is a proposal. **Titles:** ***The Official Photo*** (recommended), *Not That Happy.*, *The First One Was Better.*

## 1. One line, and why now
Vale repairs a bribe photo that shows no face; each repair proves more, until the picture itself answers: **YES.**
**Before:** *Follow the Money* leaves Zoe's photo (his); *Crisis Management* leaves the three steps. **Hands on:** Cain ruined on air; Ruby still holds the footage.

**Engine: the editing wins.** On mute each fix is one visible change in the same photo. **"Did you take the money?" / "Yes." lost:** it lives on sound, has one beat, and confesses the season's money thread too early. It survives as a picture (shot 10).
**Left for others:** 0 views and the sale (insert); the blackmail (own film); Suzan and the handshake record (Ruby TV 2).

## 2. Wants, status, first joke, loop
- Vale wants the truth out of the picture. Cain wants to be liked, so he smiles, and the smile is the evidence.
- **Status:** Vale falls from expert to beaten by his own machine.
- **0:01, physical:** WHO IS HE? on the TV over a man's back. Below it stands the same back. He turns and grins.
- **Loop:** Vale winds everything back to the first photo; Cain turns to admire it: frame 0.

## 3. Shots, about 28 s
`WM/` = `episodes/inserts/word-of-mouth/`, `POL/` = `characters/politician/`.

| # | s | Picture | Line | Asset |
|---|---|---|---|---|
| 1 | 0-2.6 | Vale's room, close on the TV: the photo (a back at Benny's kiosk, a bag on the ground), strap WHO IS HE? Below, the same back in the flesh. He turns, grins | none | room: `WM/wom_star_cut_v1.py`; turn: `POL/turn_01..08.png`; the back: **NEW** (N1) |
| 2 | 2.6-5.2 | Vale at the machine studies the photo, relaxes | VALE "No face." (pause) "Easy." | `WM/wom_star_cut_v2.py`, `WM/wom_edit_machine.py` |
| 3 | 5.2-8.2 | Vale, then Cain, grinning | VALE "Step one. Be sorry." (pause) "Are you sorry?" CAIN "Yes." | `POL/turn_03.png`; `WM/voices_cain/yes1.wav` |
| 4 | 8.2-9.8 | the hand hits CUT; a piece of film with Cain's face drops onto the back of the head in the photo | none | hand and falling film: `wom_star_cut_v2.py` ("btn"); face: `POL/SOT_politician_v2.png` |
| 5 | 9.8-12.2 | ON AIR, full screen: a man seen from behind with a huge grin on the back of his head. The strap flips to OH. HIM. | RUBY (off) "Oh. Him." | `ruby-tv/tv_kit.py`; photo **NEW** (N2) |
| 6 | 12.2-14 | Vale, flat; Cain, still grinning | VALE "Not *that* happy." | as 2 |
| 7 | 14-17 | CUT again: the bag is cut out and falls off the desk | VALE "Step two. No comment." | `props/bag_sheet_v3.py`, plain side (N3) |
| 8 | 17-19.2 | ON AIR: a glowing white hole in the exact shape of a bag; its light falls on both men. Strap: WHAT WAS THAT? | none | code |
| 9 | 19.2-22.2 | a tap on the machine: Cain's campaign card drops over the hole, as the face did | VALE "Step three. Every crisis is..." (it lands) "...an opportunity." | the word from Cain's poster; code |
| 10 | 22.2-25 | ON AIR, held: strap DID HE TAKE THE MONEY? Below it the grin and the card: **YES.** | none | code |
| 11 | 25-26 | Vale stops moving. Cain nods, delighted | none | as 1, 2 |
| 12 | 26-28.4 | the wheel goes back, the pieces fly off, the bag returns. Cain turns his back to look: frame 0 | VALE "The first one was better." | jog code in `wom_star_cut_v2.py` |

Bubbles in Vale's room; straps only on air.

## 4. Continuity
**Does the blackmail break the ledger? As told, yes.**
- **S6** (ledger lines 18, 35, 48): if the Client learns Ruby is the blackmailer, he knows she does not love him, and E15's trap fails. **Fix:** it is anonymous for good. He gets a picture of his own back, shows it to Ruby, and she holds his hand.
- **S12** (line 23) is not broken by the act, but she would be squeezing Father's courier. **Fix:** she does not know whose money it is, and it happens before E10, when his orders start.
- **S13** (line 25) says only Don sees *the recording* before E18, and that the Client never looks at the bag. Zoe's photo is another picture, but puts the bag on air. **Fix:** the public learns "a politician, a bag", never whose money or that it is the club's. New ledger row: Zoe and Ruby know of the handover; the Client carries the bag and does not look in. The footage stays off air until E18.
- **The bag gives Father away:** `props/bag_sheet_v3.png` has the club's gold lion on its front. In the photo it must show a plain side with no notes. Same in the insert.
- **S15** holds: Zoe is not shown or named.

**Other contradictions**
1. **When Vale met Cain.** The arc has him hired in *The Fifth Floor*, after *Crisis Management* (`concepts/wom-series-arc-concept-v2.md` 36-37); the ad's script offers itself as "Vale's first job for him" (`scripts/wom-cain-ad-script-v1.md` 4). But the insert after E03 already has the ad. **Fix:** he is a client since the ad; *The Fifth Floor* is a second job, the crack.
2. **The gap.** The sale follows E03; the three steps come between E07 and E08 (`scripts/wom-03-crisis-management-script-v1.md` 3). **Fix:** Ruby keeps the photo until Cain is famous enough.
3. **Father's motive.** The arc says the politician "took it and delivered nothing" (line 57), but the bomb went off in season 1 and this bribe comes later. **Fix (as in `5-the-wrong-floor-v1.md`):** the bomb missed, so now he pays. "Five." is said on the day of the blast, not after this scandal.
4. The ledger has **two S14 rows** (lines 26 and 55). Renumber one.

**Slot:** before *The Fifth Floor* (it gives Cain the reason for a family portrait), before E10. Settled in `README.md`.

## 5. Assets
**Have:** everything in the table not marked NEW, and Benny's kiosk (`episodes/04-first-contract/set/set_gemini/bagel_kiosk_gemini_picked.jpg`).
**Need:**
- N1, Gemini: Cain from behind, thighs up, arms at his sides, in the walking figures' drawing (`politician-family-v1.md` 28 calls the present back "old stiff"). Attach the SOT v2.
- N2, code: the photo = kiosk + N1 + bag. **Share it with *Follow the Money*:** it must be the same picture.
- N3, code: the bag without the lion; the hole; the card; three straps.
No new hands, no Runway.

**Voices (Kokoro):** Vale `bm_george` (his pick), Cain `am_michael` (approved), Ruby `af_sarah`. New lines: Vale 9, Ruby 1.

## 6. Risks
1. **The pasted face reads as a man facing us,** so the joke dies. Test: one still of shot 5 to three cold viewers: "which way is he facing?" If it fails: a torn film edge round the face.
2. **YES. is not read as the answer,** or the apps cover it. `tv_kit.strap` defaults to y 1580, under the description. Test: shot 10 at 270 px with the app overlay; question at the top, card above y 1440 and left of x 940.

## 7. Decisions for Tomas
1. **Blackmail:** **A (recommended)** own film, the Client never learns who; B Ruby only keeps the footage until E18. A keeps his idea and S6 both.
2. **The sale to Ruby:** **A (recommended)** stays at the end of *Follow the Money*; B a 3 s opening here. A keeps the two backs at 0:01.
3. **Cain and Vale:** **A (recommended)** client since the ad, *The Fifth Floor* becomes the second job; B move the ad after it. A leaves finished films alone.

## 8. Effort
**M.** Blocked by N1, by decision 3, and by the shared photo with *Follow the Money*.

## 9. Revision (24 Dec, 09:18)
The table, the CUT button and the falling film are also the end of *A Star for You*. There the cut wins; here it loses. So the close shot of the falling film is used **once** (shot 4). In shot 7 the camera stays on the photo: the bag vanishes from the picture and the white hole opens in the same frame. Frame 0 and the rhythm stay different.
