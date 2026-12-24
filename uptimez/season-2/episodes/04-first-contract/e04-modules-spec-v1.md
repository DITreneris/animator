# E04 *The First Contract*: build spec for the five season modules, v1 (22 Dec 2026)

Source: concept v2, "Season modules this episode builds"; D86, D88, D90 (1), D91 (7); asset plan 01–09 §0 (D93: reuse
first). Nothing is built yet. Each module is **new and opt-in** (`uptimez/src/s2_*.py`; no shipped file edited) with a
`--selftest` that must **fail on every planted fault** below before its first still goes to Tomas. "At 270 px" = the feed tile, half of the 540×960 user space: 1 user unit = 0.5 feed px. The floor for anything a viewer
must read is **9 feed px = 18 user units** of cap height (First Search's "0 RESULTS" was ~15 feed px and read).
30 fps. Hands: name the row first (`canon_enforce.job("…")`); new scripts call `canon_enforce.setup()`.

## 1. The contract strip (`s2_contract.py`) — code first, Runway P2 only if it fails at 270 px

**Starts from:** `season-2/location-code/s02_locations/sale.py` `paper(c, length)` (cream `fff8e4`, the two signing
boxes at the top, grey ruled lines `bfae92`, the curled end `ead8b2`) and `pen(c)`; timing from
`s02_locations/motion.py` `cue("bagel_sale")` (`unroll=s(.05,.70)`). Port the geometry into `kit` paper cut-out
(`kit.cut`, `INK`), keep the colours. The series pen is asset-library v2 (PLAN); until then `sale.pen`'s shape.

**Must show at 270 px:** one continuous cream ribbon of constant width, its ink outline unbroken; the signing section
(title block + signature line + X) at the head; ruled grey lines and nothing else along the body. Below the legibility
floor the title is drawn as a solid title bar, **not shrunk letters** (phone rule: helper text is dropped, not shrunk).

| State | What it is | Where E04 uses it |
|---|---|---|
| `card` | folded card, only the signing section visible, held in Don's hand (`pinch`, forearm into the hand: lesson 1162, no clutch) | beat 5 close, POP hand-off from the Sales Bubble |
| `extend` | the head stays in the hand, the body grows out of the card along a path | 0:01 (already metres out) |
| `counter` | the path runs over the counter's top edge and down its front (drawn after the counter: over, never through) | beat 1 background, beat 5 |
| `wrap` | the path spirals round a shoe: an ellipse per shoe, angle 0–π **front layer**, π–2π **rear layer** | 0:01, frame 0 one shoe wrapped, the second wrapped within 1 s |
| `trail` | the head leaves with Don, the body follows the path at its own speed and keeps sliding after he exits (N20) | beat 5–6, the slide under the CEO door |

**API (for E06, inserts, E09, E15, E18):**
```
path = s2_contract.Path(points, width)          # a centreline polyline in user space; arc length is the strip's length
path = s2_contract.wrap(path, shoe=(x, y, rx, ry), turns=1.25, t=0..1)   # adds the spiral, tags each segment front/rear
s2_contract.draw(k, path, length, layer="rear" | "front" | "all", head="card" | "open", sign=None | "scrawl", t_slide=0)
s2_contract.SIGN_BOX(path) -> (x0, y0, x1, y1)  # the only rect where letters may be drawn; feed it to of_set.protect()
```
Draw order in a shot: `draw(layer="rear")` → the rig (legs per `docs/rules-legs.md`, stance foot 0 px slide) →
`draw(layer="front")`. `length` is monotone in `extend/counter/wrap`; in `trail` the length is fixed and the body slides.
**Checks (planted faults that must fail):** (a) a letter painted outside `SIGN_BOX` (dark ink pixels in the body
that are not the rule colour); (b) the front layer skipped: the shoe fully on top of the strip at the wrap (pixel
occlusion test on the wrap crop); (c) the strip drawn through the counter (strip pixels inside the counter's front
face before its edge); (d) width varying more than 4 % along the path (the paper stretches); (e) `length` shrinking
between two frames before `trail`; (f) the signing section's title under 18 user units cap but drawn as letters.
**First still:** one sheet, five states left to right at 540 and the same row as a 270 tile under it, plus a
2× crop of the shoe wrap showing rear strip / shoe / front strip.

## 2. The phone search screen (`s2_find_ui.py`) — icon query, 0 RESULTS

**Starts from:** `uptimez/src/fs_set.py` `screen(...)` (UPTIMEZ FIND app bar in `brand.NAVY`, the search bar, the red
`0 RESULTS` panel; states `query`/`red`/`wipe`) and `fs_set.phone2` (one phone template, at most four lines, no letter
under 9 px at insert size); the kit is `uptimez/src/of_ui.py` (`status`, `appbar`, `rr`, `txt`, 100-unit screen,
`ui.hand` inside a grip, `ui.full` for a full-frame insert). Held by `canon_hands.phone_insert(...)` (v5) for the
close, `of_cast.phone_grip` v4c in a wide (row `phone_grip`, HANDS.md: passer-by "phone upright, read"). The icon is
**`season-2/location-code/s02_locations/shared.py` `bagel(c, x, y, radius)`**, the same function `sale.badge` paints on
the kiosk sign, so sign and phone match by construction.

**Must show at 270 px (phone rules, `docs/rules-hands-and-phones.md` §"The screen"):** a light screen; in the search
bar **the bagel icon, no typed word**; one thing biggest on the screen: **0 RESULTS** (≥ 18 user units cap in the
beat-2 wide, larger in the insert); colour tells the state (red panel = nothing found) because the words may not be
read; nothing under 9 units on the 100-unit screen; no real brand; the thumb off the words (a press starts below).

| State | Frames | Picture |
|---|---|---|
| `query` | 0–8 | the icon in the bar, a cursor blink |
| `wait` | 9–17 | a three-dot spinner in the panel area, the panel grey |
| `zero` | 18 → hold | the red panel, **0 RESULTS**; the search sound on frame 18 (the same sound in beat 10) |

**API (every sale, the inserts, The Ad):**
```
s2_find_ui.ICONS = {"bagel": shared.bagel, ...}          # one entry per neighbour (E05 Dr. Otto adds "tooth")
s2_find_ui.search(c, H, icon="bagel", state="query"|"wait"|"zero", t=0..1, query_text=None)   # 100 units wide
s2_find_ui.on_phone(k, x, y, s, skin, **search_kw)       # = canon_hands.phone_insert(k, x, y, s, screen=..., skin)
```
`query_text` stays `None` for sales; The Ad sets it (Vale's "Find me.": the word on screen is the word said).
**Checks:** (a) `phone_gate.install()`; a held phone painted without the v4c grip must log a fault (its own selftest
already plants this); (b) render the `zero` state at 270 and measure the "0 RESULTS" ink box: a planted 14-unit size
fails; (c) the icon on the phone and on the sign, both cut out and normalised to 64 px, must match (mean diff < 3 %):
a planted `kiosk_set_v2.bagel(kind="plain")` on the phone fails; (d) thumb mask ∩ text box ≠ ∅ fails; (e) any string
in a refuse list of real app names fails.
**First still:** the beat-2 frame (sign with the bagel, the baker leaning in, the passer-by's phone at
`zero`) at 540 and at 270, with a 2× crop of the phone and the sign side by side.

## 3. The FIND sticker and the sales sheet's gold marks (`s2_sales.py`) — SALES are Don's (D90 (1))

**Starts from:** the sticker's press: `uptimez/src/hands_v11_press.py` `press_from_left(k, tip, skin, cuff)` (row
`press_two`, two fingertip pads **on** the sticker; first use Office Noir v10, 7B). The mark: `uptimez/src/brand.py`
`mark` (the logo is never lettering typed in a font, lesson 301). The sign it lands on: `kiosk_set_v1.sign` /
`sale.badge`. The gold: `of_ui.GOLD` `(0.98, 0.72, 0.10)`. The sheet: no existing prop; paper and clip from `kit`.

**Must show at 270 px:** the sticker as one shape (navy disc or rounded square, `brand.mark`, and the word FIND only if
Tomas keeps it: open question) at ≥ 40 user units across, **off the bagel icon** (beat 10 still needs the icon match);
the sales sheet as a paper on a clipboard with a row of empty slots (≥ 16 units each) and gold marks counted left to
right; gold only here, never on the laptop (one indicator, one meaning).

| State | Frames | Picture |
|---|---|---|
| `held` | — | sticker between the two pads, the hand from the frame edge |
| `slap` | 0–3 | scale 1.15 → 1.0, a 3° settle, one corner lifts 2 units and lies down at frame 3 |
| `stuck` | hold | crooked at the shop's own angle (`angle` stored per shop, the same in every later episode) |
| sheet `mark_in` | 0–9 | the new gold mark stamps in (scale 1.3 → 1.0) in the next empty slot; earlier marks still |

**API:** `s2_sales.sticker(k, x, y, s, state, t, angle)`; `s2_sales.sheet(k, x, y, s, owner="don"|"sofia", marks=n,
new=t)`. E04 `marks` 0 → 1, E05 → 2; Sofía's sheet exists from E10 and stays `marks=0` (secrets ledger S-row).
**Checks:** (a) count gold blobs on the sheet crop = the episode's `n`: plant `n+1` → fail; (b) sticker box ∩ icon box
≠ ∅ → fail; (c) gold hue present on the laptop screen crop or screen-green on the sheet → fail; (d) the press hand
registered as `press_two` with both pads' pixels inside the sticker → a pad off it fails; (e) the sticker drawn with
typed letters in place of `brand.mark` → fail (glyph-count check on the sticker crop).
**First still:** beat 8 as one frame: the kiosk sign with the stuck sticker, the bagel icon clear, and Don's
sheet at 1 mark in an inset, 540 and 270.

## 4. The office laptop's MENTIONS count (`s2_mentions.py`) — Pam's and the robot's (D90 (1))

**Starts from:** the *Saved to Cloud* laptop: `uptimez/src/pt_canon_sheets.py` `laptop_body(k, x, y, w, seed=LSEED)`
(one body, one seed 3000, identical every frame) and `face3(k, cx, cy, s, look, roll)`; the screen card from
`uptimez/src/stc_canon.py` `_status(...)` / `_card(...)` (one card, one box, one baseline, the app name small, a
close mark). A new `kind="count"`: the app name small, the label **MENTIONS**, the number as the biggest thing on the
card in screen green `ls.UI_GREEN`.

**Must show at 270 px:** the laptop's face (dot eyes, flat mouth) and the number ≥ 24 user units cap; the label
≥ 18. The number formatted `0`, `1`, `1,000`. Passing stills in E04 (beat 8): the laptop flat, `0`, no eye-roll.

| State | Episode | Picture |
|---|---|---|
| `live n` | E04 `0`; E05 `0 → 1` (Pam's tap, `tap_insert`); E07 `1,000` | the card at rest; a change ticks over in 4 frames |
| `stopped` | E18 | the number frozen, the progress line grey (`kind="plain"` colours) |

**API:** `s2_mentions.screen(k, sx, sy, sw, sh, n, state="live"|"stopped", tick=None|0..1, look=(0,0), roll=None)`;
`s2_mentions.laptop(k, x, y, w, n, **kw)` = `laptop_body` + `screen`. The eye-roll is rationed (D91 (7)): `roll` must
be passed explicitly, never defaulted.
**Checks:** (a) render each `n` and compare the digits' raster to a stored reference per value: a planted wrong `n`
fails; (b) md5 of the body region identical across two frames (a planted second seed fails); (c) gold hue on the card
fails (shared with 3c); (d) `stc_canon.laptop_sheet` rebuilt byte-identical (the shipped film is untouched).
**First still:** the laptop on Pam's desk in the hall split (open question 3 of concept v2), four cards side
by side: `0`, the `0 → 1` tick mid-frame, `1,000`, `stopped`, at 540 and 270.

## 5. The Sales Bubble (`s2_sales_bubble.py`) — four states in 1.9 s

**Starts from:** `uptimez/src/speech.py` `draw(...)` and `uptimez/src/speech_gate.py` `check(...)`, unchanged in
behaviour: the box is measured once and held still, the tail 10–20 units to the cheek, the safe rect and `RAIL`,
`series_look()`. The new part is one opt-in keyword, `picture=(painter, w, h)` (default `None`: every render
byte-identical); with it the box is sized from `w, h` instead of text, and the painter draws clipped inside. No new
bubble module, tail length or `TAIL_K` (rules-bubbles "Read this"). Content reuses `s2_find_ui.ICONS` (the shop is the
same bagel icon), `brand.mark` as the magnifier's lens, and the contract strip's `card` state for POP.

**Must show at 270 px:** no words; one idea per state, at most three shapes; the shop icon ≥ 40 user units; the queue
as 3–4 flat silhouettes in a line, readable as people waiting.

| State | Seconds | Frames | Picture |
|---|---|---|---|
| empty | 0–0.45 | 0–13 | the kiosk icon alone, grey street, nobody |
| found | 0.45–0.9 | 14–26 | the magnifier slides in and stops over the shop; the shop lights warm |
| queue | 0.9–1.55 | 27–46 | silhouettes pop in one by one (every 4 frames) to a line |
| POP | 1.55–1.9 | 47–56 | the box scales 1.0 → 1.12 in 2 frames, bursts; frame 49 on: the contract `card` in Don's hand |

**API (every sale, Sofía's honest repeats):** `s2_sales_bubble.paint(c, box, t, shop="bagel")`;
`s2_sales_bubble.draw(k, head, mouth, t, shop, avoid, others)` → `speech.draw(k, "", head, mouth,
picture=(paint, 200, 150), avoid=avoid + [speech_gate.RAIL], ...)` returns (box, tip) for `speech_gate.check`.

**Proposed new row for `docs/rules-bubbles.md` (written out, NOT applied; Tomas picks first):**

| Place | When | The tail |
|---|---|---|
| `pitch` | (proposed 22 Dec, S2 E04, the Sales Bubble) Video, not live. A picture, no words: what the speaker promises, right after his spoken line, in the same wall the `side` row would use (beside the face, level with the mouth; never in the gap between two faces, lesson 253). Opt-in `speech.draw(..., picture=(painter, w, h))`, white fill, the series stroke. The box is held still for the whole picture (at most 1.9 s), at most four states, no text, no money. It ends by popping into a held prop (the contract card); gone one drawing after the pop. No wall: `reframe`, not a smaller picture | 10–20 px, the same as `side`: the tip on the cheek's skin at mouth height, aimed at the mouth drawn in that frame |
**Checks:** (a) `speech_gate.check` on the pixels each frame (its selftest's tail and safe plants must still fail);
(b) the box rect differs between two frames before POP → fail; (c) any glyph painted inside the box → fail; (d) the
content diff between states: exactly three changes in 57 frames (a planted fifth state fails); (e) the bubble still on
screen 2 frames after POP → fail; (f) box ∩ any face in `others` or the buyer's face → fail; (g) a render with
`picture=None` is byte-identical to the pre-change `speech.py` on the One Star v15 sheet (md5).
**First still:** one sheet, the beat-4 frame four times (one per state) at 540 with the 270 tile under each,
plus a 2× crop of the tail joint on Don's cheek. The `pitch` row is shown to him with this sheet, before any render.

## Notes for Tomas (found while reading)

- `speech.py` cites a `shout` row (14 Dec) that `docs/rules-bubbles.md`'s place table lacks (the page wins; not edited).
- `bp_phone_words.py` (named in rules-hands-and-phones) is not in this repo; checks 2(b)/(d) stand in for it.
- Open: the sticker with the word FIND beside `brand.mark`, or the mark alone?
