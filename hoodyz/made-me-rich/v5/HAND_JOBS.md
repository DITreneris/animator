# My AI Made Me Rich v5: hand jobs (step 0 of the hands canon)

13 Dec 2026, before any hand is drawn. Canon read first: DITreneris/uptimez `docs/rules-hands-and-phones.md` on main (`0ff0e5f`, 12 Dec).

**Rules and lessons that apply:**
- the rules page's section 0, steps 0–7: list the jobs, name the row, a new job gets a silhouette test, measure the gaps, a still before a render, a check that reads the picture (`canon_picture.check`), a 10 fps strip, three misreads change the gesture;
- "Anatomy first": with the elbow below a raised hand, the thumb is up;
- "The arm": the elbow stays low, and the bend stays inside the 74–145° corridor;
- lessons 249, 250, 253 and 254 (hand gates that counted names and missed what they should catch) and 289 (holds and throws).

**Which hands draw what.** People's hands are the canon `hands_ps` rows through `comfort-zone/cast_cz2` (it loads `/home/claude/uptimez/src/hands_ps.py`), with `canon_hands.setup()` at the current edition, since this is a new film. MY AI's hands are its own rig's (`myai.hand`, two-segment arm, `hand_at`). For pinch jobs it gets the series claw Tomas asked for in Photo Booth: `props.claw`, four states (open, contact, grip, release) on the prop sheet.

| Shot | Who | Hand | Job | Row |
|---|---|---|---|---|
| 0 / 1 | Hoody | both | hugs the piggy bank | **Film row (silhouette tests 13 Dec, round 2: colour 2/2):** the pig hugged sideways on his hip, the snout clear of his body; one `palm` over its back, one `under` beneath it; drawn in two passes (rig, pig, the rig's own arms again over it). Not in front of his chest: there it vanished 0/2 |
| 0 / 1 | MY AI | right | pulls the $100 out of the slot | claw `pinch` (prop sheet). This is also the seam's measured hand: same pose as shot 14 |
| 1 | MY AI | right | holds the bill up, "Trust me." | claw `pinch` |
| 2 | MY AI | right | feeds the bill into the laptop (insert) | claw `pinch`, the forearm from the frame edge |
| 3 | Hoody | right | leaps for a high five | `palm`, elbow low, the thumb toward the head |
| 3 | MY AI | both | passes his palm, shuts the laptop, tucks it under its arm | rig `palm` on the lid; the carry under the arm is the rig's own (check the reach at 0.6) |
| 4 | Hoody | right | his palm still up, in the empty room | `palm` (hold) |
| 5, 13 | Hoody | left | holds the cup on the steps | `wrap_palm` (a hold that must read) |
| 5, 13 | Hoody | right | rests on his knee | `quiet` |
| 5 | passer-by | one | drops the coin | `pinch` then `palm` (let go): forearm and sleeve from the top frame edge, never a floating hand |
| 6–8 | MY AI | both | on the wheel | rig's own grip on the wheel (measured to the rim) |
| 6–8 | Eva | screen-left | films from the passenger seat | the rig's phone grip (`eva2` 'film', unchanged) |
| 6–8 | Eva | screen-right | on the door or her lap | `quiet` |
| 8 | MY AI | right | picks the coin out of his cup | claw `pinch` |
| 8 | MY AI | left | thumbs-up | rig's thumb (Photo Booth's thumb v5b as the reference, its "middle finger" fault in mind) |
| 8 | Hoody | left | holds the cup up to it | `wrap_palm`, the elbow low |
| 9, 10 | MY AI | right | holds the coin up; drops it into the slot (insert) | claw `pinch` |
| 10 | MY AI | left | pulls the lever | rig's grip round the ball (`wrap_palm` logic) |
| 11 | women | one each | sweep MY AI off | **Film row (round 2: 2/2):** each holds one of its hands in a `fist` and they swing it up between them, its arms out and its feet off the ground. **R3-A:** apart, the robot level, three phases by bending their elbows (155/142/133), the fist drawn again over its hand |
| 5, 11 | women | one each | A: a cocktail glass at chest height; B: a small handbag hanging from her hand | the glass: `fist`, the stem along the raised forearm (Office Noir 2 row); the bag: `fist` with the strap in it (the hanging-soft-thing row); drawn by `women.py` with the series mitt shapes |
| 11–13 | Eva | one | holds the robot's gold shades | `pinch` (the glasses-frame row) |
| 13 | Eva | screen-left / right | sits down beside him, still filming; the shades in the other hand | phone grip / `pinch` |
| 14 | MY AI | right | pinches the $100 out of his cup | claw `pinch`, the measured seam hand |

**The two new jobs were tested on 13 Dec (`silh/RESULTS.md`):** the hug and the swing passed in round 2. Both are rows for this film; adding them to the uptimez canon is Tomas's call.

**Eva's phone (Tomas 13 Dec):** it stays. `eva2` is not changed; Eva films in every shot she is in.

---

# v2: the hands round (H1, 13 Dec, after G4.1)

**Why v2.** The G4 stills failed hands in 11 of 15 shots (Tomas, 13 Dec: "kodėl taip blogai?"). The table above named the canon rows, but the code drew every human hand with `cast_cz2.mitt` (a second hand system), the cup sat on an open palm, the shades on a fist, and nothing bounded the elbows. **H0 retracted (13 Dec, Tomas: "nematau jokio pagerėjimo").** Routing the rig's hands to `canon_hands` was a wrong diagnosis and a regression: `cast_cz2.mitt` already draws the canon's shapes in the series' line weight; the UptimeZ canon hands came out thin-lined and pale beside 6 px sleeves (`hands_round/audit_hands_1to1.png`). Retired to `hands_round/retired/`. The cause is arm geometry and prop parenting, measured by `arm_gate.py` (13 of 15 shots fail): targets beyond reach (ratio 1.06–1.30: the arm goes straight and the prop is left behind), targets too close (0.36–0.57: folded arms), the raised arm at the limit (0.98–1.0), robot arms 150–180°, props drawn over the hand instead of under the fingers.

**Picks (13 Dec):** 1A canon wired per film; 2A the claw only takes things (bill, coin), every other robot gesture is its own rig hand (`myai`); 3B the high five is left hanging (the robot walks past with the laptop); 4 G4 stays uncommitted until H6.

**Rules for every row below:**
- **the elbow always away from the body** (Tomas 13 Dec: "kaip gali žmogus būti su alkūnėmis, kurios išlenktos į vidų"): of the two IK solutions, the elbow on the outer side of the shoulder->wrist line; `silh_test._lowbend` picked the LOWER elbow and bent the hanging arms of shot 8 into his belly. The film's `g2._lowbend(..., q)` and the kit flag `cast_cz2.ELBOW_OUT` (Eva's two arms; off by default, Comfort Zone byte-identical) do it; `arm_gate.py` fails `ELBOW IN` (planted: the old rule fails shots 8 and 12);
- elbow inner angle 74–145° (people), ≥ 30° off straight (robot): move the body, the seat or the prop, never the arm;
- a held thing is drawn first, the fingers over its front (cup: `wrap_palm` back, cup, front; shades: `pinch` grip, the frame starts at the pads and runs away from the hand);
- no hand at an ear or cheek (reads as a phone call), no hand or claw over an eye;
- a close-up keeps both elbows in frame or cuts at the frame edge with a stub; a CU is staged for its camera, not zoomed from the medium;
- Hoody's navy sleeve on his navy hoodie: the arm crosses skin, a prop or the background, or gets the rig's edge light.

| Shot | Who | Hand | Job | Row (function) | Elbow / owner | Status |
|---|---|---|---|---|---|---|
| 1 | Hoody | both | hugs the pig on his hip | film row (silh 2/2): `palm` over its back, `under` beneath; two passes | low, by his side; the arms must cross pink, not navy | fix: contrast |
| 1, 14 | MY AI | R | pinches the $100 | claw `pinch` (props.claw grip) | ≥ 30°; claw below its face screen | ok in 14, 1 seam |
| 1b | MY AI | R | holds the bill up, "Trust me." | claw `pinch` hold | the claw beside the face, never over it | fix |
| 2 | MY AI | R | feeds the bill (insert) | claw `pinch`, forearm + wrist stub from the edge | forearm short, bent wrist | fix: pole |
| 3 | Hoody | R | high five, left hanging | `palm`, elbow low, thumb toward the head | 100–130° | **new gesture: silh test (3B)** |
| 3 | MY AI | L | laptop under the arm, walks past | rig arm, `myai` hand round the laptop's edge | ≥ 30° | fix |
| 4 | Hoody | R | the palm still up | `palm` hold | from the shoulder, not the chest | fix |
| 5, 13 | Hoody | L | the cup on the steps | `wrap_palm` round the cup | low, the forearm on his knee | fix |
| 5, 13 | Hoody | R | on his knee | `quiet` | low | ok |
| 5 | passer-by | 1 | flicks the coin | `pinch` → `palm`, sleeve from the edge | in frame to the elbow | ok |
| 6, 7 | MY AI | both | on the wheel | `myai` hand on the rim, measured | ≥ 30°, seat moved to reach | fix: straight |
| 6, 7 | Eva | phone | films Hoody | `phone_grip` (eva2) | both elbows in 7's frame | fix: 7 framing |
| 6, 7 | Eva | free | in her lap | `quiet` | low; never across her chest | fix |
| 8, 9 | Hoody | L | holds the cup up, then lowers it empty | `wrap_palm` | 90–130° up, low after | fix: on palm |
| 8 | MY AI | L | approves ("Reinvesting.") | `myai` hand, thumbs-up | ≥ 30°, beside the body | **new gesture: silh test** |
| 8, 9 | MY AI | R | holds the coin | claw `pinch` hold, below its face | | fix: 9 over the eye |
| 10 | MY AI | L | pulls the lever | `myai` hand round the ball | | ok (not in frame) |
| 11 | women | 1 each | swing the robot | film row (silh 2/2) | 155/142/133 | ok |
| 12 | Eva | free | holds the robot's shades | `pinch` hold at chest/waist height, the frame away from the hand | low, below the shoulder | **new staging: silh test** |
| 12 | Eva | phone | still filming | `phone_grip` | low | ok |
| 13, 14 | Eva | near | her arm on Hoody's shoulder | `quiet` on the shoulder | 100–140°; not a pole | fix |
| 13, 14 | Eva | far | the shades | `pinch` hold, in her lap | low | fix |
| 14 | MY AI | L | free | `myai` rest | | ok |

**Three silhouette tests (H2), 3 variants each, 270 px, two cold viewers:** the high five left hanging (3), the robot's approval with the coin (8), Eva holding the shades (12). The rest are canon rows: staged by measurement (H3), CUs re-staged (H4), fixed in the order cup → Eva's free arm → robot arms → Hoody (H5), then checked at full size and at 270 px with cold viewers (H6).

**Shots 3-4, decided 13 Dec (Tomas):** the high five is option B (the palm out toward MY AI, left hanging); MY AI walks off onto the sofa's seat with the laptop (on the desk it stood past the desk's edge, in the air); the pig sits on the windowsill, left end, 0.75 of its desk size (on the desk his raised arm crossed its back: "kodėl Hoody užlipęs ant paršiuko?"); the UNPAID stamp is whole. The audit's IT'S MONEY was rejected: ITS is the series label.
**Shot 11, 13 Dec (Tomas: "taisom"):** the swing row kept; women.py `_ik` takes the elbow away from the body; woman A's glass hand at 0.62 of her reach (was 0.36, folded); MY AI's raised arms bent 36 deg, elbows out and down (`POSE4[3] = (132, 36)`); Eva's free arm down at her side (out to the side it hit woman A's face). `arm_gate.py`: 0 of 15 shots fail.
**Shot 11 layout, 13 Dec (Tomas: "netelpa" → B, "good"):** the lifted swing alone at the casino door (women 390/360 from MY AI, its feet off the ground); Eva is not in shot 11, she comes in shot 12 at the door alone. Packing all four in (C) put MY AI on the ground in front of them and lost the swing.
**Eva's hands in 13, 14, 14e (13 Dec, Tomas: "kas ten per kringeliai?" → "tvarkom klaidas"):** three faults, all from this round: (1) with the phone hidden (2B) the rig still drew the phone grip — a palm, three fingers and a thumb round nothing; fixed by the kit's opt-in `cast_cz2.PHONE_REST` (that hand rests, `mitt`), off by default (Comfort Zone byte-identical); (2) a ring on the wrist: Eva has no cuff and the rig draws the forearm's round end over the fist; the shades pass and the rest hand now draw the forearm tube ending inside the hand, then the hand over it; (3) both hands met in her lap as one knot: the rest hand on her lap (0.70), the shades hand down at her side (0.90), clear of Hoody's sleeve. `arm_gate.py` now sees forearm tubes and a hand's width (planted stray fist in 13: FAIL).

## Thumbs (13 Dec, Tomas: "negali būti žemyn nykštys")

- `CV.mitt` puts the thumb on side `ts` across the hand's direction `d`. A palm laid on along the forearm took the forearm's direction, and `-q` then put the thumb **under** the hand (frame 0's hug palm, and the passer-by's palm in shot 5).
- Rule: an open hand (palm, fan) has its thumb on its upper side, `ts = -1 if d[0] >= 0 else 1`; a hand laid on a round thing lies along its surface (fingers down its curve), so the thumb lies forward and does not stand up as a 👍.
- `arm_gate.py` THUMB: fails any open hand whose thumb side points more than 30° below level. Planted: the old hug palm failed shots 1 and 1b. Closed hands (mitt, fist) are not checked: their thumb hardly shows, and checking them flagged the knee hands in shots 5, 11, 13, 14 with no visible fault.

## MY AI's holding hand (13 Dec): the short pincer

- A robot hand reads as a hand when the arm shows shoulder -> elbow -> forearm -> hand with the shoulder at the body below the head, a visible gap between hand and face screen, and a short grip touching the thing at one point. Test: cover the held thing; the arm must still read.
- `props.pincer(c, x, y, s, ang, layer)`: 'back' before the thing, 'front' after it. The long `props.claw` stays for the other shots until Tomas says otherwise.
- `arm_gate.py` logs the pincer as a claw (FACE, HOLD) and the separately drawn arm (`g2.robot_arm_v2`) under ROBOT.
