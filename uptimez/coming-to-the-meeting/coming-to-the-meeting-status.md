# Coming to the Meeting: where we are (temporary status, 15 Dec, evening)

A working page, replaced at each stop. The record of every step is the ledger
(`coming-to-the-meeting-ledger.md`, rows 1–33); the decisions are Tomas's picks recorded there. This page says what
exists, what is open and what comes next.

**Stage:** board v6.1 is done and checked: 29 shots, 44.0 s, all clear (`series/ctm_board_v6.png`, from
`src/ctm_scenes.py`). The silent-motion **animatic v2** of the whole film is made (`animatic/ctm_animatic_v2.mp4`:
the stills cut at the timing, the bubbles on at their lines, the picked takes dry; no motion, no sound effects).
Two outside audits are triaged (below). **Not committed yet.**

## The film, in order (44.0 s, board v6.1)

| # | Where | Shots | Time |
|---|---|---|---|
| 0 | office | 0.1 Don asleep on the throne, "Mm… approved."; Pam polishes his dome (the 0:01 joke) | 0.0–2.0 |
| 1 | building | 1.1pre "Hi, I'm on the li—" · 1.1 the door pins her · 1.2–1.4b the guards, Father, "My men go in first.", "See you soon." · 1.5 she presses (stalls on 5) · 1.6–1.7 Father arrives on 6 under Don's portrait | 2.0–18.2 |
| 3 | office | 3.1a forehead opens the door · 3.1b the duck · 3.2 the sweep over Don · 3.3–3.4b the machine check, the block, the double nod · 3.5 Pam wipes the machine · 3.6–3.6b the print, Pam on the stool wipes it | 18.2–28.3 |
| 2 | building | 2.1a Sofía powders, the Client in the door · 2.1–2.3a the lobby, the lift · 2.3b–2.3c the fingers meet on 6, "After you." / "I know." · 2.4–2.4b the doorway jam, the same two lines · 2.5 the Client's head on Don's portrait (J5) | 28.3–42.0 |
| K1 | office | E16's frame 0, held 2.0 s | 42.0–44.0 |

## Done today (15 Dec)

- **Board v6 → v6.1**, built scene by scene with every check (hands, faces, cast and props, lines, bubbles).
- **Big hands** for the guards and the Client, and **Sofía's hands** with the red manicure, all Gemini cut-outs on the
  rig's coordinates (`src/ctm_big_hands.py`); canon rows in DITreneris/uptimez **PR #55 (open)**. Sofía's pose
  library (48) recorded there.
- **The handbag** replaces the invitation in every shot (cut-out on the coded shots; Gemini re-paints of 1.1pre, 1.1,
  1.5; only the hand-and-bag box laid on the approved frames).
- **2.1a** (Tomas "A", the front): Sofía powders while the Client waits in the door.
- **The animatic v2** of the whole film (`src/ctm_animatic.py`).
- **Audit fixes:** Sofía wears one jewelry set everywhere (1.5 and 2.3b were pearls); 3.4a's back guard has the big
  hand; 2.3b's pearl halo cleaned.

## The two audits (triaged; tables in the ledger, rows 28 and 31)

| | Board v6 audit (8.2) | Animatic v2 audit (7.4) | Taken |
|---|---|---|---|
| Sound | snore, radio, silence at K1 | FAIL: 23 s with no sound (12.2–35.3 s, measured) | the sound pass (below) |
| Motion | micro-reactions | 97 % of frames still, hook 5.8 | the motion pass: the 0:01 wipe, the jam and the nods only read moving |
| Finale | K1 longer (done: 2.0 s) | K1 shorter, "Next." after a knock | not taken: a gag on sound, a new line on E16's frame 0 |
| Second "I know" | play it colder | cut it | not taken (lines v3, the jam); judged again in motion |
| Length | 40–42 s | 34–37 s | not trimmed yet (Tomas): decided after motion and sound |
| Real faults | — | jewelry, 3.4a hand | fixed; 2.5's portrait is J5, not a fault |

What correlates: most points come from three causes: no motion, no sound effects, and paints and rig drawings that
did not match (the jewelry, the guard's hand). The first two are the next two passes, not redraws.

## Open (for Tomas)

| | |
|---|---|
| Commit | everything since board v5 is uncommitted (scene file, big hands, bag, bubbles, office v6, animatic, Gemini kits, ledger rows 13–33); mp4 and board PNGs stay ignored |
| Canon PR #55 | the big men's and Sofía's hands; after the merge: `python3 tools/canon_sync.py --pull` |
| `rig_nod`, the wipe | live in animator only; canon rows in uptimez are his call |
| Length | 44.0 s; trim only after the motion and sound passes |
| Sharper sources | some Gemini sources came shrunk (941 px): the originals would sharpen the hands at 1080 |

## Next, in order (each on his word)

1. **Commit and push** on `uptimez-coming-to-the-meeting` (never main).
2. **Motion pass, 30 fps, 540**, the beats that only read moving: 0.1 the wipe (the 0:01 joke), 1.1 the door leaf,
   the lift doors and the display (1.3–1.6, 2.2, 2.4), 3.1a/3.1b the forehead and the duck, 3.4b the double nod
   (`rig_nod`), 2.1a the compact snaps shut into the bag, 2.4 the jam, 2.5 the Client's head tilt. Gemini paints move
   as cut-outs on their wrists; no walk cycles in this pass. A 10 fps strip of every changed shot.
3. **Sound pass** (the series rule: sound supports, no gag rests on it; voices dry): 0.1 a snore before and after
   "approved"; 1.1pre a beat's freeze after the slam; the lift ding and the doors; 3.1a–3.6b the guards' earpiece
   click, the machine's hiss; 3.6b the stool's creak; 2.1a the compact's "klak"; 2.3b one button beep; K1 silence and
   one snore; a quiet room tone under all.
4. **Cold viewers (G4)** on the motion animatic, mute: four of five beats told back.
5. **Length**: trim where the cold viewers and Tomas see dead air (the audits point at 12–35 s).
6. **G3** under the app overlay, **G7** on a phone (bubble size).
7. **Final render** 1080×1920, 30 fps, and **G5 QA** (loudness −14…−16 LUFS, Whisper on every line, frame 0 seam).

## Where things are

| What | File |
|---|---|
| The film: shots, timing, checks, boards | `src/ctm_scenes.py` → `src/ctm_timing.json`, `series/ctm_board_v6*.png` |
| The animatic | `src/ctm_animatic.py` → `animatic/ctm_animatic_v2.mp4`, `series/ctm_animatic_v2_strip.png` |
| Bubbles, the 1.1pre key | `src/bld_talk.py` |
| Big hands, Sofía's hands, the bag | `src/ctm_big_hands.py`, `gemini/*_cut.png` |
| Office stills (v6 options) | `src/ctm_office_v6.py` over `src/bld_office.py` (v5 md5-unchanged) |
| Building shots | `src/bld_blocking.py` |
| Voices (picked takes) | `src/ctm_voices.py`, `src/ctm_voices/` |
| Gemini work frames, paints, finals | `gemini/` (`*_work.png`, `*_gemini_*`, `*_final.png`, `hands_<shot>_bag.png`, `jewel_*`, `guard_3_4a_final.png`) |
| Lines | `coming-to-the-meeting-lines-v3.md` |
| Decisions and every step | `coming-to-the-meeting-ledger.md` |
