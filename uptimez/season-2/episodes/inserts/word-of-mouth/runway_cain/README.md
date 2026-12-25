# Runway: Mike burns, Mike is wet (Tomas, 23 Dec 15:50: "3 Runway, soaked with water and burning, reusable")
Seedance 2.6, 720p asked (1080p delivered), 24 fps, no sound. **Real price: 200 credits per 5 s** (the price list and the estimate without a start frame said 160).

| Take | Task | What happens | Read (frames) |
|---|---|---|---|
| r1 table | 74ae02c0-5409-4462-8c97-9eb069dfd2a8 | 1.3 s she has the glass, 1.9 s water hits, 2.4 s fire out, a puff; glass back empty; hair droops, drops | good. She looks at him while throwing (asked: at us), the smile holds. Water is a little see-through |
| r2 burning, green | 3c43aae7-4021-4301-a8e8-e845610be01a | fire from 0.6 s, whole hair by 2 s; a wave at 3.3 s; burns to the end | good. For a loop use 2.0 s on; the flames have no dark outline |
| r3 wet, green | not made | starts from r2's last frame: task 3370241f-4114-4185-bc60-c48954386543 | waits for Tomas's yes to the price |

Start frames: `k1`, `k2`. The .mp4 files are in his Runway library (this workspace cannot download them): he sends them.

**Tomas, 15:58: both takes are good ("one a medium shot, the other a wide").** In the ad v2: r2 = the medium of "On fire, for you", r1 = the wide with the water, then r1 cropped to Mike wet. The first two seconds of r1 carry r2's flames on his hair, so the fire does not shrink at the cut.
**Ready to use anywhere:** `mike_burning.webm` (5 s, clear ground) and `mike_burning_loop.webm` (0.75 s, repeats), made by `../cain_burning_key.py`. The wet one exists only seated at the table (r1 from 3.3 s).

## The hand (v4, shots 2 and 6-7), 23 Dec, 4 s each, 160 credits each (320)

Frames first; then the mp4s (Tomas, 16:46) read at 8 frames a second: both good, used whole in `../wom_cain_ad_v4.py`.

| Take | Task | Frames | What happens when | Verdict |
|---|---|---|---|---|
| R4 the hand | `2be8b0b5-5143-4d10-b07d-ae60070a80a4` | `43_a_holding` -> `43_b_empty_sad` | 0.8 s the stranger's hand comes in from below, he still holds hers; 1.6 s he shakes the grey sleeve, her palm open and empty, she still smiles; 2.6 s both strangers' hands, she looks at him; last: she looks down, sad | usable |
| R5 the kiss | `551172c1-dc01-44e8-b6da-61375117e1fc` | from `43_b_empty_sad` | 1.0 s she blows, one heart; 1.9 s the heart is in the candle's flame; 2.7 s it lands on his hair tip; last: a flame on the hair, he smiles on, her eyes wide | usable; the candle's flame is bigger and redder at 1.0 s, before the heart gets there (v4 puts the small flame of r4 there until 1.7 s) |

1920x1080, 24 fps, 4.04 s (R4 measured; R5 frames are 1920x1080 too).

**In v4:** the shakes at 1.4 s and 2.3 s of r4 each get their "Yes."; r5 runs whole. The rally has no country: `../wom_cain_rally.py` paints the flags of `43_e` over -> `43_e_rally_clean.jpg`. Lips: `../wom_cain_lips.py` -> `voices_cain/lips.json`.
