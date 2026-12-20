# GOOD MORNING, RUBY! — HERO SAVES TWO (TV story plan v1, 19 Dec)

A standalone prequel short: Ruby's news report on the Big Bang, told as a hero story about Pam. It is reused inside E01
later (D19, D20). It is built from Tomas's four rough clips (v1–v4), two new AI clips, and the Ruby library.
Board: `ruby_tv_hero_board_v1.py <clips dir> <out dir>` writes `ruby_tv_hero_board_v1.png` plus one still per beat
(not committed).

## Grill decisions (19 Dec)

| # | Decision | Pick | What it changes |
|---|---|---|---|
| 1 | Format | a standalone prequel, reused in E01 | its own short; in E01 Ruby still says "missing" first and "dead" at the end (D20 ladder) |
| 2 | Pam's line | **"Some blow up. Others put out fires."** (Tomas) | quote strap at the top, readable on mute; echoes Noir 5's "Some steal. Others knit." |
| 3 | The rescue | A: a new shot. Pam's extinguisher clears a path through the smoke, and Father and the Client follow her out | strap HERO SAVES TWO; goes between v2 and v3 |
| 4 | The interview | A: Pam close in the blown office; Ruby's mic enters from the frame edge (ruby nails, gold watch) | Pam is the only face; Ruby is present through her hand |
| 5 | Don missing | A: Don's portrait and a red MISSING band on the studio screen; Ruby's FAKE EMPATHY for 1 s, then the smile | crawl "DON, CEO · LAST SEEN NEAR THE COFFEE MACHINE"; band SADLY... → AND NOW: WEATHER! |
| 6 | The close | A: R09 wave + "See you on Good Morning, Ruby!", LIVE goes off, OFF AIR face, lipstick and mirror (R16) | the stinger; it reads on mute |
| 7 | Order, length | A: ~24 s, 8 beats, interview before MISSING | see the cut below |
| 8 | New shots | A: Tomas generates both Pam shots in the same AI tool as v1–v4; Ruby's hand and mic are laid in from the library | Pam matches the blast footage; Ruby matches the studio |

## The cut (board v1)

| # | Time | Shot | Graphics |
|---|---|---|---|
| 1 | 0:00–0:02 | Ruby WIDE, R06 (ON AIR smile, OK sign); the blast on the set screen behind her (v4 at 0.9 s) | BREAKING NEWS, LIVE |
| 2 | 0:02–0:07 | v1 the coffee machine blows; v4 the wide, as footage | UPTIMEZ HQ · 6TH FLOOR; THE MOMENT OF THE BLAST |
| 3 | 0:07–0:09 | v2 Pam and the extinguisher | STAFF RESPONDS |
| 4 | 0:09–0:12 | **NEW (AI)** Pam leads Father and the Client out through the smoke | HERO SAVES TWO |
| 5 | 0:12–0:14 | v3 Father and the Client walk out (shortened) | THE INVESTOR AND THE CLIENT: SAFE |
| 6 | 0:14–0:18 | **NEW (AI)** Pam close; Ruby's mic from the right edge | quote strap: "SOME BLOW UP. OTHERS PUT OUT FIRES." |
| 7 | 0:18–0:21 | Ruby R01: FAKE EMPATHY (1 s) → ON AIR smile; Don MISSING on the set screen | SADLY... → AND NOW: WEATHER!; the Don crawl |
| 8 | 0:21–0:24 | R09 wave → LIVE off → R16 OFF AIR, lipstick | SEE YOU ON GOOD MORNING, RUBY!; LIVE grey |

How it is made: Ruby is WIDE (as cut v2). The set screen is a layer drawn behind her, only where she is not; the mask is
her rig silhouette plus Gemini's hands near it. FAKE EMPATHY is the rig's face over the library's R01 (same head,
offset measured at 0.15 px).

## Prompts for the two new AI shots (same tool and style as v1–v4)

**Shot 4: HERO SAVES TWO** (9:16, about 3 s)
> Flat 2D cartoon, same style and office as the previous clips. Thick grey smoke fills a wrecked office after an
> explosion: soot on the walls, papers on the floor, a blown-out window. Pam, a small office manager (brown bob,
> round glasses, purple cardigan, ID badge, beige trousers), walks toward the camera holding a red fire extinguisher in
> both hands, both hands clearly gripping it. She blasts a white jet ahead of her and clears a tunnel through the smoke.
> Behind her, in single file, come an older man with grey hair in a burgundy coat (the investor) and a dark-haired man in a
> sooty white shirt (the client), coughing, one hand over the mouth. Pam looks determined, not scared. Camera static,
> eye level. Keep all three faces in the left two thirds of the frame and the upper two thirds; nothing important on
> the right edge or the bottom quarter. No text, no logos.

**Shot 6: THE INTERVIEW** (9:16, about 4 s)
> Flat 2D cartoon, same style. Close shot, chest up, of Pam (brown bob, round glasses, purple cardigan, ID badge) in the
> wrecked office: soot smudges on her cheek and glasses, the red fire extinguisher resting on her shoulder, held by one
> hand with the fingers clearly wrapped around it. Behind her, soft: the gold CEO throne with a REVIEW TOMORROW tag and a
> tilted framed portrait. Pam stands in the left half of the frame and turns a little to her left (screen right), toward
> an interviewer out of frame. She says one short line calmly, deadpan, then a tiny proud nod. Leave the right third of
> the frame empty at mouth height (a microphone will be added there). Camera static. Faces in the upper two thirds; the
> bottom quarter empty of anything important. No text, no logos.

Generate 2–4 takes of each; I pick by hands, face position and smoke, as for v1–v4.

## Before the render

- Ruby's mic hand in shot 6 is the R02 hand **mirrored** on the board (a mock): mirrored, it reads as her left hand,
  and the watch belongs on her right forearm. For the film: R02's hand repainted facing left (one Gemini paint from a
  rig frame), or the mic from the left edge if Pam stands right of centre (inside the dead zone limit).
- 7a: a faint trace of the library's open smile under the empathy lips; clean it before the render.
- Sound: Ruby's voice (to audition), Pam's voice (British, per-episode audition), the news sting, the blast.

## Rough cut v1 (19 Dec)

`ruby_tv_hero_cut_v1.py <clips dir> <runway dir> <out.mp4>` → 1080x1920, 30 fps, 717 frames (23.9 s), no sound; not
committed. Shared drawing is in `ruby_tv_hero_lib.py` (the board reads it too; board output byte-identical after the
split). Runway clips (Tomas's workspace, seedance): `shot4_hero.mp4` (6 s, used 1.0–4.0) and `shot6_interview.mp4`
(Tomas's Gemini frame animated, 10 s, used 0.6–4.6). They are not in the repo.

- Shot 1: the set screen plays v4 (0.4–2.4 s) behind Ruby, so the blast lands on the screen at 0:00.4.
- Shot 6: the 3:4 interview is a footage window, full width at y 420 (as v4); Ruby's R02 hand and mic slide in from
  the right edge over 0.3 s (a GrabCut cut-out, mirrored: the open point above stands).

## Cut v2 (19 Dec, polish grill)

`ruby_tv_hero_cut_v2.py` + `ruby_tv_hero_sound_v2.py` → 1080x1920, 871 frames (29.0 s), -15.9 LUFS, -1.55 dBTP.
- Ruby voices the report (voice C, af_sarah): "Breaking: an explosion at UptimeZ." / "Office manager Pam saved two
  lives." (over the rescue) / "Sadly, our CEO is missing. Rumor has it he's the son of a mafia boss. Now, the weather." /
  "See you on Good Morning, Ruby!". TV-news pauses: 0.30 s after the slug, 0.45 s between sentences, 0.70 s before a new
  item. Gives differ from captions where the recognizer needed it ("Breaking!", "Uptime Z", "C.E.O.").
- Mouths: `host_s2.TALK` (opt-in; the Ruby v2 sheet stays byte-identical, md5 f1dc935f…), 9 shapes from phonemes on
  12 fps (lesson 256), the area found by redrawing (lesson 349), the library's mic in front; a loudness talking bob,
  1.4 % about her feet (lesson 1754), Pam's window 0.8 %. `tools/motion_gate.py`: M1, M2 OK; M3 88/70/93 % (Ruby),
  60 % (Pam); v1 (no lips) reads 0 %, the known failure.
- Sound: news bed (C major, A minor for SADLY, out for the interview), ducked 12 dB under lines; the first line starts
  after the sting (at 0.15 s "an explosion" was heard "in explosion" under the bed); Whisper in the mix 3/3, Pam 2/3
  (one window "blow up here").
- Cold mute test (3 subagents, 12-frame grid): 5 of 5 beats for all three (blast, Pam saves two, the interview, the
  missing CEO under Ruby's smile, the sign-off and the lipstick). Open notes: OFF AIR reads weak (3 of 3: the grey LIVE
  is small); Pam has no name on screen (1); ticker gags too small; "← DON" cut to "DO"; Father reads as a woman (1).

## v2.3 (20 Dec): music A, dead zones, polish
- Music: Runway news theme A (`news_theme_A`, eleven-music), offset 0.5 s so its hit lands on the blast (cut 1 + 0.4 s);
  its quiet bar sits under Pam's interview, its mock-sad strings under SADLY. B lost "an explosion" in the mix (3/3 "in").
- Dead zones (TikTok/Shorts at 1080: top 0-120, bottom y > 1440, rail x > 940 y 760-1720): the set's logo sat under the
  top bar and the snap zooms cropped it; the interview mic sat under the like/comment rail.
- `ruby_tv_hero_cut_v4.py`: the logo redrawn over the zoomed studio (caps top ~140, tagline dropped); mic X 800 -> 660 at
  90 %; SADLY R01 -> R05 (finger up) under the "mafia" snap (R04's library frame is framed wider: a ghost head, dropped);
  an 8-frame, 16 px camera shake on the blast.
- Checks: motion_gate PASS (M3 85/85/93 %, Pam 63 %), Whisper in the mix 5/5, -15.8 LUFS, -1.6 dBTP.

## v2.4 (20 Dec): Ruby's voice-over across the report
- Tomas: 0:03-0:09 had no host voice. `ruby_tv_vo_v1.py` (voice C, no pauses, Whisper 3/3): vo1 "The coffee machine on
  the sixth floor exploded." (2.36 s) at cut 1 + 0.55; vo2 "Our investor and a client, trapped in the smoke." (2.37 s)
  at cut 3 + 0.55. Her words replace the report's labels as phrase subtitles; "TWO TRAPPED IN THE SMOKE" is gone.
- The blast wide filled to the whole frame (`fill_wide`, no empty band) with a +5 % push; the smoke shot 2.0 -> 1.75 s
  (no all-grey hold); STAFF RESPONDS 1.1 -> 1.65 s with a +15 % snap to Pam. 24.0 s.
- Sound: `HERO_TIMING=voices/timing_v4.json` adds the VO lines (default timing_v3 unchanged).
- Checks: motion_gate PASS, Whisper in the mix PASS (Ruby 7 lines 3/3, Pam 2/3), -15.8 LUFS, -1.6 dBTP.
- Interview mic hand (Tomas, 0:14: hung in the air, badly cut): re-masked by the library's background colours (no halo, strings or shirt lines) and the forearm redrawn in cairo out past the frame edge (`build_mic_hand`).
- The close (Tomas: the mic and then the lipstick appeared on jump cuts): a third red-band wipe into the sign-off, now a
  medium close (+40 %, chest up: the empty mic hand is out of frame); OFF AIR is "STUDIO CAM 2": a 2-frame switch-off
  flash, the picture tilted 3 degrees, colour down 30 %, viewfinder corners.

## v2.5 (20 Dec): the loop (match cut, rules-loops 0.2; lessons 74, 257)
- After OFF AIR: 0.25 s on CAM 2 as the band goes back to BREAKING NEWS and LIVE lights (a click), then CAM 1 lands on
  frame 0's picture minus the blast (the set screen runs up to v4 0.40 s, frame 0's own). No mirror-down pose in the
  library, so the state change is the band, LIVE and the camera switch. 24.73 s, 742 frames.
- The crawl's speed is set so it comes round exactly at the loop. Music: the track from 0.5 s, its skipped first 0.5 s
  (the sting's start) at the very end, so frame 0 carries straight on; the button's tail fades 0.25 s.
- Checks: loop_gate PASS (seam 1.88 vs film median 2.76, sound wrap 0.02), motion_gate PASS, Whisper in the mix PASS,
  -15.9 LUFS, -1.6 dBTP. `HERO_FRAMES=a,b,...` renders only those frames as PNG (stills before a render).

## v2.6-v2.7 (20 Dec): the hook, then the cold test
- Grill (20 Dec): 1A snap into the set screen on the blast (0.40-0.95 s, screen redrawn sharp), 2A the studio shakes
  (4 frames) and dust falls while her smile and OK don't move, 3A cold test with 3 viewers, 4A cover after the test.
- Cold test on v2.6 (3 fresh viewers, mute, 4 fps + 8 fps hook + phone sheet): 5/5 beats each, the loop read 3/3,
  all three would screenshot Pam's quote; all said "Ruby doesn't change, that's the joke". Shared faults: the half
  face in the snap (3/3) -> v2.7 zoom 1.48 with her whole head and OK beside the screen; the white OFF AIR flash read
  as a glitch (2/3) -> removed. Kept on purpose: the shake (a 4 fps sheet can't show 4 frames), the abrupt return to
  live (read 3/3 as the loop), whether the CEO caused the blast (the gag's ambiguity).

## v2.8 (20 Dec): the wave and the lipstick move
- Tomas ("A"): second keys from Gemini's image model (nano-banana-3 via Runway) on the library frames, prompts as in
  ruby-poses-v1.md; only the hand is taken from them (diff + mask), into characters/ruby_library_b/ (raw keys kept as
  runway_*.png). R09b (fingers together, tilted): the wave swings every 5 frames. R16b: try 1 redrew the whole forearm
  and dropped the necklace (rejected); try 2 slides the lipstick ~10 px along the lip with the forearm in place: the
  stroke is A/B every 3 frames for 0.9 s after a 0.3 s hold.
- The OFF AIR blink now changes only the lid lines: the rig's face patch had drawn over the lipstick tip (a ghost)
  and its skin tone showed as a box. The rig "mm" lips were dropped for the same reason (they swap in the rig face).
