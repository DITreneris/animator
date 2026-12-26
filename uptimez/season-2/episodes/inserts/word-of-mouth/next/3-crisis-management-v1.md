# *Crisis Management* · plan v1 (24 Dec 2026)

**Decision 1 is his: A (24 Dec 09:40).** Paper only. **His** = Tomas said it. Everything else, every line included, is a proposal. Paths are from `uptimez/season-2/`; **WoM** = `episodes/inserts/word-of-mouth/`.

## 1. One line, and why now
**Vale teaches three steps against a crisis while a real one falls out of his ceiling.**

**From before:** *Toothgate* leaves Benny with no customers and Vale on his phone. **Hands on:** three steps, three pictures, for *The Photo*; the lump, for the house; a ruined Benny, for *BAGELS*.
**His arc:** the scandal, Vale's podcast full of clichés, a politician sees it and hires him.

### Cain is already Vale's client. Options, cheapest first

| | Change | Cost | Problem |
|---|---|---|---|
| **A (recommended)** | Cain knows Vale as his ad man. Now he needs a **crisis** man: a lump falls into an open bag of cash on his table. Vale's phone shows the campaign picture | none: replaces a drawing we need anyway | "hires him" becomes "hires him again, for something worse" |
| B | Honest prequel: no poster in the flat, dry hair, the phone shows only "5" | small | signs of absence are not read; "Follow the Money" already has a Cain poster after E03, long before this film |
| C | Different order: this film first, the poster out of "Follow the Money", the two finished films held back | high | delays finished work |

A keeps his chain: scandal → podcast → Cain sees it → Cain calls.

## 2. Wants, status, first joke, loop
- **Vale** wants a clean lesson. **Benny** wants to be forgiven, by everyone, at length. Under them, the house wants attention.
- **Status:** Benny guest → silenced → forgotten. Vale teacher → nearly hit → hired.
- **0:01, physical:** Benny apologises so deeply that his forehead hits the table. Dust falls.
- **Rhythm:** one held two-shot, three blows (head, button, lump), then one jump upstairs.
- **Loop:** dust from the ceiling covers Vale on "Step one."; it clears on frame 0.

## 3. Shot table (about 26 s)

| # | s | Picture | Line | Asset |
|---|---|---|---|---|
| 1 | 2.6 | Podcast, two-shot. Benny, wet-eyed, hands on the table. Held 0.5 s. **At 0.9 s his forehead hits the table**; the microphone jumps, a pinch of dust falls | none | `location-pack/vale/vale_people_v1.py` (`vale`); Benny NEW (40b, cells 1, 2) |
| 2 | 4.2 | Vale to us; the screen shows a big **1** and a bowed head. Benny comes up, cap crooked. Vale's eyes slide to him | VALE "Step one. Be sorry." / BENNY "I'm SO sorry!" / VALE "Not *that* sorry." | `vale_open`, `vale_mid`; 40b cell 3; screen by code |
| 3 | 1.0 | Close: Vale's finger on a red button marked with a crossed-out microphone | none | `vale_press`, cropped; `button()` + icon by code |
| 4 | 4.2 | Two-shot. **Benny's microphone wilts on its arm like a flower.** He talks on, passionately, no bubble. The screen: **2**, a wilted microphone | VALE "Step two." (pause) "No comment." | mic `31e_props_A.jpg`, arm turned by code; 40b cells 1, 3 |
| 5 | 1.8 | The screen: **3**, empty. Benny stops and looks up. Vale does not | VALE "Step three. Every crisis is..." | `vale_open`; 40b cell 4 |
| 6 | 3.4 | **A lump lands between them.** Dust. Vale looks at it, looks at us. The lump appears in the empty 3 | VALE "...an opportunity." | lump: `WoM/wom_00_cut_v5.py` `bits()`; dust: `WoM/wom_01_board_v4.py` |
| 7 | 3.6 | Match cut, same place in frame: **a lump falls into an open bag of cash**; banknotes puff up. Behind it Mike Cain smiles; only his eyes go up | none | bag "open": `props/bag_sheet_v3.py`; Cain: `characters/politician/SOT_politician_v2.png`, heads 1, 2; flat: order 42a |
| 8 | 1.4 | Close: Vale's phone lights beside the lump: Cain's campaign face and a **5** | none | phone by code; face from `WoM/gemini_cain/` |
| 9 | 4.0 | Vale, phone at his ear, the crooked smile. Half a second of Cain, eyes up: "Yes!" Back to Vale; dust closes the picture | VALE "Are you sorry?" / CAIN "Yes!" / VALE "Good. Step one." | `vale_phone`; `WoM/voices_cain/yes2.wav` |

**For the agent of *The Photo*, unchanged:** "Be sorry." = forehead on the table. "No comment." = the button, the wilted microphone. "...an opportunity." = the lump. The three pictures on the screen are the reusable card.

**Not *Be My Guest*:** no meter, no money sign, no phone call beside the guest. There the button starts a price; here it has an icon and kills a microphone. The camera sits closer, with the table edge at y 1300 (the board has it at 1440, so the lump would lie under the description).

## 4. Continuity: contradictions and fixes

| Found | Where | Fix |
|---|---|---|
| This film sits between E07 and E08, but the queue is back by E07: the crisis would be over | `wom-03-crisis-management-script-v1.md:3`; `wom-02-toothgate-script-v1.md:23` | place it E06 → E07 |
| Cain is nameless here and first hired in *The Fifth Floor*; the ad is filed inside that film | `wom-series-arc-concept-v2.md:37`; `wom-cain-ad-script-v1.md:4` | option A; *The Fifth Floor* becomes Vale's first **house call** |
| The old 0:01 (Vale lowers Benny's waving arm) is nearly *BAGELS*' 0:01 (Vale pushes the same hand out) | `wom-03-bagels-script-v1.md:22` | the forehead |
| Vale looks at the lump / does not look | crisis script, shot 4; `wom-series-arc-concept-v2.md:47` | he looks: the pause is the joke |
| In *Be My Guest* v5 the button also cuts all sound at the end | `wom-don-podcast-script-v1.md:62` | the icon and the wilting microphone make this one new |
| The sketch board uses Benny's cell 12, an arm folded over his body | `wom_toothgate_board_v1.py:140` | not used |
| Two secrets are both numbered S14 | `secrets-ledger-v1.md:26`, `:55` | one needs a new number; not mine to change |

**Secrets.** S14: a crack, plaster and a "5" are allowed. S13: the bag bears the club's lion; nobody comments and Vale never sees it. The ledger does not list Cain as knowing about the money: "Follow the Money" must add that row. S15: the flat's gold frame stays out of shot.
**The bag needs "Follow the Money" released first.** If not, use the old script's soup.
**Kept aside:** the bathrobe (Cain wears his suit jacket: no new drawing) and Vale's eye through the bagel, which suits the opening of *BAGELS*.

## 5. Assets
**Have:** the podcast, Vale's poses, the lump, dust, bag, Cain's heads, his "Yes!", the podcast theme (`location-pack/vale/music/`).
**Need:**
- **Order 40b, changed** (one attachment, `gemini-orders/s2-wom02/40_benny_table.png`): Benny four times at the table, both hands on its edge: 1 wet-eyed, mouth closed; 2 forehead on the table, cap towards us; 3 mouth wide open; 4 looking up. The old cell 4, the wave, goes.
- **Order 42a**, as written (`gemini-orders/s2-wom03/42_flat.png`): I found no picked result, only the work frame.
- **Code:** screen card, button icon, wilting microphone, phone, puff of notes.

**Voices:** Vale `bm_george`, Cain `am_michael`. Benny C, `im_nicola`.

## 6. Risks
1. **Mute is read as "he stopped talking".** Test: shot 4 as three stills to two cold viewers: "What happened to the baker?" If they miss it, his bubble shrinks to an empty one.
2. **Nobody links the bag upstairs with the call.** Test: stills 6 to 9, no words: "Who is calling, and why?" If they miss it, Cain's half second in shot 9 shows the bag again.

## 7. Decisions for Tomas
1. **Cain:** A he calls as an old client with a worse problem / B a prequel. **A:** the finished films stay true.
2. **What the plaster hits upstairs:** A the bag of cash / B the soup. **A:** it shows why he needs help, and "opportunity" lands on money.
3. **0:01:** A forehead on the table / B Vale lowers the waving arm. **A:** it is step one as a picture, and *BAGELS* keeps its hand.

## 8. Effort
**M.** Two Gemini pictures, the rest is reuse and code. Blocked by: decision 1, order 40b, and "Follow the Money" coming first (only for the bag).
