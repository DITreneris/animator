# Shared brief for the four episode agents (money heist, UptimeZ season 2)
UptimeZ: a deadpan flat-cartoon office comedy, vertical 1080x1920, for TikTok/Shorts. Spoken lines English, 1-4 words. Your report and table: LITHUANIAN, plain and short.

## Story (approved by Tomas, the owner)
Same five-storey house for episodes 2-5. Floors: 5 UPTIMEZ (Pam, Don, robot), 4 Cain the politician (wig, shakes every hand; Suzan his tired wife; son gaming), 3 Mr. Vale podcaster (arrogant, never impressed), 2 the detective (watches TV), 1 Dr. Otto the too-cheerful dentist. Lift on the right, open side windows on the left. Street: Ruby the TV star reporter, camera man, Don's red convertible. Filipe: young vain elegant thief in a white suit, mixes Italian ("Perfetto.", "Ciao", "Basta!").
1 We're Closed: done (Filipe breaks into the same club 3 times, same boss Dad says "No.").
2 Going Up (~26 s): Cain leaves the green money bag (sticker YES.) with the robot ("Guard this."), rides the lift home. Same lift picks up Filipe with a rope. One gag per floor as he rises; windows light up only when their gag starts and stay lit, frozen. Top: robot "Zero results." He takes the bag. Finale: close on Ruby's hand mirror, behind her face the reflection of the lit window with Filipe and the bag; she squints, turns the mirror so only her lips show: "Perfect." She never notices.
3 One Sip (~24 s): Pam wants one sip of coffee; Filipe climbs down the rope tied to her desk, the bag below him. Each metre down drags the desk and the cup away; she pulls it back, he goes up. Escalates. She finds the rope, takes scissors. NEW ending: the snip itself (the fall moved to episode 4). Needs a new loop or hook ending. Only Pam's and Vale's windows lit.
4 Going Down (~22 s): snip; he falls past the same people, second reaction to the same man, whole house lit, new windows revealed (Don calmly drinking her coffee, son gaming, Suzan at the pot frightened in her robe, Otto's patient). Cain offers his hand out of the side window again, then his own bag flies past. Vale "Obviously." Detective sees the fall live on TV while it happens outside his window. Lands on Don's car bonnet (dent over the front wheel), then the bag on him. Ruby live: "Nothing ever happens here."
5 Not Mine (~28 s): detective in the street with the bag: "Who saw this?" / "Whose is this?"; windows go dark one by one, each with its own excuse gag; Cain "Not mine!" ; the sticker peels, a golden lion badge under it, nobody comments; last: Dad in his club sees it on TV: "We're open."
Pattern to study for 5: a film where one building's windows each play a gag (animator repo uptimez/payday).

## Hard rules
- Nobody says "Dad" or "club". No floor numbers. Never show Zoe, the family portrait, a string board, Don Vittorio. Nobody hurt. Dad never smiles. Pam never gets to drink. Ruby NEVER notices anything. Cain not in two places at once. Lion on the bag only in episode 5. No dialogue naming Filipe.
- One thing moves at a time: only Filipe/the lift and ONE window. Camera stands still; at most one cut-in per episode (2: mirror; 4: bonnet; 3 may cut between desk and outside).
- Read on a phone: colour, silhouette, one prop. Not facial expression in a window. Lines are bubbles placed in dark windows or sky, font at least 43 px at 1080.
- Dead zones at 1080x1920: top <190 px, caption >1440, right column x>940 for y 760-1720: no faces, story props or text there.
- Cause before effect; every line must come from something seen. First second = hook. The ending must lead back to the first picture (loop) or into the next episode's first picture.
- Code never bends a figure; poses come from drawn sheets only.
- No video, no Runway, no commit/push, no web spending, no browser. Stills only.

## Material (all local)
- `/home/claude/ag/heist/namas/H/going_up.py` : import it (`sys.path.insert(0,'/home/claude/ag/heist/namas/H'); sys.argv=['x']; from going_up import *`). `house2(cab_y, rider, lit, people, lamp, up, say)`, `who(name,...)`, `bubble(text,x,y,w,h,tip_x,tip_y,size)`, plate `PL` (2160x3840 float BGR), `cabin`, `win`, `front`. It builds on `namas/E/namas5x5_v3.py` (`house("down",fy,bag_y)` shows everyone during the fall, `stick`, `paint`, `through` for things reaching through the left side window, `screen` for the detective's TV) and `ep4/lib4.py` (`pam("desk"|"mug"|"cut")`, `ruby(n)`, `bag()`, `camman()`, `vale()`, `don_car`, `dent_car()`, `rope`, `hand`).
- Empty sets: `namas/H/dekor/Namas_tuscias.png`, `Aukstas_5..1.png` (whole floors, 1528x654), 25 rooms `namas/G/kambariai/`.
- Detective 16 poses `namas/H/poz/tyrejas_01..16.png`. Filipe: `filipe/pozos/`, sheets cut by `filipe/` and `lapai/` code; `ep4/kadrai_v2.py` shows 12 older One Sip stills (`ep4/st2/`). Character picks `namas/B/picks/`.
- Coming soon (do not wait): a sheet of Cain and Suzan (8+8) and of Pam (16). Where you need such a pose, use the nearest existing drawing and mark it "lapas".
- Run Python after `. /tmp/cv/env.sh`. One render at a time, memory is shared with three other agents: free big arrays, no multiprocessing.
- Do not edit any existing file. Work only in your own folder.

## Deliver in your folder
1. `lentele.md` (Lithuanian): one-sentence idea; table: nr | s (from-to) | what happens | which window/where | words | which asset, has/missing; total seconds; what grows; the loop/hand-over; 3 weakest points and your fix. 10-13 rows.
2. `kadrai.png`: contact sheet of 8-10 stills in order, 5 per row, each at least 400 px wide, numbered, built with the real assets. Look at it yourself at full size AND at 360 px per frame, fix what is unclear (cut limbs, floating things, covered faces, things in dead zones).
3. `build.py` that makes it, plus each still as PNG 1080x1920 in `st/`.
Be critical: if a gag does not read without sound, change the gag within the approved story and say so. Final message: under 200 words, Lithuanian, findings only.

## NEW POSES, READY (RGBA cut-outs in /home/claude/ag/heist/namas/H/poz/, overview chk_cain.png, chk_pam.png, chk_suzan.png one folder up)
Cain full body ~235 px: 01 hand out right, 02 shaking, 03 wave, 04 thumb, 05 leans far left arm out, 06 runs left, 07 runs right, 08 holds bag, 09 puts bag down, 10 finger up (order), 11 shocked, 12 hands on head, 13 palms up "not mine", 14 points right, 15 hugs bag, 16 looks sideways.
Pam head to hips ~240 px: 01 sips (mug at lips), 02 mug stopped, eyes wide, 03 reaches right, 04 looks down hands on hips, 05 pulls rope left, 06 pulls rope right, 07 leans tired, 08 mug at chest, 09 rope end puzzled, 10 follows the rope, 11 scissors up, 12 cuts the rope, 13 leans looking down, 14 arms crossed, 15 profile left, 16 empty mug.
Suzan full body ~330 px: 01 stirs (facing right), 02 tastes, 03 frightened hands up, 04 covers eyes, 05 arms crossed, 06 rolls eyes, 07 walks right, 08 drinks.
The bag in Cain 08/09/15 has no YES sticker: add the sticker. Vale with a cup: B/picks/vale_puodelis.png.
