# Daddy's Home, loop 1: Runway gags (ledger)

Keys: `src/dh_loop1_rw.py`. Cuts: `src/dh_loop1_pop.py`. Cap: one retake per gag, 1024 credits in all (Tomas, 23 Dec). Takes (`.mp4`) are not in git.

| Date | Gag | Take | Credits | Result |
|---|---|---|---|---|
| 23 Dec | 2 POP (7.2a'') | v1: Seedance 2.6, 720p, 4 s, first + last (`gag2_pop_*_v2.png`), audio off; 97 frames, 24 fps, 12 poses a second | 128 (spent 128 of 1024) | grid `rw_pop_v1_grid.png`. Dead still to 0.46 s; puff and jolt 0.50-0.9; filter out by the left edge at 1.33; puffs gone 1.55; note loose 0.95, down 3.2; camera within 0.1 px; letters whole. Cut: 12-32 the POP (note held on the machine from 22), 22-74 its fall as its own shot before "All clear."; only the moving parts are Runway's, the rest is our drawing |
| 23 Dec | 3 the filter lands (7.2b) | v1: the same settings, first + last (`gag3_landing_*_v2.png`); 97 frames, on ones | 128 (spent 256 of 1024) | grid `rw_land_v1_grid.png`. In from the right, one turn, hit at 0.71 s, drops gone 1.25, smile off by 0.92, streaks 1.9-3.9; $49,999 whole. Cut: every second frame to 26, then the streaks fast. The flight between gags 2 and 3 over the whole office is ours (`src/dh_loop1_flight.py`), no credits |
| 23 Dec | 4 Mom wipes (8.2'') | v1: keys v2 (Mom's other hand was still the old ball hand on the filter: Tomas caught it) | 128 (spent 384 of 1024) | FAIL, grid `rw_wipe_v1_grid.png`: "smear" in the prompt turned his whole face brown (frames 12-72); "slides down to his cheek" put her hand on his neck (40-48); his body leaned. Never write smear: say the thumb erases, the skin stays the same colour |
| 23 Dec | 4 Mom wipes (8.2'') | v2: keys v3 (`gag4_wipe_*_v3.png`: her other hand hangs, the filter on the floor), the thumb as an eraser, the hand never below his eyes | 128 (spent 512 of 1024) | PASS (Tomas: "sitas geresnis"), grid `rw_wipe_v2_grid.png`: skin clean all through, left drip gone by 28, right by 62, only her arm moves. Cut `src/dh_loop1_wipe.py`: 8-44 the rub, 48-86 under "...the CEO!" (the take low-passed: pressed lips) |
| 23 Dec | 1 the seat falls (0.2b) | v1: first + last (`gag1_opening_*_v2.png`), the same settings | 128 (spent 640 of 1024) | PASS, grid `rw_open_v1_grid.png`: still for 2.4 s (the "0.3 s" in the prompt was ignored), then the fall 58-72: two legs, two arms, the shoes up past his face; the tag swings to 88. Cut `src/dh_loop1_open.py`: 58-88; before it our own wide office and the camera going in (Tomas: "platesni kadra ir tada zoom in") |

## Loop 2

Takes are not in git either: `rw_jump_v1.mp4`, `rw_wipe2_v1.mp4` (Tomas's Runway library; task ids below).

| Date | Shot | Take | Credits | Result |
|---|---|---|---|---|
| 23 Dec | 4.2 Sofía jumps out of the throne | v1: task 449375fe-158c-4e33-b28d-eeb2f617d724, first + last (`loop2_jump_*_v1.png`), 720p, 4 s, audio off | 128 | used, grid `rw_jump_v1_grid.png`, cut `src/dh_loop2_jump.py` |
| 24 Dec | 4.0 Mom wipes the throne's arm | v1: task 2191a819-6af6-4871-88e5-513c228cb623, one frame as first and last (`loop2_wipe_work_v1.png`), 720p asked, 1080p made | 160 (128 approved) | PASS, grid `rw_wipe2_v1_grid.png`: her hand keeps its shape in every frame; she leans in at 1.75-3.3 s. Cut: frame 39 to the end, x1.25 (`src/dh_cut2.py`, colours and push `src/dh_wipe2.py`) |

Price: run `estimate_cost` with the very arguments of the take, the end frame included. With an end frame the 720p request was made, and charged, at 1080p.
