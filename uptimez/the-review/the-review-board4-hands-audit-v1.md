# Approved. (E16): board v4 hands audit v1 (14 Dec), H1

Tomas, on Father's stills v7: "kadrai tinka, rankas dar reikės sutvarkyti, nes dabar ne pagal kanoną". Read against
`docs/rules-hands-and-phones.md` in DITreneris/uptimez (main f0f1c0a; the page and the hand code are byte-equal to
animator's lock ca166db) and HANDS.md. `canon_picture.check` on the cast of each still: no stray skin shape (it does
not see an insert without a face, nor whether a canon hand is the right row: the job list does that).

| Shot | Hand | Row (canon) | The canon's function | What board v4 drew | Miss |
|---|---|---|---|---|---|
| 1.4a | Father's screen-left, the folded chair by its top edge | Holding an edge: `clutch` (v6, with a side) | `canon_hands.clutch(k, x, y, w, skin, arm)` → `hands_v6.clutch` | `rv_hands.clutch_draw` → `of_cast.clutch` (v1, no side): board v3's helper | **yes** |
| 1.4a | Father's screen-right | `quiet` (v8) | `hands_ps` via canon_hands.setup (edition 2026-12-13) | the same | no |
| 1.4a, 1.6 | Don on his back | `quiet` | `hands_ps` (kit.HAND) | the same | no |
| 1.6, 5.9 | Father seated, both | `quiet` | `hands_ps` (rv_hands.father) | the same | no |
| 5.9 | Don standing, both | `quiet` | `hands_ps` | the same | no |
| 4.2 insert | Father's fingertip from the left edge | Fingertip in an insert: `tap_insert` v10 (the pad, the hand's back, a cuffed stub out of the frame's edge) | `canon_hands.tap_insert(k, x, y, edge, w, skin, cuff, arm)` | my own velvet quad + `hands_ps` `point_t` | **yes** |
| 4.2 insert | the Client's fist round the mug, forearm from the bottom-right edge | A glass along the forearm: `fist` (`hands_ps`), the arm the canon's tapered arm | `arm_taper.arm` (the arm, its hand by kit.HAND → `hands_ps` fist) | my own sleeve and forearm quads + `hands_ps` fist | **yes** (the arm) |
| all | Pam | `quiet` | `hands_ps` (pam_mf, people()) | the same | no |

Three misses, all from my own drawing or board v3's helper: fixed through the canon's functions in board v4 only
(rv_layouts and board v3 untouched).
