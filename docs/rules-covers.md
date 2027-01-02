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

12. **"Too much empty space on top" has a limit.** The app's controls and the grid crop take the top 240 px. Lift the title to just under that line, and win the rest with a closer camera, not a higher title (lesson 312).
13. **After a closer camera, look for straight cuts through a figure.** A bent or turned figure is drawn on its own sheet; a sheet as wide as the film's frame slices a head at the new edge.
14. **Two parts, two pictures.** One cover per part in the same title type and place, but a different number of people, so the pair is not taken for one film on the channel.

15. **An object lost at 120 px: the wall first, its size second.** Measure the contrast of the object and the title against the wall. *Toothgate*: a white tooth on light blue 2.7, on deep blue 6.2; the yellow title 1.9 and 4.3 (lesson 317).
16. **A story object grows together with what holds it** (hand, bagel and tooth, +25 %), as if it came nearer to the camera, and only as far as the joke stays true: a tooth that must fit his gap is not made absurdly big. Leave clear wall between it and the face, or the two melt at 120 px.
17. **A face caught in the middle of a movement reads as a fault.** Flora's twitching eyelid is a joke in the film and a deformed eye on a still. A cover takes a face that is finished: a look, a smile, a shock (lesson 318).
18. **A threat needs its target between the blades.** Scissors in front of headphones and a leaf melted into one shape. Turn the target so that it stands clear in the open tool, against the plain wall (*DJ Jay 2* A v1 → v2).
19. **A headline is searched in the script before it is recommended,** also one that comes from a review or from me (lessons 314, 318).
20. **A headline or title stands alone for a stranger.** No "he", "she" or "it" without a name for them, no half of a
    sentence. *HE PROMISES.* was a true piece of a line and meant nothing; *LOWER TAXES? YES.* is a whole question and answer
    from the film (lesson 319).
21. **The object of the joke is where people know it.** A wig in the air was a grey shape; on his head with one side up and
    the bald skin under it, it was a wig (lesson 319).
22. **No face and no limb is drawn or bent by code for a cover.** First the character sheet, then the library: Cain's smile
    with his eyes up was already on `SOT_politician_v2.png`, Ruby with whole arms is R01 (lesson 319).
23. **The painted set goes, the people stay.** Figures cut from a Gemini painting onto a plain wall: the evening colours, rails, windows and glows go by colour, an outline stays only beside what it outlines, dark hair gets its own box. Look at every edge at 2x: my trimming box had cut Ruby's elbow (`cover_e03_v1.py`, `matte`; lesson 320).
24. **A headline the face denies.** I AM SMILING. over grinding teeth: a stranger gets the joke without the film. Look among the script's lines for the one the picture contradicts, before thinking of a new one (lesson 324).
25. **A thing on a cover stands on something.** A money bag laid over a table's front floats. Put it on the table top or on the floor, and take away what it would cut in half.
26. **Censorship on a cover is dark.** Squares in the colour of the skin vanish at 120 px; near-black ones with a little of the skin's variation read at once. The rest of the face, the hair and the gesture stay whole: the joke is that everyone knows her (*Anonymous* A v1 → D v2, lesson 325).
27. **An innocent gesture beats a loud picture.** The witness who waves hello was picked over the shouting headline and over the money. Keep the waving hand whole when the figure grows.
28. **A figure off its painted room:** flood the room's own colours from the edges up to the ink, and take the chair, the ears and the hands by the ink alone; two methods joined left no holes where one did (`cover_zoe_v1.py`, `cut`, `inked`).

29. **After the last change to the film, rebuild the cover and compare it with the approved picture.** It is drawn from the film's shot, so a later lean or face changes it too (lesson 326).
30. **A figure shares its outline with what stood behind it.** Cut off a sofa or a wall, she loses half her line. Draw an ink line all round after the cut, and look at the elbows, the hair's ends and the earrings at full size (`her-version/covers_v1.py`, `alone`).
31. **A card in the scene goes blank, not away.** Painting the card out left a smear on the table; its words gone, the card still stands and the headline is the only thing to read.
32. **Two parts, one kind of joke.** I STAYED CALM. over fountains of tears and I FORGIVE HER. over a scream: her own lines, and her face denies both. Two people on one, one on the other (rule 14). "Her" without a name was a known exception to rule 20: Tomas chose it.
33. **Cover the words: is it still funny?** The act is finished in the picture, not begun. *NOT THE HAIR!* v1: the wig raised a little, neat hair, a brush at a temple. v2: the wig off, its lining and the bald head visible, he looks up at it (lesson 333). Put the picture without its words on the checks sheet.

## 1b. Title and description (YouTube, TikTok)

Written after *Follow the Money* (27 Dec, lesson 332) and left on its branch until 30 Dec, so *The Terrace* broke it the same evening (lesson 320).

- The first ~100–150 characters are all a Short shows: the hook with the keywords, in words a stranger knows (who, what, the genre: "animated office comedy"). One or two main words stand in the title and in the description.
- **Every "he", "his", "she", "they" has its person named before it, in the same text.** "Then his employee sits down": whose? Read the text as someone who has seen neither the film nor the cover. "The boss is on a romantic date, live on TV. Then an employee shows up with a contract."
- Accurate to the film as cut, for people first; no dialogue (one quoted line at most, only if it is the hook), and no invented line; no spoiler of the last beat.
- Shape: hook (1–2 lines), one line of context with the genre, one link (season playlist) and a subscribe line, then 2–3 hashtags; no `#Shorts` (Tomas's rule; a vertical film under 3 min is a Short by its format).
- **First write the news in one line: who does what, and what does it cost him?** The title says that, not the tool it is done with. *Pick a Side*: the news is that a boss makes everyone choose and loses them; the tape on the floor is only the tool (lesson 326).
- **No "my", "I" or "our" unless somebody in the film tells it.** *My Boss Taped a Line…*: "whose boss?". A pinned comment may say "your boss": it speaks to the viewer.
- The title: a few words that sum up and make curious; never the cover's headline again. Best when it answers the cover: PERFECT. over *Worst Date on Live TV*.
- Kept in `<film>-release-vN.md` with the pinned comment, TikTok line and two spare titles.
34. **Figures from one clip are split by their shapes, not by a straight line.** A cut down the middle took a strip of Ruby's hair and
    left it on Don's half: a dark line on her forehead on the cover (lesson 338). Look at every face and every outer edge at 2x before the A/B/C sheet goes out, not after the pick.
35. **Small faces on the checks sheet are a fail, not a note.** If at 120 px you look for the face, move the camera before sending. Take away the floor and the feet; without a floor in the picture a short character can stand as high as the other's chin (*The Double Agent* 15b part 2, lesson 339).
36. **The story object goes where nothing is behind it.** The clip between two people covered a face and a hand; on the robot's free side, against the plain wall, it reads at once.
37. **Clean a painted take before cutting it, not after.** The wall's shadow comes along as a pale strip on a wall of another colour. Take the wall AND its shadow (the same hue, darker, joined to the wall) out of the take first.
38. **A held thing obeys the hand and its own weight.** Before sending: is it smaller than the hand that holds it (or as big as it is in the film), what holds it up, and which way does it hang? Pity's keys were
    drawn larger than the hand and lay on the air beside it, so that they could be seen at 120 px; Tomas saw it at once. Now two fingers hold the ring and the keys hang straight down, smaller than the hand. Rule 16 already said that the hand grows with the object, and I had not checked it (lesson 344).
39. **A head joined to a body in the film shows its joint on a cover.** The step at the jaw and the pale line under it are not seen in motion. Draw the figure in one piece, and look at the neck, the sleeves and the shirt at 3x.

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
(*The Best Candidate* v4: a title swapped over an unchanged picture, the ban sign), `uptimez/src/thumb_dh_loops.py`
(*Daddy's Home*, two loops: any shot of the film through a cover camera, with the checks sheet).
