# Office Noir 2: picture check of v43 (7 Dec), step B

`src/on2_picture_pass.py` reads the picture (rules-hands-and-phones §0 step 5), on the principle of `rv_layouts.picture_pass`.

**How it reads:**
- Every canon hand function draws its hand in magenta.
- At every place a hand is drawn, a hand-sized, roundish shape in skin or glove colour that touches no magenta is a **PICTURE** fault: a hand no canon function drew.
- With the canon hands hidden, the same person's skin or glove still showing where a canon hand is is a **LAYER** fault: a second hand under it.
- The places come from the code spy `src/on2_hand_spy.py`: rig arm ends, hand functions and hand ellipses.
- The picture is read before the noir grade, while skin is still skin.

**Plants (`python3 on2_picture_pass.py selftest`, exits 0 only if all hold):**
- v43's Pam (3.1) fails.
- v43's awake Sofía (8.3) fails.
- 2.6 (canon gloves only) passes.
- v44's first 8.3 (wrap_palm over the rig's ball) fails as LAYER.

**Not seen by this check (judged by eye on the map sheets):**
- hands in silhouette, which are black (7.2a–7.3, the Shadow at the door in 6.4, the Shadow behind in 7.1);
- hands smaller than 40 px (the gangsters in 1.2, the photo in 6.1);
- a hand drawn on top of a canon hand by code the spy does not know.

**Not a picture fault, but a FIX in the hand-jobs table:** a canon shape on the wrong job, e.g. `fist` on the pen in 5.6, `point` in an insert where the row is `point_t`, `grab` for the compact. The table carries those.

**Result:** 954 drawings; 381 have a fault; LAYER: 0.

| Shot | Drawings | With a fault | What (code that drew it × count) |
|---|---|---|---|
| 1.1 | 11 | 0 | – |
| 1.2 | 38 | 0 | – |
| 1.2b | 9 | 0 | – |
| 2.1 | 34 | 0 | – |
| 2.3a | 10 | 0 | – |
| 2.2 | 12 | 0 | – |
| 2.3b | 8 | 0 | – |
| 2.4 | 18 | 12 | PICTURE: Shadow, Shadow palm ELLIPSE ×54 |
| 2.5 | 12 | 0 | – |
| 2.6 | 36 | 0 | – |
| 3.1 | 21 | 19 | PICTURE: Pam, kit.arm BALL ×38 |
| 3.2 | 30 | 30 | PICTURE: Don, kit.arm BALL ×118; PICTURE: Pam, kit.arm BALL ×60 |
| 3.3 | 12 | 0 | – |
| 3.4 | 18 | 18 | PICTURE: Don, kit.arm BALL ×44; PICTURE: Pam, kit.arm BALL ×18; PICTURE: detective_back, noir2_cast:1690 ELLIPSE ×14 |
| 4.1a | 18 | 0 | – |
| 4.1b | 15 | 0 | – |
| 4.2 | 15 | 0 | – |
| 5.1 | 20 | 17 | PICTURE: Rich hand, noir2_cast:1941 ELLIPSE ×40; PICTURE: Client, client_ob rig hand (own) ×13 |
| 5.2 | 31 | 31 | PICTURE: Rich hand, noir2_cast:1941 ELLIPSE ×80 |
| 5.3 | 30 | 0 | – |
| 5.4 | 30 | 13 | PICTURE: Shadow, Shadow palm ELLIPSE ×26 |
| 5.5 | 24 | 0 | – |
| 5.6 | 30 | 0 | – |
| 5.7 | 16 | 0 | – |
| 5.9 | 27 | 27 | PICTURE: Don, kit.arm BALL ×38 |
| 5.10 | 30 | 24 | PICTURE: Don, kit.arm BALL ×70; PICTURE: detective_back, noir2_cast:1690 ELLIPSE ×4 |
| 6.1 | 24 | 0 | – |
| 6.2 | 12 | 0 | – |
| 6.2r | 9 | 0 | – |
| 6.2c | 22 | 0 | – |
| 6.4 | 24 | 0 | – |
| 6.5 | 14 | 0 | – |
| 6.6 | 20 | 13 | PICTURE: Shadow, Shadow palm ELLIPSE ×48 |
| 6.7a | 12 | 0 | – |
| 6.7 | 15 | 15 | PICTURE: Sofia, g_hide glove over the mouth (inline) ×38; PICTURE: Client, client_ob rig hand (own) ×13; PICTURE: Shadow, noir2_cast:234 ELLIPSE ×2 |
| 7.1 | 10 | 10 | PICTURE: Sofia, g_hide glove over the mouth (inline) ×43 |
| 7.1r | 9 | 9 | PICTURE: Sofia, g_hide glove over the mouth (inline) ×41 |
| 7.1c | 5 | 5 | PICTURE: Sofia, g_hide glove over the mouth (inline) ×22 |
| 7.2a | 33 | 0 | – |
| 7.2b | 16 | 0 | – |
| 7.3 | 18 | 0 | – |
| 8.1 | 30 | 30 | PICTURE: Mom, kit.arm BALL ×60; PICTURE: Client, client_ob rig hand (own) ×30 |
| 8.2 | 17 | 17 | PICTURE: Sofia, sofia rig BALL ×34 |
| 8.3 | 19 | 19 | PICTURE: Sofia, sofia rig BALL ×38 |
| 8.4 | 18 | 18 | PICTURE: Don, acts_ob.arm BALL ×72; PICTURE: Client, client_ob rig hand (own) ×18; PICTURE: m8_4, Don coupe-hand ELLIPSE ×18; PICTURE: m8_4, Don thumb ELLIPSE ×7 |
| 8.5 | 30 | 30 | PICTURE: Pam, acts_ob.arm BALL ×90; PICTURE: Sofia, sofia rig BALL ×60 |
| 8.6 | 24 | 24 | PICTURE: Sofia, sofia rig BALL ×48 |
| 8.7 | 18 | 0 | – |

**Against the hand-jobs table (`on2-hand-jobs-v44.md`):**
- Every PICTURE fault is a FIX row there.
- The check found no hand the table lacks.
- Three findings from the step-B false alarms, looked at by eye:
  - the dream's gloves have nothing under them (the earlier LAYER alarms were the forearm's end, the dress or another person behind);
  - in 2.4 the Shadow's own rig hand is behind Sofía and not visible;
  - in 5.9 the detective's fist on the glass is away from his wrist, and his wrist ends in a kit ball (PICTURE).
