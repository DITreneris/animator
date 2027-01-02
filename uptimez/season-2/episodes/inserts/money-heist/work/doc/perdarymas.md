# THE ONE FIX: render of films 2-5 (2 Jan, 10:35), from the strips. 540x960, 30 fps, sound. No 1080, git, Runway.
Everywhere: bubble pop from bendri/burbulas_pop.py on every bubble (tip fixed, 3-4 frames, then still); sound re-laid to the new times, a small pop on the same frame as the bubble; held faces get a blink or a pupil move from real drawings (not in protected holds: lion, silence before it, Pam "Okay.", handshake); nothing else changes.
Output replaces serijos/siusti/<Film>_juodrastis.mp4; first copy the current one to siusti/senos/<Film>_0945.mp4.
Voices: own local voices, no cost, same voice as now, only faster where noted; check with the speech recogniser that the words are understood.

Going Up (patikra_2/v12): "Guard this." 0.65 s, "Not impressed." 0.80 s. About 23.1 s.
One Sip (s3/v9): about 17.8 s.
Going Down (patikra_4/v9): NEW landing drawings nauji/nusileidzia_01..16.png (one canvas, same scale and place; feet per pose in nusileidzia.json [x0,y0,x1,y1]; 01 falls, 02-05 feet reach, 06-09 hit with hair up, 10-11 loses balance, 12-15 settles, 16 breathes out with closed eyes). Head must be the size of his other poses in the film. Use:
  Vale's ledge: fall -> 04 -> 07 -> 08 (hit, held) -> 10 -> 11 (wobble) -> 14 -> his sitting drawing; "Safe?"; 
  between "Safe?" and the crack: 16 if it can sit believably (crouched on the ledge), i.e. he may stay crouched instead of sitting: then 13 -> 15 -> "Safe?" -> 16 breath out -> crack. Choose the simpler one that reads best.
  Dentist's ledge: fall -> 05 -> 08 -> 09 -> 12 -> looks at Otto. So the two landings differ and the old hit drawing stays only for the car.
  "Obviously." must not overlap "Safe?". About 20.9 s. Make the two strips (going_down_1, _2) again with these drawings and look at them full size BEFORE the render.
Not Mine (s5/v10): "No comment." 0.60 s, "We're open." 1.0 s; the shrug's suit slightly brighter than his calm drawing: match it. 22.0 s or less.

Before you report: newest motion_gate (with and without cuts), animation_check, LUFS -14..-16, peak <= -1 dBTP, BT.709; look at a 4 fps sheet of the finished file and at every changed place. Report: length, gate numbers, still weak. Delete raw frames. 8 GB RAM, 8 GB disk, three agents.

# After the render (11:00), only with Tomas's notes, all together
1 Going Down TV: dark ~0.3 s on him (he notices), then falls. 2 Going Down dentist ledge: push-off before the tucked jump (nusileidzia 12 -> 05?). 3 Going Down wide shot: TV must stay off (viewer G). 4 Not Mine: muzzle flash longer (now 1-2 frames), lamp goes out after it. 5 Going Up: the scarf man is the weakest again in both lists.

# Tomas 11:05 (asked what correlates, what to fix; waits for his go)
- Not Mine end: Dad's profile (19.1-19.6) is another Dad and is cut at the trousers -> OUT; front Dad from film 1 only, eyes to the TV. TV: not the retro set but the canon OFFICE TV, black flat screen on two ceiling rods: e04/uptimez/season-2/episodes/inserts/follow-the-money/office/office_v1_cain_tv_clean.png (also in the e04 repo set 47_take1).
- One Sip 0-2.3 s: front poses virve 12-16 put the rope through his head -> never use them. Only virve_sonas / virve 2-11 (rope beside the head, as film 1). "Perfetto." = virve_sonas 3 (salute, smile).
- One Sip 12.6-13.9 and Going Down 0.9-1.9: after the cut only a stub is left above his fists. Wrong: the cut is at Pam's desk, so the whole length from desk over the sill to his fists must slide out of the window and fall with him.
- Ordered: siusti/gemini5 (8 poses).
