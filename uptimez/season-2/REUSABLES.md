# Reusables: what we already have, and how to take it
For anyone about to draw, order, voice or buy a shot. If a linked README disagrees with a row, the README wins.

**How to look, in this order**
1. This page, under the character, the room or the job.
2. The shelf `S2/runway/reusable/README.md`, then Tomas's gag takes `C/docs/gags-library-v1.md`: clips already paid for.
3. The Gemini libraries `PH/<who>_gemini/` (canon repo) and `S2/characters/`: hands, faces, poses.
4. The last film with that person in that room: its folder, `gemini/`, `voices/`, and the files Tomas uploaded for it.
5. The open pull requests of both repos (`gh pr list`) and the unmerged branches: `git ls-tree -r --name-only origin/<branch> | grep <word>`. Only then order or draw.

**Short paths.** `S2/` = animator `uptimez/season-2/` · `A/` = animator `uptimez/` · `C/` = canon repo DITreneris/uptimez · `PH/` = `C/the-blueprint/rough_work/pic_hands/`. Every row here is on `main` (checked 30 Dec; rows of *DJ Jay 3*, *My Turn*, *Vote for Her* and *Coming to the Meeting* on 1 Jan). **Pull the canon first**: old checkouts lack `alive.py`, Otto's cut-outs and two gag takes.
**Kinds.** **clip** moving pictures, ready · **cut** see-through still · **paint** whole Gemini picture or sheet, not cut · **code** a function · **sound**.

**Four limits that apply to every row**
- Takes as `.mp4` are not in animator git. A row that says "take with Tomas" needs his file first.
- Season 2 hands come from the Gemini sheets, not code (`A/HANDS.md`). A sheet cell is a reference: paint it on the shot's own frame. A **cut** may be laid as it is.
- No badges in season 2 (D81). The season 1 sheets and throne takes carry them.
- People in one frame keep their proportion: compare heads, not heights.

## 1. Characters
### Ruby
| Need | Kind | Where | How to call | Limit |
|---|---|---|---|---|
| On a TV in a room: Don shouts into her microphone, her hair flies, WANT TO BE FOUND? | clip | `S2/episodes/04-first-contract/set/tv_live/` (23 pictures), `e04_tv_live_v1.py` | `pic(d)`, 15 a second; `screen(im, d)` for the CEO office TV | 1.5 s; the whole take is with Tomas |
| Talks into the microphone | clip | `S2/runway/reusable/ruby-talk/` | `ruby_talk.read()`; lips by `rp()` in `S2/ruby-tv/04-door/film.py` | pictures 0-31 only; cover her own lips |
| Holds the microphone out | code + clip | `S2/runway/reusable/ruby-mic/` | `Rig().frame(t, im, target=…, talk=…, hold=…, lips=…)` | **only with the arm out**: the folded arm is deleted (Tomas, 27 Dec), the code refuses it |
| Both in one hand; empty arm; a finger pushing | code | `S2/ruby-tv/03-dad/work/film.py` | `talk_`, `arm_down`, `push_off` | |
| At her microphone, cut from pose R01 | code | `S2/episodes/inserts/word-of-mouth/wom_02_ruby.py` | `place(canvas, at, k, gaze, p, blink)` | |
| On the phone with a lipstick, the slip, the shock | clip | `S2/characters/ruby_library/runway/` | `ruby_phone.wide(i, room)`, `frame(i)`, `PARTS` | mouth always shut |
| Palm showing a guest | cut | `S2/runway/reusable/ruby-otto-hero/ruby_palm.png`, `ruby_palm_no_mouth.png` | lay after the guest | cut by the frame at left and bottom |
| Fist round a bundle of money | cut | `PH/ruby_gemini/money_grip_v1/cut/` | five states, same place, pivot (579, 1320) | |
| 25 poses R01-R25; turnaround, walk, champagne dress, with the Client / Don / Father / Pam | paint | `S2/characters/ruby_library/`; `S2/characters/ruby_library_v2/` | R-poses by ID, the table in the README | studio included; never use text from a sheet |
| Laugh loop, sip loop, to a guest | clip | `S2/runway/runway-ledger-v1.md` (P3a, P3b, P3c); on a TV: `S2/runway/tv_loop_comp.py` | | takes with Tomas |
| With Mom: 35 cut-outs, 4 gags | cut + code | `S2/runway/reusable/ruby-mom/` | `python3 gags.py all`; new gag: `acting()` | angry Mom's head is rounder |
### Don
| Need | Kind | Where | How to call | Limit |
|---|---|---|---|---|
| 90 faces, talking triples, blinks | cut | `PH/don_gemini/library_v2/faces/cut/`; numbers `C/docs/don-faces-library-v2.md` | on the rig: `A/src/rv_don_faces.py`; 75 and 81 through `C/src/don_calm.py` | 30, 31, 36, 39, 40, 51, 61 look angry |
| Faces 120-126 and 193-205 (120 Risen, 121 Approved, 122 plays Father; 123-126 blinks) | cut | `A/the-review/don_faces/gemini/cut/` | same | 120-123 are also in the canon: `PH/don_gemini/library_v2/faces/cut/` |
| Any of these on a painted head | code | `S2/runway/reusable/don-faces-on-paint/dface.py` | `DF.put(key, picture, face, cx, cy, width, …)` | look at the lower edge at full size |
| Season 2 rig, no badge | code | `S2/characters/don_s2.py` | `don(k, x, feet, s, pose, face_no, cut_dir)` | its hands are code: use the next row |
| Arms from Gemini on the rig (Don, Pam, robot) | code | `S2/characters/gemini_arms_s2.py` | `don(k, x, feet, s, pose, face, cut_dir)`; names in `DON`, `PAM`, `ROBOT` | |
| Cut hands: hanging, give, fist, chest, wave, press | cut | `PH/daddys_home_gemini/library_v2/` | `bank.json`; `A/src/dh_gem_hands2.py` | also has Father's, the guard's, Pam's, Sofía's |
| Whole painted arms in any colour (12 of Don, 4 of Pam), 29 hands of six people, one gesture per line | cut + code | `C/src/canon_arms.py`, `PH/canon_arms_v1/`; page `C/docs/reuse-double-agent-v1.md` | `lay(c, "don_chest_L", x, y, k)`, `gesture(td, keys)` | the film's own version on the season 1 rig: `A/src/da_gest15.py` |
| From behind, one arm rising | cut | `PH/don_gemini/library_v2/back/` | 5 pictures, same body | cut at the waist |
| Alone with the bump; Mom rubs it, licks her thumb | cut + clip | `S2/runway/reusable/mom-don/` | `fig()`, `don()`, `frame()` | studio light and scale |
| Seated, waist up, no badge: point, calm, worry, shock | code | `S2/episodes/inserts/word-of-mouth/don_seat_cut.py` | `don("point")` | faces left |
| Basics, CEO, leisure, pen, walk, turn, low angle | paint | `PH/don_gemini/library_v1/`, `PH/don_gemini/library_v2/`; E01 poses `S2/split/gemini/` (`e01_don_*`) | | club manager look: `PH/don_gemini/library_v3/` |
### Mom
| Need | Kind | Where | How to call | Limit |
|---|---|---|---|---|
| Season 2 Mom, any pose with any face | code + cut | `S2/characters/mom_s2.py`, `S2/characters/mom_s2/` | `build(pose, brows, eyes, mouth)`, `place(img, cam, cut, pose)` | needs `UPTIMEZ_CANON` |
| 80 faces, each as brows, eyes, mouth | cut | `PH/mom_gemini/library_v1/faces/layers/`; `C/docs/mom-faces-library-v1.md` | rig: `A/src/dh_mom_faces.py` | talking: M065-M080 |
| Hands cut out | cut | `PH/mom_gemini/library_v1/cuts/` | `mom_cuts.json` | |
| Rises behind the office window and sees the bag | code | `S2/episodes/02-risen/e02_window_v1.py` | `at(u)`, 2 s | E02's window gag |
### Father (Dad)
| Need | Kind | Where | How to call | Limit |
|---|---|---|---|---|
| Counts money, 16 drawings | cut | `PH/father_gemini/money_count_v1/cells/` | 12 a second, goes round | seated, eyes down |
| Lays a note, holds one, sweeps, gives the microphone | paint | `S2/ruby-tv/03-dad/gemini/` | cut in `S2/ruby-tv/03-dad/work/film.py`; his eyes and brow: `S2/ruby-tv/03-dad/sheet_money.py` `lift`, `eyes` | table on air |
| Talking mouths (16), faces | cut | `S2/gemini-orders/father-faces/` | `layers/FT##_mouth.png`, by sound in its README | sheet A is another head, B has emoji props |
| Walks in with his coffee, stops, sips | code + clip | `C/src/father_walk.py` | `step(u)`, `sip(u)` | from the take `dad_spill` |
| Watching through the glass (also the Client) | code | `S2/reactions/reaction_library_v2.py` | `close("father", "ON")`, `TO`, `BACK`, `JUDGE`, `BLINK` | face holds, only the eyes move |
| Points, hangs his arm, holds a cord | cut | `PH/father_gemini/cuts_v1/` | | |
| Behind the office glass, watching two people; the blinds slam | code | `S2/episodes/07-the-counter/e07_mid.py` `in_window`, `e07_shot6_clip.py` `glass` there | works over a finished clip | |
| Folded hands at the club table | cut | `S2/split/gemini/father_hands_cut.png` | `s2_hands.paste_father` | |
| His two bodyguards turn their heads from three quarters to the front; a guard at a door pushes (3 keys) | clip + paint | `PH/big_men_gemini/heads_turn_v1/` | `C/src/green_clip.py` `frames("guards_turn")`, `lay` |  |
| Business, gestures, personal props, pen, walk, turn | paint | `PH/father_gemini/library_v1/`, `PH/father_gemini/library_v2/` | | |
### The Client
| Need | Kind | Where | How to call | Limit |
|---|---|---|---|---|
| Walks with the money bag: side, away, toward us | clip | `S2/episodes/running-gags/client_walks/` | `client_walks.over(img, clip, t, foot, height, mirror=…)` | |
| Sits like a rock and speaks: lips, one brow, one blink | cut + code | `S2/episodes/04-first-contract/set/set_gemini/office/50_client_green_clean.png` | `rock()`, `c1s` in `e04_film_v2.py` there | never swayed (Tomas, 30 Dec) |
| Takes the pen without looking; signs | clip | `S2/runway/reusable/sign-and-pen/` | `takes.py`; per customer `build_library_v1.py [client]` | takes with Tomas |
| Takes a bagel, never pays | clip | `S2/runway/reusable/bagel-sale/` | hold on frames 68-96 | the zoom is for the end of the season (Tomas) |
| Walks into the office; types with both thumbs | clip | `C/the-blueprint/rough_work/gags/library_v1/client_walk_in/`, `client_thumbs_typing/` there | `gags.Take("client_walk_in")` | season 1 look; the first only whole |
| Lifts the dome, eats, chews | paint | `S2/kiosk-pay-library/client_grab/`, `client_chew/` there | code `S2/episodes/10-pity/client_chew_v1.py` | made for E10, which opens without it; to be a short of its own |
| Toothache: five faces, tooth in the bagel, on the phone | paint | `PH/client_gemini/toothache_v1/` | 1-5 are one shot | rooms included |
| Bites, crack, furious | paint + code | `S2/episodes/inserts/word-of-mouth/wom_02_bite.py` | `clench`, `crack`, `stare` | |
| Rest hands, basics, pen, walk, turn, in-shot cuts | cut + paint | `PH/big_men_gemini/client_hands_cut.png`, `PH/client_gemini/library_v1/`, `PH/client_gemini/library_v2/` | `s2_hands.install` | walk sheet: his face drifts; ring gear: `PH/client_gemini/library_v3/` |
| Hand in pocket: smirk, tilts his head and frowns, smirk again; six standing faces | clip + paint | `PH/client_gemini/doubt_v1/` | `C/src/green_clip.py` `frames("client_doubt")`, head zone as `A/src/ctm_act50.py` `key25v` |  |
### Sofía
| Need | Kind | Where | How to call | Limit |
|---|---|---|---|---|
| Season 2 rig, charcoal suit, ponytail | code | `S2/characters/sofia_s2.py` | `sofia(…)`; pose hands `S2/gemini-orders/s2-hands-cut/` W1-W24 | |
| Her face, driven by numbers (Tomas's route B) | code | `S2/characters/sofia_faces_s2.py` | `face(…)`, `install()` | the Gemini faces stay a reference |
| Hands 201-248, faces 300-371 and 500-510, CEO and seated looks | cut + paint | `PH/sofia_gemini/library_v3/` | IDs in `C/docs/sofia-library-v3.md` | |
| Presses a button, close, four nail colours | cut | `PH/sofia_gemini/lift_press_v1/` | | season 2 nails are dark red |
| Lowers her compact, blinks, a cool look aside; points or lifts a finger with the red bag | clip + paint | `PH/sofia_gemini/compact_look_v1/` | `C/src/green_clip.py` `frames("sofia_compact_look")`, whole figure as `A/src/ctm_act50.py` `key21v` |  |
| 32 poses with a spoon, any canon expression on any of them, a tear, a coffee stain | cut + code | `C/src/sofia_poses.py` | `cut(n)`, `act(pose, face, …)`, `turned(a)` | the hand on the heart only on poses 18-25 and 29-31 |
| Phone, beauty, fashion, basics | paint | `PH/sofia_gemini/library_v1/`; `C/docs/sofia-pose-library-v1.md` | | season 1 clothes |
### Pam and the robot
| Need | Kind | Where | How to call | Limit |
|---|---|---|---|---|
| Pam sheets: basics, office, hobbies, moods, walk, turn | paint | `PH/pam_gemini/library_v1/`, `PH/pam_gemini/library_v2/` | arms: `gemini_arms_s2.pam` | badges |
| Pam's pointing left hand, put right | cut | `PH/pam_gemini/point_left_v1/` | | the sheet's own is a turned right hand: do not use it |
| Pam on a stool wipes the glass in circles | paint | `PH/pam_gemini/wipe_glass_v1/` `wipe_1..4` | 4 drawings each, round; laid as `A/src/ctm_act50.py` `key36b` |  |
| Pam close: a look aside, a slow blink, a button in her glasses | code | `S2/episodes/07-the-counter/e07_shot8_clip.py` `glasses`, `FAST` | | |
| A big hand pulls Pam out of the picture, throws her back, grabs her again | clip | `C/the-blueprint/rough_work/gags/library_v1/pam_snatch/` | `gags.Take("pam_snatch").key(i)`, pieces in `gags.SNATCH` | PAM on the mug turns to scribble in flight: play it fast or lay the label back |
| Mom, the robot, Pam from behind, watching something | cut | `C/src/vote_clips.py` | `back("mom")`, `"robot"`, `"pam"` | painted together as three |
| Pam fires the extinguisher, foam on Ruby | clip | key `S2/runway/p5_key_gemini_v1.png`, studio `S2/runway/p5_redress.py` | | take with Tomas; E01's gag |
| Robot close-up, any words on his screen | code + paint | `S2/episodes/running-gags/robot_screen.py` | `frame("RECORDING", dot=True)`, `face()` | on the rig: `S2/split/s2_closeups_v1.py` |
| Robot blinks | code | `S2/episodes/05-mentioned/e05_rough_v1.py` | `blink6` | |
| Robot sheets: basics, repair, sabotage, habits | paint | `PH/robot_gemini/library_v1/` | `gemini_arms_s2.robot` | thumb up reads as pointing |
### The neighbours, Vale, the Cains, Jay
| Who and need | Kind | Where | How to call | Limit |
|---|---|---|---|---|
| Benny, Otto, Flora, Vale: 48 faces each | cut | `S2/characters/new_faces_library/` | `<name>/NN.png`; do-not-use list in its README | Flora: 25-48 first |
| The same four: bodies and gestures | paint | `S2/characters/new_faces_library/bodies_v2/` | take these before `bodies/` | Otto POV cell 3 out |
| Otto: mask down, grin, thumb up | clip | `S2/runway/reusable/otto-mask/` | pull 14-47, thumb 48-79 | cut by the frame's bottom |
| Otto from inside a mouth, tosses the drill; the mouth alone | clip + cut | `S2/runway/reusable/otto-mouth/` | `client_toss.webm`, `mouth_client.png` | the gap is the Client's |
| Otto: arms crossed / blinded, peeps, drill up | cut | `S2/runway/reusable/ruby-otto-hero/`; `PH/otto_gemini/drill_v1/cut/` | | 1-2 bare hands, 3-4 gloves |
| Otto waves, brushes; Benny smiles or not · Benny by the ankles, pointing; a guard's palm on the lens | paint | `S2/ruby-tv/01-otto/film/ad/` · `S2/ruby-tv/04-door/gemini/` | cut: `S2/ruby-tv/04-door/work_ankles.py`, `work_palm.py`, `work_point.py` there | |
| Ruby and Vale on his sofa: 92 drawings, his pose with any of hers; 39 of the terrace | cut + code | `C/src/ruby_vale.py`, `PH/pairs_gemini/ruby_vale_sofa_v1/` | `frame`, `pair`, `room(4)`, `terrace(…)`; `C/docs/reuse-her-version-v1.md` | |
| Vale, Otto, Flora at Vale's table | code + paint | `S2/location-pack/vale/vale_people_v1.py` | `who(sheet, cell)`, `scene(room, seats, tv, stage)` | waist up |
| Mike Cain walks (8), smiles (6), turns (8) | cut | `S2/characters/politician/` | gag: `S2/gags/politician_pass.py` | walking right is blue, left is red |
| Mike burning, also as a loop | clip | `S2/episodes/inserts/word-of-mouth/runway_cain/mike_burning.webm`, `mike_burning_loop.webm` there | | wet Mike exists only at the table |
| Mike walks away with the bag | clip | `S2/episodes/running-gags/client_walks/cain_back_diag/` | as the Client's walks | |
| Mike and Suzan at the terrace table: 32 emotions, any Suzan with any Mike (01–24); Ruby's hand on his shoulder (C1–C4); his foot and the bag (B1–B6) | paint | `S2/episodes/inserts/next-table/` `emotions/`, `c/`, `b/` | `pic('E20')` in `film.py` there | never two Suzans in a row in one shot (her hair does not turn); 26–28 have scribbled fingers |
| A table that reacts: glasses hop at a kick or a fist, wine trembles, a drop on Mike's temple | code | the same folder, `heads.py` `shake`, `thump`, `wine`, `sweat` | on those pictures | places are typed for this table |
| Mike Cain bald, hugging the bag; his wig alone; the bag with YES. | cut | `PH/cain_gemini/debate_v1/` | `C/src/cain_gags.py` `cut(name)`, `put(…)` | bald only with the bag in his arms, cut at the shins |
| Suzan walks with the suitcase, both ways | clip | `S2/runway/reusable/suzan-walk/` | ground moves 12.27 px a frame at 720 wide | no stop, no turn; Suzan seated and the voters: `S2/ruby-tv/02-suzan/film/gemini/` |
| DJ Jay: poses, faces, mouths, set, props | paint + code | `S2/dj-jay/01-corporate-paradise/film/` | list in its README; comments are Lithuanian | his moving clips are with Tomas |
| DJ Jay beaten up: black eye and plaster on any of his faces | code | `S2/dj-jay/03-bugs-baby/film/veidas3.py` | one Gemini picture, registered by his headphones | the eye is on the leaf's side |
| Father presses a stack of cash; the stack alone, 1 to 29 bundles; he smokes a cigar; the smoke alone | clip | `C/src/dad_cash.py` | `press(k)`, `stack(n)`, `cigar(k)`, `smoke(k)` | man, your table, then the pile; scale by the heads |
| Dad slams his palm on the money, smokes and riffles the notes, half a smile; a pile grows beside him | clip | `C/src/vote_clips.py` | `dad(i)` with the stretches in `DAD`, `grows(i)`, `tower(i)` | only those stretches: between them ring, watch and hands change; 15 % smaller beside others |
| Don sings, Ruby sways beside him, later her finger | clip | `C/src/don_ruby.py` | `apart(k)`, `both(k)`, `on_beat(t, bpm)` | his lips are Gemini's: lay ours; never split by a straight cut |
| Mr. Vale's fingers drum or tap on any beat | clip | `C/src/vale_taps.py` | `drum(i)`, `tap(i, close)`, `on_beat` | his brown table stays in the cut-out |
| Father polishes a revolver, looks up, lays it down, points | clip | `C/src/dad_revolver.py` | `polish`, `look_up`, `lay_down`, `point`, `put` | the barrel never at the viewer; use `mended.mp4` |
| Passers-by: Zoe, the yoga teacher, Mr. Mustard, 12 more | cut | `S2/characters/npc_walkers/` | `walk_L_01..04`, `walk_R_01..04`, feet on the last row | Zoe with a cup: `waitress/cup_walk_*` |
| Zoe with her bag, calm, then wind in her hair; Zoe fills Dad's cup | clip | `C/src/vote_clips.py` | `wind(i)`, `pours(i)` | no legs: a counter in front, `bar()` |
| Filipe the thief: 208 poses (door, window, rope, reactions, run, falls) | paint | `S2/episodes/inserts/money-heist/01-were-closed/` | `sheets.py` `cell(name, n)`, `run_v1.py` `run(n)`, `f6.py` `get(n)` | no name spoken in season 2 |
| Mr. Mustard the detective: 16 poses, his clips (magnifier walk, pistol) | paint | `S2/episodes/inserts/money-heist/work/serijos/s4/lapas` `fk_201` to `fk_218`, `serijos/s4/mustard` | cut cells, keyed frames | approved 1 Jan |
| The five-storey house at night, 15 windows, lift, lights, 25 empty rooms | paint + code | `S2/episodes/inserts/money-heist/work/namas/` | `H/going_up.py` `house2(...)`, `E/namas5x5_v3.py`, `G/kambariai` | run `work/setup.sh` first |
| Cain 16, Pam 16, Suzan 8, Dr. Otto full body 8 poses | paint | `S2/episodes/inserts/money-heist/work/namas/H/poz`, `serijos/s4/lapas` `fk_221` to `fk_228` | PNG with alpha | |

## 2. Rooms and sets
| Place | Kind | Where | Limit |
|---|---|---|---|
| Every season 2 camera, one set of numbers | code | `S2/split/s2_cams.py` | name the setup, never re-measure |
| Hall with the big TV (locked) | code | `S2/split/split_s2_v1.py` layout D; `S2/split/split-hall-set-v1.md` | |
| CEO office (locked V1); from the side; seen from the hall | code | `S2/split/office_s2_v2.py`, `s2_kside_v1.py`, `s2_hdoor_v1.py` beside it | people in the last two are silhouettes |
| Club, warm and noir (locked); press conference (locked); at the table on air | code | `S2/split/club_s2_v1.py`; `S2/split/press_s2_v1.py`; `S2/ruby-tv/03-dad/sheet_money.py` | noir after E12 is open again |
| Ruby's studio | code | `S2/split/studio_downtime_s2.py` (V3, C) | E01's dressing: `S2/episodes/02-risen/e02_show_look.py` `dress` |
| The studio empty, one or two armchairs | paint | `S2/ruby-tv/05-alpha/film/set/plate_empty.webp`; `S2/runway/reusable/ruby-mom/studio_empty.png` | |
| The studio wall falls; the microphone squeal | paint + code | `S2/runway/e02-gags/` | `code/` points to an old machine |
| Bagel kiosk: front, queue, street, from behind the counter | paint | `S2/episodes/04-first-contract/set/set_gemini/`, `S2/kiosk-pay-library/` | cut only inside the README's ranges |
| Otto's surgery, front room, lobby door | paint + code | `S2/location-pack/dentist/gemini/`, `A/src/bld_dentist.py`; film version `S2/episodes/inserts/word-of-mouth/wom_01_surgery_v1.py` | skip files named REJECTED |
| Vale's podcast and living room, six stages | paint + code | `S2/location-pack/vale/vale_plates_v1.py` | `scene("podcast", people, tv)` |
| Building, lobby, landing, lift; from inside the lift; office and hall after the blast | code; paint | `A/src/bld_set.py`, `A/src/bld_rooms.py`; `A/payday/src/pov_board.py` `pov(floor, open, …)`; `A/bloopers/office_after_blast_v2.png`, `A/bloopers/hall_far_wall_soot_v1.png` | |
| Flora's shop; the Cains' flat | paint; code | `S2/episodes/inserts/r1-roses/set_gemini/flora_shop_clean_v2.png`; `S2/location-pack/politician-flat/flat_work_v1.py` | the flat is only a work frame |
| The counter of DOWNTIME with bagels and cups, to stand in front of people | paint | `C/src/vote_clips.py` `bar()` | wall to wall, 1920 wide |
| Terrace | code | `A/src/tr_set.py`, `A/series/terrace-set.md` | E03's evening version and its clips are not in any repo yet |
| The closed club as a casino: five sets, flip sign, neon, 37 props, five guests in four states, Dad with cards and revolver | paint + clips + code | `S2/location-pack/club/` (`club_kit.py`) | Tomas, 31 Dec; the revolver only in *We're Closed* |
| Club door, cell, convertible, coaster table, sale counters | code | `S2/location-code/` (`python -m s02_locations list`) | **proposals**, Tomas has not approved them |

## 3. Props
| Prop | Kind | Where |
|---|---|---|
| Season 2 TV on any picture; one look for all TVs | code | `S2/split/s2_tv.py` `on_plate`; `S2/episodes/05-mentioned/e05_tv_v1.py` `dress`, `replay` |
| Contract, long as a carpet; guarantee seal per customer | code | `S2/split/s2_contract.py`; `S2/split/s2_guarantee_seal.py` `seal(c, x, y, r, client)` |
| Money bag with the lion, bundles; a tower of notes | code | `S2/props/bag_sheet_v3.py`; `S2/ruby-tv/03-dad/money_tower.py` `tower`, `slip`, `Fall` |
| The Golden Lion hoop sign → PAM-CAT: hangs, falls round Pam, lion flies off, the cat hoop rises, neon flickers on (one eye late); layers behind/in front of a character | Gemini pieces + code | `S2/props/pam-cat-sign/` (`sign_anim_v3.py`, `export_layer_v1.py`, README) | Tomas, 2 Jan; Pity's door; the pink is reserved for the company car |
| The pink company car fob (press, LED) and the car's double blink (body bounce, wheels still, synth beep) | code | `S2/props/company-car/fob_sheet_v2.py`, `car_blink_v2.py` | locked 2 Jan; the stand-in car is the location-code curb car recoloured (a proposal, not approved); the real car is Pity's |
| "I saw it" faces: Pam and Sofía ON / TO / BACK in the glass close-up, with the eye gate and the costume gate | code | `S2/reactions/saw_it_v1.py` (`close`, `measure`, `continuity`) | 2 Jan; Pam's `peer` brows stay under the fringe (canon) |
| Party hat, cake with 99 candles, $99 bill, door, handle, coin | code | `S2/ruby-tv/04-door/props_door.py` |
| The office coffee machine gives up: its light red, dark smoke out of the top | code | `A/src/ctm_animatic.py` `smoke22`; at cover scale `A/src/thumb_ctm.py` `smoke` |
| Lift call button close: a cuffed hand presses it twice, the dome gives way | code | `A/src/ctm_insert15.py` (the hand is Payday's `ranka_v3`: not Sofía's bracelet) |
| Falling ceiling, crumbs, lens, coffin | code | `S2/ruby-tv/01-otto/film/otto_props.py` |
| Otto's 26 small things: jar, diploma, cracks, forceps, teeth | cut | `S2/location-pack/dentist/props/` |
| Bagel icon; bagel, tooth, EVIDENCE tag | code | `S2/location-code/s02_locations/shared.py` `bagel`; `S2/episodes/inserts/word-of-mouth/wom_02_props_v1.py` |
| Throne chair D and L; the gold throne; Vale's editing machine; phone screens | code | `S2/props/throne_height_sheet_v1.py`; `A/src/dh_props.py`; `S2/episodes/inserts/word-of-mouth/wom_edit_machine.py`; `A/src/of_ui.py` |

## 4. Gags and actions
| Gag | Kind | Where | Limit |
|---|---|---|---|
| Seat drops, machine pops, filter lands, Mom wipes, Sofía jumps, throne wiped, mugs smash, throne rides and spin, armrest snaps, throne in the lift | clip | `C/the-blueprint/rough_work/gags/library_v1/`; `gags.Take(name).over(i)`, green ones `.key(i)` | takes are in git here; clothes, throne and badges are season 1 |
| A Gemini clip on green laid over a painted shot (a head only, or the whole figure), mouths after it | code | `C/src/green_clip.py` `key`, `register`, `lay`, `lips`, `retime`; how: `C/docs/reuse-coming-to-the-meeting-v1.md` | check the joins on the rendered film, not the clip |
| The robot draws a paperclip out of Don's throne, the seat falls, he points; Don and the gold throne alone in 13 poses, on any background | cut + code | `C/src/clip_pull.py`, `C/the-blueprint/rough_work/gags/library_v1/clip_pull/` | `frame(i)`, `PARTS`, `throne("84_finger")`, `put(…)` | our ticket REVIEW TOMORROW is on it; without it: `_no_ticket` in `A/src/cover_da15b_parts.py` |
| Pam pours coffee and looks up (Tomas's clip) | clip | `C/the-blueprint/rough_work/gags/library_v1/pam_pour/` | `gags.Take("pam_pour").key(i)` | her mug hangs in the air: a table under it |
| Through the eye holes of a page into the first picture; a match cut on the gold star | code | `A/src/da_acts15b.py` | `through`, `star_wipe` | both end a loop |
| Two of him (Mike blue, then red); rules for it and for the Invisible customer: `S2/episodes/running-gags/` | code | `S2/gags/politician_pass.py` `passes(before, after, out)`, `turns(…)` | once per film |
| Dad's report through the club TV | code | `S2/episodes/running-gags/dad_report_tv.py`, `report(club_a, club_b, tv_frames, rect)` | |
| Kiosk gags K1-K6 | paint + code | `S2/gags/kiosk-gags-v1.md`, `S2/gags/kiosk_gags_v1.py` | K3 weak; K5 left E10 and is to be a short of its own |
| CCTV of the money bag; a bulging lens, clock, rewind | code | `S2/episodes/02-risen/e02_cctv_v1.py` `cctv`; `A/src/blp_3r.py` `lens`, `clock` | the first is the money recording's |
| Seven shots cut from E05, drawn and voiced | code | `S2/reusable/e05-cut-shots/` | meant for the money recording |
| The sales bubble: Don's promise as a picture | code | `S2/split/s2_sales_bubble.py` `draw(k, box, tip, t, shop=…)` | flat, reads as a slide: take the next row |
| The same promise in FIND: 0 RESULTS, the glass, 1 RESULT, real passers-by, a word hops into the search field | code | `S2/episodes/04-first-contract/e04_polish_v1.py` `app(c, box, t)`; `SB.paint = app` puts it into the bubble | another shop: change `shop()` and `SB.LETTERS` |
| First second: a phone fills the frame, 0 RESULTS, springs back; the end brings a phone to the glass | code | `S2/episodes/04-first-contract/e04_open_v1.py` `d11`, `d12`, `closing(fn)` | typed for the kiosk's point of view |
| A contract that rolls, jams in the CEO door, pops through, hits Don, lands on the desk | code | `S2/episodes/04-first-contract/e04_strip_v2.py` `ribbon`, `roll`, `d61`, `d62` | Don is bent by code there (M5) |
| SALES card 0 to 1 with the coin; light and shadow on Don's pressing hand | code | `S2/episodes/04-first-contract/e04_polish_v1.py` `d82`, `card(n)`, `press(…)` | |
| A still kept alive: head, fingers, eyes, blink; a smile's sparkle | code | `C/src/alive.py` `move`, `pupils`, `blink`; `S2/fx/sparkle.py` | head 1-3 degrees |
| Bow, front walk, blow, lean of the whole figure | code | `C/docs/acting-v1.md`; `A/src/acting.py`, `C/src/lean.py` | |
| Handing over a page: how to order the take | recipe | `C/docs/handover-runway-recipe.md` | price to Tomas first |
| The cannon in Don's face; Don takes Pam's hands; Father gives the laptop back | clip | `C/the-blueprint/rough_work/gags/library_v1/` `cannon_face`, `hands_plea`, `laptop_back` | season 2 look; takes are in git |
| Two guards carry Mom or Ruby out; the armchair jumps in their hands; Mom falls back and takes Ruby's hand; the tape rewinds; an arm that gets longer | clip + code | `C/the-blueprint/rough_work/gags/library_v1/` `mom_carried`, `ruby_carried`, `chair_shake`, `mom_hand`; `C/src/carried.py`, `tape_rewind.py`, `long_arm.py` there | how to call: `C/docs/reuse-mom-is-leaving-v1.md` |
| Mike's wig jumps; the tug over the money bag; he kicks the bag twice; the wig as a wipe | clip + code | `C/the-blueprint/rough_work/gags/library_v1/` `wig_jump`, `bag_tug`; `C/src/cain_gags.py` `bag_kick`, `wig_wipe`, `tug` | in both clips lay our own Ruby's head on; the wig jumps only at a lie |
| Loop through a pair of glasses; a button that is felt; confetti, curls, smoke | code | `C/src/tricks.py` `through`, `button`, `spray`, `flake`, `curl`, `puff` | |
| Don grows on a TV with every payment while its frame and Ruby stand still | code | `S2/episodes/inserts/my-turn/film_v1.py` `tv`, `don_width`, `GROW_AT` | tied to that film's beats: copy, do not import |
| The loop through a face: it fills the frame, the set behind it is swapped, one eased move back into 0:00 | code | the same, `pull_out`, `opening` | the move slows down before the join; `docs/rules-loops.md` |
| The FIND sticker on Ruby, held by the red flag of her microphone | code | the same, `badge`, `find_sticker` | needs the flag in the picture |
| Smoke reaches a man, he coughs, his hand hits the table | code | the same, `s_cough`, `s_slam` | the close shot of the hand carries the cause |
| A vote: a face in a gold ring with a green tick; the fan; the robot's secret screen; a phone with two faces | code | `C/src/vote_clips.py` `badge(…)`; `S2/episodes/inserts/word-of-mouth/` `wom_vote_fan_test.py`, `wom_vote_film_v1.py` `rscreen`, `votescreen` | list in `C/docs/reuse-vote-for-her-v1.md` |

## 5. Words and mouths
| Need | Where | Call and limit |
|---|---|---|
| Speech bubble (rooms and streets) | `A/src/speech.py` | `series_look()`, then `draw(…)`; places in `docs/rules-bubbles.md` |
| Caption on Ruby's show | `S2/runway/reusable/live-captions/rtvcap.py` | `cap(im, who, "text")`; not `tv_kit.cap` |
| Name strap on a live call or a TV in a room | `S2/episodes/01-breaking/e01_bubbles.py` | `strap`, `tv_caption`; live pictures only |
| Lips by drawn shapes | `A/src/iwry_mouths.py`; `docs/rules-lipsync.md` | shapes M C E A O U F |
| Lips from the voice's own sound times, Ruby and Otto | `S2/ruby-tv/01-otto/film/lips.py`, `times.py` beside it | `Say(…).pose(t)` |
| Mike and Suzan speak on Tomas's pictures: 13 mouths in their style, a nod of head and hair, blinks | `S2/episodes/inserts/next-table/heads.py` | `speak(k, picture, Line(…), t)`; pictures S1 S4 S26, M1 M2 M20 only; a new picture needs its `G`, `NOSE`, `EYES` |
| Ruby's head nods with hair and earring | the same, `turn_ruby` | her terrace pictures (RC) only |
| Mouths on a painted still | `S2/episodes/01-breaking/e01_lips.py`; `S2/episodes/running-gags/gemini_talk.py` | |
| A clip's lips under our own voice | `tools/clip_lips.py` (its twin: `C/src/clip_lips.py`) | prints the table "second of our line, second of the clip"; 60 ms on average, 150 at worst |
| Gates | `A/src/speech_gate.py`, `A/src/set_gate.py`, `A/src/hand_gate.py`, `A/src/phone_gate.py`, `S2/runway/reusable/live-captions/zonegate.py`, `S2/split/ruby_season_gate.py`; animator `tools/motion_gate.py`, `tools/loop_gate.py` | a fault is a stop |

## 6. Sound
**Voices (Kokoro, dry).** Ask the bank first: `S2/voice-bank/voice_bank.py`, `get(who, text)`. "Picked" = Tomas chose it.

| Who | Voice | Call |
|---|---|---|
| Don · Sofía | `am_onyx` · `af_bella` (series) | `voice(who, line)` in `S2/episodes/01-breaking/e01_voices.py` |
| Ruby | C, `af_sarah` 1.05, picked | `ruby_give` in `S2/ruby-tv/ruby_tv_voices.py` |
| Pam | A, `bf_emma`, picked | `pam_line` in `A/src/sound_xmas.py` |
| Father | B, `am_onyx` + 45 % `bm_george`, 0.84, −3 semitones, picked | `father_line` in `A/src/dh_voices.py`. *Follow the Money*: B lower, normal pace |
| The Client | `am_fenrir` −4 semitones, flat | `client_line` in `A/src/sound_ob.py` |
| Mom · the robot | F, `bf_alice` + `bm_lewis`, aged · robot B | `mom`, `mom_shout`, `robot` in `A/src/sound_bc.py` |
| Dr. Otto · Benny | A `am_puck` · C `im_nicola`, both picked | `S2/ruby-tv/01-otto/film/voices.py` · `S2/ruby-tv/04-door/voices.py` |
| Mr. Vale · Mike · Suzan | A `bm_george` (en-gb) · `am_michael` · `ef_dora`, picked | `S2/episodes/inserts/word-of-mouth/wom_guest_voices_v2.py` · `wom_cain_ad_v2.py` there |
| DJ Jay | B, `am_eric` 0.7 + `am_michael` 0.3, picked | `S2/dj-jay/01-corporate-paradise/film/voices/balsas_f1.py` |
| Fast side-effects voice · the laptop | `am_adam` 1.3 · `af_nicole` 1.0, small speaker, both picked | `S2/ruby-tv/01-otto/film/voices.py` · `A/src/sound_pt_loop.py` |
| Zoe · Flora | B `af_nova` 0.92, picked · `af_heart` in *DJ Jay 2* | `S2/episodes/inserts/word-of-mouth/wom_zoe_voices.py` · `FL` in `balsas_f1.py` |

A made voice that must rise into a word: `C/src/voice_lift.py` `lift`. A shout that is loud and clean, and the limiter for the mix: `C/src/clean_voice.py` `shout`, `limit`. The robot hums a melody: `S2/episodes/inserts/word-of-mouth/wom_vote_robot.py`. Never on Tomas's own recordings. Finished lines lie in each film's `voices/` with `takes.json`.

| Music and effects | Where | Limit |
|---|---|---|
| Ruby's theme A | `S2/music-bank/ruby/good-morning-ruby-theme-a.mp3` | loops 4.0-12.0 s; turn it down first |
| Three E17 beds | `S2/music-bank/e17/`, facts in `index.json` one folder up | fade at the end: loop inside `body` |
| Teaser theme | `S2/music-bank/teaser/uptimez-s2-teaser-theme.mp3`; cut on its bars by `C/src/trailer_sounds.py` `bars` | the full band enters at 16 s |
| Vale's podcast theme · the Cain ad | `S2/location-pack/vale/music/vale_podcast_theme.mp3` · `S2/episodes/inserts/word-of-mouth/music/vote_for_cain_A.mp3` | not listed in the music bank |
| Jingles: "Water your plants!" (kept for later films), "He plays!" (film 1) | `S2/dj-jay/01-corporate-paradise/film/jingle/` | |
| Effects made in code | `A/src/blp_sfx.py`, `A/payday/src/garsas.py`, `A/src/sound_xmas.py` | real things are recorded by Tomas |
| Boom, thud, crack, splash, spray, squeak, click, whoosh, TV off and on | `C/src/trailer_sounds.py` `Sounds().lay(track, name, t)` | measured, not listened to |

## 7. Stings and letters
| Need | Kind | Where | Limit |
|---|---|---|---|
| UPTIMEZ letters: pop-in, explosion, one word | cut | `A/bloopers/letters/` | Tomas's own drawing; one file per letter: `S2/split/s2_letters/` |
| The neon UPTIMEZ title over SEASON 2, or any words | code | `C/src/neon_title.py` `title(last, i)` | approved 30 Dec in the teasers |
| The TV goes off and on (a loop's join); punch, shake, dutch shot | code | `C/src/trailer_cut.py` | trailers and recaps only: elsewhere the camera stands still |
| Season cover: rays, gold headline, lockup, cut-out, phone check | code | `C/src/cover_kit.py` | |
| Letters in the middle of a film, four ways | code | `A/src/blp_letters_in.py` | |
| Letters blow up and open the next film | code | `A/src/blp_sting.py` | waits for Tomas's word; needs his clip |
| Vale's four stings: microphone, dust, phone, welcome | code + clip | `S2/location-pack/vale/vale_stings_v1.py`, `vale_sting_phone_v1.py` beside it | sponsor on the TV is a setting; takes with Tomas, the phone needs none |
| A shared set of openings and endings | | not made; on the work list since 22 Dec | loops take none |

**Adding a thing.** Tomas's yes first. Then the open pull requests of both repos and the clip's `md5sum` against every `take.mp4` there: one clip, one folder (L338.13). Clips and rigs: a folder with a README in `S2/runway/reusable/`. Hands, faces, gag takes: the canon repo. Then one row here.

## From E06, E08, E09 (added 2 Jan 2027)

| Need | Kind | Where | Note |
|---|---|---|---|
| Cut figures off a wide key painting | code | `S2/episodes/06-same-again/film/cover_e06_v1.py` `cut` | by their difference to the empty set at the same framing (`e06_shop_empty_v1.png`); a part the colour of the floor is flood-filled from inside within a box; props that are in the set too (the counter) by their rectangle |
| A piece hidden behind another figure | code | the same file, `antenna` | taken from another key of the same film where it stands on plain wall (Don's antenna from k07) |
| Don's eyes and brows follow the beat on a painting | code | `S2/episodes/06-same-again/film/don_faces_e06.py` | from `PH/don_gemini/library_v2/faces/cut`; clean a taller oval than the eye whites suggest, skin from between the eyes, before the bubbles; hold the face to the shot's last frame |
| An insert into a finished cut without retiming anything | code | `S2/episodes/06-same-again/film/animatic_v16.py` `film_frame` | old frames, the insert, old frames shifted; later sound events shifted, the music runs longer |
| The FIND sticker slapped on a door or sign | code | `S2/episodes/06-same-again/film/sticker_find.py` | E04's `find_sticker` and Don's `don_back_4` hand (mirrored for his left); insert 0.5 s, E04's slap sound |
| Flora's shop: empty plate, code-drawn door that swings | paint + code | `S2/episodes/06-same-again/film/e06_shop_empty_v1.png`, `door.py` | the door closed, opening (the buyer's push) or open at the angle of k12 |
| Mouth check against the lines of a film's script | code | `S2/episodes/08-good-judgement/film/lips_gate.py` | reads the lines from the film's `ending.py` |
| The room with two figures cut from Tomas's pictures, their eyes, the TV's place | code | `S2/episodes/08-good-judgement/film/stage.py` | E08's remote scene |
| A cardboard figure burns, the curl left on the ash | clip | `S2/episodes/09-popular/film/burn.py` | Tomas's green clip, 240 pictures, keyed; foot of the board at (960, 1010) |
| Night comes: blind, sleep, one who still grins | code | `S2/episodes/09-popular/film/night.py`, `nightmove.py` | the bridge into the night, stills and motion |

## From E10 *Pity* (added 2 Jan 2027)

The cut-outs are in the canon repo: page `C/docs/reuse-pity-v1.md`, `C/src/pity.py`.

| Need | Kind | Where | Note |
|---|---|---|---|
| Star Don without a microphone: points at himself, a coin, an open hand, arms wide, "hey?", under a rope, driving, climbing out | cut | `C/src/pity.py` `pic` | something falls into his hand: `don_rope_palm_up`, never a palm turned down |
| The red car with the dented bonnet, empty or with anybody in it | cut + code | `C/src/pity.py` `car(who, head, k, pitch, roll)` | drives left; no shadow |
| Father's hand close: keys, empty, a cup; his pity face; Sofía's application for CLUB MANAGER | cut | `C/src/pity.py` `pic` | no ring: it is his right hand |
| The lady in red straightens a collar, lays her cheek on somebody | cut | `C/src/pity.py` `lady` | cut at the hip |
| Somebody is hidden by a car that drives up, and it is the first picture again | code | `S2/episodes/10-pity/film/motion3.py` `lastw` | a loop without a cut |
| A queue and club guests dip on a song's beat | code | `S2/episodes/10-pity/film/people10.py`, `top10.py` `beat` | one number for the tempo |
| A song laid on a film's bars so that it loops | code | `S2/episodes/10-pity/film/mix_song.py` | the song itself is not in git |
