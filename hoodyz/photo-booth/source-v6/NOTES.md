# HOODYZ / Photo Booth / v6

15 seconds at 30 fps. 720 × 1280. English synthetic dialogue with separate effects and speech tracks, both beginning at frame zero.

## Rebuild

Use Node with @napi-rs/canvas, DejaVu Sans Bold, Python 3 with numpy and Pillow, and FFmpeg with libx264. Run KEEP_AUDIO=1 bash render.sh to reproduce the frames and use the included audio. Run bash render.sh with FFmpeg Flite support to replace the bundled audio and mouth cues. Run python3 previews.py after rendering to rebuild all 10 GIFs. The GIFs are silent review excerpts. The MP4 uses the lossless PNG sequence.

## Edit

The Canvas rig is in booth.js. The thumb() drawing is shared by the live poses, print, magnified view and final gesture. Adjust the crops array and proof() together. The final wrist rotation and robot's response are in reaction(). For selected frames, create out/ and run node render.cjs 96 161 182 377 409 416. The master mix is in render.sh.

## Frames inclusive

- 000–038 Request
- 039–064 Robot wave
- 065–083 Stool rise and reach
- 084–104 Thumbs up and smiley
- 105–128 Remote reveal
- 129–194 Three crops. Shutters at 141, 162 and 183
- 195–236 Print and grab
- 237–314 Shock at 255 and glance
- 315–389 Lens and reply
- 390–449 Thumbs down, visor response and flash reset

## V5 performance pass
Both cuts share the exact picture including English speech balloons and mouth cues. The No_Voice cut uses effects.wav with music and Foley only. To dub the master, align dialogue at frames 4, 43 and 364. Rebuild the lip.js amplitude envelope for a new human reading if needed.
The bend() helper rotates the upper body about the waist. The reaction() function controls recoil, paper position, slouch, thumb flip and robot flinch. The source ships with timed synthetic English speech. The voice contour is editable in sound.py.

## V6 crop correction
Hoody is visible in the live setup. All three shutter poses exclude his face, hair and torso. The third print keeps the smiley on his thumb as evidence. The badge switches at frame 146, after the first shutter. The same three crops feed the viewfinder, thumbnails, printer and magnifying glass.
