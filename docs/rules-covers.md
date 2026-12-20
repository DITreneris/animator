# Rules: covers, thumbnails and channel art

What this repo has actually learned about covers, from the ones that failed and the ones that passed: the Office
Noir covers (lessons 45–48), *Secret Santa* (v2 rejected, v3 A/B/C, B2 *LOVE DENIED.*, 7 Dec), the remix covers
(*0:01*, *Meet the staff* trailer v1 → v2, 8–9 Dec) and the UptimeZ YouTube banner (v1–v3, 9 Dec).

## Read this

- Before drawing any cover, thumbnail, Shorts frame 0 meant as a cover, or channel art.
- Before fixing a cover after a review: §3 says how to triage the review first.
- If a lesson in [`lessons.md`](lessons.md) is newer than this page, the lesson wins.

## 0. What a cover is for

A cover is not a nicely laid-out frame of the film. It competes with hundreds of others in the feed and must win in
half a second, on a phone, with no sound and no reading. Order of importance: **comedy first, characters second,
brand third.**

The test before anything is drawn, in one line each:

| | Pass | Fail we shipped first |
|---|---|---|
| One emotion | strong, readable at 120 px: shock, outrage, clueless, suspicious | Pam "bored" in a cropped close-up (Secret Santa v2); all neutral (Meet the staff v1) |
| One conflict | person vs thing or person vs person, in the picture | a line-up of the cast (Secret Santa v1, Noir v1) |
| One main object | the thing the joke turns on: the present, the robot's screen | a gift tag with five words on it |
| Words | one headline of 2–4 words, nothing else that must be read | seven labels (v2), two logos and a tagline strip (Meet the staff v1) |
| Colour | warm: a yellow or gold title, red; the biggest mass at 120 px is not green | a green screen as the main object (*The Best Candidate* v3.1: "žalias viršelis nėra einamas YouTube", lesson 299) |

## 1. Composition

1. **Faces own the middle.** Each main face about a quarter of the width (≈250–300 px at 1080). Pull the camera in
   until it does; crop legs, never faces.
2. **One ensemble, not separate figures.** Overlap the group; the main character in front and in the centre; the
   others' eyes on him.
3. **Contrast the reactions.** Four faces with four different reactions is the joke (Don clueless, robot far too
   happy, Pam suspicious, Sofía knowing). Four nice faces is a staff photo.
4. **Pick each face at phone size, not by its name.** A face called "confused" read as angry at 120 px; "shock" read
   as clueless. Draw a face strip at 120 px and choose by eye.
5. **Words on a prop or screen compete with the headline.** Replace them with an icon: a crossed-out heart instead of
   PERSONAL DATA DETECTED, X eyes instead of ERROR.
   **The headline does not repeat the icon.** With a ban sign on the screen, a title that names the ban says it
   twice; a question the picture answers, or a line the picture contradicts, is the joke (*TOO OLD?* over a
   crossed-out 60+, lesson 299). A screen is about 55 px wide in the feed: one shape; a number goes *over* its
   slash with a white edge, or it is lost.
6. **Nothing behind the title.** A plain, lit wall; no wall signs, posters or portraits under the letters. Remove the
   set's own signs for the cover if needed.
7. **No bands.** No black strip, no company-name card, no empty third. If there is space left, the faces are too small.
8. **The brand once, small.** One lockup at most, never twice; the series is said by the characters and the style.
   **A series that has its own lockup keeps it:** before the first sketch, put the series' earlier covers side by
   side. Hoodyz covers all carry the ME + MY AI bar with the episode's label; that bar is the one brand, not a band,
   and the headline never repeats its label (lesson 292: *Photo Booth* v1 dropped it, v2 put it back).
   **A season's covers share one dressing:** a Christmas cover takes Happy Compliance v12's (a fir branch in each
   top corner with a red and a gold bauble, the title in gold) by importing `cover_hc_v12.branch(calm=True)` and
   `headline_gold(soft=True, lw=18)`, never a redrawn copy; render the old cover after the import to prove the rigs
   did not change (lesson 297: Secret Santa v14b).
9. **Draw it with the film's rigs and canon looks** (characters/README in DITreneris/uptimez: office looks unless
   the cover is for an episode with its costume), and the film's own title type (the trailer's slam, Lilita One for
   the jokes). A cropped film frame keeps the film's clutter. A shot function can be drawn as vectors through a cover camera
   (`hoodyz/photo-booth/cover_lib.py`: its surfaces as RecordingSurfaces, then painted scaled; lesson 292).

10. **Check a headline against the script, and a prop state against the film's set file,** before saying the film
    does not have it (lesson 299: "Ageism detected." was beat 3.7, and the red screen was the monitor's own state).
11. **A cover's colour is its biggest mass.** Before recolouring the title, name the largest colour area at 120 px;
    a new title colour does not change a green cover.

## 1b. The title standard and the cover gate (20 Dec, *First Search* v39)

A review of three covers found the titles at three heights and three places: each title had been fitted (shrunk to
900 px) and placed by eye per picture. From then on one standard, the picture framed under it
(`uptimez/src/thumb_fs_v39.py`: `headline_yellow`, `gate`, `--selftest`):

| | Standard |
|---|---|
| Size | Lilita One 140 at 1080 (caps 99 px); never shrunk to fit |
| Lines | 1 or 2, broken greedily at 840 px; a third line means the headline is too long |
| Place | the first line's outline top at y 280, centred at x 540, 14 px between the two outlines |
| Style | the yellow title of *The Best Candidate* v4 / *The Onboarding* v3 (gradient, light top, drop), outline 18 (9 px outside) |

The gate, measured on the PNG (each check fails its plant in `--selftest`): 1080×1920; 2–4 words; ≤ 2 lines at the
fixed size; widest line ≤ 840 px; title inside the grid crop; plain wall behind it (< 1 % not wall within 24 px);
title-to-picture gap 30–90 px (more is an empty third: the faces are too small); caps ≥ 10 px at 120 px; the
biggest colour at 120 px not green. By eye: one emotion, one conflict, one object; the faces' reactions at 120 px.

**Hands on a cover are the canon's rows, not the film's** (same day: "blogai su visom rankom"). A cover drawn by an
older film's renderer inherits that film's hands (First Search's kit balls, the Client's coded hands). Name the rows,
draw them in the cover's process only, and run `canon_picture.check` on the still (`--flag`): the old A had 5 skin
balls, the new 0. The Client's Gemini `client_hands` are not flagged and his face is tinted red, so the gate cannot
see his hands: looked at 1:1. A still from a film: switch the blinks off (Pam was caught with her lids shut).

## 2. Measure before showing

Every cover ships with a checks sheet next to it:

- full size; **120×213** (the feed); the **profile-grid crop** 1080×1440 (y 240–1680): title and every face inside;
- the title and faces clear of the app controls (top ~240 px, right column, bottom ~250 px);
- for channel art: the device crops (below), and the file's real size measured with PIL, not trusted from a preview.

## 3. When a review comes in

1. Table every point as OK / partial / fail / disagree, with the evidence (pixels, crops, the file).
2. Write what correlates: most points have one or two causes (brand before characters; a camera too far away).
3. Disagree where the review contradicts itself or the measurements: a corporate font for the slogan would make a
   cover that is "too corporate" more corporate; a genre line that is 6 px on a phone is not added; a reviewer who
   measured a downscaled copy is wrong about the file size.
4. When the concept itself failed (not the polish), make **three different covers**, each one emotion / conflict /
   object, and let Tomas or a review pick; then improve the winner, don't start over again.

## 4. Channel art (YouTube banner)

- 2560×1440, under 6 MB. Every device shows only the centre **1546×423** (x 507–2053, y 508–931): the name, the line and
  every face go there. Desktop shows the full width of that band; TV the whole picture.
- Big busts, two each side of the name, looking in; the bodies fade into the background under the safe zone (no floor
  to mismatch, no hard cut on TV).
- Check at 390 px wide (a phone): faces and the name must read; a slogan at that size is decoration.
- The name bigger than the stock lockup; "INC." secondary; one visual joke that matches the slogan (the robot's ERROR
  face for *System Failure*, the pulse going from green to broken red).

Code: `uptimez/src/yt_banner.py` (`--guides`), `uptimez/src/thumb_ss3.py` (Secret Santa covers),
`uptimez/remix/cover_staff_v2.py` (Meet the staff, on the remix branch), `uptimez/src/thumb_bc_v4.py`
(*The Best Candidate* v4: a title swapped over an unchanged picture, the ban sign).
