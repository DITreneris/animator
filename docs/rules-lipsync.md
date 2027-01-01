# Rules: lip sync

From *Prompt Telephone* loop v3 (lesson 285): every line was voiced and no mouth moved, although the repo had solved lip sync four films earlier (lessons 256, 272, 273). This page gathers that method so it is found. If a lesson in [`lessons.md`](lessons.md) is newer than this page, the lesson wins.

## Read this

- Before any shot in which a character with a visible mouth speaks.

## 0. The table first (23 Dec, lesson 311)

Before the first video, list every line of the film: who, which shot, which function moves the mouth. An empty cell is a fault. The robot is in the list: its screen mouth follows the loudness (`acting.loud` into `robot_mf`'s `talk`), the smile is back in the gaps. `acting.code` spreads a line's sounds over its voiced spans for any rig that takes the codes below.

## 1. The shapes: the Day One set, never a new mouth

`uptimez/src/iwry_mouths.py`: `mouth(k, x, my, code, skin, ...)` draws over the face's own mouth (an erase in skin, then the shape). Per character only the skin, the lip colour and the erase size change (lesson 273): `don_mouth`, `sof_mouth`, `pam_mf.pam(..., mouth=code)`; a new speaker gets a two-line wrapper, not a new drawing.

| Code | For | Mouth |
|---|---|---|
| "" | rest | the face's own mouth |
| M | m, b, p | shut lips |
| C | other consonants, the neutral vowel | small, open, teeth |
| E | e, i | wide, teeth |
| A | a | open, tongue |
| O | o | round |
| U | u, w, r | small and round |
| F | f, v | the lip under the teeth |

- The moving mouth is drawn AFTER any face wrapper, or a stock expression paints over it (lesson 272). Test every face a speaker uses: one that ignores the spoken mouth hides for months (lesson 352's "smug").
- The listener's mouth is shut: a static open "panic" mouth reads as talking (lesson 173).

## 1b. Where a drawn mouth sits (29 Dec, lesson 324)

- Its upper edge keeps a gap under the nose, its lower edge stays above the chin's fold. The corners of the grin it replaces are no anchor: they are high, and a narrow or round shape hung from them climbs onto the nose.
- Per picture, three numbers: the nose's lower edge, the gap, the chin (`NOSE` in `uptimez/season-2/episodes/inserts/next-table/heads.py`). If a wide-open shape does not fit between them, the opening shrinks, not the gap.
- Check every frame of every line, not a sample: print the smallest gap per line, then look at o, u and the shut mouth at full size beside the original picture.
- The head nods with all of its hair and its earrings, or it does not nod.

## 2. Timing (30 fps)

- The mouth leads the sound by 2 frames; 3–4 on a stressed word (BOLD, VIRAL, NO). Picture early is the safe side: sound early is noticed from about 45 ms, sound late only from about 125 ms (ITU-R BT.1359).
- Every shape holds 2 frames at least; a shorter one merges into its stronger neighbour.
- M, B, P always shut, 2 frames, even if the vowels beside them lose time. This matters more than any vowel.
- Not every phoneme: small ones are dropped. Gaps under 0.25 s inside a line hold A or B; rest only on a real pause; back to rest within 3 frames of the line's end.
- Shapes swap, they are not blended.
- The loudest syllable of a phrase: a head nod of 2–4° and a little more jaw, eased over 3–4 frames.

## 3. Where the timings come from

1. **The repo's method** (`tg_visemes.py`, from `day1_visemes.py`; lessons 85, 256): the line's phonemes from Kokoro's own phonemizer, spread over the take's voiced span (from its loudness), vowels given more time, every m/b/p and f/v kept as a drawing, sampled on the 12 fps drawing grid. Measured takes, never typed times.
2. Rhubarb Lip Sync (MIT, command line, `--dialogFile`) where a line's spread is visibly off: it finds each sound in the audio instead of spreading them evenly. Not yet tried in this repo.
3. The loudness envelope alone, for background characters only. On top of the letters of 1 it is for everybody: each open mouth is drawn 0.55–1.27 times its height by the loudness of that frame, a closed one is never scaled (E08, lesson 340: M3 from 3 to 9 lines of 10, no bob).
4. **The timings belong to the finished take.** A voice lowered by resampling gets longer (four semitones: 1.26 times): time the mouths after it, or stretch them by the same factor. Check every line: the last open mouth against the last loud frame (lesson 340).

The 2-frame lead in section 2 is new to this repo (the old films placed mouths on the voiced span itself): try it on one bar's motion test before it becomes the rule.

## 3b. A talking clip under our voice (29 Dec, lesson 325)

A generated clip speaks the line with its own voice and timing. Keep our voice and re-time the clip's pictures:

1. In the prompt the character says **our exact words**, so both recordings hold the same sounds.
2. `python3 tools/clip_lips.py OURS.wav CLIP.mp4 --clip <start>,<end>` gives the table "at second u of our line show second c of the clip"; the film reads it with `np.interp`.
3. `--check "<table>"` on what the film uses: 60 ms on average, 150 ms at worst. An even stretch from the first word to the last is not enough: *Anonymous* was 0.39 s off that way.
4. The table may slow the clip to about a third and speed it up 2.5 times, no more: beyond that the head and hands move strangely. Then order the line again.
5. It measures timing, not looks, and it is not a listen: Tomas judges the lips with the sound on.

## 3c. A clip's own mouths, one per sound (30 Dec, lesson 333)

When the clip says other words, or its mouths are wrong for ours, keep its body and change only the mouth:

1. A letter for every film frame of the line (`SAY`), from the phoneme times and the sound: hiss, hum, burst, silence.
2. For each letter one frame of the same character's clip in the same mood (`LIB`); for a held vowel two to seven neighbouring frames (`RUN`): it opens, holds, closes.
3. Only the mouth is taken, laid by the nose. The patch is as big as the widest mouth it has to cover, clear of the chin line and the nose.
4. Lips shut on m, b, p, and in every frame without a line (`hush`).

Code: `uptimez/season-2/episodes/inserts/word-of-mouth/wom_04_mouths.py`.

## 4. Checking

- `tools/motion_gate.py --voice t0,t1,x,y,w,h` per line: the mouth box changes in 60 % of the line's frames or more.
- At 12–15 doubled drawings a second that cannot be met (about 50 % at best). Draw the spoken parts at 30 a second and leave the rest: `spoken()` in `uptimez/src/ps_talk10.py`, used by `ps_master10.py` (lesson 326).
- Mute test: it reads as speech, not flapping.

## 4b. The grid, before any draft goes out (30 Dec, lesson 333)

The gate says that a mouth moves, not that it speaks. One sheet per character: every frame of every line plus two before and five after, cut to the mouth, numbered, with a loudness bar under it. Look for: an open mouth over an empty bar, m, b, p that are not shut, one shape held over several bars, a shadow of the old mouth. Tool: `python3 tools/mouth_grid.py`.
The 60 % is judged on the film's own frame rate: 30 fps made from 24 costs about a fifth of it.

## Where this was learned

Lesson 285. Rhubarb Lip Sync (https://github.com/DanielSWolf/rhubarb-lip-sync); Escape Studios Animation Blog, "Lipsync - Two Frames Ahead of the Audio" (https://escapestudiosanimation.blogspot.com/2022/04/lipsync-two-frames-ahead-of-audio.html); Aneja and Li, Adobe Research (https://arxiv.org/pdf/1910.08685).
