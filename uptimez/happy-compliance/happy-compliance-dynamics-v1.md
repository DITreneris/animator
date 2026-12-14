# Happy Compliance v12: dynamics plan v1 (stage 5 → 6)

Tomas 14 Dec: "tvarkom ir planuojam dinamiką". What moves in every shot, when, and how, so stage 6 (motion strips)
and stage 7 (rough cut) draw it from `src/hc_scenes.py` without guessing. 30 fps; frame numbers are film frames.
The cameras do not move (locked setups S1–S8): all energy is in the cast, the props and the cuts.

## Rules for the whole film

- **One thing moves at a time** in a frame's centre of attention; the rest breathe (1 % about the feet, 10 breaths a
  loop, so the last frame is frame 0).
- **Every action: anticipation → action → settle.** An action under 0.5 s gets a pause before and time after.
- **Easing:** people `ease` (in-out), objects thrown or dropped fall with gravity (y = ½ g t²), hits stop dead with
  2 frames of hold and a 3-frame settle; the bar (a rigid graphic) moves fast, stops with a 6–8° overshoot.
- **Reactions start 4–6 frames after the cause** (the eye needs the cause first); a reaction is never on the same
  frame as its cause, except the hit (D4: cause and effect in one frame).
- **Bubbles:** in on the line's first frame, still while spoken (the tail follows the mouth), out 3 frames after.
- **Mouths** open only while that line plays (motion_gate's voice boxes); nobody else's mouth moves.
- **Cuts** on action where an action carries over (17 → 18 the bauble in Pam's hand; 20 → 20b the throw), else on
  the line's end + 6 frames.

## Per shot

| # | Frames | What moves | Timing (frames from the shot's start) | Holds / notes |
|---|---|---|---|---|
| 1 | 0–39 | A1 as approved (motion v4) | razor stroke 0–7; bar in 8–11, overshoot 12–14; eyes 13, head dip 14, gasp 15; reach 15–16, pull 17–21; bar tips 20–23, falls 24–28; eyes front 28–31, blink 33–34 | frame 0 complete, held 0.4 s (razor stroke only) |
| 2 | 40–98 | Don's line; he keeps the robe shut | head turns left to the party 0–5; mouth on the line; a small nod at "ball" | the razor still at his jaw; no second gesture |
| 3 | 99–120 (14 Dec: 0.73 s) | 14 Dec (Tomas): the wide with the tree 0–8, a push-in (ease in-out, zoom on a log scale) into S3 8–20, the heads turn to Don's door on 15; no cut into 4 | | replaces the 2 s held stare (cold test: read as waiting); film frames from shot 4 on are 38 earlier than this column |
| 4 | 159–182 | Sofía: lids drop 0–4, "Eww." | mouth on the line | Pam still |
| 5 | 183–206 | Pam echoes; Sofía's eyes slide to Pam 2–6 | mouth on the line | the echo lands on Pam's flat face |
| 6 | 207–230 | Don's eyes drop to the baubles (left, down) 4–10, then a slow smirk 12–20 | | the razor hand lifts 18–24 (into shot 7's pose) |
| 7 | 231–308 | Don's line, the razor raised; Pam's head turns to him 6–12, lids drop 30–36 (P1) | a hold after "two for you" 8 frames | Pam's reaction is in frame |
| 8 | 309–368 | the women: still 0–9 (0.3 s), horrified 10–20 (brows up, eyes wide), furious 24–36; Pam's fists clench 30–36 | hold to the cut | no lines |
| 9 | 369–407 | the robot rolls in from the right: travel pose, wheel turns, 0–24 ease-out, stops on its mark with a 2-frame wobble; Don turns to it 18–26 | | entrance caught mid-roll on the first frame |
| 10 | 408–470 | the line; the arm points 0–6; the red beam sweeps Don head to toe twice (12–36, 36–60), a hum; Don rigid, eyes on the robot | | the burst stays clear of the hat and Don's head (F3) |
| 11 | 471–500 | the green tick pops 0–4 (scale 0.6 → 1.1 → 1.0 over 6 frames, the only pop allowed: it is a UI mark), Don exhales 6–14 (shoulders drop), smiles | | the tick whole in frame |
| 12 | 501–560 | the robot bars the tree ornament by ornament: 8 bars, one every 6 frames (slap + 2-frame settle each), its arm reaching | the bars land in a fixed order, top to bottom | the tree is the target, the robot's face smug |
| 13 | 561–620 | the T arm slides in from the left 0–12 (ease-out), the gripper lays the bar across her baubles 12–18 (slap 18, settle 18–22), the gripper opens 22–25 (lets go), the arm draws back out of frame 26–38 (ease-in); Sofía looks down 8–14, up at the empty frame edge 38–44, furious 46–56 | the bar stays where it was put | the robot out of frame (F5); only its arm: in, place, let go, out, her reaction (14 Dec review) |
| 14 | 621–668 | the robot's line, a small proud tilt 4–10 | | the barred tree beside it |
| 15 | 669–698 | Don's thumbs-up rises 0–8, holds; Pam's head turns to him 4–10, glare | | |
| 16 | 699–734 | Sofía checks who is looking (eyes left 0–6, right 8–14), then "Get him." 16– | | the silent signature before the line |
| 17 | 735–770 | the handover: Sofía's arm out 0–8, holds the barred bauble out; Pam's palm comes under it 6–14, fingers close 18–22 (`wrap_palm`), Sofía lets go 24–28 | ≥ 1.0 s, both hands in frame | cut on Pam's grip |
| 18 | 771–818 | Pam pulls the mask down over her eyes 0–8 (her hand stays on it all the way), "Human in the loop." 12– | | P4 |
| 19 | 819–854 | Sofía, sweet: "Merry Christmas, Don." | the box still from its first frame, the tail to her mouth (F6) | |
| 20 | 855–881 | Pam winds up: the arm back over her head 0–8, held 2 frames (9–10), the whip 11–14; Don still smiling | | cut on the release |
| 20b | 882–908 | the bauble flies an arc from her hand 0–3 (a trail), hits on frame 3 (cause and effect in one frame), Don flinches 3–6 (head back), hold 6–24 (0.6 s: the bauble on his head, his face), he falls 24–40 (his face above y 720), the razor flies | thud on frame 3 | F2, F9 (review: the throw must read as a throw) |
| 20–20b (locked 14 Dec, Tomas "tinka") | throw_motion | her RIGHT arm overhand, face "fury": hold 0–3 (shaking), cock-back by the ear with a small lean back 4–8, whip up 9–11, release above her head 12, the arm across her belly 13 with speed lines from her shoulder (13–14), the flight 12–16 (an arc over her head), the hit 17; the throwing arm drawn over the other arm (hc_canon.PAM_TOP) | thud on 17 | replaces the rows above where they differ |
| 21 | 909–980 | the robot to camera: "Happy compliance!" | | P5 |
| 22 | 981–1002 (cut on 21, 14 Dec) | one bar peels off the tree (a corner lifts 0–6), grows to the hero size and flies (ease-in, a trail; 14 Dec, Tomas: screen direction) up the tree's left side and out at the top LEFT by 20, at F07's angle (−1.0) and the hero size; S1 brings it in at the right edge moving left (one direction across the cut); the robot's eyes follow; no hold (14 Dec: cut on 21) | | the last frame leads to frame 0; exit at the left edge, entry at the right edge, the same direction, angle and size |

## The loop

The last frame (22, cut on 21) is the robot by the barred tree with the bar just gone off the top LEFT; frame 0 is
Don shaving in the doorway; at F08 the bar comes in from the top right, still moving left. The sound runs through the seam (F4: no fade
over 0.3 s): the bar's whoosh starts on 22 and lands on frame 8 of shot 1.

## Stage 6 (motion strips, 10 fps PNG) takes these four first

1. The 0:01 joke (shot 1): done as motion v4.
2. The censoring (12–13): the bars landing one by one, the T arm.
3. The throw and the hit (20–20b): wind-up, release, hit, fall.
4. The ending and the seam (21–22 → frame 0–12).
