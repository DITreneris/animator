# Approved. (E16): board v4 lessons v1 (14 Dec)

Order §7 step 1 (Tomas "proceed"): board v4 on the canon room, Father's shots first (1.4a, 1.6, 4.2, 5.9). CLAUDE.md
"Before writing any code" 1–2: the lessons collected from `docs/lessons.md` (line numbers), the hand rows named from
the canon page, the solved work named for reuse. Nothing is drawn until Tomas has read this.

## 1. Lessons that apply (docs/lessons.md, line)

| Line | Lesson | What it asks of board v4 |
|---|---|---|
| 604 | Never rescale one character to fit a shot; widen the camera | Father stays at his rig scale (dh_cast 0.581672); "Dad bigger" only by staging (D "Dad bigger" A) |
| 654 (69) | One size rule; only distance changes size; measure | sizes per plane from the set marks, measured on the drawn figure |
| 711 (98) | Scale is measured, not judged: biggest face radius, nothing story-critical below y 720 or in the rail | a face-size and zone measure on every still (as cameras v3 did with silhouettes) |
| 756–757 (137–138) | Sizes against the set's canon; measure that a size change reached the picture; `don_rule`: nobody taller or wider than Don beside him | **conflict to decide:** "Father the largest in frame" vs `don_rule`. Proposed: `don_rule` holds for people standing side by side; Father is largest by staging only (standing over the lying Don in L, nearest the camera in E), never by scale |
| 491 (6) | A low angle for power | the plan's "entrance from a low angle": in our flat 2D rooms there is no tilt; L (Father standing over Don on the floor, Don's eye level) is that shot. Confirm |
| 519 (18) | Compose for 9:16: faces under the bar, a foreground layer, eyelines meet, sizes consistent shot to shot | eyelines Father ↔ Don in 1.4a, Father ↔ Client in 4.2; the throne's edge or the tape as the foreground in L |
| 622 (55) | Catch an entrance mid-step | 1.4a: Father caught mid-step (the back foot still lifting), not standing on his mark |
| 620 (53) | Reactions face their target | Don on the floor faces Father; the Client in 1.6 faces his portrait; Father in 5.9 faces the throne |
| 525, 527 (21, 23) | A reaction is a take (anticipation, accent, settle, hold ≥ 0.5 s); it comes after the gag, with a hold | stills mark the accent pose; the holds are in script v7 (5.9 0.5 s) |
| 407 | A pose change in one cut reads as a fall | Don's floor pose is set up by 1.1 (the throne rolls); board v4 keeps 1.1's key b (Don on the floor) |
| 778 (153) | A lying figure is one body, not a standing one laid down | Don on his back: `rv_poses.don_on_back` (the board v3 pose that passed its sheet), not a rotated stand |
| 935 | Both elbows inside the frame | Father's arms and Don's raised arm (cup) inside L's frame |
| 1010 | A shadow is on the floor, under everything | contact shadows first, in the night shade (night v2) |
| 1230 (260) | Ground is a gate, not a look | feet on their planes: `set_gate` with E16's marks (front-desk-set.md, E16 section) |
| 1172 | A sign a person covers fails (COVER) | the REVIEW ticket at the crown stays readable in L and T with Father in front of the throne |
| 976–984 (231) | A sitting figure: the seat seen, a 90° change of view is a cut | Father seated (1.6, 5.9): the seat front across his lap, his feet on the floor |

Rules pages, not lessons (CLAUDE.md 4–6): hands → `docs/rules-hands-and-phones.md` (below); bubbles →
`docs/rules-bubbles.md` (1.4a's two lines: a place row is named when the bubbles are drawn); legs →
`docs/rules-legs.md` (Father's mid-step: the stance foot at 0 px slide).

## 2. The hands of these four shots (rules-hands-and-phones.md §0 step 0, the Jobs table)

| Shot | Who | Hand | Job (row) | Function |
|---|---|---|---|---|
| 1.4a | Father | carrying the folded chair under the arm | **Holding an edge: `clutch`** (the hand at the folded chair's lower edge, the arm pinning it to the body) | `canon_hands.clutch` |
| 1.4a | Father | the other | At rest: `quiet` | `hands_ps` (v8) |
| 1.4a | Don | the cup held straight up, from the floor | A glass along the forearm: `fist` round its body | `hands_ps.draw(..., "fist")` |
| 1.4a | Don | the other, on the floor | `quiet` | `hands_ps` |
| 1.4a | the robot | hooking the ticket on the crown (left edge) | the robot keeps its claws (lesson 149, line 768) | `robot_ps` |
| 1.6 | Father | both, on his knees, leaning hard | `quiet` ×2 | `rv_poses.father_folding(hands=("quiet","quiet"))` |
| 1.6 | the Client | at his sides | `quiet` ×2 | `client_ps` with canon hands |
| 4.2 | Father | leaning to the Client, hands at rest | `quiet` ×2 | `hands_ps` |
| 4.2 | the Client | flat under the desk, the mug on his palm | as board v3: `rv_client_flat` + E15's `palm_mug` (SAUCER_SUPPORT) — **the outside audit failed this hold; it is a "survivor" for step 4, drawn now as in v3 and marked** | — |
| 5.9 | Father | seated, straightening | `quiet` ×2 | as 1.6 |

Every row is in the table; no new row is needed for these four shots.

## 3. Reused, not drawn again

| What | From | Change needed |
|---|---|---|
| The room, cameras, marks, props, night | `rv_set_bp` (CAMS_V3, MARKS), `rv_props2`, `rv_night_bp` v2 | none |
| Father seated on the folding chair | `rv_poses.father_folding` (28 Nov, E15's `da_sheets.feet_up`) | it draws the old `rv_props.folding_chair`: an opt-in `chair=` keyword so it draws `rv_props2.chair` (default unchanged) |
| Father standing | `dh_cast.father` (E12–15 rig) | none |
| Don on his back, cup up | `rv_poses.don_on_back` + board v3's 1.2 cup | none |
| The Client lying | `rv_client_flat` (board v3) | none |
| Father's smile (4.2) | `rv_layouts.father_smile` (v2, after "contempt" 2/2) | none |
| The night on people | `rv_night` LOCK_CAST (locked 28 Nov) | none |

## 4. Two things for Tomas before the first still

1. **Father "largest in frame" vs `don_rule` (lesson 137):** proposed reading above (staging, never scale). A / B:
   A) as proposed · B) `don_rule` off for Father in E16.
2. **"Low angle" (lesson 6):** L at Don's eye level on the floor is the entrance's low angle; no new camera. A) yes ·
   B) a separate low camera for 1.4a (a seventh setup; the camera review said no new cameras).

## 5. Then

Stills of 1.4a, 1.6, 4.2, 5.9 at night on cameras L and E, each looked at full size and 270 px with the checklist
(every character: head, two arms, two hands; nothing cut at the edge; nothing over a face; the ticket readable), the
gates (hands, COVER, set, speech) red on a fault. Budget 3 per shot.
