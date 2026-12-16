# UptimeZ Inc. — On the House

## Start with the joke

Play **UptimeZ_S02_The_Coaster.mp4** once on a phone. In five seconds Don plays his chip, celebrates too early, and discovers what Pam has been using as a coaster. The car key sits on the dish between them. The practice round, the handover and the sound are outside this test.

Open **UptimeZ_S02_Comedy_Locations.pdf**. Page 2 lists the builds, page 5 compares the café states, page 6 shows the existing big screen with two new feeds and pages 12–13 cover all 18 drafts. The four links on the cover jump to sections. The UptimeZ wordmark returns to the cover.

## What to build first

1. Give DOWNTIME a window master, a short service ledge and a rolling panel. Watch the E04 crop and E08 reveal back to back. If the fry disappears behind the table, fix the sightline before drawing the host.
2. Lock the E02 handshake. Overlay the three backgrounds at that contact frame. Keep the elbow, ledge and pen in register across E05 and E13. Keep the CEO approval as its own insert.
3. Reuse the big screen and existing First Search inserts 4.5 and 8.2. Change only the broadcast and count. The optional Blueprint robot crop is the one view that excludes the screen.
4. Stage the door, booth and table in one club. Design the car before E12, including the little silhouette on the key. Test the mug slide with the visible chip edge.
5. Give the cell one shot and Pam one driving angle. Repeat the E06 office camera in E18. Leave the garage, rooftop and stage out of these drafts.

The office, façade, lobby, lift and landing already have usable source material. Match E01 damage to the locked last frame of Season 1 when it is available. The cut proposed here leaves the E17 arrest in the office.

## Files

| Path | Use |
| --- | --- |
| `episode_locations.csv` | All 18 working titles, stages, opening actions, props, dependencies and suggested blocking. UTF-8 with a BOM. |
| `sets/` | Seven editable briefs covering the café, repeated sale, office display, club, game, cell and cockpit. |
| `art/` | Eight portrait concept PNGs. For the café, compare 06 → 02 → 07. The three illustrations were drawn independently. Build one fixed master and isolate the moving parts. |
| `reference/earlier_club_door.png` | Earlier threshold study from the previous UptimeZ_S02_Location_Kit.zip, included for comparison. |
| `layouts/` | Two editable SVG floor plans and one SVG showing the contact pose for the three sales. Symbols and spacing are schematic. |
| `art_direction.md` | Shot-specific briefs for the next drawing pass, including the service ledge, door clasp and fob transfer. |
| `tests/` | Twelve vertical renders, six measured camera records and two Python scripts. The host silhouette is a scale marker. The tally 027 is a test value. |
| `stills/` | Ten key frames from the animation at 1080 × 1920. Filenames count from zero. |

## Existing office screen

The [First Search storyboard](https://github.com/DITreneris/animator/blob/9e24e5521a5689407d6d2245f4bab84bec546de1/uptimez/src/fs_storyboard_v17.py#L492-L495) already uses the large display. Each insert takes 460 of 540 logical units across the frame. The camera CSV measures separate Blueprint views.

| Original render | Season 2 content test | Keep |
| --- | --- | --- |
| `tests/FS_45.png` | `tests/FS_on_air.png` | Existing 4.5 framing and screen. The old paddle is outside the broadcast gag. |
| `tests/FS_82.png` | `tests/FS_mentions.png` | Existing 8.2 framing with the robot and remote below the count. |

## Timing of The Coaster

| Frames at 30 fps | Action |
| --- | --- |
| 000–006 | Hold both play pieces and the red key in one shot. |
| 007–030 | Don slides the blue chip just inside the ring. |
| 031–048 | He closes his eyes and straightens his vest. |
| 049–074 | Let him enjoy the result. Pam watches. |
| 075–105 | Pam slides her mug with the purple chip underneath it. It stops on the gold dot. |
| 106–149 | Don finds the mug, then Pam. His arms drop. |

## Reproduce the checks

Use a local checkout of [DITreneris/animator at 9e24e55](https://github.com/DITreneris/animator/tree/9e24e5521a5689407d6d2245f4bab84bec546de1/uptimez) with its Python dependencies, including PyCairo, Pillow, NumPy and SciPy. FFmpeg with libx264 is needed for video. Run from the unpacked folder and use fresh output directories. The scripts import the project’s local modules. They do not download data or change GitHub.

```bash
python3 tests/camera_probe.py /path/to/animator/uptimez/src --out ./probes
python3 tests/club_study.py /path/to/animator/uptimez/src --out ./study --film
```

Omit `--film` to print only the ten key frames. The output uses a 540 × 960 logical canvas rendered at 2×. The projected coordinates in `camera_check.csv` use the logical canvas. Columns ending in `at_270` simulate a phone-width preview.

## Source and creative decisions

The [v2 concept](https://github.com/DITreneris/animator/blob/9e24e5521a5689407d6d2245f4bab84bec546de1/uptimez/season-2/season-2-concept-v2.md) supplies D1–D15. The [asset inventory](https://github.com/DITreneris/animator/blob/9e24e5521a5689407d6d2245f4bab84bec546de1/uptimez/season-2/season-2-assets-v1.md) and render code supply the production baseline. The separate DITreneris/uptimez repository was unavailable for independent verification. Its inventory claims are taken from the linked documents. The earlier raffle outline has a different story.

The house game, club car design, Father watching the loss, host staging, repeated buyer’s trick and shot order are proposals. In the proposed E13 trick, a buyer changes the customer pictures after the Client signs accurate slips. The robot still reports true mentions. This is a visual way to show the Client taking the fall. The script decision remains open.

The rendered checks verify camera placement and timing. A fresh audience has yet to judge the jokes. The artwork is for concept review. Set, prop, character and hand approvals still belong to the production team.
