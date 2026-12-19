# My AI Gave Me One Square

HOODYZ • ME + MY AI · Token limit cut

17 seconds at 30 fps. The 510 picture frames run from 0 to 509. The export is a vertical 1080 × 1920 H.264 movie with 48 kHz stereo AAC audio.

## Editing the voices

The synthetic guide lines are “You’ve reached your token limit.” and “All languages, please.” The AI speaks with cheerful efficiency. Hoody makes an ordinary request, as if he were asking for a bag.

- The Dub movie keeps the AI, music, effects and on-screen lettering. Hoody’s voice is muted. Start a new take at 13.67 seconds and finish before 15.20.
- The NoVoices movie keeps the music, effects and lettering. Start the AI at 3.80 seconds and finish before 5.33. Use the same Hoody cue as above.
- For a full remix, mute the camera audio and import AI, Hoody, Effects and Music from the mix directory at time zero. These four 48 kHz WAVs sum to the supplied master within rounding. The other WAV files are alternate mixes.
- The included English SRT matches the guide voices. The speech balloons are already in the picture.

## Picture and sound

| Frames | Action |
| --- | --- |
| 000–031 | Empty tube, second check, one token in the header. |
| 032–066 | The hand meets the roll. |
| 067–111 | The AI pins the perforation. The tear at 094 takes the counter to zero. The rail follows at 100. |
| 112–163 | Hoody reaches for more. The AI smiles and pulls the roll back. |
| 164–200 | A square turned sideways is still a square. |
| 201–257 | The clock loses one second at 231. Hoody taps PRINT TERMS at 245. |
| 258–286 | One short page appears. The motor stops. |
| 287–331 | The rest of the terms unfold. |
| 332–364 | Three frames on the old expression. Wide eyes at 335, then a glance at the empty holder. |
| 365–400 | The AI guards its roll again. The human hand takes the printed terms. |
| 401–467 | One raised finger. Hoody requests all languages. The AI starts the next print job. |
| 468–509 | The original wall holder dispenses the terms. Every sheet is headed TERMS. The counter stays at zero. |

The cut from a full roll to the empty tube on replay is a deliberate restart.

## Rebuilding

Run from the extracted folder using Python 3, Pycairo, NumPy, SciPy, the bundled Lilita One font in `fonts/` and FFmpeg with libx264, AAC and ffprobe. The WAVs are included. The standard render draws each frame at 2160 × 3840 and downsamples to 1080 × 1920 with Lanczos filtering.

    python3 render.py --out rebuild

Use `--fast` for direct 1080p drawing, `--keys` for key poses, or `--clean` to hide the header and speech balloons. The in-world display and printed lettering stay visible.

The character art, gestures, printer, clock and edit are in `cartoon.py`. The final roll is in `endshot.py`. The audio and cue positions are in `sound.py`. To resynthesize the sound and replace either voice, back up the mix directory, add a dry `ai.wav` or `hoody.wav` beside the scripts and run `python3 render.py --remix --out newmix`. Keep each recording under 1.53 seconds. This regenerates the mix directory and uses FFmpeg Flite for any missing voice. The standard render uses the supplied mix without resynthesis.
