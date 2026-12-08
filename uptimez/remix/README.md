# UptimeZ remixes

Short films cut from the public episodes (1–11 and Office Noir 1–3) without redrawing anything. The approved films stay frozen: a remix only cuts, crops, zooms and frames them.

## Films (8 Dec 2026)

| Film | Built by | Length | Notes |
|---|---|---|---|
| **0:01** v4 | `remix.py clips_v1.csv … --sign` | 16.8 s | Eleven opening physical jokes back to back (ep1, 3–11, Noir 3), then the sign-off |
| **Meet the staff** v3 (A) | `staff_v2.py A` | 27.4 s | Canon office opening, six badges; the robot voice reads each name and line over *Minutes Until Monday* with stop-time rests |
| **Meet the staff, trailer** v1 | `staff_trailer.py` | 27.4 s | *Zero Documentation* narrates; quick shots with a 5.5° dutch angle cut on the beat, title slam, badges with stamp and bling |
| **APPROVED.** v1 | `approved.py` | 17.8 s | Six "Human approval required." → "Approved." pairs (ep10, 11 ×2, 4, Noir 3 ×2), each shorter; punch-in on the answer, a red stamp that flashes and goes, a small shake, the last one drains to grey; light film grain; no episode captions |
| Covers | `covers.py` | | One per film, 1080×1920 |

Renders and covers are not committed (series rule since 24 Nov); the scripts rebuild them.

## Pieces

- `clips_v1.csv`: the clip index for 0:01 (episode, source, in/out in seconds, who, tag, public). `$CACHE` in a path is the folder of the 1080 finals (default `/tmp/finals`).
- `staff_v1.csv`: the six badge clips of Meet the staff v1 (superseded by `staff_v2.CAST`).
- `remix.py`: cut list → 9:16 film. Top caption or `--layout file`, `--vo` robot takes, `--sign` for the sign-off. Ends with `check()`.
- `staff_frame.py`: badge, stamp, bling, title plates and the sign-off plate, drawn with `src/brand.py` (navy, green, the lockup and its tagline).
- `staff_v2.py`: Meet the staff A and B, the shared sign-off (`SIGN`, `sign_part`).
- `staff_trailer.py`: the trailer cut.
- `approved.py`: APPROVED. (the pairs, punch-in centres and stamp places are at the top).
- `covers.py`: the four covers.

## The sign-off (every remix)

The last sung line of *Zero Documentation* ("uptime ninety-nine point nine", song 146.35–150.0 s, the song's own stop), the canon office (`bp_still_s0` drawn by `bp_frame.paint` at a larger scale), the lockup with "99.9% uptime. 0% findability.", and a snap zoom to the 0 FOUND poster on the hit. The song's stop is the cut back to frame 0.

## Checks (`remix.check`)

Fails the build on any of:

- a stray shot of one or two frames at a cut (declared camera moves are exempt);
- silence longer than the film allows (0.25 s, or 0.6 s for the stop-time rests), the seam included;
- picture and sound lengths that differ by 0.05 s or more. 0:01 v2 and v3 shipped with sound 1.1 s short; this check came after that.

## Inputs not in the repo

- `/tmp/finals`: 1080 masters of ep9 (v22 with sound), ep10 v38, ep11 v31.
- The two songs (`MUSIC_A`, `MUSIC_B`) and the robot takes (`VO`, voice B via `sound_bc.robot`).
- `ROOM` and `ROOM_HI`: `bp_still_s0` re-rendered at 1920 and 3072 px high.

Ep3, 4, 5, 7, 8 and Noir 3 are upscaled from their 540 releases until 1080 copies are found.
