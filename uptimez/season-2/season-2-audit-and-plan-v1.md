# Season 2 (*On the House*): deep audit and production plan v1 (16 Dec 2026)

Paper only. For Tomas, and for any agent or person who starts season 2 work. Read with
[`season-2-concept-v2.md`](season-2-concept-v2.md) (the story lock) and
[`season-2-assets-v1.md`](season-2-assets-v1.md) (the inventory this page corrects in §3).

Checked against: animator `main` at `a0ae3df` (#259, *The Big Bang* v4); branch
`uptimez-season-2-locations` at `a3e4d30` (the location proposals, **not merged**); branch
`uptimez-the-big-bang-v4` at `85f6df3` (the terrace draft); `DITreneris/uptimez` `main` at `741467b`
(#55, the cast pose libraries).

---

## 1. Where season 2 stands

| Layer | State |
|---|---|
| Story | concept v2 on `main`: 15 decisions (D1–D15), 10 open (O1, O4–O8, O10–O13) |
| Inventory | assets v1 on `main`; three rows wrong after today (§3) |
| Locations | 190 files on `uptimez-season-2-locations`, made outside this process: proposals, no approved set page |
| Season 1 handoff | *The Big Bang* (E17) concept v4: the blast damage is **E17 only, the office is repaired before season 2**; the terrace is drafted at character scale (D17, awaiting lock); route A (the canon room extended upward for a true 9:16 wide) is named **season 2 work** |
| STORYLINE | still v3.5; season 2 rows not written |
| Process | v2 (`series/production-process-v2.md`) governs every film; it has no season level |

## 2. Audit of the location proposals (`uptimez-season-2-locations`)

Three folders. `location-pack/` (briefs, plans, concept art, camera checks, a coaster study),
`location-code/` (a standalone Cairo set library, `s02_locations`, 13 views), `location-kit/` (the
earlier raffle outline: garage 11, valet windows, stage; its own README calls it superseded).

### 2.1 What is right: keep

| # | Item | Why |
|---|---|---|
| K1 | **The sale registration** (`layouts/S_Sale_registration.svg`, `sets/S_The_same_sale.md`): one contact frame, the shelf edge at y 550, Don's elbow, the pen and the frame constant across bagels → DOWNTIME → club | This is D4 made physical. The repeated sale becomes one scene file with a swappable back plate: the cheapest way to make three episodes |
| K2 | **The CEO approval kept as its own insert** | Keeps the season's mechanism (APPROVER: CEO, the Client's signature) readable on mute and reusable |
| K3 | **The Coaster** (`sets/G_The_coaster.md`, `stills/coaster_*.png`): the closest chip wins; Pam's chip is under her mustard mug | A physical answer to O4 that uses Pam's canon prop and her silent signature ("she has already started fixing it"). Planted in E14, paid in E16. Not yet a pick (§4) |
| K4 | **The booth on the existing rig** (`tests/Booth_scale.png` via `client_ps.booth_room`) | Father's booth already exists from *Pick a Side*. assets v1 missed it (§3) |
| K5 | **The DOWNTIME window master + a rolling panel** (`sets/A_DOWNTIME.md`) | One fixed room, the studio as a moving layer: D5 without a second set |
| K6 | **One car, one silhouette on the fob** (`art/04_Driver.png`, the red key) | D13 needs one object recognisable at 270 px in four episodes (12, 15, 16, 18) |
| K7 | **The cell as one shot, the bars as a foreground layer, one gap on the face** | Matches "faces never covered" and the season's budget |
| K8 | Concept art (`art/`) and the plates | Good references for Gemini background paints, the way `series/building-gemini-*` were used |

### 2.2 What fails or conflicts: fix before use

| # | Finding | Rule it meets | Fix |
|---|---|---|---|
| F1 | **Two looks.** `s02_locations` is clean flat vector, outside `kit` (no `kit.cut` edge, thinner contour). The canon room is paper cut-out with a wobble and a heavy brown line; the building rooms sit between. Next to the canon rigs the club and café read as another show | `building-set.md`: "drawn with the series kit (`kit.cut`, the paper cut-out style)"; lesson 631 (64) one module per place | **Decision P1** (§4): the season's set look, then one module per place in `uptimez/src` drawn with `kit`, taking geometry and marks from `s02_locations`. The library itself is not imported by films |
| F2 | **The wrong office screen.** The TV briefs reuse *First Search*'s big display (front desk v4, episode 10). Season 1 ends in the **canon room** (E16, E17), and E17's wide-shot note says season 2 lives in that room. The canon room's screen is the small UPTIMEZ FIND screen (136×72, 16:9 world) | CANON.md scenes; rule 9 (the last film as built) | **Decision P2**: the canon room (and route A, §5) or a deliberate move back to the front desk. Not both |
| F3 | **Story decisions made inside a location pack.** The pack's CSV fixes open picks: O4 (the coaster), O5 (the buyer), O7 (TV framing), O12 (a courtesy car), the E13 buyer's trick (faces pasted over true slips), the E17 arrest in the office, a red two-seater | Process v2 stage 0.5: decisions by /grill-me, then build what was picked | Each becomes a multiple-choice row in §4. Nothing from the CSV enters a script until picked |
| F4 | **Words as gags.** The bagel sign (BAGELS), MENTIONS 027 as a big wall card, a booth "interview" read through a CV | v3.4: mute viewers do not read corporate words; one readable prop per joke | The count is a number on the screen, never a title card; shop signs stay small and out of the joke |
| F5 | **Hands not named.** Duster wipe (E04), mug slide over a chip (E16), fob into a palm (E16), handshake (E02, E05, E13), steering (E18), coaster under a moving mug (E14): no job rows listed | `rules-hands-and-phones.md` step 0: every hand listed before any is drawn | A season hand-jobs table (§5, S0.4) |
| F6 | **Inventory not verified.** The pack says the uptimez repo was unavailable to it, so its "exists" claims repeat assets v1, errors included | CANON.md: the linked page wins | Use §3 below |
| F7 | **Binaries.** 1080×1920 plates and layer PNGs committed per view; two mp4s kept out (right) | 24 Nov binary rule; 1080 renders gitignored | Keep the PNGs as references for now; new plates go through the set module, not as committed bitmaps |
| F8 | `location-kit/` belongs to the raffle outline (valet, garage 11, stage, prize reveal) | concept v2 replaced it | Park: keep as geometry, mark superseded in its README (it already says so) |

**Verdict:** a strong director's pass for staging and gags (K1, K3, K5), built outside the canon's
look and decision process. Merge it as **reference**, not as a set library films import.

## 3. Assets v1, corrected

| Row in assets v1 | Was | Is now |
|---|---|---|
| Office after the blast | blocked on E17 | **Not needed.** E17 v4: the blast is E17 only, the office is repaired before season 2. E01 opens on the clean canon room with the ribboned portrait (`bld_rooms.portrait(ribbon=True)`, opt-in) |
| The roof terrace | bird's eye only | **Drafted at character scale** (`series/terrace-set.md`, `src/tr_set.py`, on `uptimez-the-big-bang-v4`), awaiting lock D17 |
| The club's booth | missing | **Exists**: *Pick a Side*'s booth, `client_ps.booth_room`, `client_ps.table`, the oily `client_ps.handprint` |
| The office 9:16 wide | — | **Season 0 item**: route A, the canon room extended upward (E17 `the-big-bang-wide-shot-v1.md`) |
| Proposals | — | DOWNTIME, the sale, club door/room/table, cell, car: geometry and marks proposed on `uptimez-season-2-locations`; **none approved** |

Everything else in assets v1 stands.

## 4. Decisions, in the order they unblock work

**Gate 1: before any set page.**

| # | Decision | Options |
|---|---|---|
| P1 | The season's set look | the canon paper cut-out (`kit`) for every new place / the proposals' clean vector as season 2's look (a series-wide change) / clean vector for backgrounds only, people and props in `kit` |
| P2 | Season 2's office | the canon room + route A / the front desk v4 (First Search's big screen) |
| O7 | How the TV is seen | close insert on the screen / cut to the studio / the screen across the top of 9:16 with the watchers below |
| O11 | Count and tiers | 18 full builds / 9 full + 9 template shorts / 12 |

**Gate 2: before scripts.**

| # | Decision | Options |
|---|---|---|
| O1 | Why the Client signs | reads it, true on paper (the season's mirror) / trusts Don |
| O4 | How Pam wins | **the coaster** (K3) / the robot's rule / chance |
| O12 | What the car is in Don's pitch | the club's courtesy car (the pack) / a guest prize / the manager's car |
| O13 | Does Father see the loss | watching, glass in the air (the pack) / learns in the finale / never |
| O5 | The bad people | Father's bodyguards / a new buyer (the pack) |
| P3 | The E13 mechanism | the buyer covers true slips with other faces (the pack) / plain: true slips, wrong buyers |
| P4 | Where the arrest plays | office (the pack) / the club / landing |
| O6, O8, O10 | the host; the live shorts; Mom | as concept v2 |

**Gate 3: canon writes (Tomas's word on each).** STORYLINE v4 rows (concept v2 §6), the "Don't
develop" exceptions (the host; police and a cell awake), CANON.md scene rows for each locked set.

## 5. The season process

Process v2 stays the law for each film. What it lacks is a season level. Add one.

### 5.1 Season stages

| # | Stage | Out | Pass | Stop |
|---|---|---|---|---|
| S−1 | Season 1 handoff | E17 locked (its last frame, the terrace), STORYLINE row 17 | E17 as built is on `main` | Tomas |
| S0.1 | Concept lock | concept v3 from Gate 1–2 picks; one outside coverage, triaged | every open row closed or parked with a reason | Tomas |
| S0.2 | Canon writes | STORYLINE v4 (season 2 section), CANON.md rows | both repos name the same STORYLINE version | Tomas |
| S0.3 | Set pages | one page per place (§5.2), each with plan, marks, cameras, 270 px sheet; module in `uptimez/src` | `set_gate` marks; looks checked against the canon room at 270 px | per page |
| S0.4 | Props and hands | prop sheets (silhouette, full size, 270 px); the **season hand-jobs table**; new rows through the canon row process in `DITreneris/uptimez` | silhouette tests; Tomas picks; a new edition only where a row changes | per sheet |
| S0.5 | Cast | sheets for Father and the bodyguards (missing today), the host, the officer, the neighbours; season looks (restored Don, the Client as CEO, Sofía, Sofía CEO); Mom's pose library | lesson 86: a look on a sheet before any film | per sheet |
| S0.6 | Templates | the sale scene file (K1), the TV/studio insert, the counter state | one template renders three variants with only the plate and the buyer changed | Tomas |
| S1… | Episodes | process v2, stages 0–12 per film | its gates | its seven stops |

Order inside Season 0: S0.3–S0.5 for **Act I only** first (office, DOWNTIME, the sale, the TV, the
counter); the club, the car and the cell are drawn before their act starts, not before episode 01.

### 5.2 Set pages to write

| Page | For | Source to start from |
|---|---|---|
| `series/blueprint-tall.md` (route A) | every office wide | E17 wide-shot note; `bp_set.py`; lock v4 |
| `season-2/sets/downtime.md` | E04, E05, E08 | `bld_set.cafe`, `cafe_kit.py`, K5 |
| `season-2/sets/sale.md` | E02, E05, E13 | K1, `S_Sale_registration.svg` |
| `season-2/sets/club.md` | E10–E16 | `client_ps.booth_room`, `B_Club_plan.svg`, door brief |
| `season-2/sets/cell.md` | E17–E18 | K7 |
| `season-2/sets/car.md` | E12, E15, E16, E18 | K6 |
| `series/terrace-set.md` | already drafted | lock D17 |

### 5.3 Two tiers of episode

| Tier | Use | Process |
|---|---|---|
| **Full** | the arc's turns: 01, 02, 07, 10, 12, 15, 16, 17, 18 (if O11 is 9+9) | process v2 in full: concept, script, voices, talking board with people, board, motion, animation, rough, polish, master |
| **Template** | the repeated sale, the TV, the counter, the Pam beats | the template's scene file; script + gag map + hand jobs on one page; voices; talking board; render. No new set, no new prop, no new hand row, or it becomes Full |

### 5.4 Season ledger and budgets

`season-2/season-2-ledger.md`: one row per season-level change (a set page, a sheet, a row, a pick).
Each episode keeps its own ledger (rule 5). Budgets per tier: Full as process v2; Template: script 2,
board 2, film 3. Over budget needs a row first, as now.

### 5.5 Where things live

| What | Where |
|---|---|
| Season docs | `uptimez/season-2/` (concept, assets, this plan, ledger, `sets/`) |
| Set and prop code | `uptimez/src/` (`s2_*` modules), drawn with `kit` |
| Hand rows, character sheets | `DITreneris/uptimez` first, then `tools/canon_sync.py` |
| An episode | `uptimez/s2e<NN>-<slug>/` on branch `uptimez-s2e<NN>-<slug>` (one branch per episode) |
| References | `uptimez/season-2/location-*` (from the proposal branch, once merged as reference) |

### 5.6 Gates to add

| Gate | Fails |
|---|---|
| **Look gate** (with P1) | a set drawn outside the season's chosen look (no `kit` contour where `kit` is the rule) |
| **Season prop gate** | a retired prop version, or a prop with no sheet (extends `rv_props.props_selftest`) |
| **Template gate** | a template episode that adds a set, prop or hand row |
| Existing | `set_gate`, hands gate, `speech_gate`, `phone_gate`, `loop_gate`, `uz_check`, `canon_sync` |

## 6. Next ten actions

1. Tomas: Gate 1 (P1, P2, O7, O11).
2. Merge `uptimez-season-2-locations` **as reference** with a README line that films do not import `s02_locations` (or keep it unmerged).
3. Correct assets v1 → v1.1 with §3.
4. Lock E17's terrace (D17) and last frame (S−1).
5. Tomas: Gate 2 (O1, O4, O12, O13, O5, P3, P4).
6. Concept v3 and one outside coverage.
7. STORYLINE v4 season 2 rows; CANON.md rows.
8. Set pages for Act I: route A, DOWNTIME, the sale.
9. Prop sheets: contract, MENTIONED stamp, counter state; the season hand-jobs table with the handshake row.
10. Cast sheets: Father, the bodyguards, the host; restored Don's look.
