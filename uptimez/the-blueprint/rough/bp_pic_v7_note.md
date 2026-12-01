# Picture v7

`bp_pic_v7.mp4` is 400 s, 12000 frames, 1920×1080. md5 `05d77a3bf64b479a2a66f68730aa8cf7`.
`bp_pic_v7_nonight.mp4` is 360 s, 10800 frames. md5 `a59cd05162a8f47ff1fcf4e99819b02e`.
The reason is `rough/bp_pic_v7.md`. The budget stays five. v1–v6 stay. `bp_pic_v5.mp4` is still `91889e7a1ed4d8a62e42239fc14cc19a`. `bp_pic_v6.mp4` is still `60a2e935d7027eb329bae3b38fff9072`. The watch below passed. The watched cut is `bp_pic_v7`. `bp_sound_v5` was not mixed on. The four locked stills stayed `25111ff3`, `da34775d`, `0a25fcc6`, `31e044d8`.

## What changed

Times are a copy of `bp_pic_v6_timing.json` into `bp_pic_v7_timing.json`, picture name `bp_pic_v7`. `write_timing()` was not called.

`WALK_LEG` is on only inside `_Look` for version 7. The step back adds `BACK_PASS_LIFT`, 0.15 of the hip, on top of the signed pass. It is 0 at the down edge, full from the middle of the pass through frame 49, and it eases off across the up pose. Arrival does not use it. The signed cycle is not changed.

## Strip

Shot 04, step 0, before the render. `python bp_picture.py strip` exited 0.

Contact frame 0, gap 0. Last down frame 33, gap 0. First pass frame 34, gap 21. Frame 49, gap 47, stance sole x 225. First up frame 50, gap 50. Landing frame 66, gap 23, stance sole x 225.

`bp_walk_back_pass.png` stayed `1b16ebaa`. `bp_walk_back_mid.png` stayed `4f4dca3a`. The signed pass stayed `c9271f28`.

## This film

Shot 04 local frame 49 is absolute frame 2449 of the full cut. `rough_work/pic_v7/bp_v7_shot04_f49.png`. The line on that frame is FIRST CUSTOMER. The swing boot is x 175–199, sole y 861. The stance boot is x 212–238, sole y 907. The gap is 46. Raster x 225 is in the stance boot. Bubbles 43 of 43 and 37 of 37. Version 8 is refused. `bp_pic_v6` is refused. An existing `bp_pic_v5.mp4` is still refused.

## Watch

Pass, 29 Nov 2026. The leg job is `front`. This frame draws `bp_leg_side` with `BACK_PASS_LIFT` on the step back. `on4_scenes.stepped` was not called.

Absolute frame 2449 was taken again from `bp_pic_v7.mp4`. The grab matched `rough_work/pic_v7/bp_v7_shot04_f49.png` (`a7c0795df094a261796039c1aa3d647c`). The temporary file was removed. Opened beside `rough_work/pic_v6/bp_walk_back_pass.png` and `rough_work/pic_legs/bp_leg_client_front_02.png`.

The film swing sole is raster y 861, x 175–199, over the dark mat. The stance sole is y 907, x 212–238, on the beige. The gap is 46. Raster x 225 is inside the stance boot. One boot is up.

The pass still is the same pose. Its swing sole is y 861, x 174–200. Its stance sole is y 908, x 212–237. The gap is 47. The stance sole is 1 px lower than the film. The signed front pass lifts one foot and sits lower. This picture is allowed to sit higher.

| Check | Result | Evidence |
|---|---|---|
| Swing sole | ok | shot 04, frame 2449, `bp_v7_shot04_f49.png`, y 861, x 175–199, gap 46 |
| Stance sole | ok | x 225 inside x 212–238, sole y 907, on the beige |
| Pass still | ok | `bp_walk_back_pass.png`, swing y 861, stance y 908, gap 47 |
| Locks | ok | v5 overwrite refused, v6 `refused 6`, v7 overwrite refused, v8 `refused 8` |

v6 is refused by the budget line, before the existing-file check. `walk` treats `refused 6` as the refusal. v5 is `refusing to overwrite bp_pic_v5.mp4`. v7 is `refusing to overwrite bp_pic_v7.mp4`. Version 8 is `refused 8`.

`bp_pic_v5` stayed `91889e7a1ed4d8a62e42239fc14cc19a`. `bp_pic_v6` stayed `60a2e935d7027eb329bae3b38fff9072`. The pass still stayed `1b16ebaa`. `bp_walk_back_mid.png` stayed `4f4dca3a`. The signed pass stayed `c9271f28`. The four locked stills stayed `25111ff3`, `da34775d`, `0a25fcc6`, `31e044d8`. The watched cut is `bp_pic_v7`. `bp_sound_v5` is not mixed on. The slide plant is not built. Version 8 stays refused.
