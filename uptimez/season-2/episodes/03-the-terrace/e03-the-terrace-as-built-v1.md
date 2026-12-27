# E03 *The Terrace*: as built (v8, 34 s, approved by Tomas 27 Dec 2026)

A date for two, live on Ruby's show. Sofía comes with a contract, loses to Ruby's card, spills the wine, is stained back, and still gets the signature. On air everybody smiles, whatever happens.

| Time | Shot | What happens | Line |
|---|---|---|---|
| 0:00 | 1, 2, lens | Ruby pours over the Client's hand; he sees the camera and grins | CLIENT Perfect. |
| 0:03 | dive, date | the terrace from above; the two of them | |
| 0:05 | enter | Sofía walks in, the folder lands on his dinner | SOFÍA Am I interrupting? |
| 0:07 | sit, flirt, busy | she wants work, then him | SOFÍA Just one signature, boss. / Or dinner. · CLIENT I'm busy. |
| 0:11 | 4, ins, 5 | Ruby's card VALE ADS knocks the folder away | RUBY Sign my friend instead. |
| 0:14 | 6, 8, 8b | the napkin is ready, the spoon, the wine on Ruby | SOFÍA Oops. |
| 0:18 | drop, 9, 10 | Dad sees it on TV and stops counting | DAD I'm paying her. |
| 0:20 | off | LIVE goes out: Ruby's smile falls. LIVE on: it is back. Sofía does not see it (until E15) | |
| 0:23 | 12, 13, 14, trio | the thanks, the hug, the napkin on the white blouse; all three stained and smiling | RUBY How thoughtful. |
| 0:29 | sign, leave | he signs without looking, his eyes on Ruby; Sofía leaves happy | CLIENT Anything for you. · SOFÍA Best date ever! |
| 0:32 | 16 | he holds out the glass, she pours beside it: the loop | |

## Rebuild

```
export E02_CUT=<E02_juodrastis_v13.mp4> KOKORO_DIR=<kokoro models>
python3 e03_film_v8.py /tmp/e/f
LIM=0.62 LIFT=-11.8 sh build_v1.sh e03_film_v8.py e03_sound_v8.py /tmp/e 34 out.mp4
python3 cover_e03_v2.py
```

`e03_film_v8.py` imports v7, v6 ... v1: none of them may be deleted. The code still reads a few files from fixed places outside the repo. On a new machine, first:

| Copy | To |
|---|---|
| `build-inputs/{5b_1,5b_2,5b_3,6a_on,n2b,n3c,n7b}.png` | `/tmp/e03w/parts/` |
| `build-inputs/9b.png` | `/home/claude/ag/out/e03/frames_v3/` |
| `build-inputs/e03_start_napkin_hug.png` and Tomas's four Gemini clips `pour_take1`, `spoon_take1`, `e03_napkin_take1`, `e03_hug_take1` (.mp4, not in git: he has the originals) | `/home/claude/ag/out/e03/gemini_video/` |

Checks: `tools/loop_gate.py`, `tools/motion_gate.py` with a `--voice` box per line, `e03_hair_gate_v7.py`.

## Reusable

- `../../fx/terrace/`: wine-pour, wine-splash, spoon-on-glass, folder-slap, high-heels-on-wood, pen-signature (Runway).
- `../../music-bank/terrace/`: the film's bolero, and an accordion waltz not used yet.
- `e03_dolls_v5.py` (`figure`: a person cut from a painting), `e03_film_v6.py` (`talk`: lips on a painted face), `cover_e03_v1.py` (`matte`: people without the evening set).
- `voices/`: all lines, dry. Sofía `af_bella`, Ruby `af_sarah`, the Client `am_fenrir` −4 semitones.

Not done: a person who has not seen the film. In the close-ups at 0:12–0:14 and 0:16 the plates are out of sight.
