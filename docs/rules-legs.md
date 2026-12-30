# Rules: legs (27 Nov 2026)

This page wins when `docs/lessons.md` or an episode lessons file disagrees. An episode does not get its own legs file. A new way of moving the feet is a new row here, written before any episode draws it. Hoodyz keeps its own `CLAUDE.md`.

There is no series leg checker. `uz_check` limbs counts arms. A clean run is not a leg pass. The pass is the PNG, and the stance foot measured at 0 px of slide. The Blueprint step-back plant is `bp_picture.py walk`, in the check below.

## Read this

- **Name the job, then call that row.** A new shot does not invent a third walk.
- **Shipped films keep the function they shipped with.** `sofia_ss.LEGS` stays opt-in and default `None`. A new shot leaves it `None`. That flag shears one quad about the hip, so the shoe stays parallel to the thigh. That is the paddle.
- **The clock is distance.** Phase comes from where the body is on the ground (`x / step`), so an ease cannot drag a planted shoe.
- **A side view hangs both legs from one hip.** Two hips make the legs cross.
- **Cloth, hair, and props wait** until the feet read.

## Jobs

Name the job, then draw that row. If the job is not here, stop and add the row before code.

| Job | When | Function |
|---|---|---|
| `stand` | Feet under the figure, no travel | The figure's own legs. `sofia_ss.LEGS` is `None`. No `step` |
| `front` | A walk facing the camera | `on4_scenes.stepped`. The same drawing, cut at the hip, each half lifting in turn. No new leg drawing |
| `side` | A walk in profile, along the ground or on the spot | `motion_on3.stride`, and `walk`, `walk_steps`, or `her` for the figure. Phase comes from x |
| `onto a mark` | A few steps that land on a place | The plant in `ps_motion.k_gait`: each foot holds world x between swings, the body sits midway and rises while a foot is in the air. Draw the legs with the `side` row. Leave `sofia_ss.LEGS` at `None` |
| `under` | Only the legs show, as under the car | `of_set.legs`. The hips go into the dark. One leg straight, boot turned out. The other knee up, sole flat |
| `off the frame` | A shoe or a hem in a cutaway | The limb comes out of a doorway or the frame edge. One leg |
| `hop` | A small jump in place, deadpan (added 14 Dec 2026, E16 1.7: Father hops for the ticket) | The `stand` legs, unchanged, the whole figure lifted off the floor by the hop's height; the contact shadow stays on the floor, narrower (0.7 of its width). No crouch or tucked knees drawn on a board key. Both soles leave the floor together and land together on the same x |
| `toward` | A walk toward (or away from) the lens with the feet planted, the body in front view (added 15 Dec 2026, draft until Tomas picks the variant; Coming to the Meeting 1.6: the guards and Father step out of the lift. `front` cut at the hip and drawn per foot made two hips and a seam under the hem, read as broken legs) | One hip: the body's. The figure's own legs are not drawn (clipped under the hem); the canon front legs drawn from it (`bp_leg_side.front`: two hip joints under the clothes, thigh and shin of fixed length, the stance sole planted, the phase from distance as `dlx_loop.don_walk`), with one opt-in addition, `uptimez/src/ctm_legs.front_depth`: each foot on its own floor point in depth (the nearer foot lands lower), and the legs (never the body) mirrored on alternate steps so the stance foot changes sides. Standing ends use `front`'s own still. A shadow under each shoe. New costumes (guard, Father) added at run time in `ctm_legs`, measured on each rig at s = 1 |
| `toward (paint)` | A walk or a step toward the camera by a character whose own legs the canon front legs do not match (added 16 Dec 2026; the Client: cycle B picked; Coming to the Meeting 2.1, 2.5: the Client on the canon legs read as another man from the waist down) | The character's legs from the legs library (uptimez `docs/cast-legs-library-v1.md`: Gemini keys and 36-frame cycles painted on the rig), cut below the jacket's hem and laid under the rig's own body drawn by code; scaled to the rig's feet line, the belt matched. Never a whole cell (the face and hands are redrawn in each). The stance boot at 0 px of slide on every frame used; a frame that jumps is dropped or held. Held keys and cuts before a cycle |
| `behind a sign` | A figure hidden behind a board or poster, only the legs show under it, standing, with one reach (added 27 Dec 2026, Follow the Money: Mike Cain behind the Vote for Cain poster takes the bag) | Drawn once per pose with cairo under the board's bottom edge and behind its posts (both put back from the shot's own frame). Centred under the body as the shot shows it (hair or head over the board), never under the board's middle. Asymmetric: the standing leg straight, the other slanting out with its toe turned to where the action is; classic shoes with heel, welt and toe shine. The reach is the stand pose with the standing heel lifted about its toe and the other foot slid toward the action, the trouser hems riding up with the heel; the toe stays at 0 px of slide. `street/ftm_cain_legs_v1.py` |
| `heel` | A lying figure works a low lever or knob with a shoe (added 15 Dec 2026, E16 7.1b: Don, across the throne, presses its red lever with his heel; his hand cannot reach it) | The lying figure's own legs (`rv_poses.don_sprawl`, opt-in `foot`): the near leg only, the shin bent from the knee so the shoe's heel lands on the knob from above; the far leg as drawn. When the thing moves (the throne tipping), the whole figure moves with it about the same pivot. No new leg drawing |
| `side step` | A sideways crossing in front view with the body facing us (added 19 Dec 2026, E17 6.2: Pam crosses the tape in front of the Client; Tomas B, after the front walk crossed its legs twice) | `bp_leg_side.front`, pose `contact`, never a new leg drawing: the lead foot steps out, then the trail foot closes to it, so one foot is always planted (0 px of slide). `front()` always swings the screen-left leg: the trail foot as drawn; the lead (right) foot on the mirrored path (2C - x), the legs layer flipped about C with the measured offset (`_flip_fix`, ~20 px at cam E). `swing` is WORLD x (front converts it). The swing foot lifts `LIFT * sin(pi u)` with a bent knee; the body rises 3 units while a foot is up and is drawn unmirrored (face and badge never flipped), cut at the hem; the hands are drawn again uncut over it. Code: animator `uptimez/src/bb_cross62.py` (`_feet_at`, `pam_walk_layers`) |

## The picture

The Blueprint cycle, one PNG per pose, is in `uptimez/the-blueprint/rough_work/pic_legs/`. Don, the Client, Sofía, Pam, and Mom. Forty files. Signed 28 Nov 2026. The sole is the contact, and it stays on the floor. The ankle sits inside the shoe. The passing knee is the low one, not a march. Front is the office body. The two hip joints stay under the clothes. The front gap starts where the inner edges separate. A leg-coloured chord across that gap is a fail. Below the seam the shins may separate. No pelvis shape is drawn. That is `src/bp_leg_side.py`. It is not `on4_scenes.stepped`. That function still lifts each half for the films. Side is one hip, in the same file, imported only by `src/bp_leg_canon.py`. The passing pose is the high one. The down pose is the low one. The job table above still names the film functions.

These stills are the locked office look. Pick a Side's gold heel is the insert `sofia_ps.heel`, already on `uptimez/pick-a-side/ps_sofia_v2.png`. The three steps onto the tape keep the plant in `ps_motion.k_gait`. There is no strip of those steps. Leave `sofia_ss.LEGS` at `None`.

Measured on the still, in the figure's own units.

- **The standing foot does not move.** Its x is the same from the drawing it lands to the drawing it lifts. Its sole stays on the floor. The pass is 0 px of slide (lesson 89).
- **The standing leg equals the hip height at the high pose, and is shorter at the low pose.** Straight there, bent at the landing (lesson 89). The body is lowest when the weight lands and highest when one leg is straight under the hip. That rise happens twice a stride (lesson 39).
- **The front heel lands with the toe up. The back heel peels before the toe** (lesson 89).
- **A side view uses one hip** (lesson 90).
- **A walk is one loop at the film's own rate.** Eight drawings a second on a twelve-a-second film looks chopped (lesson 39).
- **The sheet shows the figure as the film uses it,** with the props of the shot, and both legs (lesson 92).
- **Under a car, the hips are in the dark.** Two identical bent knees on open floor read as a dropped pair of trousers (lesson 142).
- **A cutaway limb comes out of something.** A shoe and a hem laid on the side of a frame read as a leg hanging in the air (lesson 38).

## Before drawing

1. Name the job from the table. Reply with the row. Do not grep `docs/lessons.md` for a knee, and do not copy this page into an episode file.
2. A job that is not in the table stops. Add the row, with one opt-in function whose default draws as before, before any episode calls it.
3. One still, full size, the figure walking on the spot over marks on the floor. Black shapes first, then without props, then with them (lesson 93).
4. Measure the stance foot. The pass is 0 px of slide. At the high pose the standing leg equals the hip height. At the low pose it is shorter. On a side view, both legs leave one hip.
5. A strip at the film's own drawings per second, looked at before a cold test. A still cannot show a slide.
6. `uz_check` limbs is an arm count. It does not pass a leg. The front stills exit 1 when a leg-coloured chord joins the thighs below the seam, or when a shoe-coloured pixel in the floor band sits outside the new footprints. Paper below the seam is the two legs. `bp_leg_side.faults` only reads the side cycle, and a scan under the floor does not see that chord. A planted shoe that slides still has no plant. The PNG is the check. On the Blueprint step back, `bp_picture.py walk` reads `rough_work/pic_v6/bp_walk_back_pass.png` and exits 1 when that file's gap is not the surface it just drew. `bp_walk_back_mid.png` stays the old fail, gap 19. `walk --plant` exits 1 when that old gap disagrees. A green walk does not pass the mid file.

## A knee that has to kink

The rows above reuse walks that already passed. When a review says the step paddles or glides, and the shoe has to fold at a knee, stop. Add one opt-in solver whose default draws as before, then add its row on this page, before the shot uses it.

The picture of that triangle is `uptimez/src/bp_leg_side.py`: thigh and shin keep their lengths, the bend points toward the walk, and the planted foot is a point stored in world x. Films do not call it. A shot that needs the kink still stops until its row is on this page. Do not set `sofia_ss.LEGS` to get that knee.

## Settled lessons

The history stays in `docs/lessons.md`. These numbers are the ones this page is built from: 38, 39, 89, 90, 91, 92, 93, 142.

## Where this agrees

The house clock is `motion_on3.stride`. The house triangle is `cand_bc.ik`. On 26 Nov the same split showed up outside: opentoonz `otmcp/gait.py` plants the foot in the world, rolls heel to toe, and holds the hip high at midstance; sprite-stack keys the step off distance. This page wins when those disagree with a shipped row.
