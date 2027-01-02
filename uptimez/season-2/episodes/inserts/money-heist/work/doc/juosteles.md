# Motion strips for the one fix (2 Jan, 10:05). STRIPS ONLY, no film render, no sound yet.
Recipe for every place: preparation -> contact -> settle -> one small face/eye action. Real drawings only (sheets, nauji/, clips, or the drawing's own pupils/lids). Never bend, glue, squash or breathe a figure by code. If no fitting drawing exists: say so, show the nearest, do not invent. Camera stands while something moves. No new lines. Protect: lion hold, silence before it, Pam "Okay.", handshake.

Output per place: one PNG strip, 6-10 successive drawings (on twos unless noted) at 300x533, film second under each; top row OLD (from the current siusti/*_juodrastis.mp4), bottom row NEW, same seconds. Save in serijos/juosteles/<film>_<n>.png. Also write serijos/juosteles/<film>.json: list of {n, old_start, old_end, new_len, what}. Keep the code so the film can use it directly (new folders, old ones untouched). Look at every strip at full size yourself and correct once before reporting.

Going Up (base patikra_2/v11; new v12)
 1. 0.5-1.4 "Guard this.": robot blinks, looks at the bag (its screen eyes); hold shorter.
 2. 9.0-10.1 "Not impressed.": about half as long; light goes off right after the line.
 3. 17.5-18.2 theft: hide the step from beside to behind the desk with a close shot of the bag and his hands (real drawings fk_1-18), come back with him already there.
 4. 19.5-20.5 "Perfetto.": shorter; eyes glance at the robot, then the line.
One Sip (base s3/v8; new v9)
 1. 6.0-6.6 big pull: desk travels clearly farther (at least x1.6), he rises less high if the sill hit allows; else first a small then the big jerk. Rope taut, one line.
 2. 9.7-10.6 Pam takes the rope: pose change brace -> pull -> loop, rope twitches, he outside jolts.
 3. 4.9-5.9 Vale: glance, click, dark; about 0.6-0.7 s total.
Going Down (base patikra_4/v8; new v9)
 1. 4.4-5.1 landing on Vale's ledge: ~0.3 s: hit, curled, sits.
 2. 10.1-10.8 landing on the dentist's ledge: a landing drawing + small dust, then crouch.
 3. 5.1-6.4 "Safe?"/"Obviously.": he exhales / looks up, then ledge breaks; cut the flat part.
 4. 14.3-16.2 bag: slides slowly, tips, falls accelerating, turns a little; in his arms the arms+body give, then recover.
Not Mine (base s5/v9; new v10)
 1. 2.9-4.0 "No comment.": shorter dark.
 2. 5.0-5.7 shot: cloth slips / finger on trigger readable FIRST, then muzzle, lamp, dark (Tomas's clip of Mustard firing is in s4/mustard).
 3. 6.9-7.6 coffee: thin stream + separate drops instead of a lump, clearly out of the cup.
 4. 20.3-21.77 end: after "We're open." one chip drops on the table (code prop), his eyes go down to it, hold.
Everywhere: bubble box pops in 3-4 frames (scale .80 -> 1.05 -> 1.0 from the tail tip), text then still. Write it once in your film code; show it in one strip only.
Report in English, short: per place good / weak / missing drawing.

# State 10:30: 17 strips done and sent (juosteles/*_juosteles.png), waits for "tinka". Then ONE render of the four films.
New pictures: nauji/filipe_guzteli.png, cain_tempia_1-3.png (iskirpti5.py; source src/cain_tempia_lapas.jpg).
Film code ready: patikra_2/v12/film12.py (23.1 s), s3/v9/os9_film.py (17.8 s), patikra_4/v9/gd9_film.py (20.9 s), s5/v10/nm10_film.py (22.0 s).
Before the render: bubble pop (bendri/burbulas_pop.py) in all; shorter local takes: "Guard this." .65, "Not impressed." .80, "No comment." .60, "We're open." 1.0; GD "Obviously." not over "Safe?"; relay sound; NM shrug suit slightly brighter than its neighbours, match it.
Optional drawing: thief landing on bent knees (the same hit drawing is used three times in Going Down).
