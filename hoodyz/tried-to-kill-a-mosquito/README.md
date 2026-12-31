# MY AI TRIED TO KILL A MOSQUITO

HOODYZ  ·  HIS ENEMY → THEIR ENEMY  ·  V3  ·  16 s  ·  1080 × 1920  ·  30 fps

Hoody asks the robot to swat the mosquito. The robot hits him, wrecks his bedroom and ends up wearing the mosquito on its face. They both see it fly clear onto the sill. Hoody lowers the paddle. The robot smiles. Hoody looks straight at it, shows the slap print, and aims the paddle at the visor.

The two MP4s are delivered separately. The main cut includes the label, a speech balloon, a temporary synthetic whisper and sound effects. Clean keeps the effects and removes all lettering and speech. Both have a stereo 48 kHz soundtrack without music. The cover from V2 is in `cover.png`. The MP4s, `audio/mix.wav`, `audio/effects_only.wav` and the review stills stay local.

## Start here

Watch the clean cut once with sound off and the phone upright. The action should answer one question. Does Hoody know the bug escaped? Look for the descending paddle, the robot’s relieved smile, Hoody’s head turn from F414, the slap print shown at F418, the bug parked on the sill, and the paddle aimed at the visor on the hold. After a local rebuild, `review/HOODYZ_Mosquito_V3_Pause.png` compares the four drawings at the same crop. The shot stays locked.
 
| File | How to use it |
|---|---|
| `HOODYZ_Mosquito_V3.mp4` | Separate main cut with a temporary English whisper and lettering. |
| `HOODYZ_Mosquito_V3_Clean.mp4` | Separate text-free cut. Effects only. |
| `edit/HOODYZ_Mosquito_V3_VO.mp4` | Ready for a voice take in an editor. The main picture with its labels and the effects-only audio, copied without transcoding. Place one whispered “Get it.” at 1.420 s. |
| `audio/mix.wav`, `audio/effects_only.wav` | Stereo 48 kHz masters, frame zero aligned. Use one track and mute the MP4 audio when replacing it. |

SHA256 `HOODYZ_Mosquito_V3.mp4` `0158b668402e9d717392e12e08cbe7ed7e7476fef12563d0039de426e1b532f3`

SHA256 `HOODYZ_Mosquito_V3_Clean.mp4` `379e2d681263c007ff9339eeb93dd160a9f0718e2bb665a469896ad1c1813743`

## Rebuild

Extract the complete folder. Run the commands from beside this README. Tested with Python 3.13, the versions in `requirements.txt`, system Cairo, DejaVu Sans Bold, FFmpeg with libx264 and AAC, and ffprobe. Use a Python installation with the listed packages and put FFmpeg and ffprobe on PATH. The build needs no network or separate repository checkout once dependencies are installed.

```bash
python3 -m pip install -r requirements.txt
python3 src/build.py --out render
python3 src/check.py --out new-review --videos render
python3 src/safe.py
python3 src/verify_export.py render
python3 src/continuity.py HOODYZ_Mosquito_V3_Clean.mp4
python3 src/anatomy.py
python3 src/decision.py
```

`src/build.py` muxes picture and sound, then stamps H.264 VUI with `h264_metadata` so colour primaries and transfer stay bt709 after the copy remux.

For a quick clean preview, use a separate output directory. Film frames start at zero. End frames in pose lists are inclusive.

```bash
python3 src/build.py --version clean --width 540 --out preview --reuse-mix
python3 src/film.py gaze.png --sheet 400,406,414,419,425,434,435,450 --width 270 --cols 4 --clean
python3 src/film.py pose.png --frame 425 --width 1080
```

Full video checks expect both 1080 × 1920 movies. The additional export measurements go to `review/export.txt` and the four-frame comparison goes to `review/`. Omit the `--videos` argument to check animation and WAV files alone. Font and encoder versions may affect hashes across systems.

## Replace the whisper

The only spoken line is “Get it.” The supplied voice is a temporary synthesized performance. To use the series author's take, keep a backup and replace `audio/get_it.wav` with dry signed 16-bit PCM at 48 kHz, mono or stereo. Trim the leading silence. The current line starts at 1.420 s, runs for 0.478 s and finishes before the mouth closes. Aim for the same length. If the read runs longer than 0.55 s, adjust the mouth in `src/film.py` and the cue in `src/mix.py`. Run the full build again without `--reuse-mix`. You can also use the enclosed VO picture without rebuilding the film. To refresh that guide after changing animation, run the following command.

```bash
ffmpeg -i render/HOODYZ_Mosquito_V3.mp4 -i render/HOODYZ_Mosquito_V3_Clean.mp4 -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart edit/new_voice_guide.mp4
```

The two included stereo WAV masters also work directly in an editor. The effects-only track already contains the returning buzz at both ends of the loop.

## Edit map

| Frames | Picture and sound |
|---|---|
| 0–65 | The bug compresses its legs. Hoody opens his eyes and points. “Get it.” appears only in the main version. |
| 66–164 | Rings lock. Hoody accepts a reassuring pat. An open palm tracks the moving cheek on F120–123. A red print remains. Hoody opens one eye while the robot checks its empty palm. |
| 165–226 | Yellow opens first. Teal opens second. Hoody uses the pillow as a shield. |
| 227–299 | Pillow bursts at F227, lamp folds at F258, bed breaks at F282. Hoody reaches from the side. Both actors hold yellow at F292–297. Teal stays in the shade. |
| 300–344 | Complete silence while feathers fall. Track the passenger on the large feather. |
| 345–389 | The insect steps onto the visor. The main label changes six frames later. |
| 390–434 | Silence. Lift. Escape F400–406. They look up. The blade lowers and MY AI smiles F411–419. The bug parks on the sill. Hoody turns and looks back from F414. F416–422 he shows the slap print. MY AI’s smile dies at F420. Second lift aims the paddle at the visor, then eight still frames F425–432. Swing F433–434. |
| 435–464 | Contact at 14.500 s. The robot turns on its feet. A grid flashes on the visor, echoing the palm print. Hoody closes his eyes. |
| 465–479 | The close-up hides the wreckage. The label resets at F475. F479 and F000 use matching drawings. |

- `src/film.py` draws articulated actors, the room, the insect, contact effects and the composite. The eye movement, idle breath, and planned eight-frame freeze are part of the picture.
- `src/continuity.py` flags a neighbour-frame spike that is not a declared camera cut, impact, or story snap.
- `src/anatomy.py` fails if an elbow bends inward, a hand is a blob, a knuckle cut is missing, a Hoody arm sits inside the shoulder fold, or a drawn arm exceeds its reach. Key sheets go to `review/anatomy/`.
- `src/Mosquito_Timing.py` controls the clock, prop ownership, camera and two-joint arm geometry. Deployment and destruction share one uninterrupted wide shot.
- `src/lettering.py` draws the main version's status and one balloon. The clean version skips both.
- `src/perfect-date/` includes the shared [HOODYZ character code and drawing kit](https://github.com/DITreneris/animator/tree/2c2d618f2ad83e033c075eb4f15d6cd9e264b60c/hoodyz/perfect-date) from the V1 source. MY AI uses the original rig before its pivot turn. The seated Hoody uses custom poses. The room, tools and mosquito were drawn for this short.
- `src/mix.py` builds both mixes from four edited sources in `audio/`. Only the return buzz crosses the boundary. The original effect and voice material was created with Sound for this episode. The cover is a separate AI illustration.
- `review/vertinimas.md` records the ten editorial checks, limitations and the next viewing test. After a local rebuild, `review/story.png`, `review/acting.png` and `review/keys/` contain the story, decision and 53 full-resolution frames. Those stills stay local. `frames.csv` tracks camera, subject, prop ownership and impacts. `sound.csv` lists audio cues. `checks.txt` records the technical tests and MP4 checksums. `export.txt` logs the encoded files, the phone-size colour check, loudness and comparison with the voice guide. Frame ranges are inclusive.
