# Rules: lip sync

From *Prompt Telephone* loop v3 (lesson 284): every line was voiced and no mouth moved. If a lesson in [`lessons.md`](lessons.md) is newer than this page, the lesson wins. Status: the rules are set; the mouth itself (one parametric drawing for every rig) is not built yet and gets a sheet and Tomas's approval first.

## Read this

- Before any shot in which a character with a visible mouth speaks.

## 1. The shapes

The Hanna-Barbera six that Rhubarb Lip Sync names A–F, plus rest. One mouth drawn from parameters, never a drawing per rig.

| Shape | For | Mouth |
|---|---|---|
| X | rest | the face's own mouth |
| A | M, B, P | shut, pressed |
| B | most consonants (K, S, T) | a little open, teeth |
| C | EH, AE | open |
| D | AA | wide open |
| E | AO, ER | rounded, no wider open than C |
| F | OO, W | puckered |

With only three: shut, open, round.

## 2. Timing (30 fps)

- The mouth leads the sound by 2 frames; 3–4 on a stressed word (BOLD, VIRAL, NO). Picture early is the safe side: sound early is noticed from about 45 ms, sound late only from about 125 ms (ITU-R BT.1359).
- Every shape holds 2 frames at least; a shorter one merges into its stronger neighbour.
- M, B, P always shut, 2 frames, even if the vowels beside them lose time. This matters more than any vowel.
- Not every phoneme: small ones are dropped. Gaps under 0.25 s inside a line hold A or B; rest only on a real pause; back to rest within 3 frames of the line's end.
- Shapes swap, they are not blended.
- The loudest syllable of a phrase: a head nod of 2–4° and a little more jaw, eased over 3–4 frames.

## 3. Where the timings come from

1. **Rhubarb Lip Sync** (MIT, command line): the line's WAV and its text (`--dialogFile`), TSV out (time, shape). English only on its default recognizer.
2. Kokoro's own predicted phoneme durations, where the wrapper exposes them: approximate, check against the waveform once.
3. The loudness envelope, for background characters only: 3–4 levels, 80 ms smoothing, the 2-frame hold, shut at word ends. It reads as "talking", not as words.

Timings are taken from the dry line before the mix and placed with the line's start in the film.

## 4. Checking

- `tools/motion_gate.py --voice t0,t1,x,y,w,h` per line: the mouth box changes in 60 % of the line's frames or more.
- Mute test: it reads as speech, not flapping.

## Where this was learned

Lesson 284. Rhubarb Lip Sync (https://github.com/DanielSWolf/rhubarb-lip-sync); Escape Studios Animation Blog, "Lipsync - Two Frames Ahead of the Audio" (https://escapestudiosanimation.blogspot.com/2022/04/lipsync-two-frames-ahead-of-audio.html); Aneja and Li, Adobe Research (https://arxiv.org/pdf/1910.08685).
