# Season 2 · Assets for episodes 01–09 — inventory and plan v1 (20 Dec 2026)

Paper only. Where every existing asset goes in Act I (01–09), what is missing, and the order to make it. Sources: canon
repo DITreneris/uptimez `main` (CANON.md, `docs/asset-library-v2-plan.md`, `docs/cast-pose-library-v1.md`,
`the-blueprint/rough_work/pic_hands/`), animator `uptimez-season-2-concept-v3` (`season-2-concept-v3.md` §4,
`season-2-assets-v1.md`, `location-pack/sets/`, `split/`, `ruby-tv/`, `episodes/01-breaking/` concept v3,
`runway-pack-v1.md`).

**Status words:** LOCKED (Tomas said "Lock") · EXISTS (built, approved in a film or merged canon) · DRAFT (built, not
approved) · PLAN (paper) · MISSING. Episode rows 02–09 are concept v3 **drafts**; E01 follows its concept v3 (decided
rows). Where this page and a linked page disagree, the linked page wins.

---

## 0. Reuse first (D93)

Every new item names at least two uses or becomes a state or dressing of an existing module. Order: modules → sheets → episodes. Act I's new modules: the contract strip, the search screen, the FIND sticker, Don's sales sheet, the laptop's MENTIONS, the Sales Bubble, S-SALE dressings (bagel, tailor, florist), the terrace evening state, the general hand-off row, the G3 camera, the promo standee, the neighbours' look sheet (baker, tailor, florist).

## 1. Inventory

### 1.1 Sets

| ID | Set | State | Source |
|---|---|---|---|
| S-HALL | The hall split, layout D: TV over the glass door, 4 viewer marks (Pam, Sofía, robot, Don) | **LOCKED** | animator `season-2/split/split-hall-set-v1.md`, `split_s2_v1.py`, sheet `set_s2_hall_sheet_v1.png` |
| S-CEO | The CEO office split V1 (blinds up), its own TV; marks 1 Client (throne), 2 Father, 3 visitor | **LOCKED** | `split/ceo-office-set-v1.md`, `office_s2_v2.py` |
| S-CLUB | Father's club with the TV, warm (before E12) / noir (from E12), LIVE CALL both ends; Gemini hands v2 | **LOCKED** | `split/club-tv-set-v1.md`, `club_s2_v1.py`, sheets `set_s2_club_*_sheet_v2.png` |
| S-PRESS | Don's press conference A in the club (E13+) | **LOCKED** | same page, `press_s2_v1.py` |
| S-STUDIO | Ruby's studio. O14 closed (20 Dec): **DOWNTIME re-dressed** | **MISSING** as DOWNTIME. Pieces exist: `host_s2.studio_ruby2` (DRAFT), the *HERO SAVES TWO* studio (EXISTS, approved v2.8), location-pack `A_DOWNTIME.md` (PLAN) |
| S-BLD | Facade, lobby, lift, landing | **EXISTS** | `src/bld_set.py`, `bld_rooms.py`, `series/building-set.md` (*Coming to the Meeting*) |
| S-DT-OUT | DOWNTIME outside | **EXISTS** | `bld_set.cafe`, `cafe_corner` |
| S-TERRACE | The roof terrace | **DRAFT** | `series/terrace-set.md` on `uptimez-the-big-bang-v4` |
| S-BP | The canon office (*The Blueprint*), 16:9 and 9:16 through `pt_room` | **EXISTS** | uptimez `the-blueprint/set-16x9.md`, `src/bp_set.py` |
| S-SALE | The same sale: one animation, a dressing per buyer | **PLAN** | location-pack `S_The_same_sale.md`, location-code `s02_locations/sale.py` |
| S-NBR | Backgrounds of the neighbours (buyers) | **MISSING** (bird's-eye facades only: `bld_set.brick_shop`, bagels Gemini frame) |
| S-WALL | The office wall display: the broadcast and the count | **PLAN** (framing EXISTS: *First Search* 4.5, 8.2) | location-pack `T_Office_wall_display.md` |
| S-SOOT | The office after the blast | **blocked**: E17's last frame not locked |

### 1.2 Cast

| Who | State | Sheets and libraries |
|---|---|---|
| **Ruby** | **EXISTS, the fullest** | look v2 (`src/host_s2.py`), library R01–R16 + R09b, R16b (`characters/ruby_library*`), BLINK/TALK opt-in; library v2: **T** turnaround, **W** side walk (mic, mug, phone), **C** champagne dress (terrace: wine, splash, stain), **I** interview with Pam (white armchairs), **H** with the Client / Don / Father (uptimez `pic_hands/ruby_gemini/library_v2`, `pairs_gemini/library_v2`); voice C `af_sarah` |
| Don | EXISTS | sheets; library v1 (D + themes), v2 **S** signing, **H**, **W**, **T**; E16 pose rows (12 poses) |
| The Client | EXISTS | sheets; v1, v2 S/H/W/T; E16 C1; **K1** cut-out (hanging + pocket, in use) |
| Father | EXISTS (no `characters/` sheet) | rigs `dh_*`; library v1/v2; E16 F1–F6, FS1–FS3; **F1** club cut-out (folded on a table) |
| Sofía | EXISTS | sheets; v1 + themes, v2 S/H/W/T; **S2** hands at rest; G7 insert |
| Pam | EXISTS | sheets; v1, v2 S/H/W/T; **voice A** |
| The robot | EXISTS | library v1; screen faces |
| Bodyguards | EXISTS (no sheet) | **G2** folded cut-out |
| Mom | EXISTS, **no Gemini library** | not planned in 01–09 |
| Neighbours (buyers) | **MISSING** | 3–6 one-offs, a design each |
| Season 2 looks | **MISSING** (S0.5) | restored Don, the Client as CEO |

### 1.3 Props

| Prop | State | Source |
|---|---|---|
| The throne + $49,999 tag | EXISTS | `dh_props.ceo_chair`, CANON.md Props |
| Mugs, Pam's mustard mug | EXISTS | `da_cups` |
| Phones | EXISTS | `phone_grip` v4c |
| Sheets, invoices | EXISTS | `kit.file_sheet` |
| MENTIONED stamp | template EXISTS (ONBOARDING COMPLETE) | `ob_storyboard`, `bp_scenes` |
| Portrait with the black ribbon | EXISTS (opt-in) | `bld_rooms.portrait(ribbon=True)` |
| The studio screen band (MISSING) | EXISTS | `ruby_tv_hero_lib.screen_layer` |
| LIVE CALL band, both ends | LOCKED | `club_s2_v1.live_band` |
| The TV | LOCKED | `split_s2_v1.tv` |
| The fight bill HUMAN vs ROBOT | LOCKED (from *Office Noir 3*) | `poster_on3.bill` |
| Blinds | EXISTS | `src/blinds.py`, `ps_set._cord` |
| **The pen** (one series pen: fat black ballpoint, gold clip) | **PLAN** (asset library v2, open) | — |
| **The contract** (client copy + CEO copy, two signing boxes) | **MISSING: sheet** | location-pack S |
| **The counter** (state) | **MISSING** | the place exists: wall display / robot face |
| CEO nameplate, the remote, the call camera on the TV | **MISSING: sheets** | E01 |
| RESTORED badge, DECEASED band, foam lump on Ruby, heart on the robot's screen | **MISSING: sheets** | E01 |
| Studio dressing: sun panel, chairs, Ruby mugs, clock | DRAFT in `studio_ruby2` / *HERO SAVES TWO* | — |
| The extinguisher in Pam's hands | **MISSING: hand row** | Runway P5 |

### 1.4 Runway pack (PLAN, `runway-pack-v1.md`)

P5 extinguisher · P4 the Client fixes it · P3 Ruby's on-air life · P7 walk-ins · P8 wine arc · P1 signature · P2 paper
flies · P6 coffee on the screen glass. About 2,000 credits; every spend on Tomas's yes.

---

## 2. Episodes 01–09: which assets go where

Columns: **Sets** · **Cast and their library sheets** · **Props** · **Runway** · **New for this episode (first
appearance, built here, reused later)** · **Ruby** (the season gate: she is in every episode).

### E01 · *Breaking* (concept v3, decided)

| | |
|---|---|
| Sets | S-STUDIO (Pam's interview), S-CEO (marks 1 Client, 2 Father, 3 Don), S-HALL (Sofía, robot), LIVE CALL studio ⇄ CEO office |
| Cast | Ruby (library + **I interview with Pam** = beat 3's staging, armchairs), Pam (v2 T; extinguisher), Don (wave, open arms: rows), the Client (K1 + screwdriver paint), Father (standing at mark 2: E16 F-rows), Sofía (S2), robot (bow with a cup) |
| Props | TV, LIVE CALL, studio screen band (MISSING → DECEASED), portrait, Ruby mug |
| Runway | **P5** extinguisher, **P4** screwdriver, P3 (Ruby on the TVs) |
| New | **DOWNTIME studio re-dress**, CEO nameplate, remote, call camera, RESTORED badge, foam lump, robot heart, DECEASED band, extinguisher hand row, screwdriver Gemini paint |
| Ruby | the host of the episode |
| Blocked | E17 blast footage + the fire-escape figure |

### E02 · *Risen* — the interview that makes Don a star

| | |
|---|---|
| Sets | S-STUDIO (the interview), S-HALL (staff watch; RESTORED on the robot's screen) |
| Cast | Ruby (**H with Don**), Don (**T** seated angles for the 0:01 chair spin), robot (screen state RESTORED), Pam/Sofía in the hall |
| Props | the sun panel as a halo (studio dressing), RISEN caption, RESTORED screen |
| Runway | P3 |
| New | robot screen states sheet (RESTORED, heart from E01), the chair spin (code: T sheet angles) |
| Ruby | the host |

### E03 · *The Terrace* — Ruby and the Client dine; Sofía's spoon, the wine

| | |
|---|---|
| Sets | S-BLD (Ruby arrives: lobby, lift), S-TERRACE |
| Cast | Ruby (**W** walk in; **C champagne dress**: wine, splash, stain), the Client (**H with Ruby**), Sofía (spoon: a hand row), Pam (if the extinguisher returns: Tomas said E03 needs it) |
| Props | glasses, a bottle, the spoon, table setting |
| Runway | **P7** Ruby walks in, **P8** wine arc (first + last frame: the stain lands on the dress), **P5** (the keyed element reused) |
| New | terrace set locked (from DRAFT), spoon row |
| Ruby | on location |

### E04 · *The First Contract* — the sale in full, the only time (D4); a neighbour

| | |
|---|---|
| Sets | S-SALE (first dressing), **S-NBR #1 = the bagel shop** (D85; `location-code` `bagel_sale` and `kiosk`), S-CEO (the Client signs as CEO approver) |
| Crowd (D85) | at the bagel counter people already ask "Did you hear about UptimeZ?" |
| Sale gag (D86, D88) | Infinite Contract (0:01) + Invisible Customer as one passer-by shot used twice (start and last insert, 0 RESULTS); Ruby on the office TV inside D66's reaction shot. **New:** the Sales Bubble module (season-wide), a passer-by with a phone, the 0 RESULTS phone screen, the FIND sticker |
| Cast | Don (**S** signing, "sign here", offer the pen), neighbour #1, the Client (**S** sign at a desk; **H Client↔Don** contract), robot (says the name once, stamps) |
| Props | **contract**, **pen**, FIND sticker, Don's sales sheet (gold marks); the MENTIONED stamp moves to E05 (D90) |
| Runway | P1 signature insert optional; **the contract strip is code first** (D90; P2 only if code fails at 270 px) |
| New | contract sheet, pen sheet, neighbour #1 design + background, S-SALE built |
| Ruby (**gate: missing**) | proposal: the sale is at DOWNTIME, her studio's window seat: she is in the back, on air, unaware (location-pack A); or the sale on her show's TV in the CEO office |

### E05 · *Mentioned* — the stamp and the counter: 0 → 1

| | |
|---|---|
| Sets | S-HALL (every mug jumps), S-WALL (the count) |
| Cast | robot (stamp), Pam, Sofía, Don |
| Props | MENTIONED stamp, **MENTIONS on the office laptop** (D90), `da_cups` |
| Runway | none (stamp, jump and counter are code) |
| New | counter state sheet |
| A chain (D88) | **Perfect Demo is the first MENTIONED**: 0 RESULTS, a hand on his shoulder, sold; the robot stamps it, the stamp won't ink, Don stamps his forehead (N12); the counter 0 → 1. Neighbour #2 |
| Ruby (**gate: missing**) | proposal: on the hall TV her ticker crawls "1 MENTION" when the stamp lands |

### E06 · *Same Again* — sale three (D90): same pitch, new background

| | |
|---|---|
| Sets | S-SALE (second dressing), S-NBR #2 |
| Cast | Don (the same S cells), neighbour #2, the Client (the same insert) |
| Props | the same contract and pen; **blinds** for the 0:01 (Don pulls a backdrop down like a blind: `src/blinds.py`) |
| Runway | P1 and P2 **reused** (the point of the template) |
| New | neighbour #2 design + background only |
| Sale tag (D85) | the handshake through the changing plates is the sale (neighbour #3) |
| Background (D88) | the throne ride (D84) across the hall wide, a still state |
| Ruby (**gate: missing**) | proposal: neighbour #2 is a fan: Ruby on the TV behind the counter |

### E07 · *The Counter* — who makes it climb

| | |
|---|---|
| Sets | S-HALL, S-WALL |
| Cast | Pam (taps the robot: v2 cells), robot (counter on its face), Don (takes the credit) |
| Props | counter, Pam's mug |
| Runway | none |
| New | — (all reuse) |
| Sale (D88) | **none in the episode**: Human Arrow is the insert *Don Sells #1*; here only the counter climbs |
| Ruby (**gate: missing**) | proposal: Ruby thanks *Don* for the climbing number on the hall TV while Pam taps |

### E08 · *Good Judgement* — Sofía and the Client

| | |
|---|---|
| Sets | S-CEO (mark 1 the Client on the throne, mark 3 Sofía) |
| Cast | Sofía (**H Sofía↔Client** contract), the Client (**S**) |
| Props | throne (her chair slides to it: code), contract slid between them |
| Runway | P1 reused (if he signs) |
| New | — |
| Sale (D88) | **none in the episode**: As Seen on Ruby is the insert *Don Sells #2*; the contract Sofía slides is a sale's from the stack |
| Background (D88) | the throne ride (D84) through the office glass, a still state |
| Ruby (**gate: missing**) | proposal: Ruby on the CEO office TV, muted; the Client glances at her, not at Sofía's smile |
| Note | concept v3 O14 said E08 "Out to Lunch" needs DOWNTIME; the row in §4 is *Good Judgement* now: check |

### E09 · *Popular* — fame at its top; Father watches Ruby's show

| | |
|---|---|
| Sets | **S-CLUB warm** (Father watches; LIVE CALL to the studio for his first "assignment"), S-STUDIO, S-CEO (the stack taller than the Client) |
| Cast | Father (F1 folded at the club table: **already cut out**), guards (G2), Ruby (**H with Father**), Don on her show, the Client |
| Props | the contract stack (code), LIVE CALL |
| Runway | P3 |
| New | — (the club was built for this) |
| Ruby | on Father's TV and on the call |

---

## 3. Reuse count (what pays back most)

| Asset | Episodes in 01–09 | After 09 |
|---|---|---|
| S-STUDIO (DOWNTIME re-dress) | 01, 02, 04?, 09 | every Ruby show, E14, E15, E18 |
| S-HALL | 01, 02, 05, 07 (+ Ruby gate 04–07) | all season |
| S-CEO | 01, 04, 08, 09 | E14, E15, E18 |
| Ruby library (v2 sheets) | all nine | all |
| The contract + pen + S cells + P1 | 04, 06, 08, 09 | E15 (ten pages), E18 |
| S-SALE + neighbours | 04, 06 | E13? (concept rows) |
| Counter state | 05, 07, 09 | E18 (it stops) |
| S-CLUB warm | 09 | 10–12 (warm), 12+ noir |
| LIVE CALL | 01, 09 | the call network all season |

## 4. Build order (by first need, then reuse)

1. **S-STUDIO, DOWNTIME re-dressed** (01, 02, 09; blocks P5's composite): a re-dress sheet from location-pack A +
   `studio_ruby2` + the *HERO SAVES TWO* studio. Lock it like the split sets.
2. **E01 props, one sheet each:** CEO nameplate, remote + call camera, RESTORED badge, DECEASED band, foam lump, robot
   screen states (heart, RESTORED for E02).
3. **Hand rows and Gemini paints for E01:** extinguisher (Pam), screwdriver (the Client), Father standing at mark 2,
   Don's wave and open arms.
4. **Runway P5, P4** (E01), then P3.
5. **S-TERRACE** lock + spoon row; **P7, P8** (E03).
6. **Contract + pen sheets**, **S-SALE**, **neighbour #1, #2** designs; **P1, P2** (E04, E06).
7. **Counter state** (05, 07).
8. **Season 2 looks** (S0.5: restored Don, the Client as CEO) before any of these is drawn **final**: every sheet
   above is drawn in the office looks until then.

## 4b. Inserts between episodes (D88)

| Insert | After | Gag | New |
|---|---|---|---|
| Don Sells #1 | E06 | Human Arrow (neighbour #4) | arrow prop, queue extras |
| Don Sells #2 | E07 | As Seen on Ruby (neighbour #5) | a TV in the shop |
| Don Sells #3 | E08 | **the baker returns (D91):** "Nobody found me." / "Did you buy Premium?" / he buys Premium (the reserve gags move on) | the baker (E04's), a PREMIUM sticker |
| Sofía Sells #1–#3 | from E10 | her honest repeats (D87) | her sheet at 0 |

| The Ad #1–#3 (D89) | E09 | Mr. Vale's campaign: Make Me Bigger, Cheap Ruby, STOP → "Double the budget." | **Mr. Vale** (new face: Gemini look sheet, hands rows), the ad frame (scale/crop), price cards, the comments wall, AI Ruby (Ruby with three wrong details) |

The sale inserts are all on the D85 template and the Sales Bubble; 8–12 s each; the sticker and the tick close each. **Inserts are outside the Ruby gate** (Tomas 22 Dec): the season rule "Ruby in every episode" covers the main episodes only; As Seen on Ruby keeps her because the gag is her.

## 5. Open (Tomas)

| # | Question |
|---|---|
| A1 | Ruby in 04–08 (the gate): the proposals in §2, or other ways |
| A2 | E08's row: *Good Judgement* (S-CEO) or "Out to Lunch" (DOWNTIME) |
| A3 | **Closed by D85 (22 Dec):** five, one per episode E04–E08; #1 the bagel shop. Who #2–#5 are is still open (D15) |
| A4 | The pen: one series pen for all, Father keeps his fountain pen? |
| A5 | S0.5 looks: before or after the first board of E01 |
