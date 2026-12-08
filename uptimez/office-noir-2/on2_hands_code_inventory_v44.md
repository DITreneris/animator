# Office Noir 2 v44: code inventory of hand drawers (7 Dec) — NOT a hand audit

> **This is not an audit under the canon** (`docs/rules-hands-and-phones.md`). It lists which code functions drew at each wrist; it does not read the picture. Do not use its verdicts or counts. Reasons:
> 1. It logs function calls, not pixels (§0 step 5: the check reads the picture, `rv_layouts.picture_pass`; name-counting does not count). A hand drawn by code the spy did not wrap is missing.
> 2. "canon" was set by function name only (§0 6b/6c check the function and the gesture), and v44 does not call `canon_hands.setup()`, so `hands_ps` draws the old v2 rows. Wrong example: 3.3 `fist` beside a glass handle is marked canon; a fist beside a thing reads "glued, a hammer" (holding is `wrap_palm` / `handle_grip`).
> 3. No "should be" column: no job, no row (§0 step 0 needs the hand-jobs table: shot, who, hand, job, row).
> 4. People are named by rig, not character (the detective twice as "Don" and "Detective"; the gangsters as "Client"); the 18 px grouping splits moving wrists. The counts cannot be read per person.
> 5. No arm checks (bone length, elbow angles, taper, thumb side `hands_lr`).
> 6. Drawn with V44 on, i.e. with unverified fixes inside.
>
> Use only as a list of code lines that draw non-canon hands. The audit is step B of the plan: `picture_pass` on v43, with a planted fault first.


Every one of the film's 954 drawings (12 a second, the A2 timing, V44 on) was drawn with a spy on every hand drawer:

- `hands_ps.draw` (with its shape and glove mode);
- `canon_hands.wrap_palm`;
- `noir2_cast.hand` / `_glove_finger`;
- `sofia_ob._fingers`;
- the Client's rig hands (`client_ob`);
- and every `ellipse` drawn from a line of code that draws a hand (listed at the end).

Each one was logged in screen pixels, at 540×960. Logs of the same person within 18 px are **one wrist**; **layers** = how many hand drawings land on that wrist in that drawing.

Evidence picture: `on2_hands_code_inventory_v44.png`. Each shot's worst drawing is ringed: green = one canon hand, orange = one non-canon hand, red = two or more layers; the number is the layer count.

**Who is who.** The person is named after the rig that drew the hand:
- "Client" is `client_ob`: the Client, and in 1.2 also the gangsters by the taxi (the same rig).
- "Don" in 3.2–5.10 is the detective's base rig (`don_v4` through `kit.person`); "Detective" is the `don_on` overlay drawn over it. One man, so his arms are drawn twice (two sets, in two places).
- "prop(...)" is a hand drawn by the shot's own code (the lens handle, the bartender, 8.4's coupe and thumb, 8.5's broom).

**Count:**
- 954 drawings.
- 432 of them have at least one wrist with two or more layers.
- Wrists that are one canon hand: Sofía in the dream (every shot and insert) and the bartender. Everything else is not canon.

## By shot

| Shot | Drawings | Person | Wrists seen (drawings × wrist) | What is drawn on that wrist, bottom layer first | Layers | Canon |
|---|---|---|---|---|---|---|
| 1.1 | 11 | — | 0 | no hands | — | — |
| 1.2 | 38 | Client | 175 | client_ob rig hand (own) | 1 | NOT canon |
| 1.2 | 38 | Sofia | 66 | hands_ps.draw "quiet" glove | 1 | canon |
| 1.2 | 38 | Client | 23 | client_ob rig hand (own) + client_ob rig hand (own) | 2 | NOT canon |
| 1.2b | 9 | — | 0 | no hands | — | — |
| 2.1 | 34 | Sofia | 68 | hands_ps.draw "quiet" glove | 1 | canon |
| 2.3a | 10 | Sofia | 10 | hands_ps.draw "quiet" glove | 1 | canon |
| 2.3a | 10 | Sofia | 10 | hands_ps.draw "fist" glove | 1 | canon |
| 2.2 | 12 | Sofia | 12 | hands_ps.draw "grab" glove | 1 | canon |
| 2.3b | 8 | Sofia | 8 | hands_ps.draw "quiet" glove | 1 | canon |
| 2.3b | 8 | Sofia | 8 | hands_ps.draw "fist" glove | 1 | canon |
| 2.4 | 18 | Sofia | 36 | hands_ps.draw "quiet" glove | 1 | canon |
| 2.4 | 18 | Client | 18 | client_ob rig hand (own) | 1 | NOT canon |
| 2.4 | 18 | Shadow | 12 | Shadow palm ELLIPSE | 1 | NOT canon |
| 2.4 | 18 | Shadow | 12 | Shadow finger ELLIPSE + Shadow finger ELLIPSE | 2 | NOT canon |
| 2.4 | 18 | Shadow | 12 | Shadow finger ELLIPSE | 1 | NOT canon |
| 2.5 | 12 | Sofia | 24 | hands_ps.draw "quiet" glove | 1 | canon |
| 2.6 | 36 | Sofia | 72 | hands_ps.draw "fist" glove | 1 | canon |
| 3.1 | 21 | Pam | 42 | kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE | 3 | NOT canon |
| 3.1 | 21 | Sofia | 18 | hands_ps.draw "fist" glove | 1 | canon |
| 3.2 | 30 | Don | 60 | kit.arm BALL | 1 | NOT canon |
| 3.2 | 30 | Pam | 60 | kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE | 3 | NOT canon |
| 3.2 | 30 | Detective | 30 | kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE | 3 | NOT canon |
| 3.2 | 30 | Detective | 30 | kit.arm BALL + noir2_cast:1593 ELLIPSE | 2 | NOT canon |
| 3.3 | 12 | prop hand (glass_handle) | 12 | hands_ps.draw "fist" | 1 | canon |
| 3.4 | 18 | Don | 22 | kit.arm BALL | 1 | NOT canon |
| 3.4 | 18 | Detective | 18 | noir2_cast:1559 ELLIPSE | 1 | NOT canon |
| 3.4 | 18 | Pam | 18 | kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE | 3 | NOT canon |
| 3.4 | 18 | prop hand (detective_back) | 14 | noir2_cast:1690 ELLIPSE | 1 | NOT canon |
| 3.4 | 18 | Detective | 11 | kit.arm BALL + noir2_cast:1593 ELLIPSE | 2 | NOT canon |
| 3.4 | 18 | Detective | 9 | kit.arm BALL | 1 | NOT canon |
| 3.4 | 18 | Detective | 2 | kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE | 3 | NOT canon |
| 4.1a | 18 | Robot | 36 | kit.arm BALL | 1 | NOT canon |
| 4.1a | 18 | Sofia | 5 | hands_ps.draw "palm" glove | 1 | canon |
| 4.1a | 18 | Sofia | 3 | hands_ps.draw "grab" glove | 1 | canon |
| 4.1b | 15 | Robot | 30 | kit.arm BALL | 1 | NOT canon |
| 4.1b | 15 | Sofia | 23 | hands_ps.draw "quiet" glove | 1 | canon |
| 4.2 | 15 | Sofia | 5 | hands_ps.draw "grab" glove | 1 | canon |
| 5.1 | 20 | Client | 80 | client_ob rig hand (own) | 1 | NOT canon |
| 5.1 | 20 | Rich hand | 42 | noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE | 2 | NOT canon |
| 5.1 | 20 | Rich hand | 42 | noir2_cast:1950 ELLIPSE | 1 | NOT canon |
| 5.1 | 20 | Sofia | 40 | hands_ps.draw "quiet" glove | 1 | canon |
| 5.1 | 20 | Rich hand | 39 | noir2_cast:1941 ELLIPSE | 1 | NOT canon |
| 5.2 | 31 | Rich hand | 93 | noir2_cast:1950 ELLIPSE | 1 | NOT canon |
| 5.2 | 31 | Sofia | 38 | hands_ps.draw "quiet" glove | 1 | canon |
| 5.2 | 31 | Rich hand | 31 | noir2_cast:1941 ELLIPSE | 1 | NOT canon |
| 5.2 | 31 | Rich hand | 31 | noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE | 2 | NOT canon |
| 5.2 | 31 | Rich hand | 31 | noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE | 2 | NOT canon |
| 5.2 | 31 | prop hand (m5_2) | 31 | hands_ps.draw "fist" | 1 | canon |
| 5.2 | 31 | Sofia | 24 | hands_ps.draw "fist" glove | 1 | canon |
| 5.3 | 30 | Sofia | 60 | hands_ps.draw "quiet" glove | 1 | canon |
| 5.3 | 30 | Bartender | 13 | hands_ps.draw "fist" | 1 | canon |
| 5.4 | 30 | Shadow | 13 | Shadow palm ELLIPSE | 1 | NOT canon |
| 5.4 | 30 | Shadow | 13 | Shadow finger ELLIPSE + Shadow finger ELLIPSE | 2 | NOT canon |
| 5.4 | 30 | Shadow | 13 | Shadow finger ELLIPSE | 1 | NOT canon |
| 5.5 | 24 | Sofia | 48 | hands_ps.draw "quiet" glove | 1 | canon |
| 5.5 | 24 | Sofia | 24 | hands_ps.draw "point" glove | 1 | canon |
| 5.6 | 30 | Sofia | 20 | hands_ps.draw "fist" glove | 1 | canon |
| 5.7 | 16 | Sofia | 6 | hands_ps.draw "palm" glove | 1 | canon |
| 5.7 | 16 | Sofia | 4 | hands_ps.draw "quiet" glove | 1 | canon |
| 5.9 | 27 | Don | 54 | kit.arm BALL | 1 | NOT canon |
| 5.9 | 27 | Sofia | 54 | hands_ps.draw "quiet" glove | 1 | canon |
| 5.9 | 27 | Detective | 27 | kit.arm BALL | 1 | NOT canon |
| 5.9 | 27 | Detective | 27 | kit.arm BALL + noir2_cast:1593 ELLIPSE | 2 | NOT canon |
| 5.9 | 27 | prop hand (glass_handle) | 27 | hands_ps.draw "fist" | 1 | canon |
| 5.10 | 30 | Don | 42 | kit.arm BALL | 1 | NOT canon |
| 5.10 | 30 | Detective | 18 | kit.arm BALL | 1 | NOT canon |
| 5.10 | 30 | Detective | 18 | kit.arm BALL + noir2_cast:1538 ELLIPSE | 2 | NOT canon |
| 5.10 | 30 | prop hand (detective_back) | 6 | noir2_cast:1690 ELLIPSE | 1 | NOT canon |
| 5.10 | 30 | Detective | 6 | kit.arm BALL + noir2_cast:1590 ELLIPSE | 2 | NOT canon |
| 6.1 | 24 | Client | 48 | client_ob rig hand (own) | 1 | NOT canon |
| 6.1 | 24 | Sofia | 48 | hands_ps.draw "quiet" glove | 1 | canon |
| 6.2 | 12 | Sofia | 11 | hands_ps.draw "fist" glove | 1 | canon |
| 6.2r | 9 | — | 0 | no hands | — | — |
| 6.2c | 22 | Sofia | 21 | hands_ps.draw "point" glove | 1 | canon |
| 6.4 | 24 | Sofia | 48 | hands_ps.draw "quiet" glove | 1 | canon |
| 6.4 | 24 | Client | 15 | client_ob rig hand (own) | 1 | NOT canon |
| 6.5 | 14 | Sofia | 8 | hands_ps.draw "relax" glove | 1 | canon |
| 6.5 | 14 | Sofia | 8 | hands_ps.draw "beckon" glove | 1 | canon |
| 6.5 | 14 | Sofia | 6 | hands_ps.draw "palm" glove | 1 | canon |
| 6.5 | 14 | Sofia | 6 | hands_ps.draw "quiet" glove | 1 | canon |
| 6.6 | 20 | Client | 20 | client_ob rig hand (own) | 1 | NOT canon |
| 6.6 | 20 | Sofia | 20 | hands_ps.draw "palm" glove | 1 | canon |
| 6.6 | 20 | Sofia | 20 | hands_ps.draw "quiet" glove | 1 | canon |
| 6.6 | 20 | Shadow | 14 | Shadow finger ELLIPSE + Shadow finger ELLIPSE | 2 | NOT canon |
| 6.6 | 20 | Shadow | 14 | Shadow finger ELLIPSE | 1 | NOT canon |
| 6.6 | 20 | Shadow | 13 | Shadow palm ELLIPSE | 1 | NOT canon |
| 6.7a | 12 | — | 0 | no hands | — | — |
| 6.7 | 15 | Client | 15 | client_ob rig hand (own) | 1 | NOT canon |
| 6.7 | 15 | Shadow | 15 | noir2_cast:234 ELLIPSE | 1 | NOT canon |
| 6.7 | 15 | Sofia | 13 | hands_ps.draw "fist" glove | 1 | canon |
| 6.7 | 15 | Sofia | 2 | hands_ps.draw "palm" glove | 1 | canon |
| 6.7 | 15 | Sofia | 2 | hands_ps.draw "quiet" glove | 1 | canon |
| 7.1 | 10 | Client | 20 | client_ob rig hand (own) | 1 | NOT canon |
| 7.1 | 10 | Sofia | 10 | hands_ps.draw "fist" glove | 1 | canon |
| 7.1r | 9 | Sofia | 9 | hands_ps.draw "fist" glove | 1 | canon |
| 7.1c | 5 | Client | 10 | client_ob rig hand (own) | 1 | NOT canon |
| 7.1c | 5 | Sofia | 5 | hands_ps.draw "fist" glove | 1 | canon |
| 7.2a | 33 | Client | 57 | client_ob rig hand (own) | 1 | NOT canon |
| 7.2a | 33 | Mom | 51 | kit.arm BALL + mom_on._hand ELLIPSE | 2 | NOT canon |
| 7.2b | 16 | Mom | 32 | kit.arm BALL + mom_on._hand ELLIPSE | 2 | NOT canon |
| 7.2b | 16 | Client | 24 | client_ob rig hand (own) | 1 | NOT canon |
| 7.3 | 18 | Mom | 36 | kit.arm BALL + mom_on._hand ELLIPSE | 2 | NOT canon |
| 7.3 | 18 | Client | 31 | client_ob rig hand (own) | 1 | NOT canon |
| 8.1 | 30 | Client | 60 | client_ob rig hand (own) | 1 | NOT canon |
| 8.1 | 30 | Mom | 30 | kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE | 3 | NOT canon |
| 8.1 | 30 | Mom | 30 | kit.arm BALL + mom_bc._hand ELLIPSE | 2 | NOT canon |
| 8.2 | 17 | Sofia | 34 | sofia rig BALL + canon wrap_palm back + canon wrap_palm front | 3 | NOT canon |
| 8.2 | 17 | Sofia | 34 | sofia rig NAIL dot | 1 | NOT canon |
| 8.3 | 19 | Sofia | 38 | sofia rig BALL + canon wrap_palm back + canon wrap_palm front | 3 | NOT canon |
| 8.3 | 19 | Sofia | 38 | sofia rig NAIL dot | 1 | NOT canon |
| 8.4 | 18 | Robot | 36 | kit.arm BALL | 1 | NOT canon |
| 8.4 | 18 | Client | 18 | client_ob rig hand (own) | 1 | NOT canon |
| 8.4 | 18 | Don | 18 | acts_ob.arm BALL | 1 | NOT canon |
| 8.4 | 18 | Don | 18 | acts_ob.arm BALL + Don fist ELLIPSE | 2 | NOT canon |
| 8.4 | 18 | prop hand (m8_4) | 18 | Don coupe-hand ELLIPSE | 1 | NOT canon |
| 8.4 | 18 | prop hand (m8_4) | 7 | Don thumb ELLIPSE | 1 | NOT canon |
| 8.5 | 30 | Sofia | 60 | sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front | 4 | NOT canon |
| 8.5 | 30 | Pam | 60 | acts_ob.arm BALL + acts_ob.arm BALL | 2 | NOT canon |
| 8.5 | 30 | prop hand (m8_5) | 30 | Pam broom-hand ELLIPSE | 1 | NOT canon |
| 8.6 | 24 | Sofia | 48 | sofia rig BALL + canon wrap_palm back + canon wrap_palm front | 3 | NOT canon |
| 8.6 | 24 | Sofia | 48 | sofia rig NAIL dot | 1 | NOT canon |
| 8.7 | 18 | Sofia | 12 | sofia rig BALL + canon wrap_palm back + canon wrap_palm front | 3 | NOT canon |
| 8.7 | 18 | Sofia | 12 | sofia rig NAIL dot | 1 | NOT canon |

## Every drawing

Time in seconds; per wrist: person, x,y at 540 px, then the layers.

### 1.1

- 0.000: no hands
- 0.083: no hands
- 0.167: no hands
- 0.250: no hands
- 0.333: no hands
- 0.417: no hands
- 0.500: no hands
- 0.583: no hands
- 0.667: no hands
- 0.750: no hands
- 0.833: no hands

### 1.2

- 0.917: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,561: hands_ps.draw "quiet" glove | Sofia @418,561: hands_ps.draw "quiet" glove
- 1.000: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,561: hands_ps.draw "quiet" glove | Sofia @418,561: hands_ps.draw "quiet" glove
- 1.083: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,561: hands_ps.draw "quiet" glove | Sofia @418,561: hands_ps.draw "quiet" glove
- 1.167: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,561: hands_ps.draw "quiet" glove | Sofia @418,561: hands_ps.draw "quiet" glove
- 1.250: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,561: hands_ps.draw "quiet" glove | Sofia @418,561: hands_ps.draw "quiet" glove
- 1.333: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,554: hands_ps.draw "quiet" glove | Sofia @418,554: hands_ps.draw "quiet" glove
- 1.417: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 1.500: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 1.583: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 1.667: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 1.750: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 1.833: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 1.917: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 2.000: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 2.083: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 2.167: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 2.250: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 2.333: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @198,588: client_ob rig hand (own) | Client @197,608: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 2.417: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @227,599: client_ob rig hand (own) | Client @218,616: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 2.500: Client @49,604: client_ob rig hand (own) | Client @76,589: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @108,589: client_ob rig hand (own) | Client @166,588: client_ob rig hand (own) | Client @165,608: client_ob rig hand (own) | Client @249,621: client_ob rig hand (own) | Client @233,632: client_ob rig hand (own) | Sofia @293,549: hands_ps.draw "quiet" glove | Sofia @418,549: hands_ps.draw "quiet" glove
- 2.583: Client @45,609: client_ob rig hand (own) | Client @72,594: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @105,594: client_ob rig hand (own) | Client @163,593: client_ob rig hand (own) | Client @162,613: client_ob rig hand (own) | Client @257,656: client_ob rig hand (own) | Client @238,660: client_ob rig hand (own) | Sofia @291,553: hands_ps.draw "quiet" glove | Sofia @418,553: hands_ps.draw "quiet" glove
- 2.667: Client @33,624: client_ob rig hand (own) | Client @61,608: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @94,608: client_ob rig hand (own) | Client @155,608: client_ob rig hand (own) | Client @154,628: client_ob rig hand (own) | Client @252,672: client_ob rig hand (own) | Client @232,676: client_ob rig hand (own) | Sofia @287,566: hands_ps.draw "quiet" glove | Sofia @419,566: hands_ps.draw "quiet" glove
- 2.750: Client @14,648: client_ob rig hand (own) | Client @43,631: client_ob rig hand (own) + client_ob rig hand (own)  **[2 layers]** | Client @79,631: client_ob rig hand (own) | Client @142,630: client_ob rig hand (own) | Client @141,651: client_ob rig hand (own) | Client @244,698: client_ob rig hand (own) | Client @224,702: client_ob rig hand (own) | Sofia @281,587: hands_ps.draw "quiet" glove | Sofia @419,587: hands_ps.draw "quiet" glove
- 2.833: Client @-10,678: client_ob rig hand (own) | Client @20,661: client_ob rig hand (own) | Client @26,678: client_ob rig hand (own) | Client @58,661: client_ob rig hand (own) | Client @125,660: client_ob rig hand (own) | Client @124,682: client_ob rig hand (own) | Client @234,732: client_ob rig hand (own) | Client @212,736: client_ob rig hand (own) | Sofia @273,613: hands_ps.draw "quiet" glove | Sofia @420,613: hands_ps.draw "quiet" glove
- 2.917: Client @-6,696: client_ob rig hand (own) | Client @0,715: client_ob rig hand (own) | Client @33,696: client_ob rig hand (own) | Client @105,695: client_ob rig hand (own) | Client @104,719: client_ob rig hand (own) | Client @222,773: client_ob rig hand (own) | Client @198,777: client_ob rig hand (own) | Sofia @264,646: hands_ps.draw "quiet" glove | Sofia @421,646: hands_ps.draw "quiet" glove
- 3.000: Client @-38,736: client_ob rig hand (own) | Client @-31,757: client_ob rig hand (own) | Client @5,736: client_ob rig hand (own) | Client @82,735: client_ob rig hand (own) | Client @81,761: client_ob rig hand (own) | Client @208,819: client_ob rig hand (own) | Client @182,824: client_ob rig hand (own) | Sofia @253,682: hands_ps.draw "quiet" glove | Sofia @422,682: hands_ps.draw "quiet" glove
- 3.083: Client @-26,780: client_ob rig hand (own) | Client @57,779: client_ob rig hand (own) | Client @56,807: client_ob rig hand (own) | Client @193,869: client_ob rig hand (own) | Client @165,875: client_ob rig hand (own) | Sofia @241,722: hands_ps.draw "quiet" glove | Sofia @424,722: hands_ps.draw "quiet" glove
- 3.167: Client @31,826: client_ob rig hand (own) | Client @30,856: client_ob rig hand (own) | Client @176,923: client_ob rig hand (own) | Client @147,928: client_ob rig hand (own) | Sofia @229,764: hands_ps.draw "quiet" glove | Sofia @425,764: hands_ps.draw "quiet" glove
- 3.250: Client @3,874: client_ob rig hand (own) | Client @3,906: client_ob rig hand (own) | Client @160,978: client_ob rig hand (own) | Client @128,984: client_ob rig hand (own) | Sofia @216,808: hands_ps.draw "quiet" glove | Sofia @426,808: hands_ps.draw "quiet" glove
- 3.333: Client @-23,922: client_ob rig hand (own) | Client @-24,957: client_ob rig hand (own) | Sofia @203,851: hands_ps.draw "quiet" glove | Sofia @428,851: hands_ps.draw "quiet" glove
- 3.417: Sofia @191,895: hands_ps.draw "quiet" glove | Sofia @429,895: hands_ps.draw "quiet" glove
- 3.500: Sofia @178,936: hands_ps.draw "quiet" glove | Sofia @430,936: hands_ps.draw "quiet" glove
- 3.583: Sofia @167,975: hands_ps.draw "quiet" glove | Sofia @432,975: hands_ps.draw "quiet" glove
- 3.667: no hands
- 3.750: no hands
- 3.833: no hands
- 3.917: no hands
- 4.000: no hands

### 1.2b

- 4.083: no hands
- 4.167: no hands
- 4.250: no hands
- 4.333: no hands
- 4.417: no hands
- 4.500: no hands
- 4.583: no hands
- 4.667: no hands
- 4.750: no hands

### 2.1

- 4.833: Sofia @191,569: hands_ps.draw "quiet" glove | Sofia @488,569: hands_ps.draw "quiet" glove
- 4.917: Sofia @203,569: hands_ps.draw "quiet" glove | Sofia @498,561: hands_ps.draw "quiet" glove
- 5.000: Sofia @207,568: hands_ps.draw "quiet" glove | Sofia @501,558: hands_ps.draw "quiet" glove
- 5.083: Sofia @201,568: hands_ps.draw "quiet" glove | Sofia @495,562: hands_ps.draw "quiet" glove
- 5.167: Sofia @190,565: hands_ps.draw "quiet" glove | Sofia @483,567: hands_ps.draw "quiet" glove
- 5.250: Sofia @181,558: hands_ps.draw "quiet" glove | Sofia @473,567: hands_ps.draw "quiet" glove
- 5.333: Sofia @180,557: hands_ps.draw "quiet" glove | Sofia @472,567: hands_ps.draw "quiet" glove
- 5.417: Sofia @188,562: hands_ps.draw "quiet" glove | Sofia @479,566: hands_ps.draw "quiet" glove
- 5.500: Sofia @200,566: hands_ps.draw "quiet" glove | Sofia @491,562: hands_ps.draw "quiet" glove
- 5.583: Sofia @208,565: hands_ps.draw "quiet" glove | Sofia @498,556: hands_ps.draw "quiet" glove
- 5.667: Sofia @207,565: hands_ps.draw "quiet" glove | Sofia @496,556: hands_ps.draw "quiet" glove
- 5.750: Sofia @198,564: hands_ps.draw "quiet" glove | Sofia @487,562: hands_ps.draw "quiet" glove
- 5.833: Sofia @187,558: hands_ps.draw "quiet" glove | Sofia @475,564: hands_ps.draw "quiet" glove
- 5.917: Sofia @182,554: hands_ps.draw "quiet" glove | Sofia @469,564: hands_ps.draw "quiet" glove
- 6.000: Sofia @186,556: hands_ps.draw "quiet" glove | Sofia @472,563: hands_ps.draw "quiet" glove
- 6.083: Sofia @197,562: hands_ps.draw "quiet" glove | Sofia @482,562: hands_ps.draw "quiet" glove
- 6.167: Sofia @208,562: hands_ps.draw "quiet" glove | Sofia @492,555: hands_ps.draw "quiet" glove
- 6.250: Sofia @212,562: hands_ps.draw "quiet" glove | Sofia @495,552: hands_ps.draw "quiet" glove
- 6.333: Sofia @206,561: hands_ps.draw "quiet" glove | Sofia @489,556: hands_ps.draw "quiet" glove
- 6.417: Sofia @195,559: hands_ps.draw "quiet" glove | Sofia @478,561: hands_ps.draw "quiet" glove
- 6.500: Sofia @187,552: hands_ps.draw "quiet" glove | Sofia @468,561: hands_ps.draw "quiet" glove
- 6.583: Sofia @186,551: hands_ps.draw "quiet" glove | Sofia @467,560: hands_ps.draw "quiet" glove
- 6.667: Sofia @194,556: hands_ps.draw "quiet" glove | Sofia @474,560: hands_ps.draw "quiet" glove
- 6.750: Sofia @205,559: hands_ps.draw "quiet" glove | Sofia @485,555: hands_ps.draw "quiet" glove
- 6.833: Sofia @213,559: hands_ps.draw "quiet" glove | Sofia @492,550: hands_ps.draw "quiet" glove
- 6.917: Sofia @212,558: hands_ps.draw "quiet" glove | Sofia @490,550: hands_ps.draw "quiet" glove
- 7.000: Sofia @204,558: hands_ps.draw "quiet" glove | Sofia @481,556: hands_ps.draw "quiet" glove
- 7.083: Sofia @193,552: hands_ps.draw "quiet" glove | Sofia @470,558: hands_ps.draw "quiet" glove
- 7.167: Sofia @188,548: hands_ps.draw "quiet" glove | Sofia @464,557: hands_ps.draw "quiet" glove
- 7.250: Sofia @192,550: hands_ps.draw "quiet" glove | Sofia @467,557: hands_ps.draw "quiet" glove
- 7.333: Sofia @202,556: hands_ps.draw "quiet" glove | Sofia @477,556: hands_ps.draw "quiet" glove
- 7.417: Sofia @213,556: hands_ps.draw "quiet" glove | Sofia @486,549: hands_ps.draw "quiet" glove
- 7.500: Sofia @216,555: hands_ps.draw "quiet" glove | Sofia @489,546: hands_ps.draw "quiet" glove
- 7.583: Sofia @211,555: hands_ps.draw "quiet" glove | Sofia @484,550: hands_ps.draw "quiet" glove

### 2.3a

- 7.667: Sofia @138,821: hands_ps.draw "quiet" glove | Sofia @342,522: hands_ps.draw "fist" glove
- 7.750: Sofia @138,821: hands_ps.draw "quiet" glove | Sofia @342,522: hands_ps.draw "fist" glove
- 7.833: Sofia @138,821: hands_ps.draw "quiet" glove | Sofia @342,522: hands_ps.draw "fist" glove
- 7.917: Sofia @138,815: hands_ps.draw "quiet" glove | Sofia @342,516: hands_ps.draw "fist" glove
- 8.000: Sofia @138,815: hands_ps.draw "quiet" glove | Sofia @342,516: hands_ps.draw "fist" glove
- 8.083: Sofia @138,815: hands_ps.draw "quiet" glove | Sofia @342,516: hands_ps.draw "fist" glove
- 8.167: Sofia @138,815: hands_ps.draw "quiet" glove | Sofia @342,516: hands_ps.draw "fist" glove
- 8.250: Sofia @138,815: hands_ps.draw "quiet" glove | Sofia @342,516: hands_ps.draw "fist" glove
- 8.333: Sofia @138,815: hands_ps.draw "quiet" glove | Sofia @342,516: hands_ps.draw "fist" glove
- 8.417: Sofia @138,815: hands_ps.draw "quiet" glove | Sofia @342,516: hands_ps.draw "fist" glove

### 2.2

- 8.500: Sofia @285,787: hands_ps.draw "grab" glove
- 8.583: Sofia @285,787: hands_ps.draw "grab" glove
- 8.667: Sofia @285,787: hands_ps.draw "grab" glove
- 8.750: Sofia @285,787: hands_ps.draw "grab" glove
- 8.833: Sofia @285,787: hands_ps.draw "grab" glove
- 8.917: Sofia @285,787: hands_ps.draw "grab" glove
- 9.000: Sofia @285,787: hands_ps.draw "grab" glove
- 9.083: Sofia @285,787: hands_ps.draw "grab" glove
- 9.167: Sofia @285,787: hands_ps.draw "grab" glove
- 9.250: Sofia @285,787: hands_ps.draw "grab" glove
- 9.333: Sofia @285,787: hands_ps.draw "grab" glove
- 9.417: Sofia @285,787: hands_ps.draw "grab" glove

### 2.3b

- 9.500: Sofia @138,824: hands_ps.draw "quiet" glove | Sofia @342,525: hands_ps.draw "fist" glove
- 9.583: Sofia @133,849: hands_ps.draw "quiet" glove | Sofia @353,526: hands_ps.draw "fist" glove
- 9.667: Sofia @124,911: hands_ps.draw "quiet" glove | Sofia @373,546: hands_ps.draw "fist" glove
- 9.750: Sofia @119,945: hands_ps.draw "quiet" glove | Sofia @384,556: hands_ps.draw "fist" glove
- 9.833: Sofia @119,945: hands_ps.draw "quiet" glove | Sofia @384,556: hands_ps.draw "fist" glove
- 9.917: Sofia @119,945: hands_ps.draw "quiet" glove | Sofia @384,556: hands_ps.draw "fist" glove
- 10.000: Sofia @119,945: hands_ps.draw "quiet" glove | Sofia @384,556: hands_ps.draw "fist" glove
- 10.083: Sofia @119,945: hands_ps.draw "quiet" glove | Sofia @384,556: hands_ps.draw "fist" glove

### 2.4

- 10.167: Client @241,779: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove
- 10.250: Client @253,778: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove
- 10.333: Client @274,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove
- 10.417: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove
- 10.500: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove
- 10.583: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove
- 10.667: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @-1,545: Shadow palm ELLIPSE | Shadow @30,537: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @22,569: Shadow finger ELLIPSE
- 10.750: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @120,612: Shadow palm ELLIPSE | Shadow @152,604: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @143,636: Shadow finger ELLIPSE
- 10.833: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @213,664: Shadow palm ELLIPSE | Shadow @245,655: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @237,687: Shadow finger ELLIPSE
- 10.917: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @251,685: Shadow palm ELLIPSE | Shadow @283,676: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @274,708: Shadow finger ELLIPSE
- 11.000: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @251,685: Shadow palm ELLIPSE | Shadow @283,676: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @274,708: Shadow finger ELLIPSE
- 11.083: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @251,685: Shadow palm ELLIPSE | Shadow @283,676: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @274,708: Shadow finger ELLIPSE
- 11.167: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @251,685: Shadow palm ELLIPSE | Shadow @283,676: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @274,708: Shadow finger ELLIPSE
- 11.250: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @251,685: Shadow palm ELLIPSE | Shadow @283,676: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @274,708: Shadow finger ELLIPSE
- 11.333: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @251,685: Shadow palm ELLIPSE | Shadow @283,676: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @274,708: Shadow finger ELLIPSE
- 11.417: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @251,685: Shadow palm ELLIPSE | Shadow @283,676: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @274,708: Shadow finger ELLIPSE
- 11.500: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @251,685: Shadow palm ELLIPSE | Shadow @283,676: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @274,708: Shadow finger ELLIPSE
- 11.583: Client @285,776: client_ob rig hand (own) | Sofia @279,740: hands_ps.draw "quiet" glove | Sofia @517,761: hands_ps.draw "quiet" glove | Shadow @251,685: Shadow palm ELLIPSE | Shadow @283,676: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @274,708: Shadow finger ELLIPSE

### 2.5

- 11.667: Sofia @214,221: hands_ps.draw "quiet" glove | Sofia @281,258: hands_ps.draw "quiet" glove
- 11.750: Sofia @211,412: hands_ps.draw "quiet" glove | Sofia @287,425: hands_ps.draw "quiet" glove
- 11.833: Sofia @192,449: hands_ps.draw "quiet" glove | Sofia @322,446: hands_ps.draw "quiet" glove
- 11.917: Sofia @199,469: hands_ps.draw "quiet" glove | Sofia @316,469: hands_ps.draw "quiet" glove
- 12.000: Sofia @209,467: hands_ps.draw "quiet" glove | Sofia @313,470: hands_ps.draw "quiet" glove
- 12.083: Sofia @223,471: hands_ps.draw "quiet" glove | Sofia @314,474: hands_ps.draw "quiet" glove
- 12.167: Sofia @239,481: hands_ps.draw "quiet" glove | Sofia @318,481: hands_ps.draw "quiet" glove
- 12.250: Sofia @255,481: hands_ps.draw "quiet" glove | Sofia @322,479: hands_ps.draw "quiet" glove
- 12.333: Sofia @268,485: hands_ps.draw "quiet" glove | Sofia @322,483: hands_ps.draw "quiet" glove
- 12.417: Sofia @265,488: hands_ps.draw "quiet" glove | Sofia @319,488: hands_ps.draw "quiet" glove
- 12.500: Sofia @264,483: hands_ps.draw "quiet" glove | Sofia @318,485: hands_ps.draw "quiet" glove
- 12.583: Sofia @264,483: hands_ps.draw "quiet" glove | Sofia @318,485: hands_ps.draw "quiet" glove

### 2.6

- 12.667: Sofia @210,455: hands_ps.draw "fist" glove | Sofia @356,518: hands_ps.draw "fist" glove
- 12.750: Sofia @218,466: hands_ps.draw "fist" glove | Sofia @364,518: hands_ps.draw "fist" glove
- 12.833: Sofia @214,484: hands_ps.draw "fist" glove | Sofia @364,502: hands_ps.draw "fist" glove
- 12.917: Sofia @211,494: hands_ps.draw "fist" glove | Sofia @363,479: hands_ps.draw "fist" glove
- 13.000: Sofia @219,497: hands_ps.draw "fist" glove | Sofia @372,471: hands_ps.draw "fist" glove
- 13.083: Sofia @232,495: hands_ps.draw "fist" glove | Sofia @382,485: hands_ps.draw "fist" glove
- 13.167: Sofia @240,483: hands_ps.draw "fist" glove | Sofia @385,500: hands_ps.draw "fist" glove
- 13.250: Sofia @248,463: hands_ps.draw "fist" glove | Sofia @389,509: hands_ps.draw "fist" glove
- 13.333: Sofia @261,454: hands_ps.draw "fist" glove | Sofia @398,514: hands_ps.draw "fist" glove
- 13.417: Sofia @269,465: hands_ps.draw "fist" glove | Sofia @406,514: hands_ps.draw "fist" glove
- 13.500: Sofia @266,481: hands_ps.draw "fist" glove | Sofia @406,499: hands_ps.draw "fist" glove
- 13.583: Sofia @264,491: hands_ps.draw "fist" glove | Sofia @406,477: hands_ps.draw "fist" glove
- 13.667: Sofia @272,493: hands_ps.draw "fist" glove | Sofia @414,470: hands_ps.draw "fist" glove
- 13.750: Sofia @284,491: hands_ps.draw "fist" glove | Sofia @424,482: hands_ps.draw "fist" glove
- 13.833: Sofia @292,480: hands_ps.draw "fist" glove | Sofia @427,497: hands_ps.draw "fist" glove
- 13.917: Sofia @300,462: hands_ps.draw "fist" glove | Sofia @431,504: hands_ps.draw "fist" glove
- 14.000: Sofia @313,454: hands_ps.draw "fist" glove | Sofia @440,509: hands_ps.draw "fist" glove
- 14.083: Sofia @321,464: hands_ps.draw "fist" glove | Sofia @447,509: hands_ps.draw "fist" glove
- 14.167: Sofia @318,479: hands_ps.draw "fist" glove | Sofia @448,495: hands_ps.draw "fist" glove
- 14.250: Sofia @317,488: hands_ps.draw "fist" glove | Sofia @448,475: hands_ps.draw "fist" glove
- 14.333: Sofia @324,490: hands_ps.draw "fist" glove | Sofia @456,468: hands_ps.draw "fist" glove
- 14.417: Sofia @336,488: hands_ps.draw "fist" glove | Sofia @465,480: hands_ps.draw "fist" glove
- 14.500: Sofia @344,478: hands_ps.draw "fist" glove | Sofia @469,493: hands_ps.draw "fist" glove
- 14.583: Sofia @352,461: hands_ps.draw "fist" glove | Sofia @473,500: hands_ps.draw "fist" glove
- 14.667: Sofia @364,454: hands_ps.draw "fist" glove | Sofia @482,505: hands_ps.draw "fist" glove
- 14.750: Sofia @372,462: hands_ps.draw "fist" glove | Sofia @489,505: hands_ps.draw "fist" glove
- 14.833: Sofia @370,477: hands_ps.draw "fist" glove | Sofia @490,492: hands_ps.draw "fist" glove
- 14.917: Sofia @369,485: hands_ps.draw "fist" glove | Sofia @491,473: hands_ps.draw "fist" glove
- 15.000: Sofia @377,487: hands_ps.draw "fist" glove | Sofia @498,467: hands_ps.draw "fist" glove
- 15.083: Sofia @388,485: hands_ps.draw "fist" glove | Sofia @507,477: hands_ps.draw "fist" glove
- 15.167: Sofia @396,476: hands_ps.draw "fist" glove | Sofia @511,490: hands_ps.draw "fist" glove
- 15.250: Sofia @404,460: hands_ps.draw "fist" glove | Sofia @515,496: hands_ps.draw "fist" glove
- 15.333: Sofia @416,453: hands_ps.draw "fist" glove | Sofia @524,500: hands_ps.draw "fist" glove
- 15.417: Sofia @423,461: hands_ps.draw "fist" glove | Sofia @531,500: hands_ps.draw "fist" glove
- 15.500: Sofia @422,475: hands_ps.draw "fist" glove | Sofia @532,488: hands_ps.draw "fist" glove
- 15.583: Sofia @422,482: hands_ps.draw "fist" glove | Sofia @533,471: hands_ps.draw "fist" glove

### 3.1

- 15.667: Pam @205,573: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,494: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 15.750: Pam @205,573: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,493: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 15.833: Pam @205,572: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,493: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @23,619: hands_ps.draw "fist" glove
- 15.917: Pam @205,572: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,492: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @81,584: hands_ps.draw "fist" glove
- 16.000: Pam @205,571: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,492: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @152,573: hands_ps.draw "fist" glove
- 16.083: Pam @205,571: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,491: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @-4,610: hands_ps.draw "fist" glove | Sofia @226,594: hands_ps.draw "fist" glove
- 16.167: Pam @205,571: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,491: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @65,592: hands_ps.draw "fist" glove | Sofia @290,619: hands_ps.draw "fist" glove
- 16.250: Pam @205,571: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,491: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @134,562: hands_ps.draw "fist" glove | Sofia @354,633: hands_ps.draw "fist" glove
- 16.333: Pam @205,571: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,491: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @210,548: hands_ps.draw "fist" glove | Sofia @427,642: hands_ps.draw "fist" glove
- 16.417: Pam @205,571: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,491: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @280,564: hands_ps.draw "fist" glove | Sofia @498,643: hands_ps.draw "fist" glove
- 16.500: Pam @205,571: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,491: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @331,592: hands_ps.draw "fist" glove | Sofia @556,619: hands_ps.draw "fist" glove
- 16.583: Pam @205,571: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,492: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @384,608: hands_ps.draw "fist" glove
- 16.667: Pam @205,571: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,492: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @452,612: hands_ps.draw "fist" glove
- 16.750: Pam @205,572: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,492: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Sofia @528,610: hands_ps.draw "fist" glove
- 16.833: Pam @205,572: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,493: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 16.917: Pam @205,573: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,494: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.000: Pam @205,573: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,494: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.083: Pam @205,574: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,495: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.167: Pam @205,574: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,495: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.250: Pam @205,575: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,496: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.333: Pam @205,575: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @231,496: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**

### 3.2

- 17.417: Don @437,466: kit.arm BALL | Don @539,517: kit.arm BALL | Detective @437,466: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @539,517: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,565: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,484: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.500: Don @433,463: kit.arm BALL | Don @536,514: kit.arm BALL | Detective @433,463: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @536,514: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,565: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,483: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.583: Don @426,462: kit.arm BALL | Don @531,512: kit.arm BALL | Detective @426,462: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @531,512: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,564: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,483: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.667: Don @418,462: kit.arm BALL | Don @525,511: kit.arm BALL | Detective @418,462: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @525,511: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,564: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,482: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.750: Don @411,462: kit.arm BALL | Don @519,511: kit.arm BALL | Detective @411,462: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @519,511: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,563: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,482: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.833: Don @406,464: kit.arm BALL | Don @516,512: kit.arm BALL | Detective @406,464: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @516,512: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,563: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,481: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 17.917: Don @404,460: kit.arm BALL | Don @515,510: kit.arm BALL | Detective @404,460: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @515,510: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,563: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,481: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.000: Don @405,458: kit.arm BALL | Don @517,509: kit.arm BALL | Detective @405,458: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @517,509: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,563: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,481: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.083: Don @407,456: kit.arm BALL | Don @519,510: kit.arm BALL | Detective @407,456: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @519,510: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,563: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,481: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.167: Don @408,455: kit.arm BALL | Don @521,511: kit.arm BALL | Detective @408,455: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @521,511: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,563: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,481: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.250: Don @407,455: kit.arm BALL | Don @520,513: kit.arm BALL | Detective @407,455: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @520,513: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @194,533: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @261,613: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.333: Don @402,453: kit.arm BALL | Don @517,510: kit.arm BALL | Detective @402,453: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @517,510: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @208,534: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @278,610: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.417: Don @395,451: kit.arm BALL | Don @512,508: kit.arm BALL | Detective @395,451: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @512,508: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @208,534: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @275,613: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.500: Don @386,451: kit.arm BALL | Don @505,507: kit.arm BALL | Detective @386,451: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @505,507: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @194,533: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,619: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.583: Don @379,452: kit.arm BALL | Don @500,506: kit.arm BALL | Detective @379,452: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @500,506: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @174,534: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @222,626: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.667: Don @374,454: kit.arm BALL | Don @496,508: kit.arm BALL | Detective @374,454: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @496,508: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @160,535: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @196,631: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.750: Don @372,450: kit.arm BALL | Don @496,506: kit.arm BALL | Detective @372,450: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @496,506: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @160,535: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @192,633: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.833: Don @374,447: kit.arm BALL | Don @497,505: kit.arm BALL | Detective @374,447: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @497,505: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @174,534: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @205,632: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 18.917: Don @376,445: kit.arm BALL | Don @500,505: kit.arm BALL | Detective @376,445: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @500,505: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,566: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,485: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.000: Don @378,444: kit.arm BALL | Don @502,507: kit.arm BALL | Detective @378,444: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @502,507: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,567: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,486: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.083: Don @377,445: kit.arm BALL | Don @502,509: kit.arm BALL | Detective @377,445: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @502,509: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,567: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,486: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.167: Don @372,442: kit.arm BALL | Don @499,506: kit.arm BALL | Detective @372,442: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @499,506: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,567: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,487: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.250: Don @364,441: kit.arm BALL | Don @493,503: kit.arm BALL | Detective @364,441: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @493,503: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,568: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,487: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.333: Don @355,441: kit.arm BALL | Don @486,502: kit.arm BALL | Detective @355,441: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @486,502: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,568: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,487: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.417: Don @347,442: kit.arm BALL | Don @480,502: kit.arm BALL | Detective @347,442: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @480,502: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,568: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,487: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.500: Don @342,444: kit.arm BALL | Don @476,504: kit.arm BALL | Detective @342,444: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @476,504: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,567: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,487: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.583: Don @340,440: kit.arm BALL | Don @476,501: kit.arm BALL | Detective @340,440: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @476,501: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,567: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,487: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.667: Don @342,437: kit.arm BALL | Don @478,500: kit.arm BALL | Detective @342,437: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @478,500: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,567: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,486: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.750: Don @345,435: kit.arm BALL | Don @481,501: kit.arm BALL | Detective @345,435: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @481,501: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,567: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,486: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 19.833: Don @347,434: kit.arm BALL | Don @484,502: kit.arm BALL | Detective @347,434: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @484,502: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Pam @226,566: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @253,485: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**

### 3.3

- 19.917: prop(glass_handle) @-14,774: hands_ps.draw "fist"
- 20.000: prop(glass_handle) @-12,774: hands_ps.draw "fist"
- 20.083: prop(glass_handle) @-7,774: hands_ps.draw "fist"
- 20.167: prop(glass_handle) @0,774: hands_ps.draw "fist"
- 20.250: prop(glass_handle) @7,774: hands_ps.draw "fist"
- 20.333: prop(glass_handle) @14,774: hands_ps.draw "fist"
- 20.417: prop(glass_handle) @19,774: hands_ps.draw "fist"
- 20.500: prop(glass_handle) @21,774: hands_ps.draw "fist"
- 20.583: prop(glass_handle) @21,774: hands_ps.draw "fist"
- 20.667: prop(glass_handle) @21,774: hands_ps.draw "fist"
- 20.750: prop(glass_handle) @21,774: hands_ps.draw "fist"
- 20.833: prop(glass_handle) @21,774: hands_ps.draw "fist"

### 3.4

- 20.917: Don @17,633: kit.arm BALL | Don @410,771: kit.arm BALL | Detective @17,633: kit.arm BALL | Detective @410,771: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Detective @6,650: noir2_cast:1559 ELLIPSE | Detective @32,648: noir2_cast:1559 ELLIPSE
- 21.000: Don @17,633: kit.arm BALL | Don @410,771: kit.arm BALL | Detective @17,633: kit.arm BALL | Detective @410,771: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Detective @6,650: noir2_cast:1559 ELLIPSE | Detective @32,648: noir2_cast:1559 ELLIPSE
- 21.083: Don @95,577: kit.arm BALL | Don @471,755: kit.arm BALL | Detective @95,577: kit.arm BALL | Detective @471,755: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Detective @82,594: noir2_cast:1559 ELLIPSE | Detective @108,594: noir2_cast:1559 ELLIPSE
- 21.167: Don @95,577: kit.arm BALL | Don @471,755: kit.arm BALL | Detective @95,577: kit.arm BALL | Detective @471,755: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Detective @82,594: noir2_cast:1559 ELLIPSE | Detective @108,594: noir2_cast:1559 ELLIPSE
- 21.250: Don @95,577: kit.arm BALL | Don @471,755: kit.arm BALL | Detective @95,577: kit.arm BALL | Detective @471,755: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Detective @82,594: noir2_cast:1559 ELLIPSE | Detective @108,594: noir2_cast:1559 ELLIPSE
- 21.333: Don @95,577: kit.arm BALL | Don @471,755: kit.arm BALL | Detective @95,577: kit.arm BALL | Detective @471,755: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Detective @82,594: noir2_cast:1559 ELLIPSE | Detective @108,594: noir2_cast:1559 ELLIPSE
- 21.417: Don @95,577: kit.arm BALL | Don @471,755: kit.arm BALL | Detective @95,577: kit.arm BALL | Detective @471,755: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Detective @82,594: noir2_cast:1559 ELLIPSE | Detective @108,594: noir2_cast:1559 ELLIPSE
- 21.500: Don @95,577: kit.arm BALL | Don @471,755: kit.arm BALL | Detective @95,577: kit.arm BALL | Detective @471,755: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Detective @82,594: noir2_cast:1559 ELLIPSE | Detective @108,594: noir2_cast:1559 ELLIPSE
- 21.583: Don @95,577: kit.arm BALL | Don @471,755: kit.arm BALL | Detective @95,577: kit.arm BALL | Detective @471,755: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | Detective @82,594: noir2_cast:1559 ELLIPSE | Detective @108,594: noir2_cast:1559 ELLIPSE
- 21.667: Pam @182,607: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @206,536: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Don @301,528: kit.arm BALL | Don @501,623: kit.arm BALL | Detective @301,528: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @501,623: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]**
- 21.750: Pam @182,608: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @206,536: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Don @273,537: kit.arm BALL | Don @479,617: kit.arm BALL | Detective @273,537: kit.arm BALL + noir2_cast:1559 ELLIPSE + noir2_cast:1559 ELLIPSE  **[3 layers]** | Detective @479,617: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]**
- 21.833: prop(detective_back) @281,709: noir2_cast:1690 ELLIPSE | prop(detective_back) @491,709: noir2_cast:1690 ELLIPSE | Pam @182,608: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @206,536: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 21.917: prop(detective_back) @274,697: noir2_cast:1690 ELLIPSE | prop(detective_back) @469,697: noir2_cast:1690 ELLIPSE | Pam @182,608: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @206,536: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 22.000: prop(detective_back) @267,684: noir2_cast:1690 ELLIPSE | prop(detective_back) @448,684: noir2_cast:1690 ELLIPSE | Pam @182,608: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @206,536: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 22.083: prop(detective_back) @260,670: noir2_cast:1690 ELLIPSE | prop(detective_back) @427,670: noir2_cast:1690 ELLIPSE | Pam @182,608: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @206,536: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 22.167: prop(detective_back) @253,654: noir2_cast:1690 ELLIPSE | prop(detective_back) @406,654: noir2_cast:1690 ELLIPSE | Pam @182,608: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @206,536: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 22.250: prop(detective_back) @246,644: noir2_cast:1690 ELLIPSE | prop(detective_back) @385,644: noir2_cast:1690 ELLIPSE | Pam @182,607: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @206,536: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**
- 22.333: prop(detective_back) @239,632: noir2_cast:1690 ELLIPSE | prop(detective_back) @364,632: noir2_cast:1690 ELLIPSE | Pam @182,607: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]** | Pam @206,535: kit.arm BALL + kit.arm BALL + noir2_cast:1802 ELLIPSE  **[3 layers]**

### 4.1a

- 22.417: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL
- 22.500: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL
- 22.583: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL
- 22.667: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL | Sofia @59,366: hands_ps.draw "grab" glove
- 22.750: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL | Sofia @118,405: hands_ps.draw "grab" glove
- 22.833: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL | Sofia @118,405: hands_ps.draw "grab" glove
- 22.917: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL | Sofia @118,405: hands_ps.draw "palm" glove
- 23.000: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL | Sofia @118,405: hands_ps.draw "palm" glove
- 23.083: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL | Sofia @118,405: hands_ps.draw "palm" glove
- 23.167: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL | Sofia @118,405: hands_ps.draw "palm" glove
- 23.250: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL | Sofia @59,366: hands_ps.draw "palm" glove
- 23.333: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL
- 23.417: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL
- 23.500: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL
- 23.583: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL
- 23.667: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL
- 23.750: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL
- 23.833: Robot @172,871: kit.arm BALL | Robot @507,871: kit.arm BALL

### 4.1b

- 23.917: Sofia @253,746: hands_ps.draw "quiet" glove | Sofia @420,752: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @145,720: kit.arm BALL
- 24.000: Sofia @259,742: hands_ps.draw "quiet" glove | Sofia @426,745: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @145,720: kit.arm BALL
- 24.083: Sofia @257,749: hands_ps.draw "quiet" glove | Sofia @424,746: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @145,720: kit.arm BALL
- 24.167: Sofia @263,752: hands_ps.draw "quiet" glove | Sofia @430,746: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @145,720: kit.arm BALL
- 24.250: Sofia @313,745: hands_ps.draw "quiet" glove | Sofia @480,742: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @145,720: kit.arm BALL
- 24.333: Sofia @371,746: hands_ps.draw "quiet" glove | Sofia @538,749: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @145,720: kit.arm BALL
- 24.417: Sofia @339,754: hands_ps.draw "quiet" glove | Sofia @569,742: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @213,635: kit.arm BALL
- 24.500: Sofia @339,754: hands_ps.draw "quiet" glove | Sofia @569,742: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @213,635: kit.arm BALL
- 24.583: Sofia @352,748: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @213,635: kit.arm BALL
- 24.667: Sofia @352,748: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @213,635: kit.arm BALL
- 24.750: Sofia @352,748: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @213,635: kit.arm BALL
- 24.833: Sofia @352,748: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @213,635: kit.arm BALL
- 24.917: Sofia @352,748: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @213,635: kit.arm BALL
- 25.000: Sofia @352,748: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @213,635: kit.arm BALL
- 25.083: Sofia @352,748: hands_ps.draw "quiet" glove | Robot @-33,720: kit.arm BALL | Robot @213,635: kit.arm BALL

### 4.2

- 25.167: no hands
- 25.250: no hands
- 25.333: no hands
- 25.417: no hands
- 25.500: no hands
- 25.583: Sofia @530,183: hands_ps.draw "grab" glove
- 25.667: Sofia @420,253: hands_ps.draw "grab" glove
- 25.750: Sofia @420,253: hands_ps.draw "grab" glove
- 25.833: Sofia @420,253: hands_ps.draw "grab" glove
- 25.917: Sofia @420,253: hands_ps.draw "grab" glove
- 26.000: no hands
- 26.083: no hands
- 26.167: no hands
- 26.250: no hands
- 26.333: no hands

### 5.1

- 26.417: Client @123,601: client_ob rig hand (own) | Client @408,557: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @203,762: hands_ps.draw "quiet" glove | Sofia @400,796: hands_ps.draw "quiet" glove
- 26.500: Client @123,601: client_ob rig hand (own) | Client @408,557: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @200,757: hands_ps.draw "quiet" glove | Sofia @397,790: hands_ps.draw "quiet" glove
- 26.583: Client @123,601: client_ob rig hand (own) | Client @408,557: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @195,761: hands_ps.draw "quiet" glove | Sofia @393,791: hands_ps.draw "quiet" glove
- 26.667: Client @123,604: client_ob rig hand (own) | Client @408,557: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @192,764: hands_ps.draw "quiet" glove | Sofia @390,792: hands_ps.draw "quiet" glove | Rich hand @-34,521: noir2_cast:1941 ELLIPSE | Rich hand @-13,512: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @-17,534: noir2_cast:1950 ELLIPSE
- 26.750: Client @123,608: client_ob rig hand (own) | Client @408,557: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @195,758: hands_ps.draw "quiet" glove | Sofia @393,788: hands_ps.draw "quiet" glove | Rich hand @55,525: noir2_cast:1941 ELLIPSE | Rich hand @76,515: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @72,537: noir2_cast:1950 ELLIPSE
- 26.833: Client @123,611: client_ob rig hand (own) | Client @408,557: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @214,758: hands_ps.draw "quiet" glove | Sofia @410,799: hands_ps.draw "quiet" glove | Rich hand @99,528: noir2_cast:1941 ELLIPSE | Rich hand @120,518: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @116,541: noir2_cast:1950 ELLIPSE
- 26.917: Client @123,614: client_ob rig hand (own) | Client @408,557: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @217,759: hands_ps.draw "quiet" glove | Sofia @412,802: hands_ps.draw "quiet" glove | Rich hand @99,531: noir2_cast:1941 ELLIPSE | Rich hand @120,521: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @116,544: noir2_cast:1950 ELLIPSE
- 27.000: Client @123,617: client_ob rig hand (own) | Client @408,560: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @214,755: hands_ps.draw "quiet" glove | Sofia @410,796: hands_ps.draw "quiet" glove | Rich hand @103,534: noir2_cast:1941 ELLIPSE | Rich hand @124,525: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @120,547: noir2_cast:1950 ELLIPSE | Rich hand @566,458: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @564,481: noir2_cast:1950 ELLIPSE
- 27.083: Client @123,620: client_ob rig hand (own) | Client @408,563: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @209,758: hands_ps.draw "quiet" glove | Sofia @406,797: hands_ps.draw "quiet" glove | Rich hand @106,537: noir2_cast:1941 ELLIPSE | Rich hand @127,528: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @123,550: noir2_cast:1950 ELLIPSE | Rich hand @494,477: noir2_cast:1941 ELLIPSE | Rich hand @477,462: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @474,484: noir2_cast:1950 ELLIPSE
- 27.167: Client @123,624: client_ob rig hand (own) | Client @408,566: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @206,761: hands_ps.draw "quiet" glove | Sofia @403,797: hands_ps.draw "quiet" glove | Rich hand @103,541: noir2_cast:1941 ELLIPSE | Rich hand @124,531: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @120,553: noir2_cast:1950 ELLIPSE | Rich hand @450,480: noir2_cast:1941 ELLIPSE | Rich hand @432,465: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @430,487: noir2_cast:1950 ELLIPSE
- 27.250: Client @123,627: client_ob rig hand (own) | Client @408,569: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @209,755: hands_ps.draw "quiet" glove | Sofia @406,794: hands_ps.draw "quiet" glove | Rich hand @99,544: noir2_cast:1941 ELLIPSE | Rich hand @120,534: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @116,557: noir2_cast:1950 ELLIPSE | Rich hand @451,483: noir2_cast:1941 ELLIPSE | Rich hand @433,468: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @431,491: noir2_cast:1950 ELLIPSE
- 27.333: Client @123,630: client_ob rig hand (own) | Client @408,573: client_ob rig hand (own) | Client @142,897: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @214,758: hands_ps.draw "quiet" glove | Sofia @410,799: hands_ps.draw "quiet" glove | Rich hand @99,547: noir2_cast:1941 ELLIPSE | Rich hand @120,537: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @116,560: noir2_cast:1950 ELLIPSE | Rich hand @446,486: noir2_cast:1941 ELLIPSE | Rich hand @429,471: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @426,494: noir2_cast:1950 ELLIPSE
- 27.417: Client @123,633: client_ob rig hand (own) | Client @408,576: client_ob rig hand (own) | Client @142,900: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @217,759: hands_ps.draw "quiet" glove | Sofia @412,802: hands_ps.draw "quiet" glove | Rich hand @104,550: noir2_cast:1941 ELLIPSE | Rich hand @125,541: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @121,563: noir2_cast:1950 ELLIPSE | Rich hand @443,490: noir2_cast:1941 ELLIPSE | Rich hand @426,474: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @423,497: noir2_cast:1950 ELLIPSE | Rich hand @-37,788: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @-34,811: noir2_cast:1950 ELLIPSE
- 27.500: Client @123,636: client_ob rig hand (own) | Client @408,579: client_ob rig hand (own) | Client @142,903: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @214,755: hands_ps.draw "quiet" glove | Sofia @410,796: hands_ps.draw "quiet" glove | Rich hand @106,553: noir2_cast:1941 ELLIPSE | Rich hand @127,544: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @123,566: noir2_cast:1950 ELLIPSE | Rich hand @446,493: noir2_cast:1941 ELLIPSE | Rich hand @428,478: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @426,500: noir2_cast:1950 ELLIPSE | Rich hand @35,807: noir2_cast:1941 ELLIPSE | Rich hand @52,791: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @55,814: noir2_cast:1950 ELLIPSE
- 27.583: Client @123,640: client_ob rig hand (own) | Client @408,582: client_ob rig hand (own) | Client @142,906: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @209,758: hands_ps.draw "quiet" glove | Sofia @406,797: hands_ps.draw "quiet" glove | Rich hand @103,557: noir2_cast:1941 ELLIPSE | Rich hand @124,547: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @119,569: noir2_cast:1950 ELLIPSE | Rich hand @450,496: noir2_cast:1941 ELLIPSE | Rich hand @433,481: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @431,503: noir2_cast:1950 ELLIPSE | Rich hand @79,810: noir2_cast:1941 ELLIPSE | Rich hand @97,795: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @99,817: noir2_cast:1950 ELLIPSE
- 27.667: Client @123,643: client_ob rig hand (own) | Client @408,585: client_ob rig hand (own) | Client @142,910: client_ob rig hand (own) | Client @387,863: client_ob rig hand (own) | Sofia @206,761: hands_ps.draw "quiet" glove | Sofia @403,797: hands_ps.draw "quiet" glove | Rich hand @98,560: noir2_cast:1941 ELLIPSE | Rich hand @119,550: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @115,573: noir2_cast:1950 ELLIPSE | Rich hand @450,499: noir2_cast:1941 ELLIPSE | Rich hand @433,484: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @430,507: noir2_cast:1950 ELLIPSE | Rich hand @78,813: noir2_cast:1941 ELLIPSE | Rich hand @96,798: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @98,820: noir2_cast:1950 ELLIPSE
- 27.750: Client @123,646: client_ob rig hand (own) | Client @408,589: client_ob rig hand (own) | Client @142,913: client_ob rig hand (own) | Client @387,866: client_ob rig hand (own) | Sofia @209,755: hands_ps.draw "quiet" glove | Sofia @406,794: hands_ps.draw "quiet" glove | Rich hand @100,563: noir2_cast:1941 ELLIPSE | Rich hand @121,553: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @117,576: noir2_cast:1950 ELLIPSE | Rich hand @445,502: noir2_cast:1941 ELLIPSE | Rich hand @428,487: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @426,510: noir2_cast:1950 ELLIPSE | Rich hand @83,816: noir2_cast:1941 ELLIPSE | Rich hand @100,801: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @103,824: noir2_cast:1950 ELLIPSE | Rich hand @573,751: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @577,774: noir2_cast:1950 ELLIPSE
- 27.833: Client @123,649: client_ob rig hand (own) | Client @408,592: client_ob rig hand (own) | Client @142,916: client_ob rig hand (own) | Client @387,869: client_ob rig hand (own) | Sofia @214,758: hands_ps.draw "quiet" glove | Sofia @410,799: hands_ps.draw "quiet" glove | Rich hand @104,566: noir2_cast:1941 ELLIPSE | Rich hand @126,557: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @121,579: noir2_cast:1950 ELLIPSE | Rich hand @443,506: noir2_cast:1941 ELLIPSE | Rich hand @426,490: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @423,513: noir2_cast:1950 ELLIPSE | Rich hand @86,820: noir2_cast:1941 ELLIPSE | Rich hand @103,804: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @106,827: noir2_cast:1950 ELLIPSE | Rich hand @504,765: noir2_cast:1941 ELLIPSE | Rich hand @483,755: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @487,777: noir2_cast:1950 ELLIPSE
- 27.917: Client @123,652: client_ob rig hand (own) | Client @408,595: client_ob rig hand (own) | Client @142,919: client_ob rig hand (own) | Client @387,873: client_ob rig hand (own) | Sofia @217,759: hands_ps.draw "quiet" glove | Sofia @412,802: hands_ps.draw "quiet" glove | Rich hand @106,569: noir2_cast:1941 ELLIPSE | Rich hand @127,560: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @123,582: noir2_cast:1950 ELLIPSE | Rich hand @447,509: noir2_cast:1941 ELLIPSE | Rich hand @429,494: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @427,516: noir2_cast:1950 ELLIPSE | Rich hand @83,823: noir2_cast:1941 ELLIPSE | Rich hand @101,807: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @103,830: noir2_cast:1950 ELLIPSE | Rich hand @460,768: noir2_cast:1941 ELLIPSE | Rich hand @439,758: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @443,780: noir2_cast:1950 ELLIPSE
- 28.000: Client @123,656: client_ob rig hand (own) | Client @408,598: client_ob rig hand (own) | Client @142,922: client_ob rig hand (own) | Client @387,876: client_ob rig hand (own) | Sofia @214,755: hands_ps.draw "quiet" glove | Sofia @410,796: hands_ps.draw "quiet" glove | Rich hand @102,573: noir2_cast:1941 ELLIPSE | Rich hand @123,563: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @119,585: noir2_cast:1950 ELLIPSE | Rich hand @451,512: noir2_cast:1941 ELLIPSE | Rich hand @433,497: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @431,519: noir2_cast:1950 ELLIPSE | Rich hand @79,826: noir2_cast:1941 ELLIPSE | Rich hand @96,811: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @99,833: noir2_cast:1950 ELLIPSE | Rich hand @461,771: noir2_cast:1941 ELLIPSE | Rich hand @440,761: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @443,784: noir2_cast:1950 ELLIPSE

### 5.2

- 28.083: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @450,906: hands_ps.draw "quiet" glove | Rich hand @193,832: noir2_cast:1941 ELLIPSE | Rich hand @214,825: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @207,846: noir2_cast:1950 ELLIPSE | Rich hand @526,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @507,890: noir2_cast:1950 ELLIPSE | Rich hand @511,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @328,917: hands_ps.draw "fist"
- 28.167: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @450,906: hands_ps.draw "quiet" glove | Rich hand @193,832: noir2_cast:1941 ELLIPSE | Rich hand @214,825: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @207,846: noir2_cast:1950 ELLIPSE | Rich hand @524,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @505,890: noir2_cast:1950 ELLIPSE | Rich hand @509,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @334,917: hands_ps.draw "fist"
- 28.250: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @450,906: hands_ps.draw "quiet" glove | Rich hand @193,832: noir2_cast:1941 ELLIPSE | Rich hand @214,825: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @207,846: noir2_cast:1950 ELLIPSE | Rich hand @523,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @504,890: noir2_cast:1950 ELLIPSE | Rich hand @508,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @339,917: hands_ps.draw "fist"
- 28.333: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @450,906: hands_ps.draw "quiet" glove | Rich hand @193,832: noir2_cast:1941 ELLIPSE | Rich hand @214,825: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @207,846: noir2_cast:1950 ELLIPSE | Rich hand @525,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @506,890: noir2_cast:1950 ELLIPSE | Rich hand @510,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @345,917: hands_ps.draw "fist"
- 28.417: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,755: noir2_cast:1941 ELLIPSE | Rich hand @263,753: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,772: noir2_cast:1950 ELLIPSE | Rich hand @528,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @509,890: noir2_cast:1950 ELLIPSE | Rich hand @513,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @350,917: hands_ps.draw "fist"
- 28.500: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,695: noir2_cast:1941 ELLIPSE | Rich hand @263,693: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,712: noir2_cast:1950 ELLIPSE | Rich hand @529,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @510,890: noir2_cast:1950 ELLIPSE | Rich hand @514,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @354,917: hands_ps.draw "fist"
- 28.583: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,695: noir2_cast:1941 ELLIPSE | Rich hand @263,693: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,712: noir2_cast:1950 ELLIPSE | Rich hand @529,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @510,890: noir2_cast:1950 ELLIPSE | Rich hand @514,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @358,917: hands_ps.draw "fist"
- 28.667: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,695: noir2_cast:1941 ELLIPSE | Rich hand @263,693: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,712: noir2_cast:1950 ELLIPSE | Rich hand @526,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @507,890: noir2_cast:1950 ELLIPSE | Rich hand @511,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @361,917: hands_ps.draw "fist"
- 28.750: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,695: noir2_cast:1941 ELLIPSE | Rich hand @263,693: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,712: noir2_cast:1950 ELLIPSE | Rich hand @524,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @505,890: noir2_cast:1950 ELLIPSE | Rich hand @509,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @363,917: hands_ps.draw "fist"
- 28.833: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,695: noir2_cast:1941 ELLIPSE | Rich hand @263,693: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,712: noir2_cast:1950 ELLIPSE | Rich hand @523,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @504,890: noir2_cast:1950 ELLIPSE | Rich hand @508,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @365,917: hands_ps.draw "fist"
- 28.917: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,695: noir2_cast:1941 ELLIPSE | Rich hand @263,693: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,712: noir2_cast:1950 ELLIPSE | Rich hand @525,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @506,890: noir2_cast:1950 ELLIPSE | Rich hand @510,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @366,917: hands_ps.draw "fist"
- 29.000: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,695: noir2_cast:1941 ELLIPSE | Rich hand @263,693: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,712: noir2_cast:1950 ELLIPSE | Rich hand @528,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @509,890: noir2_cast:1950 ELLIPSE | Rich hand @513,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @366,917: hands_ps.draw "fist"
- 29.083: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,695: noir2_cast:1941 ELLIPSE | Rich hand @263,693: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,712: noir2_cast:1950 ELLIPSE | Rich hand @529,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @510,890: noir2_cast:1950 ELLIPSE | Rich hand @514,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @365,917: hands_ps.draw "fist"
- 29.167: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,695: noir2_cast:1941 ELLIPSE | Rich hand @263,693: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,712: noir2_cast:1950 ELLIPSE | Rich hand @529,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @509,890: noir2_cast:1950 ELLIPSE | Rich hand @514,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @364,917: hands_ps.draw "fist"
- 29.250: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,695: noir2_cast:1941 ELLIPSE | Rich hand @263,693: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,712: noir2_cast:1950 ELLIPSE | Rich hand @526,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @507,890: noir2_cast:1950 ELLIPSE | Rich hand @511,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @362,917: hands_ps.draw "fist"
- 29.333: Sofia @261,888: hands_ps.draw "quiet" glove | Sofia @343,755: hands_ps.draw "fist" glove | Rich hand @241,703: noir2_cast:1941 ELLIPSE | Rich hand @263,700: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,719: noir2_cast:1950 ELLIPSE | Rich hand @524,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @505,890: noir2_cast:1950 ELLIPSE | Rich hand @509,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @359,917: hands_ps.draw "fist"
- 29.417: Sofia @261,888: hands_ps.draw "quiet" glove | Sofia @343,755: hands_ps.draw "fist" glove | Rich hand @241,703: noir2_cast:1941 ELLIPSE | Rich hand @263,700: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,719: noir2_cast:1950 ELLIPSE | Rich hand @523,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @504,890: noir2_cast:1950 ELLIPSE | Rich hand @508,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @356,917: hands_ps.draw "fist"
- 29.500: Sofia @261,888: hands_ps.draw "quiet" glove | Sofia @343,755: hands_ps.draw "fist" glove | Rich hand @241,703: noir2_cast:1941 ELLIPSE | Rich hand @263,700: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,719: noir2_cast:1950 ELLIPSE | Rich hand @525,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @506,890: noir2_cast:1950 ELLIPSE | Rich hand @510,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @353,917: hands_ps.draw "fist"
- 29.583: Sofia @261,888: hands_ps.draw "quiet" glove | Sofia @343,755: hands_ps.draw "fist" glove | Rich hand @241,853: noir2_cast:1941 ELLIPSE | Rich hand @263,850: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,869: noir2_cast:1950 ELLIPSE | Rich hand @528,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @509,890: noir2_cast:1950 ELLIPSE | Rich hand @513,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @331,917: hands_ps.draw "fist"
- 29.667: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,845: noir2_cast:1941 ELLIPSE | Rich hand @263,843: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,862: noir2_cast:1950 ELLIPSE | Rich hand @529,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @510,890: noir2_cast:1950 ELLIPSE | Rich hand @514,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @283,917: hands_ps.draw "fist"
- 29.750: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,845: noir2_cast:1941 ELLIPSE | Rich hand @263,843: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,862: noir2_cast:1950 ELLIPSE | Rich hand @528,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @509,890: noir2_cast:1950 ELLIPSE | Rich hand @513,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @235,917: hands_ps.draw "fist"
- 29.833: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,845: noir2_cast:1941 ELLIPSE | Rich hand @263,843: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,862: noir2_cast:1950 ELLIPSE | Rich hand @526,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @507,890: noir2_cast:1950 ELLIPSE | Rich hand @511,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @213,917: hands_ps.draw "fist"
- 29.917: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,845: noir2_cast:1941 ELLIPSE | Rich hand @263,843: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,862: noir2_cast:1950 ELLIPSE | Rich hand @524,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @505,890: noir2_cast:1950 ELLIPSE | Rich hand @509,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @213,917: hands_ps.draw "fist"
- 30.000: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,845: noir2_cast:1941 ELLIPSE | Rich hand @263,843: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,862: noir2_cast:1950 ELLIPSE | Rich hand @523,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @504,890: noir2_cast:1950 ELLIPSE | Rich hand @508,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @213,917: hands_ps.draw "fist"
- 30.083: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,845: noir2_cast:1941 ELLIPSE | Rich hand @263,843: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,862: noir2_cast:1950 ELLIPSE | Rich hand @525,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @506,890: noir2_cast:1950 ELLIPSE | Rich hand @510,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @213,917: hands_ps.draw "fist"
- 30.167: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,845: noir2_cast:1941 ELLIPSE | Rich hand @263,843: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,862: noir2_cast:1950 ELLIPSE | Rich hand @528,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @509,890: noir2_cast:1950 ELLIPSE | Rich hand @513,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @235,917: hands_ps.draw "fist"
- 30.250: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,845: noir2_cast:1941 ELLIPSE | Rich hand @263,843: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,862: noir2_cast:1950 ELLIPSE | Rich hand @529,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @510,890: noir2_cast:1950 ELLIPSE | Rich hand @514,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @283,917: hands_ps.draw "fist"
- 30.333: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @343,743: hands_ps.draw "fist" glove | Rich hand @241,755: noir2_cast:1941 ELLIPSE | Rich hand @263,753: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @253,772: noir2_cast:1950 ELLIPSE | Rich hand @528,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @509,890: noir2_cast:1950 ELLIPSE | Rich hand @513,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @331,917: hands_ps.draw "fist"
- 30.417: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @450,906: hands_ps.draw "quiet" glove | Rich hand @193,832: noir2_cast:1941 ELLIPSE | Rich hand @214,825: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @207,846: noir2_cast:1950 ELLIPSE | Rich hand @526,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @507,890: noir2_cast:1950 ELLIPSE | Rich hand @511,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @322,917: hands_ps.draw "fist"
- 30.500: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @450,906: hands_ps.draw "quiet" glove | Rich hand @193,832: noir2_cast:1941 ELLIPSE | Rich hand @214,825: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @207,846: noir2_cast:1950 ELLIPSE | Rich hand @524,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @505,890: noir2_cast:1950 ELLIPSE | Rich hand @509,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @324,917: hands_ps.draw "fist"
- 30.583: Sofia @261,876: hands_ps.draw "quiet" glove | Sofia @450,906: hands_ps.draw "quiet" glove | Rich hand @193,832: noir2_cast:1941 ELLIPSE | Rich hand @214,825: noir2_cast:1950 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @207,846: noir2_cast:1950 ELLIPSE | Rich hand @523,898: noir2_cast:1941 ELLIPSE + noir2_cast:1950 ELLIPSE  **[2 layers]** | Rich hand @504,890: noir2_cast:1950 ELLIPSE | Rich hand @508,910: noir2_cast:1950 ELLIPSE | prop(m5_2) @326,917: hands_ps.draw "fist"

### 5.3

- 30.667: Sofia @14,764: hands_ps.draw "quiet" glove | Sofia @245,764: hands_ps.draw "quiet" glove
- 30.750: Sofia @14,788: hands_ps.draw "quiet" glove | Sofia @245,788: hands_ps.draw "quiet" glove
- 30.833: Sofia @14,803: hands_ps.draw "quiet" glove | Sofia @245,803: hands_ps.draw "quiet" glove
- 30.917: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.000: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.083: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.167: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.250: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.333: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.417: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.500: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.583: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.667: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.750: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.833: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 31.917: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.000: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.083: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.167: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.250: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.333: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.417: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.500: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.583: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.667: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.750: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.833: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 32.917: Bartender @445,430: hands_ps.draw "fist" | Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 33.000: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove
- 33.083: Sofia @14,798: hands_ps.draw "quiet" glove | Sofia @245,798: hands_ps.draw "quiet" glove

### 5.4

- 33.167: no hands
- 33.250: no hands
- 33.333: no hands
- 33.417: no hands
- 33.500: Shadow @0,274: Shadow palm ELLIPSE | Shadow @29,282: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @7,303: Shadow finger ELLIPSE
- 33.583: Shadow @74,336: Shadow palm ELLIPSE | Shadow @103,345: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @81,365: Shadow finger ELLIPSE
- 33.667: Shadow @129,382: Shadow palm ELLIPSE | Shadow @157,390: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @136,411: Shadow finger ELLIPSE
- 33.750: Shadow @150,400: Shadow palm ELLIPSE | Shadow @178,408: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @157,429: Shadow finger ELLIPSE
- 33.833: Shadow @150,400: Shadow palm ELLIPSE | Shadow @178,408: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @157,429: Shadow finger ELLIPSE
- 33.917: Shadow @150,400: Shadow palm ELLIPSE | Shadow @178,408: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @157,429: Shadow finger ELLIPSE
- 34.000: Shadow @150,400: Shadow palm ELLIPSE | Shadow @178,408: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @157,429: Shadow finger ELLIPSE
- 34.083: Shadow @155,405: Shadow palm ELLIPSE | Shadow @183,413: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @162,434: Shadow finger ELLIPSE
- 34.167: Shadow @150,400: Shadow palm ELLIPSE | Shadow @178,408: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @157,429: Shadow finger ELLIPSE
- 34.250: Shadow @150,400: Shadow palm ELLIPSE | Shadow @178,408: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @157,429: Shadow finger ELLIPSE
- 34.333: Shadow @127,380: Shadow palm ELLIPSE | Shadow @156,389: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @134,409: Shadow finger ELLIPSE
- 34.417: Shadow @72,332: Shadow palm ELLIPSE | Shadow @101,341: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @79,361: Shadow finger ELLIPSE
- 34.500: Shadow @0,270: Shadow palm ELLIPSE | Shadow @28,278: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @7,299: Shadow finger ELLIPSE
- 34.583: no hands
- 34.667: no hands
- 34.750: no hands
- 34.833: no hands
- 34.917: no hands
- 35.000: no hands
- 35.083: no hands
- 35.167: no hands
- 35.250: no hands
- 35.333: no hands
- 35.417: no hands
- 35.500: no hands
- 35.583: no hands

### 5.5

- 35.667: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @283,844: hands_ps.draw "point" glove
- 35.750: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @299,828: hands_ps.draw "point" glove
- 35.833: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @312,843: hands_ps.draw "point" glove
- 35.917: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @328,826: hands_ps.draw "point" glove
- 36.000: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @342,840: hands_ps.draw "point" glove
- 36.083: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @359,824: hands_ps.draw "point" glove
- 36.167: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @372,838: hands_ps.draw "point" glove
- 36.250: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @389,822: hands_ps.draw "point" glove
- 36.333: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 36.417: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @421,819: hands_ps.draw "point" glove
- 36.500: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 36.583: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @405,823: hands_ps.draw "point" glove
- 36.667: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 36.750: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 36.833: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @405,823: hands_ps.draw "point" glove
- 36.917: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 37.000: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 37.083: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 37.167: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 37.250: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 37.333: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 37.417: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 37.500: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove
- 37.583: Sofia @122,653: hands_ps.draw "quiet" glove | Sofia @437,653: hands_ps.draw "quiet" glove | Sofia @404,836: hands_ps.draw "point" glove

### 5.6

- 37.667: no hands
- 37.750: no hands
- 37.833: no hands
- 37.917: no hands
- 38.000: no hands
- 38.083: Sofia @388,637: hands_ps.draw "fist" glove
- 38.167: Sofia @388,637: hands_ps.draw "fist" glove
- 38.250: Sofia @177,525: hands_ps.draw "fist" glove
- 38.333: Sofia @219,512: hands_ps.draw "fist" glove
- 38.417: Sofia @260,523: hands_ps.draw "fist" glove
- 38.500: Sofia @302,510: hands_ps.draw "fist" glove
- 38.583: Sofia @343,521: hands_ps.draw "fist" glove
- 38.667: Sofia @344,509: hands_ps.draw "fist" glove
- 38.750: Sofia @163,653: hands_ps.draw "fist" glove
- 38.833: Sofia @197,641: hands_ps.draw "fist" glove
- 38.917: Sofia @230,651: hands_ps.draw "fist" glove
- 39.000: Sofia @265,638: hands_ps.draw "fist" glove
- 39.083: Sofia @298,647: hands_ps.draw "fist" glove
- 39.167: Sofia @335,634: hands_ps.draw "fist" glove
- 39.250: Sofia @369,643: hands_ps.draw "fist" glove
- 39.333: Sofia @407,630: hands_ps.draw "fist" glove
- 39.417: Sofia @444,638: hands_ps.draw "fist" glove
- 39.500: Sofia @483,627: hands_ps.draw "fist" glove
- 39.583: Sofia @526,638: hands_ps.draw "fist" glove
- 39.667: Sofia @567,631: hands_ps.draw "fist" glove
- 39.750: no hands
- 39.833: no hands
- 39.917: no hands
- 40.000: no hands
- 40.083: no hands

### 5.7

- 40.167: Sofia @552,846: hands_ps.draw "palm" glove
- 40.250: Sofia @541,829: hands_ps.draw "palm" glove
- 40.333: Sofia @517,792: hands_ps.draw "palm" glove
- 40.417: Sofia @491,750: hands_ps.draw "palm" glove
- 40.500: Sofia @472,716: hands_ps.draw "palm" glove
- 40.583: Sofia @464,701: hands_ps.draw "palm" glove
- 40.667: Sofia @494,753: hands_ps.draw "quiet" glove
- 40.750: Sofia @528,806: hands_ps.draw "quiet" glove
- 40.833: Sofia @569,868: hands_ps.draw "quiet" glove
- 40.917: Sofia @567,861: hands_ps.draw "quiet" glove
- 41.000: no hands
- 41.083: no hands
- 41.167: no hands
- 41.250: no hands
- 41.333: no hands
- 41.417: no hands

### 5.9

- 41.500: Don @331,486: kit.arm BALL | Don @439,471: kit.arm BALL | Detective @331,486: kit.arm BALL | Detective @439,471: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @364,634: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 41.583: Don @331,486: kit.arm BALL | Don @439,471: kit.arm BALL | Detective @331,486: kit.arm BALL | Detective @439,471: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @364,634: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 41.667: Don @331,486: kit.arm BALL | Don @439,471: kit.arm BALL | Detective @331,486: kit.arm BALL | Detective @439,471: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @364,634: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 41.750: Don @331,486: kit.arm BALL | Don @439,471: kit.arm BALL | Detective @331,486: kit.arm BALL | Detective @439,471: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @364,634: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 41.833: Don @331,486: kit.arm BALL | Don @439,471: kit.arm BALL | Detective @331,486: kit.arm BALL | Detective @439,471: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @364,634: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 41.917: Don @331,486: kit.arm BALL | Don @439,471: kit.arm BALL | Detective @331,486: kit.arm BALL | Detective @439,471: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @364,634: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.000: Don @331,486: kit.arm BALL | Don @439,471: kit.arm BALL | Detective @331,486: kit.arm BALL | Detective @439,471: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @364,634: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.083: Don @331,486: kit.arm BALL | Don @439,471: kit.arm BALL | Detective @331,486: kit.arm BALL | Detective @439,471: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @364,634: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.167: Don @331,486: kit.arm BALL | Don @439,471: kit.arm BALL | Detective @331,486: kit.arm BALL | Detective @439,471: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @364,634: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.250: Don @331,486: kit.arm BALL | Don @439,471: kit.arm BALL | Detective @331,486: kit.arm BALL | Detective @439,471: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @364,634: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.333: Don @323,489: kit.arm BALL | Don @430,467: kit.arm BALL | Detective @323,489: kit.arm BALL | Detective @430,467: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @314,572: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.417: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.500: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.583: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,813: hands_ps.draw "quiet" glove | Sofia @256,847: hands_ps.draw "quiet" glove
- 42.667: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.750: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.833: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 42.917: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 43.000: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 43.083: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 43.167: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 43.250: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 43.333: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 43.417: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 43.500: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 43.583: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove
- 43.667: Don @318,491: kit.arm BALL | Don @402,354: kit.arm BALL | Detective @318,491: kit.arm BALL | Detective @402,354: kit.arm BALL + noir2_cast:1593 ELLIPSE  **[2 layers]** | prop(glass_handle) @260,506: hands_ps.draw "fist" | Sofia @42,806: hands_ps.draw "quiet" glove | Sofia @256,840: hands_ps.draw "quiet" glove

### 5.10

- 43.750: no hands
- 43.833: no hands
- 43.917: no hands
- 44.000: no hands
- 44.083: no hands
- 44.167: no hands
- 44.250: prop(detective_back) @75,762: noir2_cast:1690 ELLIPSE | prop(detective_back) @360,560: noir2_cast:1690 ELLIPSE
- 44.333: prop(detective_back) @75,762: noir2_cast:1690 ELLIPSE | prop(detective_back) @370,470: noir2_cast:1690 ELLIPSE
- 44.417: prop(detective_back) @75,769: noir2_cast:1690 ELLIPSE | prop(detective_back) @360,640: noir2_cast:1690 ELLIPSE
- 44.500: Don @168,615: kit.arm BALL | Don @260,573: kit.arm BALL | Detective @168,615: kit.arm BALL + noir2_cast:1590 ELLIPSE  **[2 layers]** | Detective @260,573: kit.arm BALL + noir2_cast:1590 ELLIPSE  **[2 layers]**
- 44.583: Don @168,615: kit.arm BALL | Don @260,573: kit.arm BALL | Detective @168,615: kit.arm BALL + noir2_cast:1590 ELLIPSE  **[2 layers]** | Detective @260,573: kit.arm BALL + noir2_cast:1590 ELLIPSE  **[2 layers]**
- 44.667: Don @168,615: kit.arm BALL | Don @260,573: kit.arm BALL | Detective @168,615: kit.arm BALL + noir2_cast:1590 ELLIPSE  **[2 layers]** | Detective @260,573: kit.arm BALL + noir2_cast:1590 ELLIPSE  **[2 layers]**
- 44.750: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 44.833: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 44.917: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.000: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.083: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.167: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.250: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.333: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.417: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.500: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.583: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.667: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.750: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.833: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 45.917: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 46.000: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 46.083: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**
- 46.167: Don @117,686: kit.arm BALL | Don @331,388: kit.arm BALL | Detective @117,686: kit.arm BALL | Detective @331,388: kit.arm BALL + noir2_cast:1538 ELLIPSE  **[2 layers]**

### 6.1

- 46.250: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @23,655: hands_ps.draw "quiet" glove | Sofia @316,655: hands_ps.draw "quiet" glove
- 46.333: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @23,655: hands_ps.draw "quiet" glove | Sofia @316,655: hands_ps.draw "quiet" glove
- 46.417: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @23,655: hands_ps.draw "quiet" glove | Sofia @316,655: hands_ps.draw "quiet" glove
- 46.500: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @23,655: hands_ps.draw "quiet" glove | Sofia @316,655: hands_ps.draw "quiet" glove
- 46.583: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,673: hands_ps.draw "quiet" glove | Sofia @269,673: hands_ps.draw "quiet" glove
- 46.667: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,666: hands_ps.draw "quiet" glove | Sofia @269,666: hands_ps.draw "quiet" glove
- 46.750: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,664: hands_ps.draw "quiet" glove | Sofia @269,664: hands_ps.draw "quiet" glove
- 46.833: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,661: hands_ps.draw "quiet" glove | Sofia @269,661: hands_ps.draw "quiet" glove
- 46.917: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,661: hands_ps.draw "quiet" glove | Sofia @269,661: hands_ps.draw "quiet" glove
- 47.000: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,664: hands_ps.draw "quiet" glove | Sofia @269,664: hands_ps.draw "quiet" glove
- 47.083: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,666: hands_ps.draw "quiet" glove | Sofia @269,666: hands_ps.draw "quiet" glove
- 47.167: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,666: hands_ps.draw "quiet" glove | Sofia @269,666: hands_ps.draw "quiet" glove
- 47.250: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,664: hands_ps.draw "quiet" glove | Sofia @269,664: hands_ps.draw "quiet" glove
- 47.333: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,661: hands_ps.draw "quiet" glove | Sofia @269,661: hands_ps.draw "quiet" glove
- 47.417: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,661: hands_ps.draw "quiet" glove | Sofia @269,661: hands_ps.draw "quiet" glove
- 47.500: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,664: hands_ps.draw "quiet" glove | Sofia @269,664: hands_ps.draw "quiet" glove
- 47.583: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,666: hands_ps.draw "quiet" glove | Sofia @269,666: hands_ps.draw "quiet" glove
- 47.667: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,666: hands_ps.draw "quiet" glove | Sofia @269,666: hands_ps.draw "quiet" glove
- 47.750: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,664: hands_ps.draw "quiet" glove | Sofia @269,664: hands_ps.draw "quiet" glove
- 47.833: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,661: hands_ps.draw "quiet" glove | Sofia @269,661: hands_ps.draw "quiet" glove
- 47.917: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,661: hands_ps.draw "quiet" glove | Sofia @269,661: hands_ps.draw "quiet" glove
- 48.000: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,664: hands_ps.draw "quiet" glove | Sofia @269,664: hands_ps.draw "quiet" glove
- 48.083: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,666: hands_ps.draw "quiet" glove | Sofia @269,666: hands_ps.draw "quiet" glove
- 48.167: Client @361,355: client_ob rig hand (own) | Client @474,352: client_ob rig hand (own) | Sofia @70,666: hands_ps.draw "quiet" glove | Sofia @269,666: hands_ps.draw "quiet" glove

### 6.2

- 48.250: no hands
- 48.333: Sofia @-24,917: hands_ps.draw "fist" glove
- 48.417: Sofia @199,686: hands_ps.draw "fist" glove
- 48.500: Sofia @319,561: hands_ps.draw "fist" glove
- 48.583: Sofia @319,569: hands_ps.draw "fist" glove
- 48.667: Sofia @319,589: hands_ps.draw "fist" glove
- 48.750: Sofia @319,614: hands_ps.draw "fist" glove
- 48.833: Sofia @319,640: hands_ps.draw "fist" glove
- 48.917: Sofia @319,659: hands_ps.draw "fist" glove
- 49.000: Sofia @319,667: hands_ps.draw "fist" glove
- 49.083: Sofia @319,667: hands_ps.draw "fist" glove
- 49.167: Sofia @319,667: hands_ps.draw "fist" glove

### 6.2r

- 49.250: no hands
- 49.333: no hands
- 49.417: no hands
- 49.500: no hands
- 49.583: no hands
- 49.667: no hands
- 49.750: no hands
- 49.833: no hands
- 49.917: no hands

### 6.2c

- 50.000: no hands
- 50.083: Sofia @-9,595: hands_ps.draw "point" glove
- 50.167: Sofia @70,598: hands_ps.draw "point" glove
- 50.250: Sofia @105,599: hands_ps.draw "point" glove
- 50.333: Sofia @105,599: hands_ps.draw "point" glove
- 50.417: Sofia @105,599: hands_ps.draw "point" glove
- 50.500: Sofia @105,599: hands_ps.draw "point" glove
- 50.583: Sofia @105,599: hands_ps.draw "point" glove
- 50.667: Sofia @105,599: hands_ps.draw "point" glove
- 50.750: Sofia @105,599: hands_ps.draw "point" glove
- 50.833: Sofia @105,599: hands_ps.draw "point" glove
- 50.917: Sofia @128,600: hands_ps.draw "point" glove
- 51.000: Sofia @151,601: hands_ps.draw "point" glove
- 51.083: Sofia @174,602: hands_ps.draw "point" glove
- 51.167: Sofia @196,602: hands_ps.draw "point" glove
- 51.250: Sofia @219,603: hands_ps.draw "point" glove
- 51.333: Sofia @241,604: hands_ps.draw "point" glove
- 51.417: Sofia @259,604: hands_ps.draw "point" glove
- 51.500: Sofia @259,593: hands_ps.draw "point" glove
- 51.583: Sofia @259,604: hands_ps.draw "point" glove
- 51.667: Sofia @259,604: hands_ps.draw "point" glove
- 51.750: Sofia @259,593: hands_ps.draw "point" glove

### 6.4

- 51.833: Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 51.917: Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.000: Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.083: Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.167: Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.250: Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.333: Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.417: Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.500: Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.583: Client @50,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.667: Client @85,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.750: Client @131,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.833: Client @177,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 52.917: Client @212,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 53.000: Client @226,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 53.083: Client @226,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 53.167: Client @226,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 53.250: Client @226,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 53.333: Client @226,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 53.417: Client @226,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 53.500: Client @226,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 53.583: Client @226,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 53.667: Client @226,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove
- 53.750: Client @226,712: client_ob rig hand (own) | Sofia @305,585: hands_ps.draw "quiet" glove | Sofia @494,585: hands_ps.draw "quiet" glove

### 6.5

- 53.833: Sofia @72,823: hands_ps.draw "relax" glove | Sofia @440,592: hands_ps.draw "beckon" glove
- 53.917: Sofia @72,823: hands_ps.draw "relax" glove | Sofia @440,592: hands_ps.draw "beckon" glove
- 54.000: Sofia @72,823: hands_ps.draw "relax" glove | Sofia @440,592: hands_ps.draw "beckon" glove
- 54.083: Sofia @72,823: hands_ps.draw "relax" glove | Sofia @440,592: hands_ps.draw "beckon" glove
- 54.167: Sofia @72,823: hands_ps.draw "relax" glove | Sofia @440,592: hands_ps.draw "beckon" glove
- 54.250: Sofia @72,823: hands_ps.draw "relax" glove | Sofia @440,592: hands_ps.draw "beckon" glove
- 54.333: Sofia @72,823: hands_ps.draw "relax" glove | Sofia @440,592: hands_ps.draw "beckon" glove
- 54.417: Sofia @72,823: hands_ps.draw "relax" glove | Sofia @440,592: hands_ps.draw "beckon" glove
- 54.500: Sofia @8,670: hands_ps.draw "palm" glove | Sofia @387,823: hands_ps.draw "quiet" glove
- 54.583: Sofia @8,670: hands_ps.draw "palm" glove | Sofia @387,823: hands_ps.draw "quiet" glove
- 54.667: Sofia @8,670: hands_ps.draw "palm" glove | Sofia @387,823: hands_ps.draw "quiet" glove
- 54.750: Sofia @8,670: hands_ps.draw "palm" glove | Sofia @387,823: hands_ps.draw "quiet" glove
- 54.833: Sofia @8,670: hands_ps.draw "palm" glove | Sofia @387,823: hands_ps.draw "quiet" glove
- 54.917: Sofia @8,670: hands_ps.draw "palm" glove | Sofia @387,823: hands_ps.draw "quiet" glove

### 6.6

- 55.000: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove
- 55.083: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove
- 55.167: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove
- 55.250: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove
- 55.333: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove
- 55.417: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove
- 55.500: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @-21,609: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @-23,642: Shadow finger ELLIPSE
- 55.583: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @-38,632: Shadow palm ELLIPSE | Shadow @-7,619: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @-11,652: Shadow finger ELLIPSE
- 55.667: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @-6,653: Shadow palm ELLIPSE | Shadow @24,643: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @18,675: Shadow finger ELLIPSE
- 55.750: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @34,681: Shadow palm ELLIPSE | Shadow @66,672: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @58,704: Shadow finger ELLIPSE
- 55.833: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @76,709: Shadow palm ELLIPSE | Shadow @108,702: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @98,733: Shadow finger ELLIPSE
- 55.917: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @107,731: Shadow palm ELLIPSE | Shadow @140,724: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @129,755: Shadow finger ELLIPSE
- 56.000: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @120,739: Shadow palm ELLIPSE | Shadow @153,733: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @142,764: Shadow finger ELLIPSE
- 56.083: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @120,739: Shadow palm ELLIPSE | Shadow @153,733: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @142,764: Shadow finger ELLIPSE
- 56.167: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @120,739: Shadow palm ELLIPSE | Shadow @153,733: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @142,764: Shadow finger ELLIPSE
- 56.250: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @120,739: Shadow palm ELLIPSE | Shadow @153,733: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @142,764: Shadow finger ELLIPSE
- 56.333: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @120,739: Shadow palm ELLIPSE | Shadow @153,733: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @142,764: Shadow finger ELLIPSE
- 56.417: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @120,739: Shadow palm ELLIPSE | Shadow @153,733: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @142,764: Shadow finger ELLIPSE
- 56.500: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @120,739: Shadow palm ELLIPSE | Shadow @153,733: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @142,764: Shadow finger ELLIPSE
- 56.583: Client @232,729: client_ob rig hand (own) | Sofia @241,547: hands_ps.draw "palm" glove | Sofia @569,653: hands_ps.draw "quiet" glove | Shadow @120,739: Shadow palm ELLIPSE | Shadow @153,733: Shadow finger ELLIPSE + Shadow finger ELLIPSE  **[2 layers]** | Shadow @142,764: Shadow finger ELLIPSE

### 6.7a

- 56.667: no hands
- 56.750: no hands
- 56.833: no hands
- 56.917: no hands
- 57.000: no hands
- 57.083: no hands
- 57.167: no hands
- 57.250: no hands
- 57.333: no hands
- 57.417: no hands
- 57.500: no hands
- 57.583: no hands

### 6.7

- 57.667: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @256,600: hands_ps.draw "palm" glove | Sofia @508,702: hands_ps.draw "quiet" glove
- 57.750: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @256,600: hands_ps.draw "palm" glove | Sofia @508,702: hands_ps.draw "quiet" glove
- 57.833: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @427,635: hands_ps.draw "fist" glove
- 57.917: Client @304,492: client_ob rig hand (own) | Shadow @304,492: noir2_cast:234 ELLIPSE | Sofia @413,705: hands_ps.draw "fist" glove
- 58.000: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @361,741: hands_ps.draw "fist" glove
- 58.083: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @364,761: hands_ps.draw "fist" glove
- 58.167: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @361,761: hands_ps.draw "fist" glove
- 58.250: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @364,761: hands_ps.draw "fist" glove
- 58.333: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @361,761: hands_ps.draw "fist" glove
- 58.417: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @364,761: hands_ps.draw "fist" glove
- 58.500: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @361,761: hands_ps.draw "fist" glove
- 58.583: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @364,761: hands_ps.draw "fist" glove
- 58.667: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @361,761: hands_ps.draw "fist" glove
- 58.750: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @364,761: hands_ps.draw "fist" glove
- 58.833: Client @300,492: client_ob rig hand (own) | Shadow @300,492: noir2_cast:234 ELLIPSE | Sofia @361,761: hands_ps.draw "fist" glove

### 7.1

- 58.917: Client @292,422: client_ob rig hand (own) | Client @557,416: client_ob rig hand (own) | Sofia @132,727: hands_ps.draw "fist" glove
- 59.000: Client @292,422: client_ob rig hand (own) | Client @557,416: client_ob rig hand (own) | Sofia @135,727: hands_ps.draw "fist" glove
- 59.083: Client @292,422: client_ob rig hand (own) | Client @557,416: client_ob rig hand (own) | Sofia @132,727: hands_ps.draw "fist" glove
- 59.167: Client @292,422: client_ob rig hand (own) | Client @557,416: client_ob rig hand (own) | Sofia @135,727: hands_ps.draw "fist" glove
- 59.250: Client @292,422: client_ob rig hand (own) | Client @557,416: client_ob rig hand (own) | Sofia @132,727: hands_ps.draw "fist" glove
- 59.333: Client @292,422: client_ob rig hand (own) | Client @557,416: client_ob rig hand (own) | Sofia @135,727: hands_ps.draw "fist" glove
- 59.417: Client @292,422: client_ob rig hand (own) | Client @557,416: client_ob rig hand (own) | Sofia @132,727: hands_ps.draw "fist" glove
- 59.500: Client @292,422: client_ob rig hand (own) | Client @557,416: client_ob rig hand (own) | Sofia @135,727: hands_ps.draw "fist" glove
- 59.583: Client @292,422: client_ob rig hand (own) | Client @557,416: client_ob rig hand (own) | Sofia @132,727: hands_ps.draw "fist" glove
- 59.667: Client @292,422: client_ob rig hand (own) | Client @557,416: client_ob rig hand (own) | Sofia @135,727: hands_ps.draw "fist" glove

### 7.1r

- 59.750: Sofia @223,913: hands_ps.draw "fist" glove
- 59.833: Sofia @223,913: hands_ps.draw "fist" glove
- 59.917: Sofia @223,913: hands_ps.draw "fist" glove
- 60.000: Sofia @225,913: hands_ps.draw "fist" glove
- 60.083: Sofia @222,913: hands_ps.draw "fist" glove
- 60.167: Sofia @225,913: hands_ps.draw "fist" glove
- 60.250: Sofia @222,913: hands_ps.draw "fist" glove
- 60.333: Sofia @225,913: hands_ps.draw "fist" glove
- 60.417: Sofia @222,913: hands_ps.draw "fist" glove

### 7.1c

- 60.500: Client @306,422: client_ob rig hand (own) | Client @571,416: client_ob rig hand (own) | Sofia @132,727: hands_ps.draw "fist" glove
- 60.583: Client @306,422: client_ob rig hand (own) | Client @571,416: client_ob rig hand (own) | Sofia @135,727: hands_ps.draw "fist" glove
- 60.667: Client @306,422: client_ob rig hand (own) | Client @571,416: client_ob rig hand (own) | Sofia @132,727: hands_ps.draw "fist" glove
- 60.750: Client @306,422: client_ob rig hand (own) | Client @571,416: client_ob rig hand (own) | Sofia @135,727: hands_ps.draw "fist" glove
- 60.833: Client @306,422: client_ob rig hand (own) | Client @571,416: client_ob rig hand (own) | Sofia @132,727: hands_ps.draw "fist" glove

### 7.2a

- 60.917: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own)
- 61.000: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own)
- 61.083: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own)
- 61.167: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own)
- 61.250: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own)
- 61.333: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own)
- 61.417: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own) | Mom @564,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 61.500: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own) | Mom @525,711: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 61.583: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own) | Mom @483,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 61.667: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own) | Mom @444,711: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @570,677: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 61.750: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own) | Mom @413,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @539,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 61.833: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 61.917: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.000: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.083: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.167: Client @0,457: client_ob rig hand (own) | Client @135,585: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.250: Client @133,582: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.333: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.417: Client @133,582: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.500: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.583: Client @133,582: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.667: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.750: Client @133,582: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.833: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 62.917: Client @133,582: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.000: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.083: Client @133,582: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.167: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.250: Client @133,582: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.333: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.417: Client @133,582: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.500: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @406,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @532,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.583: Client @133,582: client_ob rig hand (own) | Mom @402,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @528,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**

### 7.2b

- 63.667: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.750: Client @133,582: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.833: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 63.917: Client @133,582: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.000: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.083: Client @133,582: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.167: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.250: Client @133,582: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.333: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.417: Client @133,582: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.500: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.583: Client @133,582: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.667: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.750: Client @133,582: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.833: Client @-30,416: client_ob rig hand (own) | Client @140,583: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 64.917: Client @133,582: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**

### 7.3

- 65.000: Client @133,582: client_ob rig hand (own) | Mom @404,718: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.083: Client @133,582: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.167: Client @127,582: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.250: Client @127,582: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.333: Client @127,582: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.417: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.500: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.583: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.667: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.750: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.833: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 65.917: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 66.000: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 66.083: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 66.167: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 66.250: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 66.333: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**
- 66.417: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]** | Mom @530,684: kit.arm BALL + mom_on._hand ELLIPSE  **[2 layers]**

### 8.1

- 66.500: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 66.583: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 66.667: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 66.750: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 66.833: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 66.917: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.000: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.083: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.167: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.250: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.333: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.417: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.500: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.583: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.667: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.750: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.833: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 67.917: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.000: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.083: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.167: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.250: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.333: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.417: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.500: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.583: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.667: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.750: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.833: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**
- 68.917: Client @-15,412: client_ob rig hand (own) | Client @150,585: client_ob rig hand (own) | Mom @267,527: kit.arm BALL + mom_bc._hand ELLIPSE + noir2_cast:380 ELLIPSE  **[3 layers]** | Mom @530,681: kit.arm BALL + mom_bc._hand ELLIPSE  **[2 layers]**

### 8.2

- 69.000: Sofia @289,762: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,759: sofia rig NAIL dot | Sofia @353,772: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,764: sofia rig NAIL dot
- 69.083: Sofia @289,760: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,757: sofia rig NAIL dot | Sofia @353,770: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,762: sofia rig NAIL dot
- 69.167: Sofia @289,758: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,756: sofia rig NAIL dot | Sofia @353,769: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,760: sofia rig NAIL dot
- 69.250: Sofia @289,758: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,755: sofia rig NAIL dot | Sofia @353,768: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,760: sofia rig NAIL dot
- 69.333: Sofia @289,758: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,756: sofia rig NAIL dot | Sofia @353,769: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,760: sofia rig NAIL dot
- 69.417: Sofia @289,760: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,757: sofia rig NAIL dot | Sofia @353,770: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,762: sofia rig NAIL dot
- 69.500: Sofia @289,762: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,759: sofia rig NAIL dot | Sofia @353,772: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,764: sofia rig NAIL dot
- 69.583: Sofia @261,638: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @279,633: sofia rig NAIL dot | Sofia @325,641: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @308,635: sofia rig NAIL dot
- 69.667: Sofia @228,579: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @246,574: sofia rig NAIL dot | Sofia @293,578: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @275,573: sofia rig NAIL dot
- 69.750: Sofia @237,597: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @255,591: sofia rig NAIL dot | Sofia @302,597: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @284,591: sofia rig NAIL dot
- 69.833: Sofia @237,590: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @255,584: sofia rig NAIL dot | Sofia @302,590: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @284,584: sofia rig NAIL dot
- 69.917: Sofia @237,594: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @255,588: sofia rig NAIL dot | Sofia @302,594: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @284,588: sofia rig NAIL dot
- 70.000: Sofia @237,597: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @255,592: sofia rig NAIL dot | Sofia @302,597: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @284,592: sofia rig NAIL dot
- 70.083: Sofia @237,597: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @255,592: sofia rig NAIL dot | Sofia @302,597: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @284,592: sofia rig NAIL dot
- 70.167: Sofia @237,594: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @255,589: sofia rig NAIL dot | Sofia @302,594: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @284,589: sofia rig NAIL dot
- 70.250: Sofia @237,590: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @255,585: sofia rig NAIL dot | Sofia @302,590: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @284,585: sofia rig NAIL dot
- 70.333: Sofia @237,588: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @255,582: sofia rig NAIL dot | Sofia @302,588: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @284,582: sofia rig NAIL dot

### 8.3

- 70.417: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 70.500: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 70.583: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 70.667: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 70.750: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 70.833: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 70.917: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.000: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.083: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.167: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.250: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.333: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.417: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.500: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.583: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.667: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.750: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.833: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot
- 71.917: Sofia @165,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @210,832: sofia rig NAIL dot | Sofia @324,845: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,832: sofia rig NAIL dot

### 8.4

- 72.000: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.083: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.167: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.250: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.333: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.417: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.500: Robot @549,718: kit.arm BALL | Robot @374,718: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.583: Robot @549,718: kit.arm BALL | Robot @374,718: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.667: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.750: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.833: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @384,547: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 72.917: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,463: acts_ob.arm BALL | Don @425,320: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @400,268: Don thumb ELLIPSE | prop(m8_4) @201,433: Don coupe-hand ELLIPSE
- 73.000: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @425,327: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @400,275: Don thumb ELLIPSE | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 73.083: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @425,327: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @400,275: Don thumb ELLIPSE | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 73.167: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @425,327: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @400,275: Don thumb ELLIPSE | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 73.250: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @425,327: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @400,275: Don thumb ELLIPSE | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 73.333: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @425,327: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @400,275: Don thumb ELLIPSE | prop(m8_4) @201,440: Don coupe-hand ELLIPSE
- 73.417: Robot @549,722: kit.arm BALL | Robot @374,722: kit.arm BALL | Client @162,394: client_ob rig hand (own) | Don @201,470: acts_ob.arm BALL | Don @425,327: acts_ob.arm BALL + Don fist ELLIPSE  **[2 layers]** | prop(m8_4) @400,275: Don thumb ELLIPSE | prop(m8_4) @201,440: Don coupe-hand ELLIPSE

### 8.5

- 73.500: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @49,680: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @283,676: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 73.583: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @49,679: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @284,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 73.667: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @51,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @286,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 73.750: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @53,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @288,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 73.833: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @55,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @290,679: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 73.917: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @56,676: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @291,680: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.000: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @55,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @290,679: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.083: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @53,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @288,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.167: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @51,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @286,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.250: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @49,679: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @284,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.333: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @49,680: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @283,676: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.417: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @49,679: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @284,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.500: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @51,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @286,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.583: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @53,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @288,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.667: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @55,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @290,679: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.750: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @56,676: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @291,680: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.833: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @55,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @290,679: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 74.917: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @53,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @288,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.000: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @51,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @286,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.083: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @49,679: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @284,677: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.167: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @52,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @287,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.250: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @52,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @287,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.333: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @52,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @287,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.417: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @52,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @287,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.500: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @52,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @287,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.583: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @52,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @287,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.667: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @52,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @287,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.750: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @52,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @287,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.833: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @52,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @287,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE
- 75.917: Sofia @399,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Sofia @440,537: sofia rig BALL + sofia rig NAIL dot + canon wrap_palm back + canon wrap_palm front  **[4 layers]** | Pam @52,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | Pam @287,678: acts_ob.arm BALL + acts_ob.arm BALL  **[2 layers]** | prop(m8_5) @293,648: Pam broom-hand ELLIPSE

### 8.6

- 76.000: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.083: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.167: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.250: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.333: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.417: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.500: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.583: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.667: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.750: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.833: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 76.917: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.000: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.083: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.167: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.250: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.333: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.417: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.500: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.583: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.667: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.750: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.833: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot
- 77.917: Sofia @197,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @229,718: sofia rig NAIL dot | Sofia @312,728: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @280,718: sofia rig NAIL dot

### 8.7

- 78.000: Sofia @289,762: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,759: sofia rig NAIL dot | Sofia @353,772: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,764: sofia rig NAIL dot
- 78.083: Sofia @289,760: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,757: sofia rig NAIL dot | Sofia @353,770: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,762: sofia rig NAIL dot
- 78.167: Sofia @289,758: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,756: sofia rig NAIL dot | Sofia @353,769: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,760: sofia rig NAIL dot
- 78.250: Sofia @289,758: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,755: sofia rig NAIL dot | Sofia @353,768: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @336,760: sofia rig NAIL dot
- 78.333: Sofia @279,791: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @298,789: sofia rig NAIL dot | Sofia @346,802: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @328,793: sofia rig NAIL dot
- 78.417: Sofia @252,885: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @274,882: sofia rig NAIL dot | Sofia @327,897: sofia rig BALL + canon wrap_palm back + canon wrap_palm front  **[3 layers]** | Sofia @307,887: sofia rig NAIL dot
- 78.500: no hands
- 78.583: no hands
- 78.667: no hands
- 78.750: no hands
- 78.833: no hands
- 78.917: no hands
- 79.000: no hands
- 79.083: no hands
- 79.167: no hands
- 79.250: no hands
- 79.333: no hands
- 79.417: no hands

## The lines of code that draw a hand as an ellipse

- `kit.py:287`: kit.arm: the ball at the wrist when no hand hook is set (Pam, detective, Mom, robot)
- `acts_ob.py:108`: acts_ob.arm: its ball (Don and Pam awake)
- `sofia_v4.py:67 / :69`: awake Sofía rig: ball + red nail dot
- `mom_on.py:357, mom_bc.py:154`: Mom _hand
- `on2_board.py:217 / :220`: the Shadow: palm + four fingers
- `noir2_cast.py:1802`: Pam (sweeper) hand over the broom
- `noir2_cast.py:1538/1559/1590/1593/1690`: the detective: hands, fingers, from behind
- `noir2_cast.py:1941/1950`: rich_hand: palm, fingers
- `noir2_cast.py:234`: 6.7 hand
- `noir2_cast.py:380`: Mom 8.1 extra hand
- `on2_motion_b68.py:550/554/560`: 8.4 Don: thumb, fist, coupe hand
- `on2_motion_b68.py:586`: 8.5 Pam broom hand
