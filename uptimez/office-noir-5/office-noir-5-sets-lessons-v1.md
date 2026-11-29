# Office Noir 5: the sets, decisions and lessons (v1, 25 Nov)

## Tomas's picks (/grill-me, 25 Nov)

Source: his photo walk of 25 Nov, 19:26–19:30 (11 photos, `on5_photos_contact.png`, not committed).

| Decision | Pick |
|---|---|
| The alley (photo 1) | the opening (0:00); hero frame = a figure under the near doorway's canopy, in its pool of light, his long shadow to the kerb; colour = warm yellow against cold blue; redrawn in pycairo as a set module (`src/alley_on5.py`, v1 stills done) |
| Sets | all four: the wrapped dome behind the long wall (8–10), the empty crossing (5–6), the garages with graffiti (2), the traffic light close (7) |
| Structure | **a chase** along the walk's route: alley → garages → crossing → light → dome |
| The dome | **the goal**: the place he must reach all night; the wrap hides what is inside (the reveal at the end) |
| Motion-blur photos (3, 4, 11) | **transitions**: whip-pan smears between places |

Still open (next /grill-me): whose dream, who runs, who chases, what is under the wrap, the physical gag by 0:01.

## The lessons that apply (docs/lessons.md, line numbers as of 25 Nov)

| # | Line | Rule | For Noir 5 |
|---|---|---|---|
| — | 17 | The first seconds make sense with no context; several quick shots, not one static wide | the alley opens on the hero frame, then cuts; not a slow push on an empty street |
| — | 19 | Loop through an action, not a repeated line | the dome back to the alley's pool of light by an action (he steps into the light again) |
| 47 | 611 | A silhouette needs a lit wall behind it, measured on a phone | the alley: figure against the lit doorway (v1 does this); the crossing: figures against lamp pools, never against black sky; the dome wall must be lit where the shadows play |
| 50 | 614 | Noir is light, not grey: one source per place, one side dark | each set gets ONE key light: doorway (alley), the lamp over the garages, the three lamps (crossing), the floodlight on the dome |
| — | 150, 160 | Smear with ghosts reads as a second character in a pause; use speed lines and a stretch along the motion | the blur transitions: streaks and stretch only, no ghost copies of a person; a smear never held as a still |
| — | 238 | Push-ins wait for entrances | a chase cut: the runner fully in frame before the camera moves |
| 55 | 622 | Catch an entrance mid-step | each place entered mid-stride, a foot still behind the wall's end or the van |
| 53 | 620 | Reactions face their target | chaser and chased look at each other across the crossing, not at the lens |
| — | 186, 214, 216 | Plant the ending in the opening shot; plants readable the first time | the dome (the goal) visible far away in the alley's first frames, then bigger each place; the graffiti word (our own) big enough at 270 px |
| 51 | 618 | Cold-test the whole board, with the loop question | the chase board as a whole, not place by place |
| 52 | 619 | Three fixes that don't land: cut | per shot |
| CLAUDE.md | — | No real brands or logos | the van has no livery; the graffiti is ours (the photo's tags belong to their writers); the church is a generic domed building, not a copy of the real one |

## Reuse before new code

| Set | Reused | New |
|---|---|---|
| Alley | `street_on3.view`, `kit`, `noir2_cast.shadow`, `on2_motion.glints` (copied) | perspective layout (done, `alley_on5.py` v1) |
| Garages | Noir 3's side-on lit wall and shadow staging (`alley_on3_v5.py`: `draw_alley2`, `gangster` shadows), its brick | the garage doors, our graffiti |
| Crossing | `street_on3`: the lamp post, its cone and pool; `glints` | the wide road, lane marks, the cyan signal, the moon in haze |
| Traffic light | — | the pole, the cyan lamp, the crossing sign (no real sign artwork beyond the generic pictogram) |
| Dome | — | the wrapped dome, scaffold ring, the long wall, trolley wires |
| Blur transitions | the series' speed lines | a streak pass over the outgoing frame |

## Tomas's picks, second photo walk (29 Nov, 17:50-17:55, 12 photos, not committed)

| Photo | Pick | Where |
|---|---|---|
| 1-2, the cathedral square's market and tree | **the square** (beat 04): mid-January, the market over (shutters down, half the bulbs dark, the tree being taken down: a ladder, the bottom third dark); only Santa Don still plays | `src/square_on5.py` v1 |
| 9-10, the park pavilion, string lights, long shadows | **the club from outside**, across the same square: the one place open; one hard light, long shadows | `square_on5.club` |
| 5-6, the tree out of focus | the transition dream → office (7.1) | later |
| 12, the park path with a dark strip | the dark strip of setts across the square (a path for the red thread) | `square_on5.paving` |
| 3-4 carousel, 7-8 terrace, 11 | not taken (a new gag and set; the terrace's red bows break the one red) | — |

Rules kept: the bulbs are WARM, never mom_on5.GOLD; no real building, sign or logo (the photo's hotel sign and the market's logo are not drawn); one key light (the floodlight, top left) and the club's door.

## The cabaret's hall, set v1 (29 Nov, Tomas "pagrindinė salė, master scena, max effort")

Module `src/cabaret_on5.py` (the set), `src/on5_board_b05.py` (the blocking, the sheets). Not Noir 4's club. One-point
perspective, 540x960; the zones, each with one job:

| Zone | Where | Job | Shots |
|---|---|---|---|
| A the stage | back, centre: proscenium, drapes, footlights, the spot from the flies (the key light) | the act: Pam (Pierrot) at the board, the robot (the fakir) | 5.1, 5.3, 6.1 |
| B the booth | front left: a curved velvet banquette, its seat front over the seated legs, a dark glass table, two glasses, Father's keys, the low lamp | Father, the Client, the guards; the glasses, the keys, the lamp | 5.2, 5.4-5.8, 6.4-6.7 |
| C the entrance | left wall, mid-depth: a door ajar, a blade of light | Sofía comes in; the red thread under the door | 5.1 |
| D the cloakroom | right wall, mid-depth: a swing door, two lit portholes | Don's three swings | 5.10, 6.1 |
| E Mom's table | right, mid-front: a small table, a lamp, an empty chair | the granny arrives | 5.4, 5.7 |
| F the patrons | the middle: three tables, black silhouettes, heads to the stage | depth, life | 5.1, 6.4 |
| G the chair | in front of the booth (off in 5.1) | the interrogation | 6.4-6.7 |

Camera setups H1-H7 and the shot table: `on5_cabaret_plan_v1.png`. Home marks: `cabaret_on5.HOME`.
Cold test (2 viewers, the 5.1 wide and the H5 frame): the place, the act, the booth and the woman at the door read 2/2.
Fixed after it: the booth's eyes to the stage (they read "at the camera" 2/2); the keys redrawn as keys (read "a fan" 2/2);
the red thread hidden behind the booth (read "a red stick" over its back 2/2); the lamp's cord dark (read "a glitch" 2/2);
the left guard behind the banquette's end, the right one in front.
Open: the forks read as knives in the wide (2/2): the close of the act (H3) shows them; H6 (the cloakroom door) is a
sliver in a one-point room: 5.10/6.1 need their own drawing of the door, a reverse angle; the guards' eyes still to us.
