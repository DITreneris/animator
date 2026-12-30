# *Bugs Baby*: New Year rap clip

Don raps, a fly wants his microphone, a million goes into the slot machine and bugs come out. They spell 2027. 28.07 s, 842 frames, 1080x1920, 30 fps, -14.2 LUFS, a loop. My AI Made Me Rich's casino street with the UptimeZ cast (Tomas, 30 Dec 2026).

**State, 30 Dec:** final file made (`Bugs_Baby_FINAL.mp4`, not in git). Waiting for Tomas: a listen with the sound on, a private YouTube test for a copyright claim, the release text. Planned release 31 Dec.

    cd film && sh build.sh        # film and cover, about 6 minutes on 2 cores

Lessons: [335](../../../../../docs/lessons.md). Four files are not in git: [`film/local/README.md`](film/local/README.md). Needs DITreneris/uptimez beside animator, or `UPTIMEZ=<path>`. Python: numpy, scipy, opencv, pycairo, Pillow, soundfile; font Lilita One; ffmpeg.

| s | Shot | Code |
|---|---|---|
| 0:00 | the fly lands on the microphone, the tug of war, Don wins | `stage.py`, `tug/` |
| 0:02.6 | the red convertible, notes fly from his hand | `vdrive.py`, `prelip.py` |
| 0:04.5 | first person through the city, zoom into the mirror | `city.py`, `vdrive.py` |
| 0:07.7 | cuts: mouth, medal U, the city in his glasses, mirror | `ed_mirror.py` |
| 0:10.2 | MAX presses one key | `gags.py` |
| 0:11.5 | KEVIN's skull jumps off | `gags.py`, `ed_party.py` |
| 0:12.8 | the casino, the camera flies through the door | `kaz.py`, `casino.py` |
| 0:16.8 | a fly pulls the lever; fly, fly, Dad, fly; -$1,000,000 | `slot.py`, `ed_slot.py` |
| 0:20.4 | the flies come out and spell 2027 | `kaz.py` |
| 0:23 | the group; RUSH's watch drags him off; HAPPY NEW YEAR!; the fly swallows the camera = 0:00 | `finale.py`, `ed_fin.py` |

## How it works

- One picture = 1/16 of a beat: 94 BPM, 376/15 pictures a second, 704 in all. `final.py` spreads them over 842 frames at 30 fps.
- `lips.py`: word times measured on the separated voice, one of Don's own mouths per picture, laid by the two lenses of his glasses.
- `group.py` cuts the four out of the group clip. `stk.py` makes the freeze "stickers". `sfx.py` adds the seven gag sounds, all made in code.
- `ed_*.py` write the cut version of a picture into `pov/cut`; `final.py` takes it before the plain shot.
- `costume.py`, `aplus.py`, `bugs.py`, `green.py`, `receipt.py`, `props_sheet.py`, `board*.py` load each other for the rigs and the fly. The boards themselves are old.

## Rules Tomas set here

- The medal's letter is U. The red on the shirt is the ketchup stain, not a tie.
- Rap cuts only in the three slow places; the gags stay whole. Fixed cameras, no white flashes, no scratches.
- Don big and high enough: checked against the app's dead zone.

## Checks, 30 Dec

- Motion gate and loop gate pass. `animation_check` F2 still names 10.87 s (MAX's lights), 19.17 s (the machine lights up) and two sticker changes at 26 s: intended.
- F3, last run before the final fixes: KEVIN's FINAL (3) is partly under the app's caption at 11.6-12.4 s and near the side in the finale. Not fixed.
- Two cold viewers without sound read the tug, the lever, the lost million, 2027 and the loop. Both asked who the old man on the reel is (Dad).

## Open

- Nobody has listened to the lips, the shout and the seven sounds.
- "...know how to party" is close to *California Love*; the Suno plan's commercial rights.
