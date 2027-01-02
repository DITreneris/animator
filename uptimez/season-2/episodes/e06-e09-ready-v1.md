# E06-E09: what each needs before its board (v1)

> **History (2 Jan 2027):** E06–E09 closed with films other than the ones prepared here. Their state is in each film's release page and in [`../README.md`](../README.md) §1.

> **27 Dec: E07 is finished** ([release](07-the-counter/e07-the-counter-release-v1.md)). Its section and its rows in the lists below are history. The spoon flick became its own short; only picture 6 may still be needed, for it.

> **30 Dec: E06's concept v3 was rejected by Tomas on 28 Dec** and the film is being made in its own chat from another idea (Flora cuts pieces off Don). The E06 section below is history. E08 and E09 stand.

Paper only. The concepts stand (`06-same-again/…-v3.md`, `07-the-counter/…-v3.md`, `08-good-judgement/…-v3.md`, `09-popular/…-v4.md`); this page lists what changed after 22 Dec and what is missing.
**Closed** = Tomas picked it. *Proposal* = mine. **Mem** = his picks in memory (file name). **[A1]**, **[SL]** = came from the branches `uptimez-s2-act-1` and canon `sofia-s2-hands-looks`; both are on main now (30 Dec). **PH** = canon `the-blueprint/rough_work/pic_hands/`. A cell "D r4c2" = sheet D, row 4, column 2. Paths start at `uptimez/season-2/`.

## 0. For all four

| Concept says | Now | Source |
|---|---|---|
| hand rows built in code (`pinch`, `clutch`, `tap_insert`) | hands from the Gemini libraries; code rows are only for placing | Mem season-2, 22 Dec |
| held stills with hard cuts | motion inside every shot, cut mid-action; no cyclic swaying. The action is a Gemini clip from our own frame, or in-between Gemini poses | Mem preferences, 23 and 27 Dec; the-terrace, 26 Dec |
| tiny gestures; one-word lines | gestures big enough for a phone; one word passes too fast. Later than the lines closed on 22 Dec: see the choices in E07, E08 | Mem preferences, 24 Dec |
| "Sell her." sends Don to Flora (E06, Closed 4) | "Sell him." is only in *Dr. Otto*; *Flora* is only a script. E06 must work with no order before it | Mem first-contract, 25 Dec; `episodes/inserts/word-of-mouth/README.md` |
| Father saw the spoon flick in E04 | it moved to E07 (section E07) | Mem first-contract, 23 Dec; [A1] concept v4 D94 |
| the cash is under the CEO desk | the Client carried it to Cain after E03; the desk is empty | Mem follow-the-money |
| (nothing) | every sale contract carries the client's guarantee seal: `split/s2_guarantee_seal.py`, `flowers` is drawn | Mem season-2, 23 Dec |

**Sofía's library is on canon main** (30 Dec): `PH/sofia_gemini/library_v3/` (hands 201-248, faces, SEAT1-4). Pull the canon first: `sofia_season_v2.py` reads it and skips its check in silence when it is missing. Her 24 painted S2 poses are here: `gemini-orders/s2-hands-cut/`.
**Badges:** the D, E, F, S, T, H sheets still show them (D81). Orders 22-24 to remove them (`gemini-orders/22-25_cast_s2_sheets.txt`) have no result in the repo. Take arms only, as `characters/gemini_arms_s2.py` does; whole figures need the badge painted out.
**Dad report runner** (the Client reports at the club): no pick puts it in E06-E09. *Proposal:* keep it out, all four are full.

## E06 *Same Again* (~26 s)

**Story.** One handshake holds while the shops change behind it, and fails only when Pam steps away. Don then asks Sofía to make seventeen hoped-for sales official; she draws a gold line under the three real ones. Only the Client, behind the glass, understands; Don reads it as approval.

| Out of date | Now | Source |
|---|---|---|
| no contract, only sticker and gold mark | a sale has a contract with a seal. *Proposal:* the seal joins beat 5's insert, no new shot | Mem season-2, 23 Dec |
| no passers-by | the Invisible Customer's run 3 is written for E06: a crowd of six | `running-gags/invisible-customer-v1.md` |
| (same page) the businessman is one of the six | he is Mike Cain now; another walker takes the place | `characters/politician-family-v1.md` |
| the florist's look is open | Flora: faces 25-48, 16 poses, and her shop is painted | `characters/new_faces_library/`; `inserts/r1-roses/set_gemini/flora_shop_clean_gemini_picked.jpg` |
| the sheet handed back blank (sheet v2, D63, Sofía's plan) | the gold line | E06 v3 |

| # | s | Beat | Made as |
|---|---|---|---|
| 1 | 0-3 | grip held; Benny, Otto, Flora change behind it | three pictures, one registered grip |
| 2 | 3-5.5 | Pam steps away to the crooked sign | **clip** |
| 3 | 5.5-8.5 | the slip: Don holds air | two poses + his face 114 |
| 4 | 8.5-11 | Pam back, it holds; "Want to be found?" | the reverse of 2, face 45 |
| 5 | 11-13 | sticker, seal, third gold mark | code |
| 6 | 13-15.5 | Ruby's still on the TV; Don pencils 17 | Don S r2c1 + code marks |
| 7 | 15.5-20 | "Just make them official."; one gold line; the pen back | **clip** for the hand-over, insert for the line |
| 8 | 20-22.6 | the Client: notice, evidence, half smile | faces |
| 9 | 22.6-26 | Don shows the sheet; his empty hand | Don S r4c2 |

- **Closed:** both spoken lines; strap "DON NEVER LETS GO"; Flora; the Client alone sees it. **Open:** the crowd (below); the lion band in Flora's bucket (`gags/money-thread-v1.md`, a draft).
- **0:01:** the same handshake, a new shop behind it. **Loop:** his empty hand cuts to frame 0's grip.
- **Hands and faces, have:** a handshake, Don with Pam, `PH/pairs_gemini/library_v2/pam_don_library_H_handover.png` r4c4 (guide for the grip); Sofía sheet, pen, palm W4, W12, W6; Don's faces 49, 114, 94, 45. **Missing:** the grip with each neighbour; the grip on air; Pam at the sign; Don-Sofía hand-over (no such pair sheet); the pen on a held sheet; the Client's half smile (`reactions/reaction_library_v2.py` has none, and it is code faces).
- **Rooms and props, have:** kiosk `04-first-contract/set/set_gemini/`; dentist `location-pack/dentist/gemini/`; hall D and the glass `split/`. **Missing:** the sales sheet (3 gold, 17 grey) as a prop sheet; the gold pen.
- **Secrets:** S3 planted. At risk: S1 (nothing on the sheet reads 0 RESULTS). After *Toothgate* Benny has no customers, so no queue in his plate.
- **Choice E06-1, the crowd of six:** A) its own 8 s insert at Flora's, E06 stays as it is. B) 2 s through Flora's window in beat 5; the film grows to ~28 s and carries a third idea.

## E07 *The Counter* (~26 s, 29-31 s with Father's twist)

**Story.** The thousandth mention fires confetti into Pam's coffee, and Don takes the credit. Father asks how many people it is, the robot says one, and Don sincerely asks her for ten thousand. Father joins in, then slides the laptop back just as she finally lifts her mug.

| Out of date | Now | Source |
|---|---|---|
| "No twist" (v3, first page; sheet v2; concept index) | Father sees Sofía's spoon flick here. It needs its own beat and its own eyeline, apart from the laptop. Which beat is open | Mem first-contract, 23 Dec; [A1] `07-the-counter/…-v3.md`, last section |
| [A1] calls that row D94; main's D94 is the robot's recording | done at the merge, 30 Dec: the branch's row is D109, the ledger is corrected | both `season-2-concept-v4.md` |
| 0 to 1 was Pam's tap | the first mention was paid for on Ruby's show; the rest are Pam's | Mem e05-mentioned; `05-mentioned/e05-mentioned-process-v1.md` §14 |
| Father's "suit cuff" in the insert | burgundy sleeve, red ring | PH `father_gemini/library_v1/` |
| Don's faces 38 DENIAL, 33 SUSPICION | Don suspects nothing here; he needs a talking triple (the plan gives E07 none). *Proposal:* PROUD 75-77, then 47 or SMITTEN 78-80 | E07 v3; `don-faces-season-plan-v1.md` |
| wine on Sofía's cuff | on her white blouse | project doc `trys-agentai-kiti-filmai-v1`, 26 Dec |

| # | s | Beat | Made as |
|---|---|---|---|
| 1 | 0-2.5 | 999, her tap, 1,000, the pop, dots in the mug | code + Pam's E05 poses |
| 2 | 2.5-4.5 | Ruby LIVE: "One thousand mentions!" | code |
| 3 | 4.5-6.5 | Don: "You're welcome." | Don D r3c1 |
| 4 | 6.5-8 | Father behind the glass sees her finger | faces |
| (T) | +5 | the spoon flick: act, notice, evidence, judgment | place: E07-1 |
| 5 | 8-12.5 | "How many people?" / the robot turns to Pam | Father's walk W, robot D |
| 6 | 12.5-18 | Don takes her hands; "Can you do ten thousand?"; one hand slips free | **clip** |
| 7 | 18-21 | Father taps beside her, faster | insert |
| 8 | 21-26 | her first clear lift; he slides the laptop back; she lowers it | **clip** |

- **Closed:** the mug ending; the seven lines; Pam taps the laptop; "You're the reason I'm successful." is never cut; Ruby in 2.
- **0:01:** confetti in her coffee. **Loop:** her last tap is the tap that makes 1,000.
- **Hands and faces, have:** Pam `mug`, `press`, `type` (`characters/gemini_arms_s2.py`); Father palm flat on a folder A r1c2, press D r4c1; Sofía mug W2, spoon W3, faces 504, 303, 301 [SL]; Father's talking mouths `gemini-orders/father-faces/` [A1]. **Missing:** Don holding both her hands; Pam's mug at her lips; Father's tap and his push of the laptop; Father's eye directions (his README: still to order); Sofía with cup and spoon together.
- **Rooms and props, have:** hall D and office V1, both locked; the laptop `05-mentioned/e05_stills_v1.py` `laptop()`; the cannon `../src/set_ob_v6.py`. **Missing:** states 999 / 1,000 / running, dots in the mug, the cannon's cable (code, one prop sheet).
- **Secrets:** S2 opens to Don and Father; S4 opens to Father. At risk: S2 and S4 in one look (never one shot); the Client must not see the count.
- **Choice E07-1, the spoon flick:** A) after beat 4, Father is already at the glass; nothing is cut, ~31 s. B) the same place, but "You're welcome." goes (already first on the cut list), ~29 s.
- **Choice E07-2, the short lines:** A) "Mentioned: Don." (as in E05) and "One person.". B) "Mentioned." and "One." as closed, with a held pause after each.

## E08 *Good Judgement* (~23 s)

**Story.** Sofía copies the Client's lean and her chair sinks until only her eyes show. He repairs the chair without taking his eyes off her, and for one beat they are level and she smiles. He smiles back, turns her chair to Ruby on the TV and asks "Better?".

| Out of date | Now | Source |
|---|---|---|
| the shot under the desk must hide the cash | the cash left in *Follow the Money*; nothing to hide | Mem follow-the-money |
| Pam's coffee behind the glass (sheet v2, G3 plan) | the throne ride, a still | D88, D90 |
| heights "REST" (`e08-setup-v1.md` §3) | V1 height and GAG only | D49, D56 |
| Sofía's hand 208 thumb up, no smile face (her season plan) | she needs one first smile: pick it from the reserve | E08 v3 beat 5; `sofia_season_v2.py` |

| # | s | Beat | Made as |
|---|---|---|---|
| 1 | 0-3 | both lean back; her chair drops | code slide; SEAT poses |
| 2 | 3-5 | her eyes over the desk edge | SEAT2 take B |
| 3 | 5-10 | his chair rises; eye contact; the ride behind | code slide |
| 4 | 10-15 | he repairs her chair, eyes on her | **clip** (screwdriver) |
| 5 | 15-17 | level; her first smile, close | her face |
| 6 | 17-23 | he turns her chair, then his; "Better?"; silence | **clip** |

- **Closed:** both chairs turn screen left; "Better?" is the only line; the repair is protected above the rise; chair D is the throne.
- **0:01:** her chair drops. **Loop:** the last picture is frame 0.
- **Hands and faces, have:** SEAT1-4 and the sunk redo [SL]; the Client seated three-quarter (`PH/client_gemini/library_v2/client_library_T_turn.png` r3c2, folding chair); a screwdriver picture from E01 (`split/gemini/p4_key_gemini_v1.png`, another object). **Missing:** his hand on her armrest; the screwdriver at her lever; the two of them turned to the TV.
- **Rooms and props, have:** office V1, chairs D and L (`../src/da_s8.py`), props-only height sheet v1 (`08-good-judgement/e08_setup_sheet_v1.py`). **Missing:** the v2 camera sheet with the TV out of frame at both heights, and both chairs at a quarter turn; the ride without Pam's card and the REVIEW TOMORROW tag (`runway/reusable/throne-ride/README.md`).
- **Secrets:** none opens. At risk: S6 (Ruby stays ON AIR on the TV); S3 (nothing says why he likes her).
- **Choice E08-1, one word alone:** A) "Better?" as closed, 0.8 s of silence before it and the long hold after. B) "There." … "Better?".

## E09 *Popular* (30.5 s)

**Story.** The Client signs a growing stack while Ruby's crew films Don, who copies his father's calm in front of the crowd. The light goes off, everyone leaves, and Don takes selfies with his own cardboard figure, moving closer after his smile drops. Father, at the glass, looks away.

| Out of date | Now | Source |
|---|---|---|
| "memorial", "portrait" left in v4's text; faces row 118 "glance at the portrait" | the standee everywhere | D92 |
| the neighbours only fill the party | the Invisible Customer ends here: the crowd stops at the standee, the three owners wave at nobody | `running-gags/invisible-customer-v1.md` |
| Sofía's cameo 332 in her season plan | she is not in E09 | E09 v2-v4 |
| Ruby's card in the stack, mark open | Vale's white card, his scarf as the mark (E03 v3, still waiting for his yes) | project doc `trys-agentai-kiti-filmai-v1`, 27 Dec |
| plain FIND pages | pages carry the seals: bagel, tooth, flowers | Mem season-2, 23 Dec |

| # | s | Beat | Made as |
|---|---|---|---|
| 1 | 0-3 | the stack, one hand signing faster; Father's back | [A1] `runway/reusable/sign-and-pen/` or Client S r1c4 |
| 2 | 3-5 | Father lays his phone face down | in-between poses |
| 3 | 5-9.5 | Ruby's crew films Don; Pam's sip lost | walkers + code |
| 4 | 9.5-13 | Don does what Father did | in-between poses |
| 5 | 13-14.5 | Father watches | face |
| 6 | 14.5-16.5 | OFF AIR, all leave | `characters/npc_walkers/` |
| 7 | 16.5-19.5 | Don bows to nobody | **clip** |
| 8 | 19.5-25 | selfie, the smile drops, a step closer, selfie | **clip** |
| 9-11 | 25-29.5 | Father: notice, evidence, he looks away | faces |
| 12 | 29.5-30.5 | black, the pen's scratch | sound |

- **Closed:** the standee; both captions ("Want to be found?", the strap); Father looks away with eyes and head; one bow; the sound loop.
- **0:01:** the hand behind the stack. **Loop:** the scratch over black runs into frame 0.
- **Hands and faces, have:** Don's selfie (`PH/don_gemini/library_v1/don_library_F_leisure.png` r4c2); Father from behind, arms hanging (T r2c1); both men with hands folded **in front** (their D r1c2); Don's faces 122, 98, 100. **Missing:** hands clasped **behind** for both; the one-finger phone for both; Don's bow; Father's eye directions (E07's sheet).
- **Rooms and props, have:** hall D, office V1, the reverse `../src/da_s8.py` `s8r_world`; the crowd. **Missing:** the standee (code, from a library pose, badge off; prop sheet first); the contract stack (E15 uses it too); Ruby's camera operator (painted in E03's work, not in this repo).
- **Secrets:** S5 opens to Father. At risk: S6 (Ruby cools while the Client is behind the stack).
- **Choice E09-1, Father's habit:** A) hands folded in front, both men have it already; two orders fewer, but Father stands side-on in beat 1. B) clasped behind, as written.
- **Choice E09-2, the Invisible Customer's end:** A) that crowd *is* the crowd of beats 3 and 6: they photograph the standee, the three owners wave behind them. B) its own insert after E09; the standee stays unseen until beat 8.

## Which to board first (*proposal*)

**E07, then E06, E08, E09.** Release order does not change.
- **E07:** both rooms are locked, no new face, no new set, laptop, cannon and Pam's poses exist, and it follows straight from finished E05. Six pictures unblock it. It waits only for E07-1.
- **E06:** eight pictures; the handshake needs three registered takes, the riskiest order of the four.
- **E08:** only four pictures, but the v2 camera sheet needs his yes and Sofía's seats must be merged first.
- **E09:** the most poses, and it reuses E07's Father sheet, E06's owners and E03's operator.

## Missing art, one list

Each row is one picture; a sheet of heads counts as one. "Frame" = our work frame with the hands already drawn, badge off. At most two attachments, one pose per request. File names are new. Rows marked * are also a clip's first frame.

| # | Picture | Attach 1 | Attach 2 | For |
|---|---|---|---|---|
| 1 | Don holds both of Pam's hands at her desk * | frame, hall D | Pam-Don H sheet | E07 |
| 2 | Pam, the mug at her lips by its handle, three-quarter | frame, hall D | Pam D | E07, E09, E18 |
| 3 | Father at Pam's desk, a finger on the trackpad beside hers | frame, hall D | Father D | E07 |
| 4 | Father's palm on the laptop's lid, pushing it to her * | frame, the desk, Pam's mug raised | Father A | E07 |
| 5 | Father, 12 heads: eyes left, right, down, away; lids lower; blink | `father_head_neutral.png` [A1] | - | E07, E09, E14 |
| 6 | Sofía alone, cup in one hand, spoon flicking over it, a small smile * | frame, hall D | `gemini-orders/s2-cast-sheets/25_sofia_s2_hands_A-D.png` | E07 |
| 7 | Don and Flora shake hands, side on, Pam at his shoulder * | frame, Flora's shop | Flora `bodies_v2/flora_01-08.jpg` | E06 |
| 8 | the same, Benny in her place | result 7 on the kiosk | Benny `bodies_v2/benny_01-08.jpg` | E06 |
| 9 | the same, Otto in her place | result 7 at the glass door | Otto `bodies_v2/otto_01-08.jpg` | E06 |
| 10 | Don's hand gripping air | result 7 without Flora | - | E06 |
| 11 | Pam straightening the hanging sign, back to us | frame, Flora's shop | Pam T sheet | E06 |
| 12 | Don holds out the sheet and the gold pen, Sofía takes them * | frame, hall D | Sofía S sheet | E06 |
| 13 | insert: her hand and the gold pen on the held sheet, forearm from the elbow | frame, the sheet | Sofía S sheet | E06 |
| 14 | the Client, 12 heads: eyes left, right, down, up; eyebrows; half smile; blink | the Client T sheet, head cell | - | E06, E08, E14 |
| 15 | the Client and Sofía in chairs D and L, both turned to the TV | frame, office V1 | one sheet: his T r3c2 + SEAT1 | E08 |
| 16 | his palm on her armrest, she faces us smiling * | frame, office V1 | the same sheet as 15 | E08 |
| 17 | under the desk: his cuff and the screwdriver at her lever * | frame, close | `split/gemini/p4_key_gemini_v1.png` | E08 |
| 18 | the throne ride, Pam's card and the tag painted out | `throne-ride/A_robot_pushes_pam_first.png` | - | E08, E15, E18 |
| 19 | Father from behind at the glass, hands clasped behind (only if E09-1 B) | frame, office V1 | Father T | E09, E10 |
| 20 | Father three-quarter back, one finger laying the phone face down | frame, desk corner | Father T | E09 |
| 21 | Don facing us, hands clasped behind (only if E09-1 B) | frame, hall D | Don D | E09 |
| 22 | Don, one finger laying his phone face down | frame, hall D | Don D | E09 |
| 23 | Don bowing to the empty hall * | frame, hall D | Don T | E09 |
| 24 | Don with the phone up beside his standee * | frame, the reverse, standee in | Don F | E09 |
| 25 | Ruby's operator with the camera (only if E03's cannot be cut out) | frame, hall D | E03's painting | E09 |

Before asking for a clip or a picture, look again at `runway/reusable/`, `characters/*/runway` and canon `docs/gags-library-v1.md`.
By code, prop sheet first: laptop states, dots in the mug, the sales sheet, the gold pen, the E08 v2 camera, the standee, the stack.
