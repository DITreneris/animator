# Coming to the Meeting: where we are (temporary status, 16 Dec, afternoon)

A working page, replaced at each stop. The record of every step is the ledger (`coming-to-the-meeting-ledger.md`, rows
1–134); the decisions are Tomas's picks recorded there. This page says what exists, what is open and what comes next.

**Stage:** after the outside audit of animatic v4 (7.2/10): the four P0 joins, the canon logo and the dialogue pass.
The current cut is **animatic v5** (`animatic/ctm_animatic_v5.mp4`, 41.7 s, opt-in `python3 ctm_animatic.py v5`); v4
stands as it was. **Committed up to ledger row 75 (`b8ac25c4`); rows 76–134 are not.**

## Closed today (16 Dec, afternoon)

| What | Pick | Ledger |
|---|---|---|
| The audit, triaged | 11 of 15 joins confirmed on frames; not taken: trims of 1.4a and 2.5, sound as the reason for a cut, "Next." | 128 |
| P0 joins in v5 | 3.1a held 1.0 s with the moving-door key; the empty stool in 3.6; the elbow insert inside 2.4; a three-frame jolt on the door's hit at 1.1 | 129 |
| Decor | typed lettering out (wall, over the lift, the door): "logo" is `brand.lockup`; the lobby directory keeps its gold row (left of the lift); the office shows the canon lockup only where the frame stays whole | 130–134 |
| 0.1 | no logo; close on Pam's rag on Don's dome, zoom out, then "Mm… approved."; to be lengthened so frame 0 holds 0.4 s | 133 |
| 3.2 | back to its own frame (the raised camera cut the throne's base) | 134 |
| Dialogue | lines v5: six new lines (Sofía alone at 1.5, two exchanges Sofía–Client, the guard's "Clear." and Pam's "Not anymore.", Don's "Move tomorrow to Friday."); not "Into elevators?" | 134 |
| Gemini keys | asked: 1.1 the leaf meets Sofía; 3.6 Pam brings the stool and steps up | 134 |

## Left in this film, in order

| | What | Waiting on |
|---|---|---|
| 1 | **The takes**: the guard's voice (A/B/C), then every new line | Tomas's ear, `ctm_voices_audition_v2.mp4` |
| 2 | **The bubble places** for the six new lines (rules-bubbles row named first, `speech_gate`, full size and 270 px) | a sheet, his word |
| 3 | **The Gemini keys** laid in: 1.1 contact; 3.6 the stool carried in and the step up (replaces v5's cut-in stool) | his paints |
| 4 | **Timing**: lines into `ctm_scenes.py`, 0.1 to 2.15 s, the shots the lines need (lines v5), `ctm_timing.json`; then **animatic v6** with the lobby directory composited into the lift shots | 1–3 |
| 5 | The rest of the audit's P1 list (the guards' entrances in 3.3–3.5, Father's step at 1.3 and 1.7, the button hold at 1.5, the Client's walk ending nearer, Sofía out of the lift first) | after v6 |
| 6 | Sound pass, cold viewers (G4), G3/G7, final render and G5 | after v6 |
| 7 | Commit and push rows 76–134; canon PR #55 (legs library, CANON row) | Tomas's word |

## Where things are

| What | File |
|---|---|
| The film: shots, timing, checks, boards | `src/ctm_scenes.py` → `src/ctm_timing.json`, `series/ctm_board_v6*.png` |
| Motion tests (one function per test, CLI names in `__main__`) | `src/ctm_motion.py`; legs `src/ctm_legs.py`, `src/ctm_walk21.py` |
| The animatic (v2 default; v3, v4, v5 opt-in) | `src/ctm_animatic.py` → `animatic/ctm_animatic_v5.mp4` |
| Bubbles, the 1.1pre key | `src/bld_talk.py` |
| Big hands, Sofía's hands, the bag | `src/ctm_big_hands.py`, `gemini/*_cut.png` |
| Office and building stills | `src/ctm_office_v6.py` over `src/bld_office.py` (opt-in `LOGO_CAM`, `STOOL_36`); `src/bld_blocking.py`, `src/bld_rooms.py` (opt-in `DIRECTORY_X`) |
| Voices | `src/ctm_voices.py`: `takes`/`audition` (v4 lines), `takes2`/`audition2` (lines v5) |
| Gemini work frames, plates, paints, prompts | `gemini/` |
| Lines | `coming-to-the-meeting-lines-v5.md` (draft); v4 is the last approved |
| Decisions and every step | `coming-to-the-meeting-ledger.md` |
