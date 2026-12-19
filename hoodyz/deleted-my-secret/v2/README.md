# My AI Deleted My Secret · Scene 08

This shot covers F366–404 inclusive in the v2 edit plan. Eva frames Hoody and MY AI. His face relaxes into the smile in the photo he tried to delete. The photo survives inside the visor.

## Protect list

These five stay unless Tomas changes them. A gate that asks to drop one of them is a choice, shown with the cost.

1. The photo he tried to delete is inside the visor, from the one gallery file.
2. The smile on his face at F375 matches that photo.
3. Eva’s blue scarf is the foreground clue, in the opening still and in the shot.
4. The shutter fires at audio sample 24,000, which is F381.
5. F381–404 is a hold: 24 identical frames, including after H.264.

The series rail is `chars.topbar` at its own size. The lower viewfinder brackets sit in the TikTok and Shorts caption bands. They stay until Tomas moves them. MY AI’s head is staged near Hoody’s head so the visor can hold the photo. That size is the photo match, not the 0.6 standing-height rule.

## Rebuild

Run from the root of the extracted package or the animator checkout. Use Python 3.12 with Cairo, Fontconfig, FFmpeg with libx264 and AAC, and ffprobe available. The included Python requirements, character modules and fonts suffice on a Linux system with these runtimes.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r hoodyz/deleted-my-secret/requirements.txt
.venv/bin/python hoodyz/deleted-my-secret/v2/render_test.py
```

The renderer reads the existing `hoodyz/deleted-my-secret/out/secret_photo.png`. Everything it writes goes to `hoodyz/deleted-my-secret/v2/out/`. The prior Scene 1 movie and the original photo stay untouched.

## Edit points

| Frame | Time in insert | Action |
| --- | --- | --- |
| 366 | 0.000 s | Start in Eva’s viewfinder. Hoody still worries about the photo. |
| 369 | 0.100 s | The focus tone starts. Eva’s blue scarf begins to move into view. |
| 370 | 0.133 s | The focus marks lock yellow as his eyelids drop. |
| 375 | 0.300 s | The involuntary smile matches the one on the visor. |
| 381 | 0.500 s | The shutter fires at sample 24,000. The viewfinder marks vanish. |
| 381–404 | 0.500–1.300 s | Hold the captured portrait for 24 frames, then cut to Eva. |

## Files to use

- `Hoodyz_Secret_S08.mp4` is the 1080 × 1920, 30 fps insert with original synthesized sound effects. Use the lossless PNG sequence under `frames/` and the 48 kHz mono `shutter_s08.wav` for the final film.
- `Hoodyz_Secret_F381.png` is the chosen shutter frame. `shutter_mute.png` has the title rail removed for testing without text.
- `Hoodyz_Secret_S08_Proof.png` compares the opening reference and both display sizes at 270 and 160 pixels wide. Inspect the sheet at 100%.
- `opening_scarf.png` previews the matching clue for the opening. The full opening pullback still needs the v2 revisions.
- `scene08.py` draws each pose with the series character rigs. Call `draw(frame, "A")` for the regular display or `draw(frame, "B")` for the wider one. B keeps the helmet size fixed and fits more of the warm original inside it. `python scene08.py` runs the same build as `render_test.py`.
- `deadzones.png` draws TikTok and Shorts on F366, F375 and F381 at 432 px wide. `cuts.json` names the 0.5 s approach and the 0.8 s hold for `hoodyz/motion.py`.

The build fails if the picture is not 1080×1920 at 30 fps, the three BT.709 tags are missing, the hold is not identical before and after H.264, an undeclared frame spikes, or the AAC true peak is above −1 dBTP. Integrated loudness belongs to the episode mix. This insert is 1.3 s of effects, so it is not judged against −14 to −16 LUFS. A first-time viewer still has to tell the story back.
