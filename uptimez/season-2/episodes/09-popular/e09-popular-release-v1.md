# E09 *Popular*: release (2 Jan 2027)

- **The film:** `E09_Popular.mp4` (not in git): 1080×1920, 24 fps, 968 frames (40.33 s, a loop), BT.709, −15.3 LUFS, peak −1.6 dB, md5 `be0c0a7caf6492f3e26510737c7a815c`.
- **Build:** `sh film/build.sh` (`UPTIMEZ_CANON` = a checkout of DITreneris/uptimez): `frames.py` takes Tomas's clips apart, `master.py` draws the 27 shots, `mix.py` joins them with the sound. The cover: `python3 film/cover_e09.py`.
- **Cover:** `covers/cover_e09.png`, STILL SMILING. (version B, Tomas's pick, 2 Jan 12:27).
- **The concepts v1–v4 in this folder are not the film,** nor is `e09-popular-lessons-v1.md` its plan.

## As built
Dad has his son's cardboard star burned, sees what it meant to him, and pays for a new one.

| Seconds | What happens | Line |
|---|---|---|
| 0–3.3 | Two identical Dons; one of them takes a selfie, then sets the other one's curl: cardboard | DON: "Goodnight, superstar." |
| 3.3–9.9 | Dad on the hall's television, tired. Don hears nothing, he shows him the cardboard | DAD: "Son. We need to talk." · DON: "It's for you." · DAD: "Get rid of him." |
| 9.9–15.4 | The guard points at the real Don. His finger turns the cardboard on its edge | GUARD: "Which one?" · DAD: "The quiet one." |
| 15.4–20.8 | The light goes, 18:30 runs to 02:14. Two guards, a torch, a giant shadow; one jumps into the other's arms | – |
| 20.8–26.3 | The Client goes through the night's recording, runs it back, goes in. The grin burns last | – |
| 26.3–32.1 | Morning, the ash. Dad has come. Both guards slowly turn to him | DON: "Who did this?" · DAD: "A fan." |
| 32.1–35.3 | Don's curl. Dad's brows. His hand on the money, a new cardboard | – |
| 35.3–40.3 | Dad sets the real Don's curl; it comes off. He presses it back. A selfie: the first picture | GUARD: "Which one did we burn?" |

**What it says:** Don is his own biggest fan. His second biggest fan would never admit it. **Before it:** *Bugs, Baby*, *My Turn*. **After it:** *Pity* opens with the cardboard bought here.

**Tomas's rules for it:** the cardboard is life-size, never bigger; the curl only in close-up; Dad comes by television, from his own club, not as Gulliver behind the wall; the Client acts; one hand stays one hand.

## Checks on the finished file
- File, loudness, loop gate PASS. Motion gate PASS: acting 52 %, 0 of 27 shots fail, sway 4 %, all eight mouths, silence.
- **Named and meant:** the jump check at 17.42 s (the torch is switched on); the zone check at 21–22 s (the reader takes the Client's shirt for letters).
- Speech recognition hears all nine lines; "Which one?" as "with one".
- Two viewers without sound told the whole story: the order, the night, the jump, Dad's guilt, the loop. Both said the session's notes had named the episode, so they were not fully cold. **Neither knows who the Client is; both guess that the money buys the new cardboard.** Small mends were made after them and not shown again.
- **Not done:** nobody has reported listening to the mix; nobody has said whether it is funny; not seen inside a real app.

## Sources
Tomas's Gemini clips (`film/clips/`): the burning cardboard, the leap (played backwards), Don's selfie, the sooty guards, the guard who points. His Gemini sheets (`film/sheets/`): star Don, Don and his curl, Dad's hand with the curl, the guards with the torch and the lighter, the sooty guards. The hall is his polished Gemini picture (`film/hall_v3.png`). The Client's faces (`film/cl/`) are drawn by E08's `client_p5.py`. Father: uptimez `father_gemini/library_v2` with a face that acts (`film/dadp/`, made by `film/made_with/dad_rig.py`). From uptimez also: `rapper_v1`, `carry_v1`, `heads_turn_v1`, `dad_press`, `dad_pays`. Music: `music-bank/teaser`. Voices (`film/voices/`): Kokoro, Dad by our `father_line`, Don `am_onyx`; `film/made_with/voices_*.py`. Every effect is made by `mix.py`.

What can be used again is in uptimez, `docs/reuse-popular-v1.md`.

## YouTube (sent to Tomas 2 Jan 12:50; he has not said yes or no to the text)
**Title:** The Office Has Two Dons. One Has to Go.

**Description:**
Every star needs a life-size cardboard.
Not every father needs two of them at home.

An animated office comedy about fame, family and a very bad night for two bodyguards.

Popular, UptimeZ Inc., season 2.
Subscribe before they pick the wrong one.

#UptimeZ #officecomedy #animation

**Pinned comment:** Be honest: which one would you keep?
