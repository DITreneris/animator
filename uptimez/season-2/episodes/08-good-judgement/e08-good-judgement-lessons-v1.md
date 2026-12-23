# E08 *Good Judgement*: lessons that apply before any scene is drawn (CLAUDE.md rule 1), 22 Dec 2026

Sources:

- `docs/lessons.md` (line numbers as of `5831e0e8`; where a lesson has a number, it is given in brackets);
- concept v4: D10–D12, D47–D50, D55, D56, D73, D81, D88; G3 (plant), G7 (draft);
- `gags/g3-throne-height-plan-v1.md`, `e08-setup-v1.md`, `props/throne_height_sheet_v1.py`;
- the sets: `split/ceo-office-set-v1.md` (V1, LOCKED), *The Double Agent* S8 (`src/da_s8.py`, `da_coldtest_s8_v2.md`);
- `runway/reusable/throne-ride/README.md` (the throne ride takes).

Hands, bubbles and legs have their own rules pages and are not repeated here. The hand jobs E08 needs are named against
rows of `docs/rules-hands-and-phones.md` at the end of this page.

## Topics: throne, chair height, the mirror, office glass, two stories in one frame, repair, 0:01, signs

| Line | Lesson | What it means for E08 |
|---|---|---|
| 760 (141) | The 0:01 joke is a gate: name it and its frame | The joke is chair L dropping to Sofía's eyes as she copies his lean-back, frames 0–30. It must be in the first shot, so it must be legal in that shot's set version (V1 may only drop: concept Q1). |
| 1048 | An audit of 0:00–0:01 found the joke at 3.7 s behind an empty door and a walk | No establishing beat before the drop: frame 0 is the two already seated, mirrored, the contract already on the desk. Ruby's show is on the TV from frame 0, not cut to. |
| 526 (22) | One idea at a time: in each shot one thing moves | In every shot of the mirror only one sitter moves at a time (he leans, then she leans; he lifts, then she drops). The throne ride behind the glass does not move (D88: a still state). |
| 1227 (257) | Two spaces at every place change: the other space shows through the glass as a **still state**, never a second action | The throne ride is exactly this: Pam and the robot frozen mid-ride in the hall, one picture held under the office action. No wheel turning, no Pam blinking. |
| 1225 (255) | A move through a glass is one world | No push through the glass into the hall in E08. The hall stays a far plane (`office_s2_v2.far_plane`), drawn once at hall scale. |
| 450 | A background gag that can't be read is a distraction | The ride at hall scale (cast 0.36–0.40) must read at 270 px as "Pam on a gold throne, the robot pushing". The crown and Pam's purple are the reads. Judge it at 540 and 270 (lesson 220, line 896). |
| `da_coldtest_s8_v2.md` (not in lessons.md) | The gold throne seen from behind through the glass read "a crowned door, a coffin" 3/3 (`da_s8.THRONE_IN_GLASS` off) | The ride takes are a front view, so this is fine **only** if the throne faces the office. A side or back view through the glass is refused. |
| 1230 (260) | Ground is a gate: people and props floated above the floor while every check passed | The ride's casters sit on the hall's floor line at hall scale. Chair D's gas column and chair L's base sit on the office floor at every height (REST/GAG of the setup sheet). Log what is drawn, not typed points. |
| 1783 | `set_gate` checks marks and floor lines, not limb-against-prop depth | Chair L at −80 goes behind the desk: the desk is drawn after the chair (`e08_setup_sheet_v1.py` does this), and Sofía's knees, hands and the chair's armrests must be checked for depth by eye on full-size frames. |
| CLAUDE.md "The set" + 1752 | A person or prop somewhere else after a cut fails the set gate; screen direction across a cut | V1 (throne x 278, Sofía mark 3 x 434) → the E08 setup (throne x 170, chair L x 380) moves both chairs at the cut, and the TV disappears. Either a new camera explains it or a `SET_MOVES` entry with the reason (concept Q2). The ride faces the same way in every shot. |
| D49, G3 plan §0 | The height holds across a cut; a rise only in the office + hall version | Every cut carries the throne's and chair L's heights unchanged, including the loop seam (last frame → frame 0). |
| 700 (96), 756 (137) | Decide sizes once; check against the set's canon | Chair D 0.96, chair L 0.90 (setup) vs 0.93 (throne sheet v1) and Sofía 0.74, the Client 0.76 (V1 marks). One table of scales for the episode before any figure is drawn. |
| 310 | A tight two-shot needs a gap between bodies | The setup measures 21 units between the armrests. Keep it at GAG: the risen throne's armrests and the sunk chair's must not merge into one outline. |
| 216, 305 | Plants must be readable the first time, 2–3× bigger, with a beat of their own | E08 **plants** G3 for E18. The GAG height (her eyes only over the desk, his column showing) gets a held beat at full size, and the E18 payoff is matched to it to the unit (D49). |
| 592 | Two viewers making the same mistake is a staging fault | Sofía's SEAT2 take A "reads as peeking over a counter"; take B (the chair seen under the desk) is the one for E08 (`sofia-season-plan-v1.md`). The chair must show it is a chair going down, not a woman crouching. |
| 714 (101) | A glance is not a turn: give the turn to a hand and a prop | The Client's look from Sofía to Ruby on the TV is the episode's last turn. It needs a hand or a prop as well as the eyes (the throne turning toward the TV, or the contract slid aside). |
| 254 | A blind press needs the hand and the eyes in one shot | G7 "repairs without looking": his hand at her chair's lever and his eyes on her (or on the TV) must be in one shot. An under-desk insert alone breaks it (concept Q5). |
| 1144 | Eyes shut read as asleep | "Without looking" is eyes open, looking elsewhere, never shut. |
| 625 (58) | Whose hand is it: the owner's sleeve | A P4 under-desk insert shows his cuff and ring coming in; her hand coming up over the desk edge shows her charcoal sleeve. |
| 1853 | A Runway take that fails in the middle is cut, not redone | If P4 (the screwdriver insert) is reused for G7, cut to the part that works; no second take is paid for a flattened hand. |
| 1810 | A reflex or timing gag cannot be prompted | The drop and the rise are timing gags: built in code (the setup sheet's heights as states), not by Runway. |
| 1805 (300) | The first frame is ours | The throne-ride keys carry Pam's PAM lanyard (D81) and the REVIEW TOMORROW tag (*Approved.*). Repaint from our frames before any season 2 use (the README says so). |
| 1234 (264) | Every rig in a composite on the same hands | The ride is Runway pixels, the office cast is Gemini paints on code rigs. The ride's hands are at hall scale and still, but they are checked in the same pass as the cast's. |
| 335 | No cropped words: a sign whole or not at all | The REVIEW TOMORROW tag, the contract's title, the TV's show strap: each whole and legible at 270 px, or out. At hall scale the tag can't be legible, so it goes. |
| 1005, 1625 | A camera move can cut a sign; three of four composition faults came from pushes | Check the TV picture, the contract and the ride at the peak of any push (the GAG beat is the likely push). |
| 1834 (303) | LIVE gets captions, VIDEO gets bubbles | Ruby's show on the TV is LIVE: only her caption, only inside the TV picture, and only if she has a line (recommended: none, muted). The office is VIDEO: bubbles. |
| 1236 (266) | A line goes where both speakers are in the frame | Sofía's and the Client's lines go in the two-shots (setup or V1), never over the under-desk insert or a single. |
| 358 | A side bubble needs wall: frame for the bubble | In the setup the wall above the heads is the glass with the hall and the still ride. A bubble must not cover the ride (pass its rect in `avoid=`); if there is no room, the ride moves to the other side of the glass, not the line. |
| 873 (204) | A rule that conflicts with the frame is a question for Tomas | The 0:01 order (V1 first, V1 only drops) and the cut between V1 and the setup are set out as questions in the concept, not solved in geometry. |
| 257 (line 257), 271 | A matched loop rewinds state; a narrative loop can beat a seamless one | If the film loops into frame 0, the heights must be back at V1 height / chair L normal before the seam (concept beat 6). Otherwise a narrative loop on her face, with a written exception (Q6). |
| 1001 | A gag needs a different last picture than its first | First picture: she sinks (eyes over the desk). Last picture: level again, and he is looking at Ruby, not at her. |
| 1229 (259) | Pair every line across the glass | Not used: nobody in the hall speaks (the ride is still). The hall carries no sound beyond room tone. |

## Hand jobs (named against `docs/rules-hands-and-phones.md`, not repeated)

| Who | Job in E08 | Row |
|---|---|---|
| Sofía | slides the contract across the desk, palm flat on the page | `palm` (open hand; "the hand that reaches for a thing"); her hands are Gemini paints on her S2 work frames (D82); season table names hand 225 (E08, DROP) and 208 (looks up) |
| Sofía | her fingertip comes up over the desk edge to tap the page while sunk | `point_t` (fingertip, down) |
| Sofía, the Client | the mirror while seated | **No crossed forearms** (the page's rule): seated = a hand on the armrest (`clutch`) or hanging (`quiet`). The setup's "folds her hands" is replaced (concept Q8). The Client seated: one Gemini paint per pose (the "rig pose's hands" row) |
| Sofía, the Client | the lever pull | none: the lever is below the desk line; the pull is a shoulder dip (setup §3) |
| The Client | takes the screwdriver from his breast pocket and works her chair's lever without looking (G7, if picked) | `pinch` (out of the pocket); the lever turn: `handle_grip` is the nearest row, but the runway pack says P4 is a **new Gemini paint + a new row**. Stop and add the row first |
| The Client | turns to the TV | `client_hands`-style Gemini paint for the seated pose (no coded `quiet` at male width: "long and thin") |
| Pam, the robot | on the throne ride | Runway pixels from take A or B, hall scale, still. Pam's folded hands (take A) are a clasp at the lap, not crossed forearms; checked at 540 |
