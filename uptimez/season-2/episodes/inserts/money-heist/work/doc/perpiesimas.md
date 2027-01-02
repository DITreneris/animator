# One redraw of films 2-5 (2 Jan 2027, 09:15). Stills approved with an outside audit (One Sip 85, Going Down 83, Not Mine 80).
Result per film: ONE 540x960 30 fps draft with sound, built from the approved stills (perziura_v10 / perziura_v5 / s5/v8) + the newest film code. No second version, no 1080, no git, no Runway, no new props. Old drafts stay untouched: new folders.

## For all
- A contact is never one frame: before / contact / after, each from a real drawing. Code never bends or glues a figure; whole-figure shift, small turn and squash on contact are fine.
- After every hit the parts stop in order: head first, body, then legs (next drawing of the same sheet), then rest. Extreme of a swing = short hold; fastest on the way back.
- Loaded rope = straight and taut; only the free end below the hands waves. Rope length constant. Hands do not slide on it without a regrip.
- One thing moves at a time; where the joke is, the background and the camera stand. Payoff readable at 270 px wide.
- Pam, Vale, Dad: minimum movement, same face. Only the thief is big. Nobody adds a line. Keep all lines.
- Car everywhere at X0=285 from perziura_v5/sedi.py; wheels stay on the road, only body dips, rebounds once, settles. Seat: deeper dent + stronger contact shadow than in the stills (two viewers only half believed it).
- No seamless-loop tricks that bring a person back wrongly: plain cut.
- Bubbles >=43 px at 1080, out of dead zones. Style: drawings on twos.

## Going Up (~24 s)
1. Last picture: Cain returning with the bag in the lift is REMOVED, plain cut. 2. Dentist: two CLOSE shots (wants a patient; thief panics, hits button). 3. New doorway stills v10. 4. Ends of movement: 0.1-0.2 s hold before each answer.

## One Sip (~18 s)
1. Opening: calm, then a hard jerk: 0.0 Pam reaches, 0.2 he puts his weight on the rope, 0.4 taut, 0.5 desk jerks, 0.7 mug slides. 2. Swing with different leg drawings. 3. Vale: sees, thief begs, calm click, dark. No smile, no line. 4. Big pull uses the NEW picture pam_traukia_2 (already in one_sip_kadrai.py d2/d3, TRAUKIA2, KT2): brace (hold ~0.2) -> short jerk in which the DESK visibly travels, rope taut -> head hits sill -> legs still rise one or two drawings -> he drops back, rope taut again. Mug goes up with the jerk, clear of her fist. 5. Rope passes the knot and the window as one line in every shot. 6. "Perfetto." clear of the buttons. Ending height = Going Down's opening.

## Going Down (~21-22 s)
1. Catch: on contact Cain as a whole drops a little towards the window, thief's legs still go down, then both settle; ~0.3 s silent hold; then the smile and "Vote Cain!". 2. TV remote: pose on TV = pose outside; click, screen off, THIEF'S OWN WINDOW/light goes dark and he starts falling on the SAME drawing, one sound accent. 3. Car landing: dip, rebound, settle; legs swing after. 4. Cain at the sill: hips stay inside, free hand on the frame/sill; bag leaves the fingers before it falls; bag turns a little while falling and lands with weight (arms and body give). 5. Hold on the bag in his hands before "Perfetto.". Opening = new ending height of One Sip.

## Not Mine (~21-22 s)
1. "Me.": a small raised hand like a pupil ONLY if such a drawing exists; else as is. 2. Vale: glance to the street, glance to the switch, click, dark, then "No comment." (different from One Sip). 3. Lamp: lit / flash / dark / street light changes / detective looks at it. No extra particles. 4. Pam: yellow flash and sound arcs REMOVED; cup at lips, small head recoil, coffee in an irregular stream, big drops farther, same face at once. 5. Sticker close shot LONGER: coffee runs to it, corner curls, gap shows, logo under it NOT yet readable. 6. "Whose is this?": shrug = elbows at the body, palms up, shoulders up, head tilted; never hands over the head. 7. Cain on the stairs: same side in, lit window, same side out, light off, even rhythm tap-tap-TAP. No smile while running. 8. Hiding: peeks / reaches / sees detective and is gone, the third shortest. 9. Payoff: sticker starts to peel 0.2, falls 0.3, his eyes follow it 0.2, LOGO clear and still >=0.5 s (take 0.7 if the length allows). His smile stays. 10. End: cards calm / eyes to the TV / hands stop / cards down / only then the head turns. No wide eyes. Cards never vanish; no grey chair slab.

## Before you report
motion_gate (newest, real cuts, whole and per shot), tools/animation_check.py with voices and cuts, loudness -14..-16 LUFS, peak <= -1 dBTP, BT.709 tags, a 4 fps sheet of the finished file LOOKED AT, plus the 8 fps strip of every contact above looked at in full size. Fix what you see once. Report: file path, length, gate numbers, and plainly what is still weak or what you could not do.
Memory: `. /tmp/cv/env.sh`, render in halves, foreground.

# Known after the redraw: for the ONE fix (wait for Tomas's notes, then all together)
- Both new viewers: falls that end in a sitting pose with no landing (Going Down: Vale's ledge, dentist's ledge); big pull reads only if the desk's travel is seen; cut-off rope end; Cain holds a man with no strain; Going Up thief jumps behind the desk; old man in Going Down appears behind the car from nowhere; Vale weakest in Going Up and One Sip.
- Going Up: drag-out without a grip. Not Mine: coffee jet a solid lump, gunshot cause unclear, cards stand on chips, acting 35 %, lips.
- TV-off = fall: one viewer got it only from the sheet.

# Four outside audits of the redrafts (2 Jan, 10:00), checked on the files. NOT STARTED: waits for Tomas's "darom"
Causes: (1) nothing moves after a line or a pose: still frames GU 56 %, OS 46 %, GD 42 %, NM 71 % (NM 20.33-21.77 is 43 frames still); (2) answer without landing: GD dentist ledge has NO contact drawing (falls -> already crouching at ~10.27), GD Vale ledge only ~0.13 s, OS desk travel small; (3) everything enters at once: bubbles appear whole in one frame in all films.
Do: trim flat tails (GU 0.63-1.27, 9.1-9.87, 19.63-20.47; OS 11.37-12.13 stays calm; GD 5.6-6.2; NM 3.17-4.0, 19.13-19.7); bubble box 3-4 frame pop, letters then still; landings; blink/lids on held faces from existing drawings; last beat of each film (NM: one chip drops after "We're open.", OS: drop sound + cut).
Keep: lion hold, silence after the sticker, OS "Okay." calm, handshake.
Refuse: camera shake, whip-pans, flashes, parallax, squash/skew/breathing by code, HUD, LOCKED/ALARM icons, new lines ("No sugar!"), wheel spin (car is parked), reporter noticing, Dad looking at the viewer.
