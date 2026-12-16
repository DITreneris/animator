# Ruby: the poses she must have, and the prompt (v1, 16 Dec)

Ruby = the host of **GOOD MORNING, RUBY!** ("Your morning. Her version."), look locked on v7 (B) and
`host_s2_ruby_v2_sheet.png` (smile, six faces, three studio shots). This page lists the poses the first
episodes need, the hand job each one is (`docs/rules-hands-and-phones.md`, section Jobs), and the prompt for
painting them with her props and her ruby manicure.

**Why Gemini for the hands.** Her poses hold props close to the face (a mic, a glass, a compact) and the
manicure must read. The canon already takes Gemini's own pixels as cut-outs where coded hands failed (rows of
14–15 Dec: the Client's mug, Father's invoice, Sofía's card). Same route here: Gemini paints the pose on the
shot's work frame, the hand is cut out **with the prop it touches**, placed at the rig's hand anchor and logged
to the gate. Ruby's nails exist only in those pixels: the coded hands have no nails, and adding them is a
change in DITreneris/uptimez canon first (CLAUDE.md 4a), not here.

## The manicure

| | |
|---|---|
| Colour | ruby red, the show's colour: `RUBY["red"]` (0.68, 0.07, 0.16), one white gloss dot per nail |
| Shape | short-medium almond, all ten the same |
| Rule | the nails read at MEDIUM; at WIDE they may be one red tip; never on the coded `quiet` hand (it has no nails), so a Ruby hand that must show the manicure is always a cut-out |

## The poses

Status: **row** = an existing canon row fits; **new row** = needs a silhouette test and a row before it is drawn.
Priority by first use: E1–E3 first.

| # | Pose | Props | Faces | First use | Hand job | Status |
|---|---|---|---|---|---|---|
| P1 | Standing, the base (both hands hanging) | — | base, offair | all | `quiet` ×2 | row |
| P2 | **ON AIR, the mic at her chin**, elbow down, the other hand hanging | hand mic (ruby flag, sunrise symbol) | 01 ON AIR | E1, studio | `wrap_palm` round the mic | row; the reach to the chin to test (`arm_ik`, elbow low) |
| P3 | **The mic held out to a guest**, arm forward at chest height, her face to the camera | hand mic | 01, 03 | E1 (the Client), E2 (Don) | `wrap_palm`, arm forward | row |
| P4 | **Cue cards** in one hand at the hip, the mic in the other | cards, mic | 01, 06 | studio, E2 | `sheet_hold` + `wrap_palm` | row |
| P5 | **A finger to the earpiece** (the producer talks; the smile holds) | earpiece | 04 RAGE, 05 BREAKING | finale, LIVE gag | fingertip to her own ear | **new row** (must not read as a phone call: row 32's warning) |
| P6 | **Hand on the hip**, weight on one leg, the other arm hanging | — | base, 01 | look sheet, E2 | knuckles on the hip | **new row** + legs row (the bent knee) |
| P7 | **Palm on her own chest**, flattered ("me?"), at Father's money | — | 01, sweetheart | Father's scenes | `palm` on own chest (`arm_ik`, bt+44) | row |
| P8 | **Wine glass by the stem**, at the terrace, raised a little | wine glass (red) | 01, 03 | E3 | `grab` by the stem (as row 51, bare hand) | row |
| P9 | **After the spoon**: both hands up and out, palms open, looking down at the dress | — (the stain) | 05 BREAKING, 04 | E3 | `palm` ×2 | row; the arms' pose to test |
| P10 | **Off air: compact and lipstick**, the mirror at face height, the lipstick to the lips | compact, lipstick | 02 OFF AIR | LIVE gag, recaps | `clutch` (compact) + `pinch` (lipstick) | **new row** (two props near the face) |
| P11 | **Seated in her studio chair**, legs crossed, the cards on her knee | cards, chair | 01, 06 | E2 studio interview | `sheet_hold` on the knee | **new row** (sitting, legs crossed: legs page) |
| P12 | **A hand on the Client's forearm** (the mechanic who fixes cars) | — | 01 (for ratings) | E1 end, E3 | `palm` laid on another rig | **new row** (contact with another rig) |
| P13 | **"Good morning!"**: one hand up beside the face, a small wave to the lens | — | 01 | the show's opening | `palm`, the arm as row 32 (elbow low, wrist out from the face) | **new row** (a wave, not "excuse me") |
| P14 | **Breaking news sheet** held up, the other hand at the earpiece | printout, earpiece | 05 | finale (the Client's arrest) | `sheet_hold` + P5 | row + P5 |

**Order of work:** P1–P4 and P8–P9 (E1–E3) on rows that exist; then P5, P6, P10 (the LIVE gag); P11–P14 when
their episode is planned. Every new row: three variants at feed size, a blind 2/2, then the row, then the
paint.

## The prompt (Gemini, one work frame per pose)

Attach: the work frame of the shot (Ruby drawn by the rig in the pose's arm position, the prop placed),
`host_s2_ruby_v2_sheet.png` as the style reference. One pose per paint; a new pose is a new paint with the
same prompt, not a redraw.

```
Repaint ONLY Ruby's hands and the prop they hold in this frame. Keep everything else pixel-identical:
her face, hair, outfit, body, the background, the framing.

Style: the exact flat paper cut-out cartoon of the reference sheet. Thick dark-brown outlines
(the same width as her arms' outline), flat colours, no gradients, no texture, no shading except
one flat darker tone. Her skin colour exactly as her arms in this frame.

Hands: adult woman's hands, slim, four fingers and a thumb on each, fingers of four different
lengths, the thumb shorter and lower than the index. One outline for wrist, palm and fingers.
The wrist continues her forearm without a gap.

Manicure: every nail ruby red (#AD1229), short-medium almond shape, one small white gloss dot
on each nail. All nails the same colour and shape. Nails visible on every finger that faces us.

Pose: [POSE: e.g. "her right hand holds the hand microphone upright at her chin, fingers wrapped
round the handle, the thumb over them, the elbow down by her side; the left hand hangs relaxed"].

Prop: [PROP: e.g. "a black hand microphone with a silver grille and a small square ruby-red flag
with a gold half-sun symbol; no letters, no real brand"]. The hand and the prop touch: no gap
between the fingers and the prop.

No extra hands, no extra fingers, no jewellery other than what she already wears, no text.
```

**Pose lines ready to paste** (the `[POSE]` slot):

- P2: "her right hand holds the microphone upright at her chin, fingers wrapped round the handle, the elbow down by her side; the left hand hangs relaxed by her thigh"
- P3: "her right arm reaches forward at chest height holding the microphone out toward the guest, fingers round the handle; the left hand hangs relaxed"
- P4: "her left hand holds three white cue cards by their side edge at her hip, the four fingers over their front, the thumb behind; the right hand holds the microphone at her chest"
- P8: "her right hand holds a red-wine glass by the stem, fingertips on the stem, the glass raised a little in front of her chest; the left hand rests on the table"
- P9: "both hands raised to shoulder height, palms open toward the camera, fingers spread, as if shocked; she looks down at the red wine stain on her dress"
- P10: "her left hand holds an open round gold compact mirror at face height; her right hand holds a ruby lipstick by its case near her lips, thumb and index on the case"

**Gag pose lines** (work frames `ruby_work/ruby_work_G1…G5, P7.png`; poses from the Gemini library in
`ruby_gemini/`, on our rig):

- G1: "her left hand holds the red RUBY mug by its handle at her lips, she sips, eyes half closed; the right hand hangs relaxed"
- G2: "her right forearm across her chest, the wrist turned up, she looks at the small gold watch on it; the left hand hangs relaxed"
- G3: "her left arm out to the side at shoulder height, the index finger pointing at the teleprompter screen, the other fingers curled, the thumb on them; the right hand hangs relaxed"
- G4: "her left hand up beside her face and out from it, an OK sign: thumb and index tip touching in a ring, the other three fingers up; the right hand hangs relaxed"
- G5: "her right hand holds a gold hand mirror up by its handle at face height; her left hand holds a ruby lipstick by its gold case at her lips, thumb and index on the case"
- P7: "her left palm flat on her own chest, fingers together, flattered ('me?'); the right hand hangs relaxed"

G4's OK sign and G3's point are new hand shapes for Ruby (`point` exists; the OK ring has no row): each still
gets its row after the paint, with the 270 px check.

## The three prompts, in order (one chat per frame)

1. **Paint**: attach `ruby_work_<pose>.png` + `host_s2_ruby_v2_sheet.png`; paste prompt 1 with the pose line.
2. **Fix**: in the same chat, paste prompt 2 (only if something is off; otherwise go to 3).
3. **Cut-out**: in the same chat, paste prompt 3. Save both: the painted frame (from 1 or 2) and the green one.
   If prompt 3 moved the hand, the cut is made from the painted frame by its difference to the work frame.

**Prompt 1: paint**
```
Image 1 is a frame from my cartoon. Image 2 is the style sheet of the same character, Ruby.
Repaint ONLY Ruby's hands and the prop they hold in image 1. Keep everything else pixel-identical:
her face, hair, clothes, body, arms down to the wrist, the background, the framing, the size 1080x1920.

POSE: [paste the pose line]

Style: the exact flat cartoon of image 2. Thick dark-brown outlines as wide as her arm's outline,
flat colours, no gradients, no texture, no soft shading. Skin exactly the colour of her arms in image 1.
Hands: slim adult woman's hands, four fingers and a thumb, fingers of four different lengths,
the thumb shorter and lower than the index, one outline for wrist, palm and fingers, the wrist
continuing the forearm with no gap or step.
Nails: every nail ruby red #AD1229, short-medium almond shape, one small white gloss dot each.
The prop: keep its shape, colours and size from image 1; the fingers touch it, no gap.
No extra hands, no extra fingers, no new jewellery, no text, no logos.
```

**Prompt 2: fix** (send only the lines that apply)
```
Same image, change only the hands:
- each hand must have exactly four fingers and one thumb;
- every nail ruby red #AD1229, almond, with a white gloss dot; no nail missing on a finger facing us;
- the outline as thick as her arm's outline, flat colours, no shading or gradient on the hands or the prop;
- no gap between the fingers and the prop;
- the wrist joins the forearm with no step.
Everything else stays pixel-identical to the previous image.
```

**Prompt 3: cut-out**
```
Same image. Keep ONLY her two hands (from the wrist, where the forearm meets the hand), the prop they
hold, and the sleeve cuff above each wrist, exactly as they are now, same pixels, same position, same size.
Replace everything else with flat pure green #00FF00: face, hair, body, clothes, background.
No outline glow, no shadow on the green, the image stays 1080x1920.
```

## Open

- New rows P5, P6, P10–P13: each needs its test before it is painted.
- D5 (her studio: DOWNTIME redressed or her own): decided at E04/E08, does not change any pose.
