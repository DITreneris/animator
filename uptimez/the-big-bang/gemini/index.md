# The Big Bang: Gemini kit (16 Dec)

Tomas's Gemini pictures for E17 and the work frames they were painted on, kept as in the prequel's
`coming-to-the-meeting/gemini/` (a source beside the work frame it came from). Moved in from the workspace on
16 Dec (process audit, ledger 16 Dec): until then they existed only outside the repo.

**Nothing here is canon yet.** These are the blast and plate studies made before the script, out of the process
order (see [`../the-big-bang-process-v1.md`](../the-big-bang-process-v1.md) §2). They are kept so nothing is
painted twice; the script decides which of them are used.

## Work frames (what Gemini was given)

| File | Made from | For |
|---|---|---|
| `work_W_work.png`, `work_E_work.png`, `work_R_work.png`, `work_door_work.png` | E16's canon room, cameras v3 (`src/rv_set_bp.py`) | the office after the blast, one prompt per camera (16 Dec) |
| `work_cctv_16x9_work.png` | the canon 16:9 room whole | the whole-room bang as a CCTV key ([`../the-big-bang-wide-shot-v1.md`](../the-big-bang-wide-shot-v1.md)) |
| `plate_B1_work.png` | camera B1 (788, 395, 2.60), `src/bb_cams.py` | the kill: Don at the machine. **His three stages are not generated yet** |
| `plate_B2_work.png` | camera B2 (802, 330, 3.40) | the burst: the machine alone |

## His sources

| File | What | State |
|---|---|---|
| `blast_wide_src_a/b/c.jpg` | three whole-room blasts, 16:9 | picked and joined: `blast_wide_pick.png`, `blast_wide_pick_alt.png` |
| `blast_seq_src_00` … `_15.jpg` | sixteen frames of the blast, calm (15) → burst (00); the order recovered exactly against `blast_seq_order.png` | **continuity faults** found: the door's blind and push-bar change frame to frame, papers vanish at 06–05, the lamp flickers, the tape tail is charred already in 15. Usable as CCTV keys, not as a sequence |
| `b2_variant_src_1` … `_6.jpg` | six B2 variants | three matched the plate exactly, two were normalised, one (the taller machine) discarded |
| `b2_glow_src.jpg`, `b2_split_src.jpg` | the glow and the split | in the stages below; the split's gauge needle still points into green (left on purpose) |
| `b2_s5_s12_sheet_src.jpg` | an S5–S12 progression as one 2048 sheet | panels too small for plates (~480×600); regenerate full size if wanted |

## Assembled

| File | What |
|---|---|
| `b2_s1.png` … `b2_s6.png` | B2's six stages on the plate: calm → steam → smoke → column → glow and sparks → split. Control panel frozen from the calm frame so the needle and lamp stop flickering |
| `b2_stages_row.png` | the six in one row |
| `blast_seq_order.png` | the sixteen frames in order, labelled |

The white flash is done in code, not painted.

## The establishing shot (16 Dec)

Tomas's picks: the establishing shot goes **only at the start, after the invoice** (T1 hand opens → the push, the
paper falling past the 6th floor → the wide); the left neighbour is **Father's nightclub** (black facade), DOWNTIME
stays across the corner. An outside audit (8.4/10, "nothing to redraw") was triaged in the chat: geometry locked, the
invoice made readable, the smoke left to Gemini. Work frames are drawn by `src/bb_establish.py` (rebuilds them
byte-identical).

| File | What | State |
|---|---|---|
| `est_wide_work.png` | the canon bird's eye (`bld_set`, day) with Father and the Client at their T0 marks on the terrace | work frame for people, the club |
| `est_push_work.png` / `est_push_invoice_v2.png` | the push on the roof (zoom 3.4), clean / with the crumpled $80 sheet falling past the 6th floor glass | the invoice reads at 270 px as a white crumpled sheet |
| `smoke_work_push.png` | the push with **one blown pane** of the 6th floor (between two mullions, left of the men, dark, shards in the corners, soot above) | work frame for the smoke, so it has a source |
| `t0_work.png` | the terrace T0 with both men in colour | work frame for the closing shot's smoke |
| `club_wide_src_a/b/c.png` | his three paints of the nightclub (martini sign: white frame / lit purple / arched) and people around, DOWNTIME with customers | **pick pending**; the club then goes into `series/building-set.md` (S4) and `bld_set.py` |
| `bld_zoom_src.png` | his closer view of the building with the club at the left | reference |
| `smoke_push_src_1…3.png` | his first smoke paints on the push | the smoke comes from the deck behind Father, not from a window (no source); the invoice is still in frame. Redo on `smoke_work_push.png` |
| `roof_meeting_src.png` | Gemini redrew both men | **off-model** (the Client in a white shirt with a paper, Father changed): reference for the terrace only, never a source |

## The exterior smoke shot (16 Dec)

Placed **before the closing T0** (Tomas: "taip, prieš uždarymą"): aftermath → this shot → T0 "Rest in peace.".
Built as **held keys** from his 9:16 pictures ("darom jau iš to, ką turim") by `src/bb_smoke_keys.py`: each source
registered once onto `smoke_work_push.png`, and only the smoke blob that passes through the blown pane is cut out
(the men and the building stay ours; Gemini's dark hole gives way to our window).

| File | What |
|---|---|
| `smoke_video9x16_0p5s_src.png` | his 9:16 Gemini video at 0.5 s (key K1). The video's camera drifts and from ~5 s it pushes in and adds a helicopter, fire and off-model men: only this frame is used |
| `smoke_still_lean_src.png`, `smoke_still_tall_src.jpg` | his 9:16 stills (keys K3, K4) |
| `smoke_keys_sheet.png` | K0 (clean) and the three keys on our frame |
| `smoke_motion_preview_src.gif`, `smoke_dense_preview_src.gif` | his two code-drawn puff GIFs on our frame (16 frames, 10 fps, 405x720). Used for the **birth only** (Tomas: "A"): motion frames 1–2, then dense frames 2–4, then a 0.25 s dissolve into K1 |

Timing (~3.5 s): K0 held 0.4 s; the birth from his GIFs 0.5 s; dissolve into K1 0.25 s; then K1/K3/K4 boil every 6 frames while the
smoke layer grows 5 % from the window. His 16:9 video (the band x 0–1080, y 656–1264) and the mixes tried on it are
not used: the column was cut at the band's top.

## v3 (16 Dec): the smoke from his own frames

| File | What | Used |
|---|---|---|
| `window_smoke_src.gif` | his Window_smoke.gif: 80 frames, 6 s, on our push frame (diff 1.6); one smoke animation from the first puff in the window to the full column | **the exterior smoke shot** (Tomas: "taip, dūmai iš šio GIF"). Only the smoke is cut out (`gif_shot` in `src/bb_smoke_keys.py`): the GIF greys and soots the men, ours stay clean |
| `t0_smoke_01…08.png` | his 8 frames of the smoke rising behind the two men, painted on our `t0_work.png` (only the smoke differs: the men are untouched, measured) | fallback for the closing T0 (`t0_closing`: held keys, last one held) |
| `t0_smoke16_00…15.png` | his 16 frames of the same smoke as a **seamless cycle** (15→00 step = any neighbour step, measured; men untouched vs `t0_work.png`) | **the closing T0** (picked 16 Dec): each frame held 3 (~8 fps, 2 s cycle), looped as long as the lines need (`t0_loop`) |

The keys/GIF-birth mix (v2) stays as the fallback.
