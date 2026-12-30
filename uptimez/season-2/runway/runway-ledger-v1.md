# Season 2 · Runway ledger v1 (20 Dec 2026)

Takes made from `../runway-pack-v1.md`, in Tomas's Chrome (Runway Tool, Seedance 2.6, 720p, 4 s, native audio off,
128 credits each; every spend on Tomas's yes with the price). Grids: frames every 0.4 s. mp4 takes and cuts are not
committed (rebuild the cuts from the take files with the commands below).

| Shot | Keys | Take | What happens | Used | Credits left |
|---|---|---|---|---|---|
| P5 Pam fires the extinguisher | `p5_key_gemini_v1.png` (Gemini, from the I10 sheet cell; first frame only) | v1 `rw_p5_v1_grid.png` | 0.9 s the jet; 1.2–3.4 s foam on Ruby's head; drips on the skirt | as is (Tomas: "naudojam, padarysim dekoracijas"); E01 0:01; studio dressing later in code. Not a flat plate: E03 needs its own key (+128) | 6,545 |
| P4 the Client fixes the remote | `../split/gemini/p4_key_gemini_v1.png` (IK work frame `p4_work_v3.png` + hand examples, Gemini) | v1 `rw_p4_v1_grid.png` | 0.6–1.8 s the right hand flattens over the handle (fail); 2.4–2.8 s the lid shuts; 3 s the screwdriver away | cut 2.0–3.2 s at 1x (`p4_cut_v1_strip.png`); the TV picture returns in code at 0.7 s of the cut | 6,283 (134 left the balance between P5 and P4 outside this session) |
| P3a Ruby laughs | R01 first = last (Ruby library) | v1 `rw_p3a_v1_grid.png` | 0.8–2.8 s the laugh, back to R01 | loop: frames 0–95 (the last frame is R01 again); seam diff 7/765 | 6,155 |
| P3b Ruby sips | R14 first = last | v1 `rw_p3b_v1_grid.png` | 1.2–2.8 s the mug at her chest, a closed smile; 3.6 s sipping again | loop as P3a; seam 7/765 | 6,027 |
| P3c Ruby to a guest | R01 first, R02 last | v1 `rw_p3c_v1_grid.png` | 1.6–2.4 s the arm out (small overshoot), 2.8 s R02 | full take; R02's Gemini pendant pops in at 1.6 s: removed per frame (`p3c_pendant_fix.py`, `p3c_v1b_neck.png`) | 5,899 |

Total today: 640 credits (P5, P4, P3a, P3b, P3c).

## The TV loops

`tv_loop_comp.py <loop.mp4> <out.mp4> [office|office_gemini] [crop_y]`: the set drawn with a black and a white TV
picture, each loop frame laid in by out = black + (white - black) x picture (bezel and sheen exact). Crops from the
1080x1920 loop: P3a 40 (hair to chin), P3b 150 (the mug). Stills: `office_tv_p3ab_stills.png`.

## Rebuild the cuts

    ffmpeg -ss 2.0 -i <P4 take> -t 1.2 -vf "scale=1080:1920:flags=lanczos,fps=30" ... p4_cut_v1_1080.mp4
    ffmpeg -i <P3a take> -vf "trim=end_frame=96,setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30" ... p3a_loop_v1_1080.mp4
    python3 p3c_pendant_fix.py <P3c take> p3c_v1b_1080.mp4

## P5 in the studio (20 Dec, Tomas "good!")

`p5_redress.py <P5 take> <out.mp4> [still]`: the take is the master (Tomas: "mums reikia derintis prie šito"). Its
flat cream wall and floor are found per frame by a flood fill from the frame edges, bounded by the ink outlines, and
replaced by the studio plate (`../split/studio_downtime_s2.py`, variant C, no furniture) with the v3 rug under the
take's furniture (its own soft shadows land on it). The news screen shows UptimeZ HQ (the canon building, day, roof
terrace and top floors: `studio_downtime_s2.uptimez_hq`; Tomas: "TV kadras turi rodyti kažką iš UptimeZ").
Stills: `p5_studio_v1_trio.png`, `p5_studio_v2_f0.png`. The scene needs nothing more (Tomas).

## E02 *Risen*, the two studio gags (22 Dec 2026)

| Take | Keys | Model | Credits | What happens | Used |
|---|---|---|---|---|---|
| R1 the squeal | 29-3 → 29-4 (`e02-gags/`) | Seedance 2.6, 720p, 4 s, no audio | 128 | still to 0.9 s, blast at 1.0 s, hair back to the end; thin wind lines from Don's face, taken out in `seq.py` | 0.5–2.5 s (script v4, 1a) |
| R2 the backdrop | 29-1 → 29-5 | the same, 5 s | 160 | wobble 0.5 s, fall 1.75–2.4 s, dust to 3.3 s, hold | 0–4.0 s (7a) |

288 credits. Nano Banana 3 in Runway refused the open vest (third-party filter, refunded); redrawn in `vest.py`. The halo is
our own layer over both takes (E2-58). The takes themselves are in Tomas's Runway, not in the repo.

## P1 the signature (reusable, `reusable/sign-and-pen/`) — 23 Dec

| Take | Keys | Prompt | Credits | Result |
|---|---|---|---|---|
| p1 v1 | first `p1_first.jpg` (49_take1 with the ink taken off, `keys_v1.py`), last `p1_last.jpg` (Gemini order 49 take 1) | flourish signed left to right from 0.8 s, pen stops 3.2 s; seedance-2.6, 4 s, 720p, 9:16, no audio | 128 (Tomas "paleisk"; 2728 before) | task fdc6ffea-90ea-4fb6-8e43-afbb0b005e22, `p1_take_v1.mp4` (720x1280, 24 fps, 4.04 s), grid `rw_p1_v1_grid.png`: 0-0.8 s hold, 0.8-1.4 the pen moves to the line's left end, 1.45-2.85 the flourish left to right with the ink behind the tip, 2.85-4.0 hold; five fingers and the pen in every frame. Used: E04 7.2 (`e04_client_sign_cut_v1.py`, 1.45-2.85 s sped to 1.0 s) |

## P10 — pen handover (reusable, E04 7.1)

- Take p10 v1, 23 Dec, 128 credits, task `2120099d-256a-4da4-8ecd-52753f58dad4`.
- seedance-2.6, 4 s, 720p, 9:16, no audio. First = Gemini order 50 (`reusable/sign-and-pen/p10_first.jpg`, Runway `take_0.jpeg`, asset e0f3ad89); last = `48_take1` (`p10_last.jpg`, asset 6ab62f5e).
- Prompt: Client keeps looking up at the TV; ~1 s near hand leaves armrest, reaches blind; ~2 s fingers close on the pen's upper part; Don still, smiling; from 2.5 s hold.
- Result (read from grid `reusable/sign-and-pen/rw_p10_v1_grid.png` and full-size crops at 1.0/1.4/1.8/2.2/2.6 s): OK. 0–0.5 s hold; 0.5–1.2 s the near hand leaves the armrest and reaches blind (eyes stay on the TV); 1.6–1.9 s fingers close round the pen's upper part, Don holds the lower end; from ~2.4 s still. One hand per arm, no new people.
- Watch: frame 0 is framed a touch wider than frame 1 (jump 12.5 vs ~0.5 mean); the last 4 frames (93–96) snap toward the end key. Use frames 1–92 (0.04–3.83 s). File `reusable/sign-and-pen/p10_take_v1.mp4` (not committed).
