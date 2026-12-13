# Office Noir 5: the props, v1 (30 Nov)

Tomas: "reikes rekvizitu list serijos, sketi jau turime, kas dar". One prop, one function, one look (rules page,
"One prop, one shape, one place"; CANON.md, "Props": a recurring prop uses the latest episode's function). The sheet
is `sets/on5_props_v1.png` (`src/on5_props_sheet.py`), each cell drawn by the function below.

Colour: THE red is only Mom's yarn (and her hat). Gold only on Sofía's hoops, Father's keys, the trumpet. No brands.

| Prop | Function (and flags) | Shots | Status |
|---|---|---|---|
| Mom's umbrella, shut (sword, hook, cane) | `umbrella_on5.furled`; her grip `hands_v4.handle_grip_v5b` (canon v5b) | 1.1, 2.1, 2.3, 3.4, 7.2 | have (v2) |
| Mom's umbrella, open: the board inside (photos, red threads to Don) | `umbrella_on5.open_three(stage 1-3)`, `open_inside`, `on_chair` | 1.2, 3.1, 5.4, 5.7, 7.5 | have; stage 2 gets one more photo: Santa's gift (4.3) |
| Knitting, the red yarn, the scarf | `mom_on5.knitting`, `mom_on5.yarn`, `mom_sheet_on5` | 1.2, 3.3, 4.3 (new), 5.4, 6.4, 7.2-7.3 | have |
| Santa Don's trumpet (gold) | `don_on5.trumpet` | 4.1-4.3 | have |
| The trumpet case, three silver coins | `square_on5.case2` | 4.1-4.3 | have; 4.3 v2: the bottle comes out of it |
| **The poison bottle** (dark glass, skull and crossbones, cork; a ribbon bow as Santa's gift) | `on5_board_b05.poison(bow=)`, `cork_` | **4.3 (new: the gift)**, 5.2 | new (5.2 v3 drawn; the bow from 4.3 on) |
| Sofía's coin | square_on5's coin (silver) | 4.3 | have |
| The drink glasses (two on the booth table; the swap) | `on5_board_b05.glass_` (new: was drawn inline) | 5.1-5.5 | new function; 5.1/5.4/5.5 to switch to it |
| Father's keys (gold, on one ring) | `cabaret_on5.keys` | 5.1, 5.8-5.9, 6.2-6.6, 7.3 | have |
| Forks (thrown, stuck, held; one size: x 1.9 of Pam's scale) | `pam_on5.fork`, `fork_stuck3`; `on5_board_b05.FORK_WORLD` | 5.1, 5.3, 6.1 | have (5.3 v11) |
| The throwing board | `pam_on5.board3` | 5.1, 5.3 | have (set piece) |
| The booth's table lamp | `cabaret_on5.table_lamp` | 5.x, 6.4 | have |
| Don's torch (and the beard on it) | `don_on5.torch`, `beard_loose`, `beard_draped` | 6.2-6.5 | have |
| The whistle | `on4_cast.whistle` (Noir 4) | 6.1 | have |
| Sofía's phone (DON: KEYS = OFFICE) | `hands_v4.phone_grip` (v4c) + the series' UI kit | 1.3 | have (the screen: to check) |
| Awake: Don's cup, the throne, its price tag, the tape line | `da_cups` (episode 15 branch, not on this one), `dh_props.ceo_chair`, swing ticket v2, the tape | 7.1-7.5 | `da_cups` to bring onto this branch |
| Retired | the pill bottle `pill_bottle`, the child-proof cap `cap_`/`cap3`/`cap4` | — | not drawn from 30 Nov |

Costume, not props: Santa's hat and beard on his chin, the turban, Pierrot's cuffs, the cop's cap and gloves.

## v2 (30 Nov, after the outside review of the v1 sheet; Tomas: "tvarkom")

`src/props_on5.py`: every prop in three flat tones (base, shadow, light) with thinner inner lines, in its owner's
character; the v1 functions are not edited (a film opts in). The sheet: `sets/on5_props_v2.png`
(`src/on5_props_sheet_v2.py`): v1 | v2 and its states | v2 at a medium shot's size after the film's grey pass | at 270 px.

| Prop | v2 function | States drawn |
|---|---|---|
| Yarn ball (new; script 1.2 had none) | `props_on5.yarn_ball` | at her feet, the end loose |
| Knitting | `props_on5.knitting(rows, tension)` | V stitches, uneven edge, steel-grey needles, the working yarn (taut: 6.4) |
| Trumpet (antique gold) | `props_on5.trumpet(pressed)` | the plumbing in order, three valves with silver caps, the bell's dark throat |
| Trumpet case | `props_on5.case(state)` | open (plush grey-blue, the hollow, coins at angles), shut; silver latches, a handle |
| Poison + bow | `props_on5.poison(cork_in, bow)` | corked, open, tipped; the lip ring, the glint, the worn label, the bow's two tails |
| Cork | `props_on5.cork` | upright, on its side (flying) |
| Glass | `props_on5.glass(state, tilt)` | full, tilted to drink, empty; elliptic rim and foot, two glints |
| Father's keys (gold) | `props_on5.keys(swing)` | a heavy ring, three cuts and one ornate clover key |
| Fork | `pam_on5.FORK_V2` -> `props_on5.fork_head` | curved neck, four tines, a glint; one size (x 1.9 of Pam) |
| Table lamp | `props_on5.lamp(on)` | pleated Deco shade, dark stem, stepped base; on / off (the glow stays cabaret_on5's) |
| Torch | `props_on5.torch(on, beam)` | knurled grip, slide switch, reflector, the lens; on with the beam, off |
| Beard | `props_on5.beard(state)` | on (the band taut), loose (held), limp (dropped) |
| Whistle | `props_on5.whistle` | chrome barrel, mouthpiece, the air slot on top, the cord ring |

Kept against the review (Tomas's rules): no bordo yarn (the one red), no bordo velvet or brass hinges on the case, no
brass lamp or amber cone (gold only on the hoops, the keys, the trumpet; the film is grey but its accents). No new
dressing (pocket watch, tray, ashtray, ice bucket, cigarette case, microphone): none has a job in the script. No gift
box: the bow is on the bottle so the skull shows in 4.3.
Not yet: the shots still call the v1 functions; each shot switches to v2 when it is next redrawn (its stills to Tomas).
