# Order 13: Sofía's S2 hands painted on her work frames (the canon method)

Tomas 22 Dec ("paruošk"): her hands must be HER hands (*Coming to the Meeting*: slim, pointed dark red nails, the gold bead
bracelet), not library cells. Each work frame has her rig's code hands (Gemini needs hands to repaint, Tomas 22 Dec); one Gemini edit per work frame: attach `s2-hands-work/<id>_work.png`, paste its prompt,
**two takes each**, keep both. The paints come back as `<id>_gemini_A.png` / `_B.png`; they are cut out against the
same pose drawn without hands (`<id>_nohands.png`) (`characters/work_frames_s2_hands.py` makes the frames; the cut = what the paint has that the frame has not).

Frames: `s2-hands-work/work_frames_sheet.png`. The figure is drawn at x, feet 2050, scale 4.0 on 1080 x 1920, as the
*Coming to the Meeting* work frames, so the cut lands back on the rig in its own coordinates.

- **W1_rest**: left of image: relaxed, hanging at her side; right of image: relaxed, hanging at her side → `13_W1_rest.txt`
- **W2_mug**: left of image: relaxed, hanging; right of image: holds a white coffee mug by its handle at chest height → `13_W2_mug.txt`
- **W3_spoon**: left of image: holds a silver teaspoon up between thumb and index, bowl up; right of image: relaxed, hanging → `13_W3_spoon.txt`
- **W4_sheet**: left of image: holds a blank white A4 sheet out, thumb on its front, fingers behind; right of image: relaxed, hanging → `13_W4_sheet.txt`
- **W5_point**: left of image: relaxed, hanging; right of image: points with the index finger, the other fingers curled → `13_W5_point.txt`
- **W6_palm**: left of image: palm up, open, offering; right of image: relaxed, hanging → `13_W6_palm.txt`

**Four sheets of six (Tomas 22 Dec: "sudėk viską į vieną lapą ir generuojame lapais", "duok 4 prompt, padarom 4x6"):** `s2-hands-work/13A..13D_sheet_work.png` with `13A..13D_sofia_hands_sheet.txt`. A: the basics (rest, mug, spoon, sheet, point, palm); B: the season's props (napkin, spoon on the glass, the soaked napkin, the toast, the CV, the pen); C: gestures (hip, both hips, one moment, thumb up, palm on chest, lapel); D: more (button, phone, wave, stop, handbag, shush). Each cell is the frame from y 400 down, 600 px wide; the returned sheet is resized to the sent size, split by the grid, each cell scaled back onto its frame (x 0, y 400, scale 1080/600) and cut against `<id>_nohands.png`. The per-frame prompts `13_W1..W6` stay for redos.
