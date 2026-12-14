# Happy Compliance v12: gates on the rough cut (stage 7)

File: `uptimez_xmas_anim_v12.mp4`, 540×960, 30 fps, 1003 frames (33.43 s). Built by `src/hc_film.py frames`
(picture) and `src/sound_hc_v12.py takes|mix` (sound); timings and per-frame faults in `src/hc_film_timing.json`.
14 Dec.

| Gate | Result | Evidence |
|---|---|---|
| Frame count after muxing | PASS | ffprobe: 1003 read, 1003 declared |
| Loudness | PASS | −15.3 LUFS integrated, true peak −2.3 dBFS (limiter at 4× then loudnorm, measured on the AAC) |
| motion_gate M1 holds | PASS | longest still run 29 frames at 11.30 s (limit 30); breathing, blinks (shots 3, 7, 19), the handover's three steps (17) |
| motion_gate M2 silence | PASS | quietest window −45 dB (room tone and the bed run through) |
| motion_gate M3 mouths | PASS | all ten lines 75–100 % (boxes from the faces as drawn, `hc_film_timing.json` heads) |
| loop_gate L3 frame 0, L4 tail, L6 file | PASS | |
| loop_gate L5 sound (F4) | PASS | wrap step 0.0009, the last 0.3 s +1.2 dB over the film: the bed and the bar's whoosh run round the seam |
| loop_gate L1 seam | FAIL, declared | the join is a cut (robot by the tree → Don in the doorway): 46.0 against the film's own worst cut 45.9. The seam is a cut by design (shot list, D-choices); the bar's flight carries it (exit left edge, entry right edge, the same direction) |
| loop_gate `--validate` | gate gap | the planted 1 s fade is not caught by L5 on this film (its tail threshold −18 dB; a linear 1 s fade leaves the last 0.3 s at about −15 dB). A tool fault, reported, not fixed here |
| speech_gate (every bubble frame) | PASS | 0 faults. Each line's box is placed on the still pose and kept for the whole line, 6 px further from the tip (the talking bob moves the face ~4 px) |
| Dead zones (faces) | PASS but shot 9 | the robot's face crosses the rail while it rolls in from the right, frames 369–384 (0.5 s, an entrance). Declared |
| Hands and arms | PASS with the listed exceptions | Don's razor arm 22°, his clutch 65–66°, raised arm 60–71°; robot arms 150–180°; Sofía's reach 156° (shot list, arm-exception table) |
| Continuity (frame-to-frame spikes) | PASS, declared | every spike is a cut, an impact (F12, the tree bars, the slap on her baubles, the hit), a motion window (the robot's roll-in 9, the arm in 13, the whip and flight 20, the topple 20b), a bubble in/out or an eye dart (16). The thumbs-up snap in 15 was caught and fixed (cut on the thumb) |
| hc_regress (FILES, FRAMES, LEAK, CANON) | PASS | the fury face moved out of `pam_xmas3.py` into `hc_canon` (the shared module byte-identical); the harness's leak test now draws hc_scenes shots (it expected an engine_v film) |
| Cold mute test (2 viewers, frame grids every 8th frame) | 5/5 beats both; loop NO both | see below |

## Cold mute test on the rough cut

Both told back the five beats: the 0:01 censor on Don; the women's "Eww" and his "two for you"; the robot clears Don
and censors the tree and Sofía; the women's revenge (handover, mask, the throw); "Happy compliance!". Shared misreads:

1. **The thrown bauble on Don's head** read as a hat or a knit cap with writing (2/2): the climax is not read at grid
   size.
2. **What Don holds** (the shaving foam on the razor) read as a sack, snowballs, cotton (2/2): "two for you" is fuzzy.
3. **The loop**: both read the end as a cut back to the start, not as the end causing the beginning (2/2); one saw the
   bar leave left and come in right.
4. The 0:01 bar is fast (0.5–0.8 s) and the robe snatched shut read as "suddenly in a coat" (2/2).
5. Why the robot clears Don (the green tick) read as unfair rather than the joke (1/2).

## Rough cut 2 and the 1080 master (14 Dec)

Rough cut 2: the push-in in shot 3 (965 frames, 32.17 s), the bar kept on the handed bauble (17-19), the robot's roll-in
in 6 frames, the HR lettering inside its card (santa_robot.HR_FIX through hc_canon). Gates on the 540: motion PASS, loop
PASS (all six), bubbles 0 faults, dead zones: the robot's face in the rail on 4 entry frames (declared), hc_regress all
green. Not cold-tested again.

Master `uptimez_xmas_anim_v12_1080.mp4`: loop_gate PASS (1080x1920, 965 frames, BT.709, -15.1 LUFS, true peak -1.9).
Compared with the 540, scaled down, per frame: median 29-40 dB a shot; the lowest (27-30 dB) are the line shots, where
the bubble text is hinted differently at 2x inside the same boxes.
