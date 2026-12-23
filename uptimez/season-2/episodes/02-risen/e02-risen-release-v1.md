# E02 *Risen*: released v1 (23 Dec 2026, Tomas: "tvirtinam")

- **The film:** `E02_Risen_1080_v1.mp4` (not in git): 1080×1920, 30 fps, 1346 frames (44.87 s), BT.709, AAC 48 kHz,
  −15.2 LUFS, −1.6 dBTP, md5 `f37bba14981cd9baff473d8a0942272f`.
  Rebuild: `E02_MASTER=1 python3 e02_rough_v4.py <out.mp4>` (without `E02_MASTER`: the 720p24 draft).
- **Needed and not in git:** the two Runway takes with the halo laid on, `R1_halo_v1.mp4` and `R2_line_v1.mp4` (`E02_TAKES`);
  a DITreneris/uptimez checkout and the Kokoro model (lips).
- **Cover:** A *MIRACLE?* (`covers/cover_e02_A_v1.png`, `cover_e02_v1.py`); B *RISEN.* and C *RIGHT BACK.* kept beside it.
- **Lines:** live = the show's caption; office and hall = the series' bubbles (`PLACE` in `e02_rough_v4.py`: below, antenna,
  shout, and a DAD card for the one off-screen line).
- **Checks:** cold mute test on v12 (4 AI viewers, 5 of 5 beats; at least one had seen project context), fixes in v13–v15, not
  re-tested; motion gate holds and silence OK (28 frames at most), its mouth check not run; seam 0.44/255; loop gate fails only
  L5 (44.87 s is not a whole number of bars; no jump in the sound at the seam); speech recognition reads every line except "Keep him?".
- **Known:** a thin line by the armchair for about 0.1 s as Don leans (about 1.8 s).
- **For E04/E05 (D94):** `e02_cctv_v1.py` draws the camera's picture of the bag handover.
