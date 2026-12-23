# E06 *Same Again*: lessons that apply before any scene is drawn (CLAUDE.md rule 1), 22 Dec 2026

Sources:

- `docs/lessons.md` (line numbers as of `5831e0e8`, its last change; repo HEAD `41d80192`);
- concept v4: D24, D63, D68, D71, D84, D85, D86, D88 (D88 amends D84–D87 and wins), N10, §5 (the sale template: one
  contact frame, the plate behind changes);
- `split/eyes-plan-v1.md` §9–10 (the twist is a cut: ACTION → NOTICE → EVIDENCE → JUDGMENT, PASS 3/3 on 21 Dec);
- `secrets-ledger-v1.md` S1, S3;
- `split/reaction_glass_v2.py` (camera A), `split/split-hall-set-v1.md` (D, LOCKED), `location-code` (`*_sale`: the
  registered contacts, the `blind` control), `runway/reusable/throne-ride/README.md`.

Hands, bubbles and legs have their own rules pages and are not repeated here. The hand jobs E06 needs are named
against that page's rows at the end.

## Lessons

| Line | Lesson | What it means for E06 |
|---|---|---|
| 760 (141) | The 0:01 joke is a gate, not a hope | The 0:01 is the first plate cut with the handshake unmoved. It must land by frame 30, so the first cut comes at about frame 15. Name the frame in the board. |
| 1252 (271) | A cold open is read only when its object never leaves the hand | The handshake *is* the object. Don's grip doesn't move, change size or regrip across any cut until the slip. |
| 526 (22) | One thing moves in each shot, and everything else waits | In the plate cuts only the plate (and, on option E6-1 a, the buyer) changes. In the hall shot only the throne ride moves, and the TV picture is a still. In the ACTION wide nothing moves until the ride has left. |
| 1187 | Optical-flow morphs work for the same pose, not for a move | If a plate change is ever a morph or a Runway shot, it is only between two plates with the identical held pose. Hard cuts are the default (E6-3). |
| 1237 (267) | A cold-test sheet at 3 fps loses sub-second gags | Plates held 0.5–0.7 s vanish on a 3 fps sheet. The cold test of beat 1 needs a 7.5 fps detail sheet, or it will report a fail that isn't one. |
| 305 | Small plants: 2–3× bigger, with a beat of their own | N10 is planted here for E12 and E17. Pam stepping away gets its own beat, with the plate held. The blank page in the EVIDENCE shot is shown at full size. |
| 216 | Plants must be readable the first time | Pam beside Don must be obvious from frame 0 (in the frame, at character scale, not cut by the edge). Otherwise the slip has no cause. |
| 1652 | A cause nobody reads on mute needs a shape, a duration and a trace | The cause of the slip is Pam's absence. Shape: her empty place beside Don. Duration: the whole slip shot. Trace: the crooked sign she went to fix. |
| 1231 (261 d) | Anything near a falling man is read as his pusher | When the handshake slips, nothing else may stand near Don (no prop, no extra), or the viewer blames it instead of Pam's absence. |
| 1231 (261 a, b) | A prop beats a gesture; a body pitched hard reads as a shove | Sofía's refusal is a prop (the blank page), not a head shake. Don "presses" her by stepping closer and holding out the pen, with no lean and no contact. |
| 527 (23) | The reaction comes after the gag, with a hold | Don looks at his empty hand and holds. The Client's JUDGMENT holds. Never cut on the slip's own frame. |
| 1001 | A gag needs a different last picture than its first | First picture: Don's hand gripped, Pam at his side. Last: Don's hand held out, empty, in the hall. |
| 1090 | The loop is a match cut on an action | Don's empty hand held out to Sofía cuts to frame 0's grip at the same screen place. |
| 257 | A matched loop rewinds state, not just the picture | Frame 0 must not show what the film changes: no FIND sticker on plate 1's sign, no counter in frame. The sticker goes on the last plate's sign only. |
| 1227 (257) | Two spaces at every place change | Sale → hall: the hall shot shows the sale as a still state on the hall TV (Ruby's segment). Hall → office: the ACTION wide shows the Client small behind the glass. |
| 1225 (255) | A move through a glass is one world: put the destination itself behind it | The picture on the hall TV is the sale's own frame (the held handshake), not a redraw. |
| 1228 (258) | A line spoken inside is never heard over the outside picture | Don's hall line sits in the ACTION wide. It never runs under the Client's close-ups: the reaction is silent (eyes plan §10). |
| 1236 (266) | A line goes where both speakers are in the frame | L10 (if picked) goes in the counter two-shot. Don's line to Sofía goes in the wide where both stand. |
| 1834 (303) | LIVE gets captions, VIDEO gets bubbles | Ruby's segment on the hall TV: her show's caption, inside the TV picture only. The sale and the hall are VIDEO: bubbles. |
| 1240 (270) | A hand-off reads both ways unless the object ends with its new owner | The blank page ends in Don's hand, and Sofía's hand leaves it (that is also the EVIDENCE picture). |
| 280 | Draw a handed-over object in front of the receiver | The page passes in front of Don's body, never behind it. |
| 1725 | A hand-over was the cut, not the drawing | If the page passing between two small hands won't draw, the hand-over happens in the cut: ACTION ends on her hand giving, EVIDENCE opens on it in his. |
| 1162 | A sheet hanging below a top-edge clutch reads as glued | Don holds his sales sheet with `sheet_hold` (the forearm going into the hand), never with a top-edge clutch. |
| 625 (58) | Whose thumb is it | In the EVIDENCE shot, Don's hand shows his vest cuff and Sofía's shows her charcoal sleeve and red manicure (D82). That is the "piece of the person" the eyes plan asks for. |
| 626 (59) | Props carry one job | The sales sheet carries one thing: what makes it inflated (E6-9). No logo, no table, no small text. |
| 717 (104) | One prop, one drawing, across the series | The FIND sticker, the counter and the pen are E04's drawings. The sheet is `kit.file_sheet`. The S-SALE dressings are `location-code`'s. |
| 450 | A background gag that cannot be read is a distraction | The throne ride must be read at 270 px: the gold throne and both riders at character scale in the hall shot, not a speck behind the glass. If it can't be read, cut it (load check). |
| 1805 (300) | The first frame is ours, drawn through the canon | The throne-ride takes are the bloopers', with Pam's lanyard card. A season 2 take starts from our work frame (D81: the card repainted out). |
| 1144 | Eyes shut read as asleep | The Client's JUDGMENT: lids may drop (E04's cut), but never to shut. |
| 1625, 1005 | Faults come from camera pushes; a move can cut a sign | There are no pushes in E06 (hard cuts only). Still, run `box_state` on every plate: each shop's sign must be whole or out of frame, legible at 270 px. |
| 518 (17) | Reactions cost time; don't pay for them with the setup | The twist's four shots (≈ 7 s) are not shortened to fit the ride. The ride goes first (load check, concept). |
| 1235 (265) | Don't build a choice the person hasn't made | Every line below is an option. No wording is voiced, recorded or cut until Tomas picks. |

## Not from `lessons.md` but binding (season pages)

| Source | Rule | For E06 |
|---|---|---|
| eyes plan §9–10 | The twist is four hard-cut shots: ACTION (wide) → NOTICE (watcher close-up, pupils drop in 4 frames) → EVIDENCE (his eyeline through the window, 0.8 s, the consequence centred and a piece of the person) → JUDGMENT (close-up, pupils back to her in 4 frames, then held). The second close-up is never a copy of the first | Copy E04 v5's timing. The Client is the watcher, and the consequence is the blank page in Don's hand. |
| eyes plan §2 | One screen direction for the season: the action is screen left of the office glass, ON looks left and a little down, TO looks down left | Don and Sofía stand screen left of the glass in the ACTION wide. |
| eyes plan §8 | The Client is not nervous: his reaction is "he got it" | His JUDGMENT must not copy Father's writing-off (E6-12). |
| eyes plan §3, plan v4 §4 | The pupil stays inside the white; a reaction is read in a close-up, never in a two-shot | The Client's iris darker and the blinds lighter, opt-in, camera A only (§8). |
| `location-code` `*_sale` | The contacts are fixed: handshake (264, 475), signing (280, 530); Don (140, 337), buyer (385, 337) | The plates register on these contacts. A new dressing is a new `kind` in `sale.wall`, not a new camera. |
| sheet v2, load rule | One A and at most one B | See the concept's load check. |

## Hand jobs, named against `docs/rules-hands-and-phones.md`

| Who | Job | Row on the hands page |
|---|---|---|
| Don + the buyer | **the handshake, held across every plate** | **no row.** The page only warns that two hands near each other read as a handshake (line 114). Precedent: *The Onboarding* hand jobs v2, 2.1 (the two palms meeting). New row: three silhouettes, two cold viewers, then Tomas's pick (lesson 1585), then **one Gemini paint per pose** (the row "a rig pose's hands … one Gemini paint per POSE") reused on every plate |
| Don | the slip: his hand left gripping air | new state of the handshake row (the same paint with the buyer's hand removed); or `handle_grip` v5b if E6-5 (b) is picked |
| Pam | at Don's side | `quiet` v8 |
| Pam | straightening a crooked shop sign (E6-4 a) | close to "a frame onto a nail above the head" (`palm` ×2 under its bottom edge), but at head height: to be checked, or a new row |
| Don | the FIND sticker | E04's row (its close shot reused, no new drawing) |
| Don | holding out his sales sheet, and the pen | `sheet_hold` (sheet seen from the front) + `pinch` v9.1 (pen) |
| Sofía | taking the sheet, turning it, handing it back | her Gemini hands on her S2 work frames (D82): cells 209 (D9, pressed) and 222 (A9, the refusal), from `sofia_season_v2.py` |
| Don | the blank page in his hand (EVIDENCE) | `sheet_hold`, his vest cuff in frame |
| Don | his empty hand held out to Sofía (the loop) | `palm` (the open hand that reaches) |
| the Client | at the glass | `client_hands` (Gemini) at rest; his close-ups keep the hands out of frame (motion test v2) |
| Pam, the robot | the throne ride | inside the Runway take (no code hands); the take is redone without the lanyard (D81) |
| neighbour #3 | his hand in the handshake | Gemini, with his look sheet |

Legs: Pam's step away and back (`onto a mark`), Don's entrance and Sofía's exit in the hall wide (`side` or
`onto a mark`). Bubbles: L10 at the counter and Don's hall line take place rows from `docs/rules-bubbles.md`
(`side`, or `below` if no wall). Ruby's caption is `strap`, LIVE only, inside the TV.
