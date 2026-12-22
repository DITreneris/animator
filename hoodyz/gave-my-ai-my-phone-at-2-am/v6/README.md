# HOODYZ · I Gave My AI My Phone at 2 AM

## V6 · Animation pass

Both cuts keep the first 564 frames of V4. The lock clicks on frame 558. The courier returns at 564, lands at 573 and gets Hoody’s attention.

| Export | Length | What happens after the click |
| --- | ---: | --- |
| Hoodyz_2AM_v6A.mp4 | 20.80 s | The courier checks both sides and opens a wing to reveal five spare pencils. |
| Hoodyz_2AM_v6B.mp4 | 21.50 s | The AI holds its hand out again. Hoody gives up the courier too. |
| Hoodyz_2AM_v6_AB.mp4 | 7.50 s | A followed by B. The second version starts at 3.40 s. |

The full cuts use H.264, 1080 × 1920, 30 fps and 48 kHz stereo AAC. All frame numbers are zero-based and inclusive. A and B each open on the phone. The comparison reel opens on frame 522 and hard-cuts to B at 3.40 s.

## Edit points

| Master frames | Action |
| --- | --- |
| 0–93 | The unsent text, phone handoff and journaling suggestion |
| 94–173 | Hoody writes the same text and gives the paper to a pigeon. |
| 174–237 | His ex smiles and begins to reply. |
| 238–343 | The birds assemble the typing bubble. He starts a heart. |
| 344–429 | Her AI takes the pencil. The lights go out and the birds leave. |
| 430–521 | Hoody finishes the heart, looks up and hands over his pencil. |
| 522–563 | The fourth pencil goes into the case. |
| 564–578 | The courier returns. |
| A · 579–623 | The close-up, hidden pencils and wink |
| B · 579–644 | The open palm, two hops and the shared deadpan look |

The two excerpts in the comparison start on frame 522 of their respective masters. A lasts 102 frames and B lasts 123. Their separate audio tracks are `Ending_A.wav` and `Ending_B.wav`.

## Animation pass notes

V6 keeps the V5 edit and adds a drawing pass:

- `timing.h` names the cut points. `episode.cpp` owns the scene order and the two master lengths.
- The return close-up continues the heart from local frame 309 when it comes back at master frame 430. The pencil is up before Hoody looks up at frame 460, and the completed heart then holds.
- Arms use the two-bone helper in `art.h`. The lockbox sleeve is attached to that solved elbow.
- The closed wing pocket shows three pencil tips when the courier returns. Ending A still opens the wing to reveal five pencils.

## Editing the sound

Mute the full MP4, align the corresponding `FX_A.wav` or `FX_B.wav` to frame 0, and record new dialogue over it. `Dialogue_A.wav` and `Dialogue_B.wav` are timing guides. Each stem has independent peak protection. The MP4 contains the final mixed sound.

Hoody’s line “Don’t let me text her again” starts at 0.02 s. The AI says “Try journaling” at 2.13 s. The dry sources are Flite RMS (`hoody_rms.wav`) and SLT (`ai_slt.wav`). `voice.py` turns the RMS take into the hushed line the mix plays, and `render.sh` high-passes both takes before the mix. There is no new speech after the lock closes.

## Rebuilding the animation

Run Bash in the extracted project on Linux or WSL with g++ supporting C++17, libcairo.so.2 with Fontconfig, FFmpeg with libx264 and AAC, Python 3 and NumPy. The picture width has to be a multiple of 9. Caveat and Open Sans, with their license notices, are in the fonts directory. `render.sh` writes the MP4s under `exports/` and the WAV stems in this directory.

```bash
bash render.sh
```

For a quick comparison render, run the following command.

```bash
ONLY_TAGS=1 WIDTH=540 DEST=preview bash render.sh
```

After compiling, generate individual PNGs with these commands. `anim` writes them to `tests/`, and that directory has to exist.

```bash
mkdir -p tests
export FONTCONFIG_FILE="$PWD/fonts.conf"
./anim 540 A 558 573 579 594 599 609 623
./anim 540 B 586 599 614 622 631 644
```

## Source map

- `timing.h` names the scene boundaries and major cues.
- `episode.cpp` defines the scene order and the two lengths. The shared animation uses the existing local shot clocks.
- `courier.h` draws the courier, eyelids, beak, flight, the closed wing pocket and the opened wing lining.
- `tag.h` handles the return to Hoody’s desk and the two moving hands. Frame 564 is local frame 0 in both endings.
- `art.h` draws the cast, writing tools, two-bone arms and header. `sets.h` handles the desk, the phone, both handoffs and the pigeon on the ledge. `other.h` and `reply.h` handle the close-ups and the second bedroom.
- `sill.h` handles the three typing pigeons and courtyard. `drawer.h` draws the overhead lockbox.
- `voice.py` shapes Hoody’s line. `mix.py` builds the sound effects and mixes both alternate endings.
