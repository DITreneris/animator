# Rules: hands, arms and phones

Copied from [DITreneris/animator](https://github.com/DITreneris/animator) `docs/` on 26 Nov 2026, where it covers UptimeZ and Hoodyz. `docs/lessons.md` and the episode folders it names are in that repo. This page wins when `docs/lessons.md` disagrees. A new job is a new row here, written before any episode draws it. An episode does not get its own hands file.

## Read this

- **One hand for the whole cast.** `hands_ps`, through `kit.HAND` inside a rig or `of_cast.ps_hand` outside one. A rig with its own hand hook (the Client's `client_ps.hand`) is a second hand system: an episode routes it to `hands_ps` from the episode (episode 16: `rv_hands.CLIENT_CANON`, the rig's styles mapped to rows, its default to `quiet`).
- **One hand per wrist.** The prop sits at the hand the pose returns. A second hand, a sleeve stroke, an oval finger, or a phone rectangle on top of that hand is a second hand.
- **The arm is two bones of fixed length** (`of_scenes.ik2`). Move the shoulder or shorten the travel. A stroke of one width is not an arm.
- **A phone is `of_cast.phone_grip`**, upright, thumb off the words. A rectangle with words on it is a slide.
- **A still comes before motion.** Full size, and again at 270 px wide. The same misread three times changes the gesture.
- **Two hands, two sides.** A screen-left and a screen-right hand are mirror images; check every still for two left hands (below, "The hand itself").

- **One way in (30 Nov): `canon_hands.setup()`** ([`src/canon_hands.py`](../src/canon_hands.py)). It does the wiring every episode used to do for itself, each a little differently: `hands_lr.setup()`, then `hands_v4.enable(phone="v4c", handle="v5b")` with every held phone v4c, `relax` drawn as `quiet` (`hands_ps.reset`'s own default is `relax`, which is not a row), and, inside `with canon_hands.people():`, `kit.HAND = hands_ps.hand`. `with canon_hands.shot(label, jobs=n):` runs the left-right check and counts the hands against the shot's job list. Its self-test (`python3 canon_hands.py`) plants the old thumb rule and a missing hand; both must fail. An episode's own adapter (animator `da_hands`, `rv_hands`, `on5_hands`) keeps only what is the episode's: its rigs' own hand hooks and its job lists.

**Editions (11 Dec):** `canon_hands.setup(edition=...)`. A film approved before a row changed keeps its edition (`"2026-12-10"` for every script before 11 Dec); a new film calls `setup()` and gets the current one (from 11 Dec `"2026-12-11b"`: `quiet` v8 and the tapered arm). See `CANON.md`.

A film that cannot import these modules still uses these shapes. It does not invent another hand.

## Jobs

Name the job, then draw that row. If the job is not here, stop and add the row before code.

| Job | Shape | Function |
|---|---|---|
| At rest | `quiet` | `hands_ps`; **v8 from 11 Dec** (Tomas; blind test 4/4 over v6, `docs/hands-attempts-v7.md`) after `canon_hands.setup()`: a relaxed hand longer than wide, the fingertips curling toward the body, the thumb hidden, the palm's edge straight back to the wrist, one outline with the wrist (`hands_v8_quiet.quiet_v8`). v6's thumb oval read "a lump, a ball, a lightbulb" |
| Fingertip, level | `point` | `hands_ps` |
| Fingertip, down or in an insert | `point_t` | `hands_ps` |
| Palm on his own chest (flattered: "me? about me?") | `palm` | `canon_hands.arm_ik(..., elbow="low")`, the palm mid-chest (body point bt+44, 14 units to the arm's side), the elbow down by the body, inner angle 40° or more (a hand on its own body). Cold test 9 Dec, Prompt Telephone loop, 3 variants at feed size: 2/2 "me? flattered"; bt+74 read as "a hand on the belly / full after a meal" 2/2, bt+34 as "at the chin, grabbing the collar" 2/2 |
| A thing far out of reach (a word high on a board) | `wrap_palm` + a long tool | `canon_hands.tool_reach`: the elbow stays below the shoulder by her side, the bend 74–145°, and a long tool held across the fist (a giant marker, a pointer; narrower than the fist, its butt past the fist) reaches it; the tip solved along the path. Never lift the elbow over the shoulder to reach (Prompt Telephone, 9 Dec: "alkūnės, ar taip kas nors laiko?") |
| Fingertip, raised to a thing above the head (a screen over him) | `point` | `hands_ps`: the arm up toward it with the elbow a little bent (20° or more: a straight arm is a pole), the finger along the forearm, aimed at the thing's middle (within 15°), the tip short of its edge by a quarter to one and a quarter of the hand's width: a finger on a sign reads as holding it. The hand is `quiet` while the arm rises and points only on arrival (silhouette test 28 Nov, episode 16's 6.5: 2/2 over a 45° arm stopping short, "pointing over there", and an L-arm, "raising a hand in class, hailing") |
| A hand raised to call a waiter ("excuse me, one please") | `point`, the index up | `canon_hands.arm_ik(..., elbow="low")`: the elbow down by her side, the forearm up, the wrist beside her face at about shoulder height and out from it (never at the ear or cheek: that reads as a phone call), the index straight up, the thumb up with it (elbow below the hand). The hand is `quiet` while the arm rises and becomes `point` on arrival. **New row, 11 Dec** (Tomas; I Will Replace You v3, shot 4; three variants at feed size, blind test 2/2 for the index up: "excuse me, one please", "waiter!"). An open `palm` read as "hey, hold on" but as a claw or a fist blob at 270 px; a finger toward the robot read as "you", accusing, a finger-gun, and the hand merged into the robot 2/2 |
| Holding a thing | `grab` | `hands_ps` (v2). Side-on it does not read as a hold (three versions: "a beak", "a claw, pliers"; its attempts are spent, 30 Nov). Where the hold must read, use `wrap_palm` |
| Holding an edge (sheet, card, lid) | `clutch` | `canon_hands.clutch(k, x, y, w, skin, arm)`: **v6 from 30 Nov** (Tomas): `of_cast.clutch` with a side, the thumb under the edge on the body's side. `of_cast.clutch` itself has no side (two of them are two left hands) |
| Pen, or thumb and index meeting (a tag's corner, a glasses frame, a pen) | `pinch` | **v9.1 from 1 Dec** (Tomas; blind test 2/2 over v8, `docs/hands-attempts-v9-pinch.md`): after `canon_hands.setup()`, `hands_ps.draw(k, "pinch", ...)` draws its grip; `canon_hands.pinch(k, x, y, w, skin, d, arm, pose=)` draws the job's three poses: `reach` (the beak open forward, no V), `grip` (the pads on the thing: the thumb behind its edge, the index over it), `hold` (the same contact, the wrist turned). One outline for wrist, palm, thumb and the curled three; the thumb shorter and lower than the index. The thing held starts at the contact point and runs away from the hand, never across it; from `grip` on the thing moves with the pads |
| Empty closed hand | `fist` | `hands_ps`; **v6 from 30 Nov** (Tomas; blind test 2/2 over v2) after `canon_hands.setup()`: wider than the wrist, four knuckles, the thumb across the fingers |
| Open hand | `palm` | `hands_ps`; **v6 from 30 Nov** (Tomas; 2/2 over v2) after `canon_hands.setup()`: four fingers of four lengths, the thumb out. Also the hand that reaches for a thing and the hand that has let go |
| A hold that must read (a stick, a torch, a handle grabbed) | `wrap_palm` | `canon_hands.wrap_palm(c, x, y, w, ang, skin, arm, part)`: **new row, 30 Nov** (silhouette 2/2 on 29 Nov, in the hand style 2/2 over `handle_grip` v5b): the palm side toward us, `part="back"` (wrist and palm) before the object, `part="front"` (four fingers round its far edge, the thumb crossing above) after it |
| Thumbs-up | `thumb` | `hands_ps` |
| Phone | `phone_grip` | `of_cast.phone_grip`. **Enlarged for a close insert, v5 from 8 Dec** (Tomas): `canon_hands.phone_insert(k, x, y, s, screen, skin, thumb, cuff, stub)`: the palm as v4c, four fingertips of four sizes on the bezel (never on the screen), heel and thumb in one piece, a cuffed stub. v4c enlarged read as "separate ovals, a boomerang thumb" |
| Handle (lamp, tool) | `handle_grip` | `of_cast.handle_grip`; **v5b from 29 Nov** (Tomas): `hands_v4.enable(handle="v5b")` in a film, or `hands_v4.handle_grip_v5b(..., part="back"/"front")` round the object it holds. **At film size, v6 from 13 Dec** (Tomas: "A"; blind test 2/2 over v5b at film size, `docs/hands-handle-grip-test-v6.md`): from edition `2026-12-13` (`canon_hands.setup()`), a grip narrower than 20 device px is drawn by `hands_v13_handle.handle_grip_v6` (one outline, the four fingers one shape, the outline thinner with the hand; same anchors and parts), v5b above it. v5b at film size read "a striped clamp, a dark barcode" 2/2 (Pam's mug, *The Double Agent* 8.1h). The wrap does not read side-on (three attempts, `docs/hands-handle-grip-test-v5b.md`); where the grip itself is the joke, use the three-quarter row (pending) |
| A board, tablet, card or printout in two hands | `board_two` | `hands_v4.board_two`, after `canon_hands.setup()` with a left and a right `clutch` (`hands_v6.board_two`): the board first, then one `clutch` at each upper corner (silhouette test 26 Nov: 2/2 over grab-at-the-sides and palms-under) |
| A tap on a screen in an insert | `tap_insert` | `hands_v4.tap_insert`: `point_t`, the forearm and a cuffed wrist stub from the bottom edge (test 26 Nov: 2/2; no stub reads as a floating hand, from the side reads as pointing, not tapping). **Enlarged for a close insert, v10 from 8 Dec** (Tomas: "tvirtinu"; blind tests 2/2, the attempts in `src/hands_v10_insert.py`'s header): `canon_hands.tap_insert(k, x, y, edge, w, skin, cuff, arm)`, the back of a pointing hand, a tapered wrist and a cuffed stub out of the frame edge. `point_t` enlarged ten times read as "a ball with a rod, a lollipop" |
| Two fingertips pressing a sticker onto someone's coat, close-up, the hand from the frame's edge | `press_two` | `hands_v11_press.press_from_left(k, tip, skin, cuff, w, arm, ang)`, after `canon_hands.setup()`: `tap_insert` v10's back of the hand, tapered wrist, forearm and cuff, with the middle finger out beside the index (about 17 % shorter, 10° toward it, a slight bend, the web filled), both pads ON the sticker, drawn after it. **New row, 13 Dec** (Tomas: "2"; test `docs/hands-press-two-test-v1.md`: the old two capsules read "sticks, chopsticks, a pole" 2/2; a fingertip that only touched the sticker's edge read as pointing 2/2; pads on it read as a press). First use: animator *Office Noir* v10, shot 7B |
| A sheet held up by its side edge in one hand, the sheet seen from the front (minutes, a page shown to someone) | `sheet_hold` | `canon_hands.sheet_hold(k, x, y, w, skin, d, arm, part)` (`hands_v14_sheet`), after `canon_hands.setup()`: `part="back"` (wrist, palm, the thumb), then the sheet with its edge at `canon_hands.sheet_edge(...)` running on along the forearm, then `part="front"` (the four fingers over its front, creases from w 10). **New row, 14 Dec** (Tomas: "Keturi pirštai ant lapo"; test `docs/hands-sheet-hold-test-v1.md`: `pinch` beside a sheet's face read "a fist butted against the edge" 4/4 in the film; the blind test split, so the pick is Tomas's). The sheet's edge sits between the fingers and the palm; the fingers stay off its words. `pinch` v9.1 stays for a thin thing seen edge-on (a tag, a strip, a temple). First use: animator *The Double Agent* 15b, shot 6.8 |
| A toy handcuff on a wrist, chained to another wrist | `cuffed_wrist` round the rig's own `fist` (pulling) or `quiet` (at rest) | **New row, 11 Dec** (Tomas; silhouettes 2/2, blind test 6/6 over Mandatory Fun's cuffs, `docs/hands-cuffed-wrist-test-v1.md`): `canon_hands.cuffed_wrist(k, hx, hy, w, d, part, toward, pull)` at the point and direction the rig's hand was drawn with: `part="back"` before the rig (the ring's far half), `"front"` after it (the near half, keyhole, hinge, loop). A ring, not a plate, right at the wrist's mouth (a cuff off the wrist loses the hand, 2/2); it turns with the forearm. The chain is `hands_cuff.chain` (fixed links and length, drawn behind the hands): it sags while the wrists are closer than its length and is straight only at its length; never place the rigs further apart than the chain. The loops turn to the pull |
| A frame (a picture, a sign) onto a nail above the head | `palm` ×2 under its bottom edge, from a step | the rig's arms straight up by IK to the bottom edge (the plate, if one hangs under it), each hand drawn again over the frame after it (the canon's "one hand, two passes"); she stands on a low step (animator `pm_ps.stool`, Pick a Side's), her face below the frame. Added by Tomas, 7 Dec (The Onboarding v21, 1.5). Silhouette test 2/2 ([`hang_frame_silhouettes_v1.png`](../the-blueprint/rough_work/pic_hands/hang_frame_silhouettes_v1.png)) over tiptoe on the floor ("balanced on her head") and hands on the sides ("carrying it, hugging it"). **In motion:** a short character cannot carry a frame from a person to a nail above her reach; a carry read as "the frame moves by itself" three times (v16, v19, v21b, 2/2 each). Show the result after a cut: the frame already on the nail, her on the step under it, her hands coming down outward (cold test 2/2: "Pam hung it", nothing moves by itself). Measure the reach first: two bones of `LN`, from the shoulders |
| A gloved hand taking a glass by the stem (two glasses swapped) | `grab` in a glove | `hands_ps.draw(..., "grab")` with glove mode on (`hands_ps.GLOVE`, Mom's black: shade and shine from the glove, not skin), the glass drawn first and the fingers over its stem; the wrist backs off along the forearm by about 1.1 hand widths so the glove's cuff shows; the two hands cross over a lit patch so the black reads. Added by Tomas, 30 Nov (Office Noir 5, 5.4b: "mamos pirštinė, keičiam kanoną"); cold test 30 Nov: the swap 85 %, at 270 px 70 % |
| A gloved palm over keys lying on a table (a mirror of the bare palm that gave them up) | `palm` in a glove | the rig's own arm to the table by IK, `palm` with glove mode on; the keys flat on the table first, in a pool of light, then the forearm and palm again on top through a mask (the table's front layer hides the rig's hand). A raised black glove against a dark wall read "whose hand?" three times; on the lit table 2/2 followed the arm to her shoulder (Office Noir 5, 5.9b, 30 Nov) |
| A hand hanging at his side, seen from behind | `quiet` | the rig's own arm and glove; from behind the thumb is in front of the palm, so the hand is the thumbless `quiet`, not `relax` (Don the cop's BACK_MASTER, Office Noir 5, 1 Dec) |
| A gloved hand over her own mouth (caught, hiding) | `palm` | `hands_ps.draw(..., "palm")`, the wrist below her chin to one side, the fingers up and across the mouth, eyes clear; the arm drawn in front of her hair and dress by two bones (bend at most 140°), the forearm tapered with a visible elbow. Silhouette and style test, 2/2 over `quiet` (back of the hand: "a mitten, can't read it") and `fist` ("a tiny fist on a stick arm"). Office Noir 2 v44, 7 Dec (Tomas) |
| A stick held to the chest in one hand (a roll, a party blower) | `wrap_palm` | `canon_hands.wrap_palm` on one hand, the stick across the forearm (wrist square to it), diagonal over the chest; the other arm down, `quiet`. Two hands on one stick at the chest do not reach on the short rigs (the wrists do not meet the forearms) and read "crowded, whose hand is whose" (1/2). Style test 2/2, Office Noir 2 v44, 7 Dec (Tomas) |
| A soft thing carried hanging from the hand, seen from behind (a wrap, a stole) | `fist` | `hands_ps.draw(..., "fist")` with the forearm hanging; the thing drawn first, its top inside the fist and hanging out of its bottom. Draped over the wrist with no grip read "nothing holds it, it floats" 2/2; a `pinch` at one corner read, but thin. Silhouette and style test 2/2, Office Noir 2 v44, 7 Dec (Tomas) |
| A small flat thing taken from a holder (a coin from a claw), in an insert | `pinch` | `hands_ps.draw(..., "pinch")` on the thing's edge, the forearm from the frame's edge. `grab` read "pressing, or about to grab" (1/2); `wrap_palm` round the edge read "sausages, too small for the arm". Style test 2/2, Office Noir 2 v44, 7 Dec (Tomas) |
| A bottle (or glass) whose long axis runs along the forearm (pouring, holding up a glass from below) | `fist` | `hands_ps.draw(..., "fist")` round its body, the object drawn first. `wrap_palm` needs the wrist square to the object; at 24° off the forearm (the bartender's pour) that cannot be drawn without restaging the arm. Office Noir 2 v44, 7 Dec (Tomas); cold test at the film's step E |
| Polishing a glass held in front of the chest | `clutch` + `fist` | the glass upright, held at its side edge by `canon_hands.clutch` turned to the forearm (fingers over its front, thumb showing); the other hand a `fist` with the cloth on the rim, going round it. The glass whole in frame, both hands within reach (98 and 92 of 108 on the bartender). Office Noir 2 v44, 7 Dec (Tomas); cold test at the film's step E |

**The sheet in films (26 Nov):** `hands_v4.py` (animator `uptimez/src`) draws the sheet's `grab`, `pinch` and `fist` (v2) after a film calls `hands_v4.enable()`. The phone in films is v4c (`hands_v4.enable(phone="v4c")`, checked in One Star v27 at 1:04; it passes `bp_phone_words.py`). v4b covered the screen's edge words and stays off (Tomas, 26 Nov). A film that calls `enable()` without `phone` keeps the old `of_cast.phone_grip` (v3), and a film that does not call it draws as before. Since 30 Nov `hands_v4.py` is in this repo's `src/` too (the same file as animator's), and a new drawing script does not wire these calls itself: it calls `canon_hands.setup()` (below). The two new rows came from the series hands and phones audit v1 (animator `uptimez/series/hands-phones-audit-v1.md`), where each film had improvised its own.

**The rows as films draw them (30 Nov):** [`bp_hand_rows_films_v2.png`](../the-blueprint/rough_work/pic_hands/bp_hand_rows_films_v2.png) (`python3 bp_hand_rows_films.py`, from `src/`): every row of the table above, drawn by the function the table names after `canon_hands.setup()`, a screen-left and a screen-right hand, male and female. It has the rows the class sheet lacks (`board_two`, `tap_insert`, the raised `point`). v1 showed that `of_cast.clutch` has no side (so `board_two` was two left hands); v2 (30 Nov) has the accepted v6 rows: `palm`, `fist`, the mirrored `clutch`, `wrap_palm` and the tapered wrist. Still true: the left-right gate does not see `clutch`, `handle_grip`, `phone_grip` or `wrap_palm` (they do not go through `hands_ps.draw`); their side is the `arm` the caller passes.

The picture of this table is the class sheet, `the-blueprint/rough_work/pic_hands/bp_hand_classes_v4.png`: male width 17, female 15, the same shapes, no nail. It is the target. Its `grab`, `pinch`, `fist` and `phone_grip` are drawn by the sheet scripts, so a film that calls the function in this table gets the older drawing unless it calls `hands_v4.enable()`. How a row changes: [`CANON.md`](../CANON.md).

`hands_ps` also contains `point_s`, `two`, `two_s`, `salute`, `tuck`, `beckon`, `relax`, `relax_s`. Those stay for shots that already shipped them. A new shot uses the table.

- **A hand at film size is a silhouette (1 Dec, Secret Santa v6.3).** Pam's hand in a medium shot is about 18 px wide at 540, 9 px in the feed: joints, pads and nails are noise there. What reads is the outline: for `pinch`, two unequal fingers converging on one point, the curled three a mass behind the index, not between. Fine mechanics belong to inserts and close-ups.
- **Look in the canon before drawing a hand (1 Dec).** A pinch drawn from scratch (v7) repeated a ring the silhouette test of 29 Nov had already failed; the canon held `pinch` v2, `hands_ps` `pinch` v6 (Pick a Side) and two rules on pinches that read. List what exists, then change it.

## 0. Before drawing

A review or a cold test that names a hand is not a request to patch that hand. In this order, before code:

0. **List every hand of the script first** (episode 15, 27 Nov). Before any hand is drawn, the episode writes one table: shot, who, which hand, the job, the row from the table above. A job with no row is marked as new and goes through step 2. Each shot then declares its rows to the episode's hand gate, which fails a hand that is not on its shot's list and counts misreads (3 changes the gesture, step 7). Example: animator `uptimez/the-double-agent/the-double-agent-hand-jobs-v1.md` with `src/da_hand_gate.py` (branch `uptimez-double-agent`). The table names rows; it is not a copy of this page.

1. **Name the job.** Reply with the row from the table. Do not grep `docs/lessons.md` for a shape, and do not copy this page into an episode file.
2. **A job that is not in the table is a new gesture.** Three solid black silhouettes, side by side, 270 px wide, two cold viewers. Keep the one both read as meant. Then add the row.
3. **Measure the gap.** Finger to screen, finger to hair, hand to the other hand: pixels on the frame, then the same gap on the 270 px tile. A 15 px gap at 540 is about 7 px in the feed.
4. **One still, as a PNG, before any render.** The hand sheet is this film's jobs at one scale.
5. **The check reads the picture.** It fails a second hand on the wrist, a phone with no `phone_grip`, and a sleeve drawn as one stroke. A check that measures boxes the drawing function just built does not count. ~~`bp_draw_audit.py --hands`~~ does not exist any more (its box check was retired; animator `uptimez/CLAUDE.md`, "Drawing audit"). For 9:16, animator `uptimez/src/rv_layouts.picture_pass` is that check (episode 16, 29 Nov):
    - it draws the frame with every canon hand function painted in a flag colour;
    - it samples each person's skin from his face;
    - it fails every skin-coloured shape of a hand's size, inside that person's reach, that touches no flagged hand.
    **In the canon since 11 Dec:** [`src/canon_picture.py`](../src/canon_picture.py), the same method for any frame: `canon_picture.check(draw, (W, H), heads, hand_px, allow)`, heads as `(x, y, r)` device px (r = 50 x scale). Its self-test plants kit's ball hand and a skin ball drawn by hand (Mandatory Fun's cuff shots); both must fail. A new film runs it on every still it sends.
    Its plant (`picture_selftest`) puts the Client's old rig hands back and must fail. Its first board run found the Client's own cartoon hands (`client_ps.hand`, episode 13) in 8 shots; the name-counting gate had passed all of them, because a rig's own hand hook logs nothing. `uz_check` limbs is an arm count. On 16:9 the hand command is `--grips`, and its plant must exit 1. A cold viewer who names the action has not passed the hand. Plant the faults first; a check that always passes is worse than none.
6. **A 10 fps strip of the encoded file** for every shot whose hand or arm code changed, looked at before the cold test.
6b. **The gate checks the function, not the job's name** (episode 16, 28 Nov). Every row in the table names a function, and a hand drawn by any other code is a fault even when it is logged under the right job. Episode 16's gate passed 13 shots drawn with episode 15's `hand_lib_v4` because that library logs its poses under the canon's job names, and viewers saw "pasted" and "a sticker". The fix is animator `uptimez/src/rv_hands.py`, rule FUNC: a library hand fails unless its job is a pending row. Plant one first; `python3 rv_hands.py` must show it failing. A silhouette test drawn with a non-canon hand does not count.
6c. **The gate reads the gesture, on every drawing** (episode 16, 28 Nov). A job logged under the right name can still break its row: a `point` 48° up beside the face, a press straight up, and fists hanging beside the hips all passed by name. Animator `uptimez/src/rv_hands.gesture_faults` reads the drawn hand:
    - a `point` within 20° of level;
    - a raised point's aim and gap (the row above);
    - a fist on the hip (0.6-1.15 of the torso's half width).
    A motion test runs it on every drawing, in-betweens included (`rv_motion.py gate`); the episode-16 motion harness had skipped the gate entirely. Plant the old drawing first; it must fail.
7. **The same misread three times changes the gesture.** After one hour, or two full checks, with the faults not falling, stop and report.

## 1. Hands and arms

### Anatomy first

- **Elbow below the hand (the arm raised) → the thumb is up, toward the head.** A thumb down with the elbow bent down does not exist in anatomy. This is not a question for cold viewers and not a reading test: it is never drawn (Tomas 10 Dec, *Saved to Cloud* bar 4, said twice).
- **A gate fault is never silenced to keep a wrong thumb.** Keeping a hand's first-frame thumb side (`hands_lr.shot()`) is for a hand whose forearm stays on one side of level; it must not hold a hanging hand's thumb on a hand that rises past level.
- **An arm that rises past level and falls again changes its thumb with its shape** (*The Double Agent* 15b, 0.1c, 14 Dec). `quiet` while the arm travels, `point` only while the forearm is above level, `quiet` as it falls. The thumb's side has to change at level; it changes in the drawing where the hand changes job (a new shape, `hands_lr.frame(cut=True)`'s "new pose"), never inside one shape. An open `palm` held through the rise and the fall jumped its thumb across the hand twice. A pose kept under level is not the way out: the thumb ends under the pointing hand and the arm straightens into a pole.

### Gestures

- **A hand at the ear or the cheek reads as a phone call,** with or without a phone. A counting or warning finger goes in front of the chest, or toward the thing counted.
- **A pointing finger that stops near a sign reads as holding it.** When the arm drops, the sign floats. Point from a measured gap, or do not point at a wall sign.
- **Two hands near each other read as a handshake,** whatever the props. Keep a clear gap, or use another gesture.
- **`point` aimed down, or large in an insert, grows a second finger** from the thumb across the knuckles. Use `point_t` there (index out, no thumb). Pointing level reads. Pointing down reads as pointing at the floor.
- **No crossed forearms.** Folded arms draw two forearms across the chest, the fault episode 15 found in its script (5.4). Standing: fists on the hips, elbows out (`fist` ×2). Seated: a hand on the armrest (`clutch`) or hanging (`quiet`).

### The hand itself

- **One shape per state.** Rest is `quiet`. A fingertip is `point` or `point_t`. A hold is `grab`, `clutch`, `pinch`, or `handle_grip`. One closed fist for every job reads as toes.
- **A face beats a gesture.** No hand or prop over an eye in a reaction shot.
- **Left and right are mirrored: on a hanging arm the thumb is toward the body.** `hands_ps` and the `hands_v4` rows put the thumb on side `arm × sign(cos a)` of the forearm (`a`, its angle on screen). A mirror image needs the opposite side, and that rule never gives it: two forearms hanging down get both thumbs on one screen side, two left hands (Pam, The Double Agent, 26 Nov); two forearms out level get one thumb up and one down.
  - **The rule (27 Nov):** the thumb on side `arm × sign(sin a)` at every angle. Hanging, it is toward the body. Raised, toward the head. Out level, both thumbs on the same side, up or down. The side changes only when a forearm crosses level.
  - **Inside a shot a hand keeps its side.** The side of its first drawing in the shot holds until the cut, so a move through level, or through 45°, never jumps the thumb across the hand.
  - **The code is the canon's [`src/hands_lr.py`](../src/hands_lr.py).** A new drawing script calls `hands_lr.setup()` once, before `hands_v4.enable()`, then `with hands_lr.shot():` and `hands_lr.frame()` before each frame (`frame(cut=True)` for a new pose). `hands_ps.py` and `of_cast.py` are not edited, and films that shipped keep their drawing (the freeze rule). Every Blueprint frame has it (`bp_frame` calls `setup()`); the locked stills did not change, since none of their hands go through `hands_ps`.
  - **The gate:** `python3 bp_hands_lr.py` (from `src/`) draws [`thumbs_left_right_v2.png`](../the-blueprint/rough_work/pic_hands/thumbs_left_right_v2.png) and runs `hands_lr.check()`: a mirror pose that is not mirrored, a hanging thumb turned away from the body, a thumb that changed sides between two frames. It exits 1 if a canon row has a fault, or if the old rows stop being caught. A new drawing script can call `hands_lr.check()` on its own frames.
  - **Animator's `da_arms.setup()`** (episode 15, branch `uptimez-double-agent`) used the new side only for forearms nearer vertical. Its level and raised pairs stay unmirrored, and at 45° one arm switches rules inside a move. Episode 15's locked frames keep it. Anything drawn after it uses `hands_lr`.
  - `arm` must be the screen side (−1 screen-left). `hands_ps.hand` (the `kit.HAND` hook) counts arms screen-left first. `of_cast.quiet_hand` passes `kit`'s elbow-bend sign instead, so check its frames with the gate.
  - Pictures: [`thumbs_left_right_v1.png`](../the-blueprint/rough_work/pic_hands/thumbs_left_right_v1.png) (Pam and Don, 26 Nov), [`thumbs_left_right_v2.png`](../the-blueprint/rough_work/pic_hands/thumbs_left_right_v2.png) (the gate's rows).

### The arm

- **The elbow stays low.** Of the two solutions take the lower elbow (`canon_hands.arm_ik(..., elbow="low")`, lesson 262's ELBOW_RULE); `elbow="out"` only for akimbo, a phone at the ear and the like. An elbow at or over the shoulder with the hand hanging below it is a chicken wing (Pam's marker arm, Don's L-slam, 9 Dec).
- **The bend's corridor.** On a reach, the elbow's inner angle is 74–145° (lessons 262, 268). A hand on its own body (chest, mouth, ear: within 0.9 of a bone from the shoulder) may fold to 40°. A straight arm that hangs is fine.
- **Out of reach: a tool, not a lifted elbow.** Move the target, shorten the travel, or give the hand a long tool (row above). A giant prop is fine; a giant prop on a chicken-wing arm is the fault.
- **The gate checks arms, not only hands.** `hands_lr.setup()` hooks `kit.arm`; `hands_lr.check_arms()` returns ELBOW and FOLD faults per frame, next to `hands_lr.check()`. Run both over every frame of a shot. A gate at 0 on hands alone passed a day of bad elbows (9 Dec).
- **Two bones, fixed length.** Out of reach, the arm goes straight and reads as a pole from the neck. Shorten the travel.
- **A load over a big head leaves the arms straight.** Two-bone arms of a big-headed rig cannot bend under a stone above the head, and a smaller stone does not change it (Every Failure, measured 180° at both sizes). Lower the load and it covers the face; carry it on a shoulder and it reads as a box. Keep the overhead load for the strain beat only, with the body rocking, and hold every other carried thing at the chest (252).
- **A target near the shoulder folds the arm** into a V, or lays it across the head, and the drawing jumps. Catch the arm already up, and drop it straight down out of the frame.
- **The wrist is narrower than the forearm. The upper arm is wider. The elbow is a real joint.** Equal widths read as a rubber tube.
- **A sleeve is no wider than the arm in it.**
- **Patched from the episode, opt-in** (episode 16, 29 Nov; animator `uptimez/src/rv_hands.py`). `acts_ob.arm`, Don's arm, is one width (17); episode 15's `da_arms.tapered` patches `kit.arm` and never reaches him. Three flags:
  - `TAPER`: one cut-out, w + 3 at the shoulder to w - 4 at the wrist.
  - `SHOULDER`: an arm raised past 45° pivots at the torso's top corner. Without it, a raised arm read as "a tube out of his chest" 2/2; with it, "from the shoulder" 2/2.
  - `ELBOW`: a crease at the inside corner of a bend over 15°. After it, a 35° elbow on a straight reach still read as a tube for 1 of 2 viewers.
- **An elbow under about 20° that does not hang is a pole. A fold over about 140° is a lump.** Square shoulder patches, a wrist past the prop, and crossed forearms are drawing faults of the same kind: one round cap, the target on the prop, elbows out and the hands meeting at the prop.

- **The elbow stays on its own side of the shoulder when the hand is out (TUCK, 9 Dec).** Don's slam landed 51 px from his shoulder with 172 px of arm: the arm folded to 79° (inside the corridor) and the elbow went 34 px into his torso, the forearm coming back across his body; in the strike it crossed 82 px in one frame ("alkūnė išlekia, ranka užlenda ant kūno", on the first motion test). A hand out to the arm's side has its elbow on that side too: move the target away from the body (the sheet 60 px further: 117°), never fold the arm to reach a thing that is too near. A hand on its own body (the chest palm) is the other case: hand inward, elbow out. `canon_hands.arm_check(..., inward=)` and `hands_lr.check_arms()` check it wherever a figure drew two arms (the gate was blind to it: the angle was legal).
### Close-ups

What fails, in the order viewers say it: one stroke from the edge is a pole; an elbow and a sleeve with no person is a tube; a hand alone in the middle is a hand walking in space.

- **At the frame's edge:** a hand and a short wrist stub (`of_scenes.insert_cuff`). The stub runs out of the nearest edge.
- **In the middle:** the owner is in the shot. Body (the back is enough: his hair, ears, shoulders) and both arms from the shoulders.
- **Both elbows inside the frame.** An elbow outside it splits into a forearm from the edge and a sleeve lying apart. Pull the camera back before cutting the elbow.
- **After pulling back, cut down the biggest flat light area.**
- **What he wears sits on the wrist,** along the forearm. A watch drawn in the old place floats once the arm is gone.

### Poses before motion

- **The target has to match the arm.** Much closer than the bones are long, the arm folds into a lump. Move the target until shoulder, elbow, forearm and hand are one line.
- **One static pose approved before any motion.**
- **One target path per hand per shot.** Blend between places. A switch of target inside one drawing pops.
- **In-betweens are drawings.** If a move pops, list the key poses that do not exist yet and draw them. A change of view of 90 degrees is a cut.
- **Chain the parts:** hips, trunk, head, then shoulder, elbow, wrist. Each a drawing or two after the one before.

### Holding and moving things

- **A held thing is attached at the arm's end.** `canon_hands.grip(hx, hy, w, d, flip)`: the wrist of `wrap_palm` sits on the end of the rig's arm (`hands_v6.wrap_wrist_anchor`, inverted), the thing crosses the forearm, and its direction comes from the arm, not from the scene. Put a `wrap_palm` at the rig's hand point and turn it toward the target, and the wrist sticks out sideways off the forearm ("visi daiktų laikymai blogi", 9 Dec). To aim the thing, move the arm.
- **Draw the object, then the fingers over it.** A handle comes out past the fist.
- **A prop in a rig's hand is drawn in that hand's coordinates.** Record the matrix at the hand call, draw the prop under it, call the same hand again on top. One hand, two passes. Drawn in scene coordinates, the prop sits off the hand and at the wrong size.
- **Hold the object where its shape shows.**
- **A sheet hanging below one hand's top-edge `clutch` reads as glued** (episode 16, 28 Nov: four cold rounds, 2 of 2 each time). It read that way with the library hand and with `of_cast.clutch` alike, and with `board_two` on a report wide enough to hide both forearms ("stickers, no wrists"). The same `clutch` on a chair's top bar, its forearm coming in from above, read 2 of 2, and so did a `pinch` on a tag's corner. What reads is the forearm visibly going into the hand. A sheet that hides the wrist turns the hand into a stamp. Until a new gesture passes a silhouette test drawn with the canon's hands: hold a sheet so the wrist shows (a narrow card, the forearm from above, or the sheet resting on a knee or armrest), and keep `board_two` narrower than the forearms are apart.
- **A mug is held by its handle** (`handle_grip`). A `grab` round a mug's wide body read as a hammer or a dumbbell, 0 of 2 cold viewers: the body as wide as the fist makes one black block. A `grab` round a body reads only when the object is narrower than the fist and the knuckles pass its edge (a thermos, 2 of 2). Episode 15 hand library, 27 Nov.
- **A drink seen front on hides in the face.** A sip from a saucer read 0 of 2 (a wave, "hmm", a phone call). A cup in `pinch` at the cheek, held out past the head's outline, the little finger out, read as a sip 2 of 2. The saucer on a flat palm under it is not yet a row (proposed: animator `the-double-agent-hand-jobs-v1.md`). Episode 15, 27 Nov.
- **A hand that changes job moves in order:** reach (about 0.3 s), grip, then lift, the object locked to the hand. Rest the hand near the next action, so the reach is short.
- **A tool leaves by the wrist.** The arm stays.
- **Taking and letting go (30 Nov, two silhouette strips, 2/2):** reach with `palm`, apart from the thing; then the thing is inside the hand, fingers on its far side (`wrap_palm`), before it moves; letting go is the same in reverse. A `fist` beside a thing read as "glued on, a hammer" 2/2, and a C touching it as "touching or pushing" 2/2: the contact frame needs the object in the hand.
- **The wrist (30 Nov):** `hands_ps`'s wrist is a round-ended capsule as wide as the forearm and shows as a bead between sleeve and hand. After `canon_hands.setup()` it is one tapered, flat-ended piece (`hands_v6.wrist`), the narrowest place of the arm.
- **One outline at the joint (10 Dec, attempt v7, waiting for the process below):** with the rig's even-width arm the sleeve ran on under the narrower canon wrist to the palm, so two lines and white strips showed beside it; the palm's and fist's closed edge cut across the wrist; the resting hand's thumb was a second oval behind the palm. Viewers and a review read "two wrists" on Pam, Don and RUSH (animator *Saved to Cloud*, review FAIL). The fix is two parts: the arm tapered to the wrist (`TAPER`, above: the sleeve no wider than the wrist), and [`src/hands_v7.py`](../src/hands_v7.py) (opt-in `hands_v7.enable()` after `canon_hands.setup()`): `palm` and `fist` with the block's edge hidden across the wrist's mouth, `quiet` as a `hands_v4.DRAW` row (so `hands_lr`'s side reaches it) with the mitten under the wrist and the thumb a short ridge. `hands_ps` is not edited. Pictures: [`attempt_v7_joint_left.png`](../the-blueprint/rough_work/pic_hands/attempt_v7_joint_left.png), [`attempt_v7_joint_right.png`](../the-blueprint/rough_work/pic_hands/attempt_v7_joint_right.png) (5x, three rigs, before and after). In use in animator *Saved to Cloud* (Tomas 10 Dec: "tinka"). Still to do before `ACCEPTED`: the comparison sheet and a blind test.
- **A gesture misread three times takes a prop (Secret Santa v6.2, 30 Nov).** Don's palm on his bald dome read "a knob" (`quiet`), "a fist" (`wrap_palm`), "a fist" (`palm` across the crown, outside audit). A polishing rag over the hand (`ss6_props.cloth`, white with red checks) says the action, hides the hand, and moves: the press goes round the glint, the corner lags. Keep the glint on bare skin beside it.
- **A hand on a head rises in view, or is there from the first frame.** An arm swung up behind the head is hidden for all its in-betweens and the hand pops onto the crown. Start the shot with the hand already up.
- **An insert's object leaves room for the hand inside the frame.** A pinch on the glasses' temple at the frame's edge was a hand mostly outside it; on the lens rim it covered the reflection. The glasses drawn at 80 % to the left, the temple run on to the hand from the right edge: index over, thumb under, both lenses clear.
- **A tag held from below: the pinch drawn before the tag** (fingers behind it). The pinch over the bottom edge read "fingers wrapped round the edge" (outside audit); a thumb redrawn through a clip window cut its outline.
- **Contact all the way.** A lid keeps the hand on it through the slam and after. A hand beside it reads as a wave.
- **Each person handles his own prop.** A reach toward someone else's clasped hands reads as holding hands.
- **A handover is close, both hands in frame:** out, taken, carried, at least 1.0 s. The camera comes close. Slowing the wide shot does not make the pass readable.
- **A held prop drops over 0.4 s or more.** The body turns back after the drop. A drop and a turn in the same tenth of a second jump.
- **One prop, one shape, one place.** The same rag, tool or card, drawn the same way, in the hand only. No second copy in a pocket or an insert.
- **One prop, one hold, in every shot of the film** (*The Double Agent* 15b, 14 Dec, Tomas: "can the same person have different pinches?"). Seven shots held one sheet five ways. Before a hand that holds a prop is changed, every shot with that prop is listed from the film's hand-jobs table; all of them change, through one function, or none. They are shown as one sheet, old row over new.
- **The prop follows the hand.** It starts at the row's contact (for `sheet_hold`, `canon_hands.sheet_edge`) and runs on along the forearm; the shot says where it wants the prop and the wrist is solved for. A prop placed by a fixed offset beside the hand ends up under a raised forearm: the arm lies across the sheet. Measure it: the angle between the forearm and the line from the pads to the prop's middle (0° is right; from 45° it fails; 90° reads as crossing) and the share of the wrist and palm on the prop (20 % at most). A film gates those two numbers and shows the gate failing on a plant.
- **A shared rig is patched from the episode**, the way `client_of` patches its source. The shared file stays, because another film's build reads it as text.

### A phone in a hand

- **`of_cast.phone_grip` for every phone.** Palm behind, thumb over the edge toward the body (`body_x`), fingertips round the other edge. At the ear, the back of the phone is against the head.
- **Upright, when the screen must be read.**
- **The holder is in the shot, or the arm implies him.** A phone held from above belongs to someone standing over it. An arm along the floor from the edge has no owner.
- **The thumb stays off the words.** A press starts below the word and travels to the button.

### The screen

- **One UI kit per film.** Status bar, app bar, cards with a soft shadow, pill buttons, avatars. Every screen is 100 units wide, through `ui.hand` (inside a grip) or `ui.full` (a full-frame insert). A film without `of_ui.py` still follows the rest of this list.
- **One word carries the story, and it is the biggest thing on the screen.** A real-app detail that shrinks that word comes off.
- **Light screens.** The call is light green, the name in white, clear of the fingers.
- **Nothing smaller than about 9 units** on a 100-unit screen. Helper text is dropped, not shrunk.
- **Shadows and gradients stay weak.**
- **The word on the screen is the word someone says.**
- **No real brands, apps or logos.**
- **Colour tells the state** (green ringing, grey declined), because the small text may not be read.

### A lamp

A lamp has its parts: grey ribbed handle, orange shield, cage, bulb lit or dead, hook, and a cable from the handle to the floor. The beam follows the lamp's angle. A dead lamp darkens the frame a shade (`of_set.lamp`, `lamp_cable`).

## 2. Speech bubbles

- **A line's box stands still for the whole line.** Placed once, pasted after the frame. Only the tail follows the mouth drawn in that frame.
- **No cut inside a line when the box cannot keep its place.** One picture, and a slow push-in that holds the speaker's head. Where two pictures share a free area, both get the same box.
- **An off-screen speaker is shown.** The card's tail points at that speaker's own small head, peeking in at the frame's edge on its side. A card alone beside the listener reads as the listener's line.
- **A long line goes over the head, two rows,** when the tail would cross the chin.

Bubble measure, tail length and the safe rect live in `speech.py` and `speech_gate.py`. This section is only the placement.

## Where this was learned

Lessons 147, 149, 163, 178, 179, 200, 201, 206–208, 221–226, 231, 263, 264, 417, from *The Offer*, One Star, Daddy's Home and Pick a Side; the hand-jobs table, crossed forearms, the mug by its handle and the front-on sip from *The Double Agent* (episode 15, 27 Nov). The numbers are the history. The rows above are the rule. When a new film teaches a hand or a screen something this page does not say, add the row here.

## Superseded

- **200.** "An insert's arm is a hand, an elbow and the frame edge." The owner is in the shot, and both elbows are inside the frame.
- **201.** "A short forearm as wide as the hand, cropped tighter." True only at the frame's edge, and there it is a wrist stub.
- **221.** "An insert arm with a shoulder and a torso disc." The disc read as a dome. The owner's body is in the shot.
- **222.** "Hand and wrist stub only." True at the frame's edge only.

## One arm drawer, one check (Office Noir 2 v44, 8 Dec)

- An arm is drawn in one order: the upper arm, then the forearm over it, then the hand at the forearm's end. A forearm drawn first is hidden by the upper arm whenever the hand comes in front of the body, and the hand is left on the side of the upper arm with no wrist (Pam, Don, the bartender, 8 Dec).
- The hand sits on the forearm's end and its wrist continues the forearm. A grip whose wrist must be square to the object (`wrap_palm`) needs a pose whose forearm is square to it; otherwise the grip or the pose changes, not the wrist.
- A film keeps one arm drawer and one measurement on it (hand to forearm end, wrist off the forearm, elbow under 140°), run on every drawing. When a fault is found in one arm, search the code for every other arm drawn the same way before calling it fixed.
- The shoulder joint sits at the costume's shoulder, not inside the chest (Don's rig had it at 40 inside a coat 50 wide: the arm came out of his chest). With the hand below the shoulder, the elbow hangs: at least 45° below the shoulder's level and no further out than half the upper arm. Where the hands cannot reach their object that way, the object comes down, not the elbow out (Don's CASE CLOSED page, 8 Dec). A rig's ik that always puts the elbow outward is not used for a hand in front of the body. Exceptions are named per shot (a stamping arm at a chest-high bar seen from behind).
