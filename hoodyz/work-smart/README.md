# Hoodyz · Work Smart

**Working title** — I Asked My AI for a Bigger Fish

A fishing host asks MY AI for a bigger catch. Eva turns the camera to the robot and its fish. To win his close-up back, the host voluntarily steps into the empty lift net. He goes back on air as the catch.

The proposal adapts [the unfilmed registry entry](https://github.com/DITreneris/animator/blob/493ad4f27ef00c51b5262d7b66c52a71b57f9306/hoodyz/IDEAS.md#L35). The host, net, camera and dialogue are new. This is a timing and blocking pack. It contains no finished drawings, audio or rendered episode.

## Protect list

1. Hoody asks MY AI for a bigger catch.
2. Eva gives MY AI the presenter’s shot.
3. Hoody willingly steps into the empty lift net.
4. The host comes back on air as the catch.
5. F000 and F479 share one aboard close-up, so the film can loop.

## Start with the hardest question

Will people see Hoody choosing the net to get back on air? Make one unpopulated pier and check the grip and boarding pose. Then build a silent test of F075, F165, F186, F254, F310, F339, F345 and F405. Add the first and last close-ups and watch twice. On the first test leave the changing ownership label off. Keep the LIVE mark inside the feed.

Ask two new viewers individually to tell the story without prompting. Look for each of the five events below. Both people should name at least four, including the third and fourth.

1. The host wants help getting a bigger catch.
2. MY AI brings up a huge fish.
3. Eva gives MY AI the presenter’s shot.
4. Hoody willingly steps inside and signals for the lift.
5. The host is the catch and gets his shot back.

If 3 fails, isolate MY AI repeating the host wave. If 4 fails, keep both shoes visible while the crank waits. Test one change at a time. If the second board still needs an explanation, move to the missing-poster story.

## Use the included export

The timing source runs on Python 3.10+ without other packages. Run from this directory. The export path must be new.

```bash
python3 Work_Smart_Timing.py
python3 Work_Smart_Timing.py --export next_board
```

| File | Meaning |
|---|---|
| board/shots.csv | Twelve shots. Frame numbers are zero-based, inclusive at both ends. |
| board/rig.csv | One row per frame. Coordinates are in the master stage, before editorial camera transforms. Angles are degrees. |
| board/cuts.json | Shot name, start seconds, exclusive end seconds in the format expected by hoodyz/motion.py. |
| board/cut_starts.txt | Comma-separated editorial starts after F000. |
| board/continuity.txt | Shot starts plus declared impacts for `continuity.py --cuts`. |
| board/keys.json | Sorted set of proposed pose keys including every shot start. Compare against the actual loaded pose IDs before rendering. |
| board/lines_plan.json | Provisional line windows. Replace durations with measured performances to produce lines.json. |
| lines.json | Provisional QA lines, same windows as `board/lines_plan.json` until the takes are measured. |
| Work_Smart_Timing.py | Edit here and regenerate the other files. A default run fails if `board/` or `lines.json` drifts from this source. Any edit to stage, timing or pose may require revising dependent cues and the proof. |

## Block one scene

Keep this pack in hoodyz/work-smart/. Keep existing masters and shared modules untouched. The reference snapshot is 493ad4f27ef00c51b5262d7b66c52a71b57f9306.

Use one pier, three actors, a tripod camera, a hoist with a geared crank, two fish and a plate inside the mesh. Use six view types from the timing file. The actor positions below are proposed front-elevation anchors for the full wide. Eva works on a near walkway. Project the live feed from her camera, preserving left-to-right geography. Validate the lens angles in the empty set and again with actors.

| Object | Parent and position | Change over time |
|---|---|---|
| Hoody | 560 px tall in this pack. Deck x375, y1400. Net centre x585. | Aboard at both ends. Track him out in S01, on deck from F044, board in S09. Step in front of the rear cable. F339 onward, both soles follow floor_y. |
| Eva | 560 px tall, same as Hoody in this pack. | Works the camera from the near walkway. |
| Minnow | Screen-left hand. Clear of eyebrow and far cable. | Remains with Hoody. Tail tick at F009. Raise it again from F417. |
| Eva and camera | x132 and x240 respectively. Anchor pan bar to the operating hand. | Pan right in S04, tighten right again in S07, follow the second lift in S10. Return to host close-up in S12. Keep the front tally on. |
| Net and winch | Rear lines x465 and x705. Axis near x743.24, y1288.48. Front mesh behind the fish during its exit. | Rim at 1040 raised, 1400 boarding and 1580 dipped. Floor is rim + 110. Use the same cable travel in both sight lines. |
| Big fish | Basket centre. Height 148 stage px. Front water mask begins at y1525. | Hidden at first. Lift starts F105 with the fish still under water. First breach F110. Leave the plate at F274. Draw in front of the rim from F278, the first frame the entire silhouette has cleared it. Stay in front through the fall. Splash F297. Out of view F298. |
| MY AI | x862, y1400, 336 px tall. Screen-left arm drives crank. | Stays in contact. Free hand repeats the host’s wave. Head tilt and visor act. The torso stays fixed for this rig calculation. |
| Live feed | Same camera matte, live_overlay in rig.csv. | S01, S05, S07, S11, S12. Match the mark and wave. The tighter crop hides the mesh at the seam. |
| Header | HOODYZ / ME + MY AI. Episode-specific safe placement. | HIS SHOT until F185, ITS SHOT F186–455, HIS SHOT from F456. Only one 15-frame pulse F186–200. |

## Rig integration

Use the rigs in comfort-zone/cast_cz2.py for the humans and perfect-date/characters/myai.py for MY AI. made-me-rich/v5/cast.py is the wiring example only: keep this pack’s 560 px Hoody/Eva height and 336 px MY AI. Do not drop in that file’s 740 px standing scale without recomputing `S` and every stage coordinate. Make local film wrappers for the grip, shoes and operating arm. An unmodified Eva pose may retain the phone or cup. Recheck all bounding boxes after fitting her hands.

Pass the already imported MY AI module as A. A.myai expects the screen-left arm first. Keep rotation and bob at zero while the claw is attached. For a moving torso, inverse-transform the crank target through the torso first.

```python
import Work_Smart_Timing as T

T.validate(A.hand_at)  # Run once before rendering.

def draw_winch_operator(context, f, free_arm, tilt):
    a, b, x, y = T.crank(f)
    pose = (a, b)
    A.myai(context, T.AI_X, T.GROUND, T.S, arms=(pose, free_arm),
           rot=0, walk=None, bob=0, tilt=tilt)
    return x, y
```

Draw the crank shaft behind the hand and its knob at the returned target. A geared drum pays out 500 stage px per crank revolution. The two rear lines share the same drum. The model describes a prescribed lift and a ballistic fish arc. It does not simulate loads, cloth or collisions in three dimensions. Check finger overlap, clearances and a side view of the opening dismount before committing.

## Before calling a render ready

1. Measure the actual voice takes. Record “And we’re back” as polished TV patter and “Get me a bigger one” as an aside. Only Hoody speaks. Use the measured waveform for the two mouth shapes. Leave room for the first tail hit.
2. Render a silent rough, then separate motion tests of the boarding, crank and re-entry. Check three repeats, the pose keys and exact F000/F479 uncompressed pixels. The numerical state comparison alone cannot establish a seamless film.
3. Check every transformed text corner inside x60–960 and y210–1600. Simulate phone UI and review the story at 432 px and 270 px, including the overshoot of the label. Inspect bodies and contact shadows as well as text.
4. From the repository root, after placing the production inputs and measured lines in the proposed episode folder, use the commands below. Inspect low-motion warnings individually, including the 12-frame deadpan. Verify primaries, transfer and matrix all say bt709. Set ASR_DIR and repeat speech checks at neighbouring timing and level settings. No skipped check counts as a pass.

```bash
ep=hoodyz/work-smart
python3 hoodyz/motion.py "$ep/film.mp4" "$ep/board/cuts.json"
python3 hoodyz/motion.py "$ep/film.mp4"
python3 hoodyz/perfect-date/v2/continuity.py "$ep/film.mp4" --cuts "$(cat "$ep/board/continuity.txt")"
python3 hoodyz/qa.py "$ep/film.mp4" 480 "$ep/lines.json"
```

## Verification boundary

The proposed schedule covers F000–F479. The numerical grip is checked against `hand_at` when that rig can be imported, otherwise against the same two-link formula. It stays within the rig joint limits. The basket is stationary during both transfers and the modeled endpoint fields match. No listener test, cold-viewer result, final camera visibility, encoded audio or pixel seam is claimed.
