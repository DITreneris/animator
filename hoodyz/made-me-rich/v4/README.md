# HOODYZ / MY AI MADE ME RICH / V4

600 frames, 30 fps, 1080 × 1920. All edits use zero-based frame numbers.

My_AI_Made_Me_Rich_v4.mp4 contains three lines of English synthetic dialogue with music and effects. RICH_v4_No_Voice.mp4 contains music and effects. RICH_v4_Silent.mp4 has no audio stream. All three use the same video, including the bubbles and mouth animation.

## Rebuild on Linux

Install Node.js, Python 3, FFmpeg with libx264 and DejaVu Sans Bold. The board uses /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf. The voice and timing files are included so that FFmpeg's optional Flite filter is only needed to change the dialogue.

```bash
npm install
python3 -m pip install -r requirements.txt
bash render.sh
bash encode.sh
python3 board.py
python3 previews.py
python3 package.py
```

For selected frames, run bash render.sh 58 61 264 297 378 419 461 462. To change the dialogue, edit dialogue.py and run python3 dialogue.py before the rebuild. The Flite voices are rms and slt. Adjust the visible lines in src/04_home.js and src/06_car.js to match. The script writes voice.wav and levels.json. The latter controls mouth openings and antenna pulses. sounds.py creates the music and effects. mix.py lowers the effects under each line. Run bash encode.sh audio to change only the mix.

## Art

Edit src/*.js. The render script combines these files in numeric order into film.cjs. Run bash render.sh sheets to export the reference sheets and transparent character poses.

- 01 draws reusable shapes, props and the header.
- 02 and 03 control Hoody's expressions and the robot's visor and movement.
- 04 stages the piggy bank, the folded note, the graph and the high five.
- 05 and 06 control the church, the car, both steering contacts and the stolen coin.
- 07 draws the casino and jackpot.
- 08 and 09 produce the cast sheets and video frames.

## Review

The note is held at both ends through F60. The entrance spans F237–272. The owner label changes at F296. The viewer sees the coin above the cup at F378. Hoody peeks at F408 and opens both eyes at F419. The blue-star coin crosses the cut at F461–462. The jackpot ends at F549. Use the MP4s for exact timing. Each GIF is a 360 × 640 review loop.
