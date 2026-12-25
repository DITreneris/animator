# E10 *Pity* cold open v1: On the House (22 Dec)

Picked in the 22 Dec grill (gags/kiosk-gags-v1.md, K5): the Client takes the premium bagel himself and eats it.
Stills only; `client_chew_v1.py` makes the chew.

| # | Time (12 fps) | Shot | Source | Job |
|---|---|---|---|---|
| 1 | 0.00–1.25 s | back, high, the queue (the Client, Pam, Sofía); nobody behind the counter | `kiosk-pay-library/client_grab` 01–08, 10–16 (09 = 08, dropped) | he lifts the dome himself (0.33 s: the first physical joke), takes the bagel, puts the dome back empty |
| 2 | 1.25 s → | close, front three-quarter, he chews, eyes shut | `kiosk-pay-library/client_chew` 01–16 (code chew on Gemini 20b/01), loops | the pay-off: he enjoys what he did not pay for |

Checked on the phone mock (540 and 270 px): the dome, the bagel and his face stay clear of the top bar, the
button rail and the caption zone in every shot. Pam's face touches the button rail in shot 1 and Sofía stands in the
caption zone: both are background, not the joke. The bagel stays in his right hand (screen left) across the cut.
The cut is a reverse (back → front), so it crosses no line of action of a moving thing.
Open: the coat boil in grab 05–12 (kept by pick; watch in the cold test); how the cold open hands over to Father's
LIVE CALL.

## v1 closed (22 Dec): the push-in to an extreme close-up
`e10_cold_open_v1.py` (frames + strip, no video). 45 frames = 3.75 s at 12 fps:
grab 15 frames (1.25 s) → medium chew 8 (0.67 s) → push-in 6 (0.5 s, eased, 1x → 2.57x, ends on the ECU framing)
→ ECU chew 16 (1.33 s, one full chew cycle; brows to chin, crop 310,287 420x747 of the chew plate).
All from our own frames; the Gemini video (1280x720, 10 s) was not used: a second bagel appears at 2.8 s, a name
badge (D81), another kiosk behind him, the watch on the wrong wrist, and a painted style that reads as another man.
Steps: the push is a snap (38–56 per frame at 270): a declared camera move, not a fault. The cut grab → medium is
a declared cut (54.6). ECU chew steps 3–7. Mouth and chin stay above the caption zone in the ECU.

## v2 (22 Dec, after the mute test; Tomas "bc"): `e10_cold_open_v2.py`, 46 frames = 3.83 s
- **B done:** after grab 16, a 0.42 s push on the same frame to the dome + 0.25 s hold: the dome reads empty
  (brown stand, clear glass). Then the cut to the medium chew.
- **C partly:** the close-up is 0.75 s (was 1.33 s) with bigger chews (cheek 0.32, jaw 28, nod 8). The swallow
  does NOT read: the plate's cheek bulge is drawn (its crease line), a warp can only shrink it, not flatten it.
  Fix if wanted: one Gemini edit of client_eat/01 with the cheek flat and a smug closed-mouth smile, as the last key.
- **C done (Gemini 21, `kiosk-pay-library/client_eat/swallowed.png`):** only the cheeks and mouth changed (0.48 % of
  pixels; background 0 %). The close-up now ends: chew ×4 → the cheek goes in (warp, 2) → the swallowed key with a
  0.25 s gulp (chin dips 10 px and back) → 0.33 s smug hold. The step into the key (18 at 270) is the swallow beat.
  Cold open v2: 53 frames = 4.42 s.

## Continuity (22 Dec, Tomas)
- **D94:** the dome this scene empties is the one Benny sells as the AI bagel afterwards (AI-2, after E10). Until this scene it holds the Premium bagel.
- **D95:** at the club, the rope shuts on Don because of *Word of Mouth* #4's unpaid bill: its end is in the guard's hand.
