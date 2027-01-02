# Rules: motion (poses, holds, impacts)

From *Prompt Telephone* loop v3 (lesson 285) and the practice research of 9 Dec. Frame counts are at 30 fps, converted from 24 fps animation guides and 60 fps game-feel guides: starting values, tuned by eye on a motion test. If a lesson in [`lessons.md`](lessons.md) is newer than this page, the lesson wins.

## Read this

- Before animating any bar, and before calling a board "ready to render".
- Run `python3 tools/motion_gate.py FILM.mp4 --cuts shots.json` on every render, the first draft included, and read its **M4** table shot by shot: act / wriggle / jump / still / sway. M4 FAIL stops the film: no "final", no 1080, no cover, and the final is not even offered (Tomas, 28 Dec, lesson 323). A pause he chose is named with `--hold NAME`.
- The gate is the one on `origin/main` now, not the one in this checkout: `git fetch`, `git show origin/main:tools/motion_gate.py`. `--cuts` holds the film's own cut list; run it once more without, since a flash or a camera jump read as a cut hides one shot and names another (lesson 326).

## 1. A pose change is four phases, never one lerp

| Phase | Frames | Rule |
|---|---|---|
| Anticipation | 5–8 | 10–20 % of the travel the opposite way, ease in and out |
| Action | 3–5 (2–3 for a slam) | accelerating; on ones |
| Overshoot | — | 5–15 % past the target (15–25 % for a big cartoon beat) |
| Settle | 8–12 | one or two shrinking bounces: a damped spring, damping ratio 0.4–0.6 for heads, hands and props, 0.7–0.9 for torsos |
| Hold | 6 at least, usually 15–45 | a moving hold (section 2) |

Every frame is a function of its number, so the spring is the closed-form underdamped solution, not a step-by-step integration. Slow in, very fast across, slow out: the contrast is the impact.

## 2. No hold is frozen

- **Breath:** torso scale Y +1–2 % on a 90–120 frame sine, a different phase per character.
- **Blink:** 2 frames closing, 1 shut, 3 opening, with a half-shut drawing each way (straight open-shut-open reads as a dropped frame). Every 60–120 frames, ±30 % from a seeded generator per character; never two characters together; one more on each head turn or change of gaze. Panic: 2 closing, 3 opening, no hold. A change of thought ("...Finally."): 3, 2, 4.
- **Eyes:** a change of gaze takes 3–4 frames. Panic: 2–3 darts of 2–3 px with 6–10 frames between.
- **Drift:** over a hold of 15 frames or more the pose eases 1–3 % further its own way.
- A still screen in an insert needs its own life: a cursor, a blink of the face on it, a slow push-in.
- The engine's line boil is not life (lesson 285).

## 2b. Held paintings (Gemini stills): the same rule, on the picture (lesson 331)

- §2 applies to every held painting with people, not only to rigs: breath, head sway, blinks, a nod on the stressed word, all as displacement fields on the still before the crop (`uptimez/season-2/episodes/inserts/follow-the-money/ftm_alive_v3.py`).
- Size it in phone pixels in the final crop: at least ~1 px per frame on a 540 screen at the fastest point; wide shots get more (×1.6–2.6).
- Blinks are found from the eye whites inside the eye band of each head; paint them only when both eyes are found.
- A figure's breath goes on its plate before a passer-by is drawn over it.
- Measure before and after on the whole film: per-second share of frames under 0.15 mean change (270×480 grey). Report it every round.

## 3. Not everything at once

Two characters, or two limbs of one, never start on the same frame: 2–4 frames apart. The head follows the torso by 2–3 frames; a tie or hair by 3–5 (a looser spring, 0.3–0.5).

## 4. Impacts (a slam, a key stab)

- Wind-up 6–8 frames, strike 2–3 frames, the fast part stretched 1.2–1.4× along its path for 1–2 frames.
- Hit-stop on contact: 3–4 frames for a slam, 2 for a key.
- Camera shake along the blow, 15–25 px at 1080×1920 (6–8 px for a key), decaying to nothing in 4–6 frames. A shake that does not decay reads as a broken camera.
- The sound on the contact frame or one frame after, never before ([`rules-sound.md`](rules-sound.md)).
- Do not cut on the contact frame: contact, hit-stop, then the cut in the settle, or the reaction 4–8 frames later.

## 7. Life in a hold is never a loop (One Star V33m, lesson 309)

- People: no hand-held camera, no sway cycle. The speaker moves on the loud syllables of the take and is calm between words; breath is slow (~3.5 s) and in the chest only.
- Camera: still on people; a motivated move only (a snap on a hit, a push on a reveal). An insert gets one slow push one way, 5–6 % over its length; 3 % reads as frozen to `motion_gate.py`.
- In-betweens between two painted keys are smears on a real key, never a 50 % blend (it shows two limbs). No in-between across a camera cut.
- A motion pass is opt-in per shot and checked frame by frame against the last approved render: untouched shots must stay identical.

## 5. Twos and ones (open: Tomas picks on a motion test)

Characters stepped on twos (`f - f % 2`), the camera, shakes and strikes on ones. Smooth 30 fps interpolation of flat puppets reads as motion graphics; stepped poses read as a cartoon. Not decided for this series.

## 5b. The body, not the arm (23 Dec, lesson 311)

A working pose moves the hip: `uptimez/src/acting.py` (`bowed`, `rocked`, `squashed`, `sleeve`; tables `BOW`, `WALK`, `HIT`), written up in DITreneris/uptimez `docs/acting-v1.md`. A front-view figure that slides in is walked in instead. A bow needs about 1 s to read as a gag.

## 5c. Every spoken shot gets one move, and the whole figure makes it (25 Dec, lesson 312)

- A shot where only the mouth moves reads as a slide show. One move of the body per spoken shot: pose to pose, then a hold (section 7: never a cycle).
- `uptimez/src/dh_act2.py` bends a finished figure from the hip, the head later: `KEYS` per shot, `MARGIN` for a camera closer than the film's. For any other film: DITreneris/uptimez `src/lean.py`, with six ready curves, and `src/cams.py` for the camera.
- Clothes, collar, zip, face and anything stuck on the figure take the same bend. After wrapping a drawing function, find every other name it is reached by, and look at each acted shot at full size.
- A press: a target at the height of his hand, the arm over several drawings, contact, the thing gives way and springs back, and only then its answer (`dh_press2.py`).

## 5d. Cuts and cameras (24 Dec, lesson 312)

- The same person on both sides of a cut: one camera, or a move of it instead of the cut. Another person: at least ×1.3 closer or wider.
- A changed camera is compared with both neighbours, not only looked at alone.
- A new scene in the same room is carried in by the camera (a pan of about 0.7 s). Whoever is there is already at work, and speaks only after the camera arrives.
- A shot whose camera moves is drawn 30 a second, its people still 12 (`dh_cam2.py`).
- **A film that stays in one wide shot needs a camera plan too** (lesson 340): it goes near for what must be read and for the face that turns, and stands while the joke is a difference between two figures.
- **The way back shows something new:** what changed while the camera was near (he has sunk, she is watching) is the second joke.
- **After a cut the effect waits about 0.3 s,** so that its cause is seen first.
- **Heavy things rise and sink once, smoothly:** no overshoot, tremble or lean on furniture (Tomas, E08).
- **Name the height of every camera** (lesson 342): all the shots on one sheet, each marked eye level, from above, from below, tilted or insert. Five in a row at eye level before one wall read as "something is missing", and faster cutting does not cure it.
- **A height belongs to a person:** who is small is seen from above, who has the power from below, until that changes in the story.
- **Time passing gets its own shot** (lesson 342): a clock that runs, the light that goes, in the same place. Evening and then two men in the dark is a jump, not a night.

- **A close shot of the same drawing is a new drawing** (30 Dec, lesson 333): go through all its frames. The wide had hidden a body that did not move, a ragged wrist and a scrap of another frame.
- **Close on the joke's first word, wide again on the act.** Stay wide where the joke needs two things in the picture.
- **A shout moves the body:** a small squash, a stretch up from the desk on the stressed word, a settle; what he leans on stays (`YELL` in `wom_04_film.py`).

## 5e. Props and hands from frame to frame (27 Dec, lesson 316)

- A held thing stays in the same hand until we see it change. No cut between two pictures of the same person holding it in different hands.
- It changes owner on screen: half a second of the new owner holding it is enough.
- Under one camera nothing vanishes or appears: it is pushed, taken, or the camera changes.
- A hand that puts a thing down is drawn in front of what it puts it on. If it is behind, it waits above.
- A thing gets from A to B on screen, and we see what moved it. A tooth in his mouth and then in a bagel is a mistake to the viewer (lesson 317).
- What the story changed stays changed in every later picture (the gap in his teeth, on the television too).
- An action happens once across a cut: the wide shot ends before the bite that the close shot shows.
- **Everything a figure wears leaves the plate with it** (microphone, headset, cord). After a cut-out move the figure 40 px and look at the plate alone; whatever is left hangs in the air as soon as he moves (31 Dec, lesson 336).
- A rig's body drawn without its moving arm is a body with a stump: every shot has both arms, or the frame's edge or a table hides them.

## 5f. A line and its picture (27 Dec, lesson 318)

- A thing that a line praises or names fills the screen from that word, for 2–3 s; the other person's answer comes after it.
- Before the stills, list every such line with the second at which the thing is seen. An empty cell is a missing shot.
- A change of feeling is several faces in a row (about 30 frames for a big one), ending in the action it causes.

## 5g. Figures from drawings and clips (29 Dec, lesson 325)

- No code bends a painted arm, elbow, neck or head. Movement comes from another drawing or from a clip; code only shows, moves or scales a whole figure.
- The gate sees it: `motion_gate.py` **M5** (30 Dec, lesson 334). Bent frames are not acting, a shot that sways in 25 % of its frames or a film in 8 % fails, from 10 % a shot is named to be looked at. It does not see a bend under about 5 px in a sixth of a second, a head alone (too small), nor a sleeve hidden behind an arm: look at the film too.
- **Before a still is moved by code, look for the moving picture:** Tomas's uploads, the reusables, the last films. A television in a room plays a clip, never a swayed still (31 Dec, lesson 336).
- A character whose joke is that he does not react does not sway: lips, a brow, one blink. If the shot goes dead, his neighbour moves.
- After a sway or a wobble is taken out, check that the head still lives. A head that stands over a moving hand reads as glued on.
- **A clip on green:** the library's own pose (short sleeves, both hands whole) on one flat green, one picture and one short prompt; "head, hair and arms move together, the feet stay, the background stays flat green". Our set goes behind her in code, sharp and still.
- The key: smooth the green difference before cutting (a clip's colour is half size), take the green out of the edges, keep only the largest figure, clear the specks between fingers. Look at the hands, the hair and every join at 1080.
- Step through the whole clip first and list the bad frames (a broken palm, a smear, an arm that drops). They are not shown.
- For a loop, let one clip say the film's last line and then its first.
- **An action that must end on our own drawing is ordered backwards** (lesson 342): the clip starts from the drawing and undoes the action (a guard climbs down), the film plays it in reverse (he leaps into the other's arms). Check smoke, sparks and light beams: in reverse they give it away.
- **Somebody who watches, acts:** several faces in a row and something he does (runs the tape back), never a stare at a screen.

## 5h. A film of whole drawings from sheets (30 Dec, lesson 327)

- The frame stands: no shake, push or zoom to make a still look alive. Whole drawings follow each other; nothing is stretched or blended between them.
- Before any order: a list of the drawings there are, used and unused, and why. Then one sheet for the whole scene.
- Register every drawing by things that cannot move (table foot, rail, plate, door), never by a lamp or a person.
- Whoever does not act in a drawing is held from one drawing, so only the actor moves.
- One person across sheets: compare nose, irises, hair, lips and skin of every drawing with the character's library, on one contact sheet and in numbers, before the first render. Correct them once, where drawings are read. Measure again after the light is graded.
- Look at a colour mask drawn over every drawing before using it (wine is the colour of lips, a nose's shade the colour of hair).

## 6. Checking

0. The gate runs on the file that is delivered. A film split into parts is checked part by part: the whole can pass while a part fails (*Good Aim*, 39 %).

1. The board of stills checks staging only.
2. A motion test of the hardest bar at 540 px before the full render (on "render").
3. `tools/motion_gate.py`: M1 no frozen stretch over 30 frames; M3 mouths; M4 somebody acts in every shot and in 40 % of the film; M5 no painted figure bent by code (5g).
   Declare the real shots (`--cuts`): a long take hides a stretch in which nobody moves (*The Official Photo*, first 3.5 s; lesson 333).
   `python3 tools/animation_check.py FILM.mp4 --cuts cuts.json --out DIR` (30 Dec) runs it together with the file, the one-frame jumps, and every text on every frame against the TikTok and Shorts dead zones, and writes the sheets to look at. It does not see hands, bubble tails or faces under the buttons. Without `--voice` for every line and `--cuts` it is not finished: a NOT RUN is told to Tomas, never "no errors".
4. The cold mute test, as before.
5. The whole film drawn once in one process and compared with the approved drawings before a merge: a shot can leave a changed function behind for a later one.

## Where this was learned

Lessons 285, 309, 311, 312, 316, 317, 318, 325, 327, 333, 342. Practice: Richard Williams, *The Animator's Survival Kit* (twos and ones, mechanical inbetweens); Bloop Animation on blinks (https://www.bloopanimation.com/blinking-animation/); AWN, *The Advanced Art of Stop-Motion Animation* (holds of 6 frames or more, https://www.awn.com/animationworld/advanced-art-stop-motion-animation-character-animation-part-1); game-feel practice for hit-stop and decaying shake (https://gamedesignerx.com/blog/hit-feedback-in-frames-designing-impact-with-hit-stop-shake-and-knockback).
