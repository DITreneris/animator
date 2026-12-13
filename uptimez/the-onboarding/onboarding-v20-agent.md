# The Onboarding v20 — record, not a build order

Audit of main @ 37a4307, PR #202 (7 Dec 2026): **not closed.** v19 stays the release, and live `ob_anim.py` is v19 again (the v20 drawing is commit `c7c673e`). Do not extend these frames. Do not treat the notes below as permission to build. Reply to Tomas in Lithuanian.

The body under this line is what the building session believed, kept as the record of the 1.5 measurement. Since then: the gate it would have run, `ob_anim.py qa`, was blind (it loaded the film twice and moved the VISITOR sticker); it is fixed, and the fixed gate fails v20 at 2.2. "Five frames" names six changes, and the film is 76.83 s, not 76.9 s. Below, "live file" and `V = "v20"` describe `c7c673e`, not main. Lesson 283 in `docs/lessons.md` is the list of what this pass got wrong.

## Open question

He watched `uptimez/the-onboarding/uptimez_ob_anim_v20_preview.mp4` and asked why Pam's hands rise with the picture when she hangs it, and whether the Client's elbows had regressed. Then he asked for the best ways to fix the hang.

The rise is the v16 carry in `s1_5`. v20 did not touch it. A pixel compare of the preview against the pinned v19 film matched on shot 1.5 (6.583 s and 7.0 s), the handshake 2.1 (8.2 s), and the open palm 4.2 (32.2 s). Do not restage the Client's elbows. `_ik` already takes the lower elbow when the hand is in reach. On 1.5 the target leaves her reach, so both arms lock straight up and there is no hanging elbow left to choose.

## Why the hands leave the arms

`s1_5` (`uptimez/src/ob_anim.py`) glues two skin ellipses to the frame's side points, then draws them after `pam()`. Those ellipses are not `o["hands"]`.

```python
f = 0.0 if d < 3 else ease(min(1.0, (d - 3) / 6.0))
cxf = c0[0] + (c1[0] - c0[0]) * f
cyf = c0[1] + (c1[1] - c0[1]) * f - 36 * math.sin(math.pi * f)
hands = ((cxf - half + 3, cyf + 4), (cxf + half - 3, cyf + 4))
```

`c0` is the frame centre on his neck. `c1` is `FRAME_AT2 = (240, 498)`. `half = 30.8`, `drop = 46.2` (frame scale 0.7). Neck centre is about `(118.4, 588.8)`, so `c0` y is about 635. The straight trip already rises 137 set units. The sine adds another 36 at `f = 0.5`, which is drawing `d = 6`, film time 6.583 s. Camera zoom 2.15 turns that extra 36 into about 77 screen pixels at 540. That is the frame in front of his face.

`acts_ob._ik` clamps the reach at `2 * LN - 0.2` (`LN = 48`, so 95.8 body units) and then picks the lower elbow. Pam is drawn at scale 0.67, feet on `F = 800`, head passed as `F + pm.HY * 0.67`. With `h = 1.02`, `HY = -272`, her shoulder in body units is `-214` (`-300 * h + 92`), which is set y about 657. A straight arm reaches about 64 set units, so the highest hand she can draw is set y about 592.

The ellipses follow the frame. On the straight path the hand (`cyf + 4`) crosses 592 at about `f = 0.34`. The sine crosses it sooner. After that the arms stay at full stretch and the balls keep climbing to the nail. The nail centre y 498 is about 159 set units above her shoulder, and even the bottom of the hung frame (centre plus ~38) is still above that highest hand. She cannot touch the picture once it is on the wall. v16 put the balls on the frame because two cold viewers saw it fly up alone. The balls fixed that misread and created this one.

Do not move `FRAME_AT2`. Every later shot hangs the picture there. Do not change `_ik`. Do not take the balls off the frame for the whole shot: that brings back the "it flew up by itself" read.

## Options Tomas was given

He has not chosen. Recommended, and not built:

1. **Hold it while she can reach it, then let go.** Delete the `- 36 * sin` term. While the frame point is inside arm length, put the frame on the arm endpoints (`o["hands"]`) and draw the ellipses there, not on an unreachable point. Drawings `d = 10` and `d = 11` finish the trip to `FRAME_AT2`; her arms stay at full reach. Elbows hang at the start, the way the Client's do, because the target is still in reach. They rise at the end because the nail is above her. `FRAME_AT2` stays.
2. **Delete only the sine.** The hop in front of his face goes away. The frame still leaves her hands before the wall.
3. **Leave 1.5.** It is the approved v16 picture, the same in v19 and v20.

## What v20 already changed (leave it)

Live file `uptimez/src/ob_anim.py`, `V = "v20"`. Pin `uptimez/src/ob_anim_v19.py` (`V = "v19"`). Do not edit the pin. `acts_ob.py` is v8: `pam(face=, tablet=True)`, `pam_floor(upright=False)`, `don(face=)`. Defaults draw the old picture, so a re-render of the pin stays v19. There is no `acts_ob_v7.py`. Do not copy `acts_ob` unless asked.

- 3.1 (~15.2 s): Client scale 0.84, x 118, both `hands_ob.edge` grips on the plan (scale 1.15), speech form A with `outside=True` and `at=(16, 168)`.
- 5.1 (~38.7 s): while the finger is up, `face="pressed"` and `tablet=False`. `avert` would lock her look at `(1.0, 0.5)`. `fade` keeps the look but paints glossy lips.
- 8.5, 9.1, 10.4, 10.5: `pam_floor(..., upright=True)`. Both knees down, shins tucked, lean −8, strips at the chest. The act path `floor` / `floor_up` still calls `pam_floor` without `upright`, so that path stays the sprawl.
- 4.5 (~36 s): Don's `edge` grip and a short cuff on the roll while `g < 0.40`, then gone. No body on the slot.
- 2.2 (~10.2 s): bubble `dx=-28, dy=36`, under the OUR FIRST CLIENT plate.
- Stain stays. 4.1 and 5.1 use act `tug` (the gap under the badge). `tug_low` sits on the ketchup. 2.3 and 3.1 were measured and already clear of the red.

Film length stays 76.9 s. Shot durations and sound stay. Do not call `film()` (it remixes). `render()` does not write a v20 timing json; timing is still `src/ob_anim_timing_v19.json`.

## Approved film and the preview

The release a README calls current is `uptimez/the-onboarding/uptimez_ob_anim_v19.mp4`. Replace that only when Tomas says v20 is good. The preview `uptimez_ob_anim_v20_preview.mp4` is 540×960, about 76.87 s, no audio, and is not committed. Do not commit a new mp4. Do not update the README "current" line.

Also leave: the door slam, the leaf, the pearls, the UPTIMEZ FIND card, the confetti cannon, the photo in the frame, the loop (he is outside with the strip), the first joke, the stain itself.

## If he later says to build option 1

Copy live `ob_anim.py` to `ob_anim_v20.py` before the edit. Bump `V` only as part of that edit. Keep the five v20 frames and the `acts_ob` defaults. Draw full-size stills at 6.083 s (in his hands), 6.583 s (old peak; the frame should no longer cover his face, and the ellipses should sit on the arm ends), and the last two drawings of the carry (the frame meets the nail, arms at full reach). Compare those stills to v19 before sending. A checker that passes is not a reason to skip the frames. Image captions of stills in this session were often wrong; measure `QA["faces"]` and tight crops.

Python on Windows is the Store stub. The interpreter that draws is WSL `/home/tomas/bpvenv/bin/python`. ffmpeg is WSL `/usr/bin/ffmpeg`. PowerShell eats escaped quotes; pass a `.py` file.

`the-onboarding/_cmp/` still holds the v19-vs-v20 stills from the regression check (1.5, 2.1, 4.2). They are leftovers, not a source.
