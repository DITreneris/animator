# Season 2 voice bank

Picked lines, voiced once and chosen by how they survive **the mix**, kept for reuse in later films.

- `voice_bank.get(who, text)`: the kept take, or `None`. Ask the bank before voicing a line again.
- `python3 voice_bank.py <who> "<text>" --gives "a|b|c" --ctx "<cue text>:<cue who>" --after <s to the next line> [--line <E01 id>]`
  tries every give at three tempi (1.0, 1.06, 0.95) and scores each take:
  - **alone /6**: after its cue, and with 0.6 s of silence after it (CLAUDE.md "pocketer");
  - **mix /9**: under the show's bed ducked as in the mix, three offsets, cut like the mix check;
  - **film /3** (with `--line`): heard in the film's own mix in that line's place (`e01_sound.in_mix`). It ranks first.
- `index.json`: who, text, give, tempo, the three scores, length, cue.

Why: in E01 (21 Dec) "Not now.", "Keep it there." and "Better." were 6/6 alone and 0–2/3 in the mix, and any small mix change flipped the speech gate. The generic mix probe scored 9/9 on takes the film then heard 0–1/3, so a film's own mix is the probe that decides.

Known gap: `in_mix` hears the mix before the limiter, loudnorm and AAC. "Not now." scored 3/3 there and 1–2/3 in the mastered file.
