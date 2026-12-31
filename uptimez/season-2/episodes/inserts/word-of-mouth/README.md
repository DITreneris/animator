# Word of Mouth: Ruby and Mr. Vale's spin-off (UptimeZ season 2)

How a TV host and an ad man turn a falling house into money. Vertical loops, 20-50 s. **Ten films are finished (30 Dec 2026).**
New here? This page, then [`next/README.md`](next/README.md) (what comes now), then
[`concepts/wom-series-arc-concept-v2.md`](concepts/wom-series-arc-concept-v2.md) (the story).

## Finished films

| Film | Length | Master script | As filmed | Voices | Cover (picked) | Release text |
|---|---|---|---|---|---|---|
| *Get Me This Client* (#0, before E03) | 21.7 s | `wom_00_master_v1.py` (of `wom_00_cut_v5.py`) | `concepts/wom-00-get-me-this-client-concept-v1.md`, build order at its end | `voices00/` | `covers/cover_wom00_A_v2.png` | - |
| *Vote for Cain* | 23.3 s | `wom_cain_ad_v7.py` | `scripts/wom-cain-ad-script-v1.md`, last part | `voices_cain/` | `covers/cover_cain_F_v3.png` | - |
| *A Star for You* | 27.8 s | `wom_star_ad_seq.py`, then `wom_star_cut_v2.py` | `scripts/wom-star-script-v1.md`, last part | `voices_star/`, the ad's `voices_cain/` | `covers/cover_star_A_v1.png` | - |
| *Be My Guest* (after E04) | 42.4 s | `wom_guest_cut_v13.py` | `scripts/wom-don-podcast-script-v1.md`, last part ("Rebuild") | `voices_guest/`, `voices_guest_v2/` | `covers/cover_guest_B_v2.png` | - |
| *Dr. Otto* (#1, E04 to E05) | 37.9 s | `wom_01_cut_v2.py` | `scripts/wom-01-otto-script-v7.md` | `voices01/` | `covers/cover_otto_A_v1.png` | `scripts/wom-01-otto-release-v1.md` |
| *Toothgate* (#2, E05 to E06; a seamless loop) | 27.3 s | `wom_02_cut_v1.py` | `next/2-toothgate-v3.md` | `voices02/` | `covers/cover_toothgate_A_v2.png` | `scripts/wom-02-toothgate-release-v1.md` |
| *Crisis Management* (#3, E06 to E07, after *Follow the Money*; a loop) | 50.0 s | `wom_03_film_v1.py` | `next/3-crisis-management-v3.md` | `voices03/` | `covers/cover_crisis_B_v1.png` | `scripts/wom-03-crisis-management-release-v1.md` |
| *Anonymous* (Zoe; after *Follow the Money*, before *The Official Photo*; a loop) | 34.0 s | `wom_zoe_film_v1.py` | "Anonymous" below | `voices_zoe/` | `covers/cover_zoe_D_v2.png` | `scripts/wom-zoe-anonymous-release-v1.md` |
| *The Official Photo* (#4, after *Anonymous*; a loop) | 33.6 s | `wom_04_film.py`, then `wom_04_sound.py`, `wom_04_master_v1.py` | "The Official Photo" below | `voices04/` | **A2** `covers/cover_photo_A_v2.png` | `scripts/wom-04-the-official-photo-release-v1.md` |
| *Good Investment* (Dad's marionettes; after *DJ Jay 2*, before E11, proposed; a loop) | 18.5 s | `wom_puppets_film_v5.py` | "Good Investment" below | `voices_puppets/` | **A** `covers/cover_puppets_A_v1.png` | `good-investment-release.md` |
| *Vote for Her* (after *Good Investment*, proposed; a loop) | 41.0 s | `wom_vote_film_v1.py` | "Vote for Her" below | `voices_vote/` | **A** `covers/cover_vote_A_v2.png` | `vote-for-her-release.md` |

The films are not in git. Render with `RW=/tmp/rw E02_CUT=<E02 rough cut v15.mp4>` and an output name, one at a time; `FULL=1` gives 1080 for *Dr. Otto*. Each script's
first lines say how. `board/` is made by scripts and is not in git either.

## Next films, in order

*Crisis Management* → *Anonymous* (finished) → *BAGELS* (after E08, `scripts/wom-03-bagels-script-v1.md`) → *The Official Photo* (finished) → *The Fifth Floor* (with *At Three*) →
*The Wrong Floor* (after E18). Plans, state and what blocks each: [`next/README.md`](next/README.md).

*Flora*, *Golden Lion*, *Found.*, *Lucky Cat* are Vale's other clients: scripts v1 in `scripts/`, no date.

## The shelf: look here before drawing or ordering

Paths from `uptimez/season-2/`; the last four rows are in this folder.

| Where | What |
|---|---|
| `runway/reusable/README.md` | every Runway clip with sizes and frames: the bagel sale (Tomas: the zoomed version is for the end of the season), Otto's mouth, Ruby's microphone, Suzan's walk |
| `characters/ruby_library/runway/` | Ruby on the phone with a lipstick |
| `characters/new_faces_library/` | Vale, Otto, Benny, Flora: poses and heads |
| `characters/politician/SOT_politician_v2.png`, `characters/politician-family-v1.md` | Mike Cain and his family |
| DITreneris/uptimez, `docs/reuse-dr-otto-v1.md` | the reusables of *Dr. Otto* |
| `wom_01_alive.py` | moves parts of a finished drawing: heads, lamp, fingers, pupils, blinks |
| `wom_edit_machine.py` | Vale's editing machine |
| `runway_cain/README.md` | Mike burning (clear ground, also a loop), the water, the hand, the kiss |
| `music/vote_for_cain_A.mp3` | the campaign's music; Vale's podcast theme is `location-pack/vale/music/vale_podcast_theme.mp3` in the season folder |

## Voices (Kokoro, picked by Tomas)

Vale `bm_george` · Ruby `af_sarah` · Otto `am_puck` · Benny `im_nicola` · Mike Cain `am_michael` · Suzan `ef_dora`.
Don is `am_onyx`, Father is voice B of `uptimez/src/dh_voices.py`, the Client comes from `episodes/01-breaking/e01_voices.py`. Zoe `af_nova` (Tomas, 28 Dec). **None yet:** Flora.
Speeds are in `wom_01_voices.py`, `wom_star_voices.py`, `wom_guest_voices_v2.py`, `wom_cain_ad_v2.py`.

## Sets (from `uptimez/season-2/`)

| Place | Where |
|---|---|
| Vale's podcast and living room, 2nd floor | `location-pack/vale/`, rules in `vale-studio-grill-v1.md` there |
| Otto's surgery and front room, ground floor | `location-pack/dentist/`; the surgery as redrawn for the film: `wom_01_surgery_v1.py` here |
| Benny's kiosk | `kiosk-pay-library/README.md` |
| The Cains' flat, 5th floor | `location-pack/politician-flat/` (work frame only) |

## Rules

1. Read `uptimez/CLAUDE.md`, then `uptimez/season-2/secrets-ledger-v1.md`. **The Client never learns that Ruby does not love him.** The bomb is ledger row **S16** (S14 before 26 Dec).
2. The opening and the cutting change with every film (Tomas: not templated). First joke physical, by 0:01. The last picture leads into the first.
3. LIVE (studio, TV, call) speaks in the show's caption; rooms and streets in bubbles with tails.
4. *Ruby TV* is a different line (`uptimez/season-2/ruby-tv/README.md`): it never leaves the broadcast.
5. Covers: `docs/rules-covers.md`. Loops: `docs/rules-loops.md` (both from the repo's root).

## Planning pages still in use

| Page | What |
|---|---|
| `wom-process-v1.md` | state of the six v1 scripts, clashes, shared parts; the rest is history |
| `wom-canon-review-v1.md` | those scripts against the canon, with Tomas's answers |
| `wom_scenes.py` + `wom_build.py` | the one source of the v1 scripts, `wom-lines-v1.md` and `wom-orders-v1.md`; change it there, never in the pages |

## History (kept, do not build from it)

| Page | Replaced by |
|---|---|
| `word-of-mouth-concept-v1.md`, `word-of-mouth-concept-v2.md`, `word-of-mouth-script-v1.md`, `concepts/wom-01-otto-concept-v1.md`, `scripts/wom-01-otto-script-v1.md` to `v6` | `scripts/wom-01-otto-script-v7.md` (its rebuild still points to v6) |
| `word-of-mouth-spinoff-v1.md` (the eight-beat skeleton) | loosened by rule 2; still behind *Flora* to *Lucky Cat* |
| `concepts/wom-house-arc-concept-v1.md` | `concepts/wom-series-arc-concept-v2.md` |
| `scripts/wom-02-toothgate-script-v1.md`, `scripts/wom-03-crisis-management-script-v1.md` | the plans in `next/` |
| `scripts/wom-suzan-morning-script-v1.md` | *Ruby TV* 2: `ruby-tv/02-suzan/suzan-script-v2.md` in the season folder |
| `wom_board_v1.py`, `wom_01_board_v2.py` to `v4`, `wom_01_rough_v1.py`, `wom_01_cut_v1.py` | `wom_01_cut_v2.py` (it still imports `wom_01_board_v4.py` to `v6`: keep them) |
| `wom_sting_v1.py` | nothing: no finished film uses it |
| lower versions of the other films' `*_cut_*`, `*_board_*`, `wom_cain_ad_*` and covers | the finished films' rows; newer scripts import older ones, so **delete none** |

## Toothgate (Word of Mouth #2): how to rebuild the film
`FINAL=1 RW=... E02_CUT=... KOKORO_DIR=... python3 wom_02_cut_v1.py <out.mp4>` (1080x1920, 819 frames, 27.3 s, a seamless loop; without `FINAL` 720p). `sheet <frame> ...` draws stills, `sound` only the wav. Voices: `wom_02_voices.py`, then `wom_02_picked.py` (always after it). Parts: `wom_02_board_v4.py` the kiosk, `wom_02_ruby.py` Ruby from library pose R01, `wom_02_bite.py` the bite and the gap in his teeth. All decisions: `next/2-toothgate-v3.md`.

## Crisis Management (Word of Mouth #3): how to rebuild the film
`CLIP=<frames> KOKORO_DIR=... python3 wom_03_film_v1.py part <a> <b> <dir>` draws frames a to b-1 (1080x1920, 1500 frames, 50.0 s; `W540=1` half size), `sound <out.wav>` the mix; then ffmpeg as in `next/3-crisis-management-v3.md`. **Draw 1070 to 1499 in one run**: Cain's TV keeps the last picture of Vale it was given.
Not in git (`*.mp4`): `gemini_clips/49d_ceiling_1.mp4` (Tomas's Gemini clip of the ceiling, `gemini_generated_video_9807a0cd.mp4`; CLIP is its frames as files, the sound uses it too) and `Toothgate_1080.mp4` (TOOTH, the bite's sound).
Parts: `wom_03_times.py` every time in the film, `wom_03_life_v1.py` breath, blinks and one move per line, `wom_03_wig_v1.py` Cain's wig, `wom_03_day_v1.py` day to evening, `wom_03_hello_v1.py` Benny's wave, `wom_03_guest_v1.py` his introduction, `wom_03_loop_v1.py` the ending, `wom_03_sound_v1.py` the sound, `wom_03_board_v1.py` and `wom_03_props_v1.py` the pictures under all of it.

## Anonymous (Zoe): how to rebuild the film
The story: Ruby's show promises a scandal, a politician for sale. Zoe photographed Cain with the bag at the bagel kiosk (0 views) and sold the picture to Ruby at DOWNTIME. On air only her eyes are hidden; Ruby thanks her by name. Cain asks at home who she is; Suzan and the boy know and say nothing. "I know who he is. And I'll tell you on the next show!"

1. `python3 wom_zoe_clips.py <folder with the clips>` makes `wom_zoe/ruby_green/` and `wom_zoe/cain_clip/` from Tomas's four Gemini clips (not in git: `gemini_generated_video_9dbcb6e8`, `fe06abb5`, `0fe90b87`, `4bb79d85.mp4`).
2. `CLIP=<frames> KOKORO_DIR=... python3 wom_zoe_film_v1.py part <a> <b> <dir>` draws frames a to b-1 (1080x1920, 1019 frames; `W540=1` half size), `sound <out.wav>` the mix; then ffmpeg, +9.5 dB with a limiter at 0.76.
   It needs the same surroundings as *Crisis Management*: its `CLIP` frames, `RW`, the canon repo beside this one, and `board/` made by the older scripts. The stills come from `wom_04_board_v1.py` and `wom04/`, the paused *Official Photo*: keep them.
3. Cover: `cover_zoe_v2.py` (it uses `cover_zoe_v1.py`, the three first ideas).

Parts: `wom_zoe_board_v1.py` the stills, `wom_zoe_studio_v1.py` Zoe in the armchair, `wom_zoe_voices.py` the voices, `wom_zoe_green.py` Ruby's R01 on green for the next clip, `wom_zoe_plate.py` the empty studio. Pictures in `wom_zoe/`: `kiosk/`, `studio/`, `shrug/`, `family/` (Gemini drawings), `handover/` (Tomas's clip of the DOWNTIME scene).
**Reusable:** `ruby_green_poses_tomas.jpg` and the clip method (`docs/rules-motion.md` 5g), Zoe in the armchair, the Cains at breakfast.
**Known:** M4 fails one shot, "Who is he?" (17.1–18.3 s: the mouth and the camera only); the film as a whole acts 48 %. Approved by Tomas 29 Dec 07:35, before that gate was run. Zoe's "I don't know." has held, drawn mouths (27 % in M3).

## The Official Photo (Word of Mouth #4): how to rebuild the film
The story as filmed (it replaces the plans in `next/4-the-photo-*`): Ruby, close: "This politician took the money. His name? After the break." On the photo a man with a bag; in front of it the same man, Mike Cain, with the same bag. "That's not me!" (the wig hops: it does only when he lies) "Clear my name, Vale!" "OK." Vale paints over the suit without looking: "Too red." "Too blue." "Not the hair!" "Something forgettable.": his own scarf. "Nice wig." "It's REAL!": the wig flies onto Vale. Bald Cain pushes the bag to him and slips away. LIVE: "His name is... Mr. Vale?!" "Obviously." The camera goes into Ruby, and she begins again.

| Step | Command (in this folder) |
|---|---|
| 1. Clips to frames | Tomas's three Gemini clips, not in git, as `%04d.png`: Vale 54b in `/tmp/v54/f`, Cain 54c in `/tmp/v54c/f`, bald Cain with the bag 54d in `/tmp/v54d/f` (`gemini_generated_video_fa718e93`, `_f5977316`, `_3ba6678d.mp4`); orders and results in `../../../gemini-orders/50_official_photo.txt` |
| 1b. Ruby | Tomas's clip `gemini_generated_video_ff3d4ba3.mp4` (not in git) as `%04d.png`, then `python3 wom_zoe_ruby_sleeves.py <those frames> wom_zoe/ruby_clip 15 108`: her canon short sleeves; without `wom_zoe/ruby_clip/` the film does not start |
| 2. Voices | `wom_04_voices.py`, `wom_04_phones.py`; the wavs in `voices04/` are the picked ones |
| 3. Pictures | `CLIP=<Crisis Management clip frames> python3 wom_04_film.py`: 805 frames, 24 fps, in `/tmp/v54/film`; `--only 10,11` some of them; `JOBS=1` if memory runs out |
| 4. Sound | `MUSIC=both python3 wom_04_sound.py DRAFT.mp4` |
| 5. Final | `python3 wom_04_film.py --master`, `python3 wom_04_master_v1.py OUT.mp4`: 1080x1920, 30 fps, 1008 frames |
| 6. Covers | `cover_photo_v1.py` (the wig raised), `cover_photo_v2.py` (the wig off); first `wom_00_ruby_v1.py` and `wom_00_ruby_v2.py`, which make `board/ruby/` (not in git) |

Parts: `wom_04_mouths.py` a mouth for every sound from the clips' own frames, `wom_04_dive.py` the camera into and out of Ruby, `wom_04_hop.py` the wig, `wom_04_strip.py` the news strip and LIVE, `wom_04_scene.py` and `wom_04_vale_*.py` the painting shot, `wom_04_bag_clip.py` the bag, `wom_04_open.py` the room with the TV.
**Reusable:** clip 54d, bald Cain pushes a bag and slips away (good frames 1–36, 40–60, 98–127, 146–160; between them the arms and the bag grow); Vale paints (54b); Cain frightened, relieved, offended, his wig flies off, bald (54c); `wom_04_mouths.py` as a method (`docs/rules-lipsync.md` 3c).
**Known:** `tools/animation_check.py` ends in FAIL: F2 on bubbles and the wig's flight (opened, no fault), M3 on 2 of 14 lines only at 30 fps, M4 on 1.2–3.5 s (Ruby talks small, Cain starts). Not tested on anyone who has not seen it.

## Good Investment (Dad's marionettes): how to rebuild the film
`./build_puppets.sh <clips folder> <uptimez checkout> <out.mp4>` (about 4 minutes; the clips' names are in its head, they are not in git). The film is a stack: `wom_puppets_draft_v1.py` (the opening) -> `_film_v2` (the shaking, the loop through the television) -> `_v3` (the quicker table) -> `_v4` (clip 57's arm, our coffee clip, wide television pictures, bubbles) -> `_v5` (the blows, "Good investment.", the sounds); run only v5, keep all five. `wom_tv_wide.py`: Jay's and Sofia's vertical films on a 16:9 television. `wom_jay_studio_wide.py`: Jay's studio as a wide picture, any scale.
Covers: `python3 cover_puppets_v1.py <uptimez checkout>` after the build (it reads clip 55b's frames in /tmp/m/a). Voices: `wom_jay_shouts.py`, `wom_father_orders.py`, `wom_good_investment.py` (Kokoro); the takes in use are in `voices_puppets/`.
Checked: motion gate (acting 69 %), loop gate, bubbles, words heard by Whisper; "Two." under Sofia's song is heard only in part of the windows. The sounds are made by code. Not tested on viewers.

## Vote for Her (Dad pays, the people vote): how to rebuild the film
`./build_vote.sh <uptimez checkout> <Bug_in_My_Sobriety_FINAL_1080.mp4> <work folder> <out.mp4>`; `COVERS=1` gives the covers. The five takes (Dad's palm and cigar, his growing money, Zoe in the wind, Zoe pours, Vale's fingers) are in the uptimez gag library; until uptimez branch `reuse-vote-for-her` is merged, use that branch. Sofía's clip is not in git, its own folder makes it.
Parts: `wom_vote_sofia.py` Sofía's frames in her own rig (gag, song, talk, look), `wom_vote_fan_test.py` the fan and the key of Zoe's take, `wom_vote_robot.py` the humming robot, `wom_vote_robot_clean.py` its cleaned takes, `wom_vote_voices.py` the voices, `wom_vote_lips.py` their mouths, `vote_parts/` the ready backgrounds and faces, `voices_vote/fan.wav` the motor. Orders: `gemini-orders/s2-vote/` 59-63.
**Reusable:** see uptimez `docs/reuse-vote-for-her-v1.md`, also for what the film did not use.
**Known:** Dad's clip has one good hand on frames 1-18 and 62-121 only. The sounds are made by code. Not tested on viewers.
