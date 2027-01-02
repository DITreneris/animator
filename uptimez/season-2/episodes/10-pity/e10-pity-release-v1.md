# E10 *Pity*: release (2 Jan 2027)

- **The film:** `E10_Pity_FINAL_1080.mp4` (v10, not in git): 1080×1920, 30 fps, 1052 frames (35.07 s, a loop), BT.709, −15.0 LUFS, peak −1.8 dB, md5 `c5590e2a03bd0e222cb12c21dfd5e32b`.
- **Build:** `sh film/build.sh OUT.mp4`, with the song's two stems in `film/local/` (see [`film/README.md`](film/README.md)). The cover: `cd film && mkdir -p build && python3 cover_final.py`.
- **Cover:** `covers/cover_e10_B.png`, I EARNED THIS. (version B of three). Redrawn on 2 Jan after Tomas's note that the keys were bigger than the hand and weighed nothing: Don holds the ring up between two fingers, the keys hang straight down and are smaller than his hand. Dad is drawn in one piece.
- **The 22 Dec bagel cold open in this folder (`e10-cold-open-*`, `e10_cold_open_v*.py`, `client_chew_v1.py`) is not this film.** It is to be a short of its own before Benny's AI bagel.
- **Reusable parts:** uptimez `docs/reuse-pity-v1.md`, `src/pity.py` (branch `reuse-pity` until it is merged).

## As built
The club lets in Don's cardboard and keeps the real Don outside. Dad, out of pity, gives him the keys; Don's first act as owner is to keep Dad outside.

| Seconds | What happens | Line |
|---|---|---|
| 0–3.1 | The dented red car, two Dons in it, one is cardboard. The guards bow to the cardboard and carry it in | – (the song's chorus) |
| 3.1–8.1 | Don jumps out after it; the rope shuts on him | DON: "I'm Don." · GUARD: "Don's already inside." |
| 8.1–12.6 | He lifts the rope to slip under. A guest takes him for the doorman and tips him: the coin drops into his palm | DON: "A fan!" · GUARD: "Rules are rules." |
| 12.6–16.5 | Dad talks to the cardboard. It falls on his cheek; he blinks, goes on talking and pushes it back | DAD: "You know what I like about you?" · "You let me finish a—" |
| 16.5–18.9 | Don at the door with his coin. Dad drinks the cardboard's health and waits for an answer | DON: "DAD!" · DAD: "...sentence." |
| 18.9–21.5 | Nobody looks at Don's coin. Inside, a lady straightens the cardboard's collar and lays her cheek on it | – |
| 21.5–25.6 | Dad's cup stops in the air: pity. He takes the keys off Sofía's application for the same job; the cup lands on her face | – |
| 25.6–29.7 | The keys fall beside the coin. Dad says nothing, under HOUSE *Always* WINS | DON: "I earned this." |
| 29.7–35 | The rope shuts on Dad. The red car drives up and hides him: the first picture | DAD: "I'm the owner." · DON: "Then you know the rules." |

**What it says:** Dad gives Don the club because he is sorry for him. Don thinks it is talent. **Before it:** *Popular* (Dad buys the cardboard), and the money heist (the thief dents the car's bonnet). **After it:** E11 (Sofía's CV is Dad's coaster), E12 (Don renames the club).

**Tomas's rules for it:** the real Don never holds a microphone, only the cardboard has one, printed; the phones flash for the cardboard, never for Don; Dad has one ring, on his left ring finger, and the canon arms; no swaying; the car stays on the road; nobody says "pity", and no line explains it.

## Checks on the finished file
- File, zones, reading time, loop gate PASS. Motion gate PASS: acting 57 %, 0 of 18 shots fail, sway 4 %, all eleven mouths, silence.
- **The jump check FAILS at ten places** (9.77, 17.57, 18.80, 19.67, 20.67, 21.07, 21.20, 26.87, 30.07, 31.70 s): changes of pose and bubbles that appear. All ten were opened; no fault found.
- **Rebuilt from this folder** (`film/build.sh`, 2 Jan): 1052 frames, the sound identical, the cover identical; the pictures differ from the delivered file by compression only (the lowest frame 46.8 dB), because its changed shots were spliced in.
- Speech recognition hears all eleven lines ("Don" as "Dawn").
- Two cold viewers without sound saw draft v3: both told all five beats and said the keys are given out of pity. **Nobody cold has seen v4–v10.**
- **Not done:** nobody has reported listening to the mix (the song under the lines, the cardboard's bump at 13.9 s). Claude cannot hear it.
- **Open: the rights to the song** "Bugs, Baby" (made with Suno). Upload as private first and look for claims.

## Sources
Tomas's Gemini pictures (`film/`): `g1_1920.png` the car with two Dons, `don_*.png` four poses of the star Don, `g4c_*.png` driving and climbing out, `g567/` the keys, the page and the cup, `g8.jpg` the lady, `g9.png` the open palm. uptimez: `big_men_gemini/library_v1` and `carry_v1` (the guards), `father_gemini` (library_v1, v2, coffee_v1, the front reference), `canon_arms_v1`, `npc_walkers`. This repo: `location-code/layers/club_door`, `location-pack/club/` (the front, guests, neon, glass). Voices: Kokoro, Don `am_onyx`, Dad by our `father_line`, the guard `am_michael`, lowered. Effects by `film/mix.py`; the song's vocals and music were parted with sherpa-onnx (`film/made_with/song_split.py`). Runway: 0 credits.

## YouTube (sent to Tomas on 2 Jan, 15:09; he has not said yes or no to the text)
**Title:** A Dad Gave His Son a Nightclub. Out of Pity.

**Description:**
A music star arrives at a nightclub. The guards bow to his cardboard cutout and stop the real man at the rope.
Then his dad comes out with the keys.

An animated comedy about fame, fathers and one very thin VIP.

Pity, UptimeZ Inc., season 2. Music: "Bugs, Baby" by Don.
Subscribe before the cardboard does.

#UptimeZ #comedy #animation

**Pinned comment:** Who earned the keys: Don or the cardboard?

**TikTok:** The club let in the cardboard star. Not the real one. 🔑 #UptimeZ #comedy #animation

**Spare titles:** A Star Lost His VIP Spot to His Own Cardboard · The Club Let In the Cardboard, Not the Star
