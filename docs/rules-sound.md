# Rules: sound (music stops, silence, voices)

From *Prompt Telephone* loop v3 (lesson 285): "skamba kaip klaida". If a lesson in [`lessons.md`](lessons.md) is newer than this page, the lesson wins. Loop sound across the seam is in [`rules-loops.md`](rules-loops.md).

## Read this

- Before writing or changing any mix, and before stopping music on a joke.

## 1. Never digital zero

- A room tone runs under the whole film (air, a hum periodic over the loop). No 100 ms window under −60 dB: `tools/motion_gate.py` M2.
- "Silence" for a joke is the room alone.

## 2. Stopping music on a punchline

- The music stops ON the hit (the THUD), and its last chord rings out for 1.5–2.5 s. Never a gate or a fade of milliseconds to nothing: that is the sound of a dropout.
- Or a button: one to three notes on the hit frame.
- The beat of room alone after it: 0.5–1.5 s. Five seconds is a fault in a feed.
- The music comes back as something: here the theme, soft (slow attack, no drums), under the last line, and its last beat is a pickup into bar 1.

## 3. The loop's length

A whole number of frames and of bars: choose the tempo so a bar is whole frames (56 frames = 128.57 BPM; 128 BPM is 56.25). Tails wrap the seam (`add()` wraps; reverbs are circular over the loop).

**A song sets the cut if the lengths are close.** Count its bars against the film first: 14 bars of the song were 1.9 % longer than *Pity*, and sped up by that much it loops and its downbeat falls on a cut. **New music makes the old movement wrong:** everything that moves on a beat (crowd, lights, steps) takes the tempo from one number, and after a change of music that number is changed and those shots are drawn again. *Pity*'s crowd went on nodding at 117 to a song of 96 (lesson 344).

A bed shorter than the film goes back once. Search for the place (`longer()` in `uptimez/season-2/episodes/04-first-contract/e04_sound_v2.py` joins two spots; try every 0.05 s for the best match of 1.5 s) and put it under a spoken line. E04: 0.53 at a fixed place, 0.77 found (lesson 336).

## 4. Voices and effects

- One small room for every voice in a scene (decay about 0.45 s, low: noticed only when muted).
- Music ducks under speech.
- An effect lands on its picture's contact frame or one frame after, never earlier.
- Master: −14 to −16 LUFS, true peak −1 dBTP or under, measured on the encoded file. A working convention; the platforms publish no target.

- The bed 10–14 dB under the voices while they speak; print the per-bar map (voice, effects, music, room). At 17 dB under nobody hears it (lesson 286).
- `alimiter` needs `level=disabled`.

## 5. What a measurement cannot say

Whether a voice suits the character, whether the stop is funny, whether two lines blur: a person listens. Name those in the hand-over.

## 6. Effects (Coming to the Meeting, lesson 302)

- **Keyed to the cut, checked against it.** An effect table keyed by shot id is checked before every mix: a key with no shot in the cut fails (a rename or a cut silenced the steps, the ding and the intercom), and each effect's time is checked against its contact frame in the current cut (a hold added to a shot moved a door's thump onto a shut door).
- **Audible, measured alone.** Measure each effect apart from the bed (the mix with and without it): at least 6 dB over the music under it, and the music ducked under the effect. A diff that only says "the mix changed here" passes an inaudible effect.
- **Phones.** A hit that is mostly under 300 Hz is lost on a phone speaker: it needs a bright transient too.
- **Real objects are recorded.** A synth stands in only when named as one. For a door, a handle, a body against glass, ask Tomas to record it; he names which take is which before they are placed. Take each event whole, only its ends faded.

## Where this was learned

Lessons 285 and 302. Film Editing Pro on the music stop with a ring-out (https://www.filmeditingpro.com/the-most-powerful-trailer-editing-technique-you-could-ever-learn/); US patent 8,411,876 on silence read as a dropout; ITU-R BT.1359 and EBU R37 on sound against picture (https://tech.ebu.ch/docs/r/r037.pdf).
