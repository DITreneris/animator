# E08 *Good Judgement*: release (1 Jan 2027)

- **The film:** `E08_Good_Judgement_1080.mp4` (not in git): 1080×1920, 24 fps, 528 frames (22.0 s, a loop), BT.709, −16.0 LUFS, −1.7 dBFS, md5 `9f72a88522c5decafd84745102680210`.
- **Build:** `sh film/build.sh OUT.mp4` (`UPTIMEZ_CANON` = a checkout of DITreneris/uptimez). The cover: `python3 film/cover_e08.py`.
- **Cover:** `covers/cover_e08_C.png`, STAY WITH ME! (Tomas's pick, 1 Jan 09:07).
- **The concepts v1–v3 in this folder are not the film.** As built: whoever holds the remote sits higher. The Client switches Ruby's show on and hands Sofía the remote ("Volume up."); it works Ruby, not the sound: lipstick across her face, a moustache, an OPEN TO WORK post. She rises, he sinks to his eyes. He takes it back, goes through the channels, falls in love with Ruby and her moustache, is caught looking, and switches it off. No screwdriver, no lever, no Pam behind the glass.
- **Tomas's rules for it:** the chairs only rise and sink, once and smoothly; a hand is always drawn with its owner; one giggle.

## Checks on the finished file
- Loop gate PASS. Motion gate: acting 42 %, sway 2 %; **M3 (mouths) fails on "Stay with me!"** (50 %, 60 needed: one long "ee"), 9 of 10 lines pass (`film/lips_gate.py`).
- `tools/animation_check.py`: file, zones and reading PASS; **jumps FAIL** at 11.58 s (the giggling mouth), 15.79, 16.92 and 18.00 s (channel changes): looked at, meant.
- Two cold viewers without sound read an earlier cut (one wide shot): the remote, the heights, the moustache, the loop. **Not done:** cold viewers for the cut with the camera; nobody has reported listening to the mix. Lips are measured, not listened to.

## Sources
Tomas's Gemini pictures (`film/art/`): P1 both in their chairs, P4 Sofía with the remote, P5 the Client with the remote, P5b his six faces; their orders are beside them. Ruby: the library's poses R11, R18, R20 and the take `ruby_phone_lipstick`. Sofía's faces: uptimez `library_v3`. The room: E04's office. Music: `music-bank/teaser`. Voices: Kokoro (af_sarah, af_bella, am_fenrir four semitones down).

## YouTube (approved by Tomas, 1 Jan 09:35)
**Title:** This TV Remote Controls the Presenter

**Description:**
The boss only wanted the news a little louder.
The remote had other buttons.

An animated office comedy about two chairs, one remote and a very bad night on live TV.

Good Judgement, UptimeZ Inc., season 2.
Subscribe before somebody presses the button again.

#UptimeZ #officecomedy #animation

**Pinned comment:** One press. What would you change on live TV?

**Other titles:** The Boss Said Volume Up. Big Mistake. · Whoever Holds the Remote Is the Boss
