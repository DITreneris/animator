# Picture v6

`bp_pic_v6.mp4` is 400 s, 12000 frames, 1920×1080. md5 `60a2e935d7027eb329bae3b38fff9072`.
`bp_pic_v6_nonight.mp4` is 360 s, 10800 frames. md5 `9c3d1a99671bb3700bcd88f5f4574afa`.
This is the one picture past the budget in `rough/bp_one_picture.md`. The budget stays five. v1–v5 stay. `bp_pic_v5.mp4` is still `91889e7a1ed4d8a62e42239fc14cc19a` and the no-night is still `3fcec6b6bda3f4526913424c40ca0daf`. The watched cut stays v5 until this film is watched. `bp_sound_v5` was not mixed on. The four locked stills stayed `25111ff3`, `da34775d`, `0a25fcc6`, `31e044d8`.

Re-rendered the same evening, before the watch. The first files hopped the body by a step. These ease.

## What changed

Times are a copy of `bp_pic_v5_timing.json` into `bp_pic_v6_timing.json`, picture name `bp_pic_v6`. `write_timing()` was not called.

`WALK_LEG` is on only inside `_Look` for version 6. Shot 01 and shot 04, the first 90 frames, draw `bp_leg_side.front` for the Client. The body follows `_walk_x`. The stance ankle stays on the mid-step plant. The swing foot travels to the next plant. The hip drops only when that stance leg would pass the bones. Arrival starts at x 48. The step back starts at 132 and walks toward the door (`forward=-1`). The hold is still `stand` at x 132. The face is the room face, including the pocket strip.

## Gates

`python bp_picture.py walk` exits 0.

Arrive, one plant, contact frame 0 and up frame 41: stance sole raster x 135, then 135.
Step back, contact frame 0 and up frame 66: sole x 225, then 225.
Arrival frames 41–42, the jacket moves 1.5 world px. Step-back frames 66–67, it moves 0.5.
Footfall, the arriving swing sole and the new stance sole: arrive frames 41–42 differ by 1 raster px, step-back frames 66–67 differ by 1.

The pass frames are `rough_work/pic_v6/bp_walk_arrive_mid.png` and `bp_walk_back_mid.png`, opened beside `rough_work/pic_legs/bp_leg_client_front_02.png`. One foot lifted, sole on the floor, hips under the jacket, pocket strip on the jacket. The contact frames are `bp_walk_arrive_contact.png` and `bp_walk_back_contact.png`.

Flag off, shot 01 frame 45 against the frame taken from `bp_pic_v5.mp4`: mean absolute error 2.22.
Bubbles 43 of 43 and 37 of 37. An existing `bp_pic_v5.mp4` is still refused. Version 7 is refused.

## Watch

Fail, 28 Nov 2026. The four frames were opened beside `rough_work/pic_legs/bp_leg_client_front_00.png` and `bp_leg_client_front_02.png`. The watched cut stays `bp_pic_v5`. Nothing was rendered.

Shot 01, `bp_walk_arrive_mid.png`. One boot's sole is on the beige floor. The other boot is above that line, on the mat. The hips sit under the jacket. `bp_walk_arrive_contact.png` has both soles on the floor.

Shot 04, `bp_walk_back_mid.png`. Both boot soles sit on the beige floor, raster y 908. The feet are apart. Neither boot is up. `bp_walk_back_contact.png` also has both soles on the floor, closer together. The signed pass, `bp_leg_client_front_02.png`, lifts one foot. This frame does not.

The gate's stance numbers stay: arrive sole x 135 then 135, step-back 225 then 225. The miss is the swing foot on shot 04, not a slide of the stance foot.

## Pass still

29 Nov 2026. `rough_work/pic_v6/bp_walk_back_pass.png`, frame 49, the same pass `_pass_pair` already used. `BACK_PASS_LIFT` is 0.15 of the hip, on top of the signed −0.10. It is 0 at the down edge of the pass, full from the middle of the pass through frame 49, and it eases off across the up pose so the landing is the signed sole. The swing sole and the ankle rise together. The stance sole stays on the floor, raster x 225. The swing sole is raster y 861 and the stance sole is y 908, 47 px of clearance. The swing boot sits on the mat. The stance boot is on the beige. The hips sit under the jacket. Opened beside `bp_leg_client_front_02.png`. Shot 01 was not redrawn. `python bp_picture.py walk` keeps an existing `bp_walk_back_mid.png`. That file stayed `4f4dca3a`. The signed pass stayed `c9271f28`. `back` exits 1 if the swing sole is not at least 30 px above the stance sole. No picture was rendered.
