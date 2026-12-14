# The Onboarding v23: the outside audit (14 Dec 2026)

An outside OK/FAIL audit scored v22 8.0/10 ("PASS – polish required"). It watched a 720×1280 copy with no sound
and no canon. Tomas kept Pam's line and the hands as they are, and picked five points ("darom visus 5"), then A for
the hook ("A tinka").

## Triage

| Audit point | v22 measured | Verdict |
|---|---|---|
| 01 Hook 0–3 s | the catch lands at 0.92 s in the wide | OK already; a push-in was tried twice and cut Sofía or the sign at the edge; **A: the wide stays** |
| 02 Sofía 17–19.5 s | 3.4 an extreme eyes close-up, 12 drawings | **done:** 22 % wider (`EYES23`), 8 drawings; the silence before "Oh..." (3.7) kept |
| 03 Shred 28–30.5 s | 4.5 1.5 s, the full bin seen ~0.4 s | **done:** +0.25 s still before the roll goes in, +0.25 s on the full bin |
| 04 Fingers 38–39 s | 6.3/6.4 are the canon's tap v10 (8 Dec) | not changed (canon) |
| 05 Robot 45–50 s | 7.3 CONTACT APPROVED is grill 2's payoff of 2.2 | **done:** 7.3 kept; 7.2 −2, 7.4 frozen tail out, 8.2 −3 drawings |
| 06 Pam's line | | kept (Tomas) |
| 07 The strip 55–60 s | 10.1 insert 0.5 s; the red ring of bay 7 is on it | **done:** held 1.0 s (with its boil). He does *not* recognise it (the joke, the loop); 10.4 is the loop's camera and stays |
| Robot hands, Don's and the Client's faces, terminal hand | canon | not changed |
| Confetti over faces | every drawing after the cannon: 0 faces > 2 % covered | OK |
| Bubble text | smallest 27.7 px at 540 (2.2, 3.1, 3.2, 4.3, 8.1, 9.1) | a floor of 30 px compared at 270 px: hardly different, 9.1 nearer Pam's hand; `BUBMIN23` left off |
| 1080 | the 1080 master exists (8 Dec) | the audit was given another file |

## Build

v23 is an edit of v22's EDL (`ob_anim.py`, end of file); every drawing is still v21's or 1.1's. Pin: `ob_anim_v22.py`.
60.75 → 60.83 s, 40 shots. Mix: `sound_ob_mix_v23.py` runs v22's mix on the v23 cut (no cue dropped), −14.1 LUFS.

Gates: hands 730 drawings 0, picture 0, frame 0, hand size 0 (each plant fails as it must). `qa_ob`: 27 badge
warnings (DON/SOFÍA 77–89 % visible in 2.3–6.7), the same 27 as v22, none in a changed shot. Not run here:
`qa_ob_speech.py` (no speech models in the session); run `./build.sh ob` for it and the 1080 master.
