# E06 *Same Again*: release (2 Jan 2027)

- **The film:** `E06_Same_Again_1080.mp4` (not in git): 1080×1920, 30 fps, 879 frames (29.3 s, a loop), BT.709, AAC 48 kHz, −15.4 LUFS, −1.5 dBFS, md5 `d136e3e379c431b4a5114c993c6d4451`.
- **Story:** Flora the florist is Don's new client. Each time he pitches FIND she cuts a piece off him (the headset mic, a stain, a sleeve, his trousers) and tucks a rose into the hole in his shirt. She signs; Don struts out and slaps the FIND sticker on her door (0.5 s insert at 26.9 s, E04's sticker and Don's own `don_back_4` hand); "Another satisfied customer."; Pam's button, CHIK, and the rose again (the loop).
- **Cover:** `covers/cover_e06_A_v1.png`, SATISFIED CUSTOMER. (`film/cover_e06_v1.py`, A; Tomas asked for A on 2 Jan). B and C were weak: B's headline is not contradicted by the picture, C put Pam's face under the button rail.
- **Build:** `film/build.sh`. The code reads its inputs by absolute path from `/home/claude/e06g`: link that path to `film/`. Not in git: the clip frame sequences listed with sha1 in `film/SEQUENCES-NOT-IN-GIT.sha1` (620 MB), the Kokoro voice model, and `uptimez/src/kit.py` as on commit 879df600 (it differs from main).
- **Checks on the delivered file:** gate B0 OK (11 lines, 11 bubbles); motion gate M1–M3 OK (mouths on all 9 windows), M4 fails only k07b (kept by Tomas's word), k09 and k14 held on his word; loop gate PASS; the 1080 master matches the 540 review film frame by frame (PSNR median 39.6 dB, lowest 31.3).
- **Late changes (2 Jan):** the FIND sticker insert; Don's eyes and brows follow each beat in k04–k08 from his Gemini faces library (`film/don_faces_e06.py`); breathing raised from 1.6 to 4 px (`film/life.py`).
- **Not done:** no cold viewer has seen the final cut; nobody has listened to the mix. Lesson 343 says why the film took four days and what Tomas thought of the result.

## Title
She cut him to pieces. He closed the deal.

## Description
A salesman walks into a flower shop to sell the florist FIND. ✂️
Every pitch costs him another piece of his outfit.
He keeps smiling.

UptimeZ Inc., season 2, episode 6: Same Again.
Corporate life. System failure.

#UptimeZ #AIcomedy #officecomedy #animation

## Pinned comment
Would you sign after a pitch like this? ✂️👇

## TikTok
She cut him to pieces. He closed the deal. ✂️ #UptimeZ #officecomedy #animation

## Other titles
Every pitch cost him a sleeve · The florist had scissors. He had FIND.
