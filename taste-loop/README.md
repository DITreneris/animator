# taste loop (working title)

16 generated frames `taste_01..16` (1080x1920): a crowned brain on a velvet cushion, a crown on a telescoping rod
under a brass arm, a silver spoon with a sugar crystal on a wall pivot, a tongue on an engraved silver plate,
a red thread over two pulleys from the plate's lever to the arm, a gothic gilt cabinet.

## Measurements (2 Dec)

- **The 16 are 8 pictures played forward and back.** Frame k equals frame 17-k pixel for pixel (9 = 8, 16 = 1).
  So the "seamless" join 16→1 is 0.0 because 16 *is* 1, and the film undoes itself: the crown goes back up and the
  spoon lifts away with the sugar still on it.
- Steps between the 8 pictures: 3.8, 4.3, 4.8, 8.2, 8.1, 8.7, 6.7. Too big to play as frames at 30 fps.
- The still parts boil: the arch changes 2.9-6.5 against the mean picture, the base 2.8-6.0, the tongue 6-10.5
  (redrawn texture each time), the plate 6-10.
- What really moves (change maps against picture 1): the spoon swings down to the tongue's tip (1-3) and rests
  there (4-8); the crown comes down its rod (5), touches the brain (6), fits over it (7) and is pressed down with
  the brain bulging out of it (8). **The thread and the arm do not move** (thread within 1-5 px, arm within 7 px):
  nothing in the pictures causes the crown to fall. The sugar never leaves the spoon; the tongue never reacts.

## Build

**A puppet from one master and its edits** (the "sixteen renders" case, here eight). Picture 1 is the master and
the plate; the spoon is cut once and turned about its wall pivot; the crown is cut once and slid down its rod;
the crown-on-brain layering (front band before the brain, back band behind it) and the bulge come from pictures 7
and 8, used only inside the crown/brain zone. The thread, the arm and the sugar are drawn on the clock.

## Open decisions (for the grill)

1. The reset: how the crown gets back up and a new crystal arrives without rewinding.
2. The cause: what makes the crown fall (the thread is the obvious linkage; it must visibly act).
3. The tongue: does it take the sugar (a curl / lick), drawn by warp or from one new edit.
4. Frame 0 / the thumbnail: the crowning, or the spoon arriving.
5. Title and music.

## Tongue-curl edits (Gemini, asked as an edit of picture 4)

Registered to picture 4 (ECC affine; all three are 1438-1449 x 2576, scale 1.00). All three are full redraws
(correlation 0.91-0.95, the arch and base off by 7-8 against the master), so only the tongue zone may be used.

- **A** (corr 0.926): the curl works, the spoon is empty, but the whole tongue is rebuilt bigger and swollen
  (pedestal zone 11.3). Backup.
- **B** (corr 0.907): **rejected.** A mouth with lips appeared under the pedestal and the spoon was redrawn with a
  second, hanging handle (two spoons).
- **C** (corr 0.954): **the pick.** The tongue's left half keeps the master's shape, the tip curls up at the
  right front with the crystal on it, the spoon is empty and resting where it was (tongue zone 17.6, pedestal 8.1).

Use: the tongue zone of C only, tone-matched to the master, feathered across the plate. Flat → curled cannot be
morphed (two tongues); it is a one-frame swap on a beat, the lick being fast. The crystal on the spoon sprite
vanishes on that frame and C's crystal on the curl carries on. Board: `board/tongue_curl_edits_vs_master.jpg`.
