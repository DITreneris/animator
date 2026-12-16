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
