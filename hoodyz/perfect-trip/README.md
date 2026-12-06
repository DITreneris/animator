# Perfect Trip

ME + MY AI episode. 1080×1920, 30 fps, 816 frames (27.2 s), −14.3 LUFS, true peak −1.9 dBTP.

On the park bench Hoody asks Eva, "Do you want to go on a trip?" MY AI pops up from behind the bench: "I'LL PLAN EVERYTHING!" At every landmark the perfectionist director demonstrates the classic tourist photo better than Hoody can, and Hoody loses his role: **hero** in Pisa, **extra** in Paris ("STEP BACK!"), **assistant** in Giza ("MORE!", the bags, the camel), **cameraman** in Rome. The Rome photo is Eva and MY AI, and the label turns HIS TRIP → ITS TRIP. Back on the bench: "How did you like our trip?" Eva turns her phone to him. "THANKS FOR THE PHOTOS!" "…Another trip?" MY AI facepalms, ducks behind the bench, and the last frame is frame 0.

- `perfect_trip.mp4`: the final (x264 crf 14 slow, AAC 256k, faststart)
- `cover.png`: the Paris photo with the title (`cover.py`)

## v4 (work in progress, branch trip-v4; v3 frozen as `render_v3.py`)

Build: `bash build.sh` → `perfect_trip_v4.mp4` (the cover stays `cover_v2.png`). QA: `ASR_DIR=… python3 ../qa.py perfect_trip_v4.mp4 816 lines_v4.json`; every line also passes at its start ±0.1 s.

| v3 finding | v4 |
|---|---|
| **QA FAIL:** "More!" read as "No way" in the mix: Hoody's "whoa" came 0.55 s after it | MORE! at 0.1 s into Giza, the yank, the rope creak and "whoa" at 0.95 s, effort at 1.55 s (`MORE_AT`, `WHOA_AT`). The MORE! bubble had an ambiguous tail, so (Tomas, a) the line is heard where it is and its bubble appears only after the camel hauls Hoody clear, above MY AI |
| Pisa: his outstretched hand touched nothing; MY AI's telescopic arm read as a pole | Palm-out first try read 2/2 as "he points at the robot"; changed the gesture: he leans in and pushes the tower with **both palms** (arm pose `push` in `perfect-date/render.py`, additive), read 2/2. MY AI's long arm read as a pole as a telescope and as a spring; forced perspective failed in stills. Final (Tomas, A): it holds a **grabber** (red handle in its fist, trigger, metal shaft, jaws; `trip_photos.grabber`, opt-in `v4=True`). Read as a selfie stick, accepted by Tomas |
| Paris: the claw ran along the tower's leg (2/2 fail with the grabber too; a smaller tower did not help) | (Tomas, a) **no tool**: hand on its hip, foot tapping, STEP BACK!; he walks back and it poses in his place, the far arm rising over 8 frames. A pointing hand met his (a handshake), a hand by its head reads as a phone call. The Paris photo uses the same pose |
| The bench after: her phone covered his whole body | Smaller (184×300), on her side |
| Rome: his phone was a black slab | Seen from behind: case colour, lens block, flash; his other hand comes up to it |
| Dissolves between trip shots: double exposures | The photo swipes off, the next place swipes in; the shutter into each photo is a hard cut with the flash |
| Giza: MY AI over Eva's coat; 'pff' fell on MORE! | MY AI further left, Eva further right; 'pff' removed |
| All four of MY AI's speech tails ended at its antenna tip | Each ends on the dome's shoulder (`TL.robot_top(..., dx=80)`); I'LL PLAN's bubble moved left. A side tail to the visor was blocked by Hoody (bench, Paris) |

Note (5 Dec): the v4 source was lost with a replaced work container before it was committed and was rebuilt from the v4 render and the notes; QA as above.

Polish 1 (5 Dec): MY AI no longer pops: a crouch, then it climbs up over the backrest in 12 frames with an overshoot; at the end it hops back, sneaks along the backrest with its head above it (visible beside Eva) and sinks until only the antenna shows, which is frame 0. Seam 0.000/255.

Polish 2 (5 Dec): Paris and Giza held 0.6 s longer each (852 frames, 28.4 s; 852 = 12 × 71 keeps the blink loop exact). QA PASS (8/8 lines, ±0.1 s), seam 0.000/255, 0 of 1526 text boxes outside the zone.

Cold test after polish 2 (2 viewers, 4 fps sheets, 8 fps on the yank, phone size): both read all five beats (bench + takeover, Pisa hero, Paris extra, Giza porter, Rome cameraman + ITS TRIP) and the loop. Shared misreads: "THANKS FOR THE PHOTOS!" speaker unclear (Eva or the robot); a thin stick by Eva at 26.5 s (her phone edge-on as she lowers it: a v4 bug); in Paris he seems to shrink rather than walk away; a thin line at his leg in Giza (the heel skid line); the robot hangs in the air on its hop at 27.25 s. Single: the swipe's half frame looks like a glitch; ITS TRIP is tiny at phone size.

Fix round (5 Dec, after that cold test): her phone rises from her lap at full width (no edge-on stick), its sleeve fades with it; THANKS bubble on MY AI's far side; Giza heel skid line removed; the hop is a crouch and a 6-frame low hop; Paris: he walks back up the path for 2.2 s with a contact shadow, his feet on the ground for his size (x 580, y hz+120), while MY AI steps forward (PARIS_AI4), photo to match; the swipe's photo card casts a shadow; ITS/HIS pops 2.1x below the bar, slides right, then rises into place (old label stays in the bar until it lands; never over ME + MY AI); Giza: the hand-hold never read and stretched her arm 180 px, so she steps in and rests her hand on its dome (photo to match); Rome: MY AI starts clear of the cat box and hands him the phone with its near arm; the yank is 20 frames. Two more cold rounds (4 viewers): Paris "clearly walks away" 2/2, hand on its dome 2/2, THANKS = robot 2/2, no stick, no float, big ITS TRIP seen. Still open: Hoody's yank to the back of Giza reads as a jump (3rd time: change the gesture, not the timing); the photo "rises into her lap from nowhere" (2 viewers); the robot's last sink is one 4-fps step.

Last fixes (5 Dec): Giza: he is dragged across the sand over 1 s, no overshoot (the yank read as a jump 3x); her phone lies in her lap in every bench shot (frame 0 too) and is picked up from there over 16 frames; the robot's last sink is 13 frames. Cold test (2 viewers): no jump or teleport at Giza (still "a jumble" at phone size); the photo still reads as appearing from her lap; the loop's last 4-fps step shows the head, then the antenna. Stopped here.

New music and punch (5 Dec, Tomas: "no dynamics, slow, dull, change the music"): back to 27.2 s (the polish-2 holds removed). A driving loop replaces the piano (`MUSIC=piano` rebuilds the old bed): 14 bars at 123.5 bpm fill the film exactly and are drawn circularly (no seam); the drop lands on the title card; four-on-the-floor kick, claps, offbeat bass pumping against the kick, chord stabs, a hook every other bar, a riser into the drop; the bench (open and end) is the same groove filtered, without the kick. Whooshes end on the swipes into Paris and Rome; a camera punch (1.06x, 12 frames) with a hit on I'LL PLAN, STEP BACK, THANKS and the facepalm, a punch and shake on the camel's yank. ASR: the music made "More!" read "No way" / "Why?" (a silent break made it worse); ear-fixed take `vo/ai_more_v4.wav` = v3 take + 5 dB high shelf at 2.5 kHz; all 8 lines pass at ±0.1 s.

More rhythm and bass (6 Dec, Tomas): four-on-the-floor kick with a click everywhere (softer on the bench), open hats on the offbeats, a 16th shaker, a rolling eighth bass with octave jumps and a sine sub; the master limiter at 0.6 (`LIMIT`) so the AAC true peak stays under -1 dBTP. QA and the ±0.1 s sweep pass.

Open, from v1 (Tomas, 5 Dec: two polish rounds, then a cold test): 1) done in polish 1; 2) Paris and Giza go by in about 2 s each; 3) in Rome it is unclear who holds which phone; 4) the cat sits in the same corner in every city.

## The memory look

The trip plays like a phone's photo-story video (generic, no real app or brand): a thin title card, **PERFECT TRIP · NOV 2026**; a synthesised gentle piano with warm strings (80 bpm, C–Am–F–G, an original tune) from the title card to the Rome photo, swelling on Rome and fading back to the park on the bench; 6-frame crossfades between trip shots; each album photo drifts slowly towards Hoody's spot (Rome: where he isn't), with a soft vignette and grain. The bench before and after is real life: park sounds only. The sweet music over his demotion is the irony.

## Build

```bash
bash build.sh        # render.py final → audio.py → master.sh → perfect_trip.mp4, then cover.py
```

A clean rebuild from `git archive` gives the same decoded video and audio (md5). It needs `../perfect-date/` (characters, park, bench).

## Files

- `render.py`: 12 shots. `VO` places every line; the lip sync and `audio.py` both read it
- `trip_photos.py`: the four album photos (also used live, animated by a progress value) and the shared pieces: MY AI's **telescopic arm**, the cat's **backpack and moods**, the camel, the luggage
- `places.py`: Pisa, Paris, Giza, Rome as flat backgrounds; landmark size, centre and horizon are parameters (forced perspective), plus the passport **stamps**
- `photo.py`: the Rome ledge and the first stills; loads Perfect Date's `render.py` under its own name
- `audio.py`: per-place ambience, the arm's clicks, a shutter and a stamp thunk per photo, the rope, the flourish, the voices
- `vo/`: Tomas's takes (invite 1, selfie 3, how-did-you-like 2, another-trip 4; huh, whoa, effort, proud hm, sigh) and MY AI's locked voice (`voices.py`)

## Checks on the final

| Check | Result |
|---|---|
| Frames, size, rate | 816, 1080×1920, 30 fps |
| Loudness | −14.3 LUFS, true peak −1.9 (music bed about 5 dB under the voices) |
| Speech recognition in the final mix | all 8 lines read correctly ("MORE!" regenerated at speed 0.8: at 0.85 the single word flipped with the window) |
| Phone-app zones | no text in the top strip, right rail or caption area |
| Loop | the last frame is frame 0 below the title bar (difference 0.45/255); the label resets HIS TRIP on the cut |
| Clean rebuild | identical decoded md5 (checked on the version before the music) |
| Cold mute tests | three rounds on the roughs; fixes in the commit log |

## Lessons from this episode

1. **Lose the role, not just the size.** "He shrinks photo by photo" needed decoding. Hero → extra → assistant → cameraman reads at once, because each is a situation.
2. **Forced perspective needs arms that can reach.** MY AI's arms only reach its head, so every landmark came out tiny or hidden behind it. A telescopic arm fixed the geometry and became a joke in its own right: a body that does poses no human can copy.
3. **One gag per place.** "The robot touches the landmark" three times read as one joke; each place now has its own beat.
4. **A frame story makes the loop.** The bench before and after, with "…Another trip?" leading into "Do you want to go on a trip?", the same two-shot, and MY AI's antenna peeking over the backrest from frame 0 (planted, then paid off).
5. **Clothes can impersonate a character.** Eva's navy trousers read as Hoody's legs in a photo he wasn't in. Distinct colours per character, all the way down.
6. **Speech tails go to the mouth.** Four of Hoody's tails stopped in his hair; a review caught them, as one did on Perfect Date. Check every tail against the open mouth.
7. **A punchline label must stay inside its bar.** The ITS TRIP pulse grew over the series name; it now swells in place.

## Caption (draft)

> He asked her on a trip. His AI planned everything. ✈️🤖 Watch the top bar.

Pinned comment: *Which photo hurt the most: Paris, Giza or Rome? 📸*

Hashtags: #MEandMYAI #Hoodyz #AIcomedy #animation #travel #fyp
