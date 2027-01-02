# *We're Closed* (money heist 1)

Filipe hangs on a rope over the card table: "...Per favore?" Dad shoots the sign OPEN, it flips to CLOSED. He runs, finds a door, sighs with relief, picks it, "Perfetto.", and it is the same casino. Door, window, rope, and the shot again. 720 frames, 24.0 s, 1080x1920, 30 fps, a seamless loop.

**State:** closed (Tomas, 1 Jan 2027: "tinka"). `We_Closed_1080_v3.mp4` is not in git (md5 4ce06470ddcbc7f21d63b70d7bb38760); `build.sh` makes it. Cover A, ARE YOU OPEN?. Texts: [`were-closed-release.md`](were-closed-release.md). Lesson: [341](../../../../../../docs/lessons.md).

| s | Shot | Code in `film_v13.py` |
|---|---|---|
| 0:00 | the rope, the shot, the flip sign, the pair, the neon | `o_fav`, `s9`, `s12`, `s13`, `s14b` |
| 0:03.9 | the run | `s15` (`run_film_v3.py`, first six cuts) |
| 0:06.0 | he arrives, looks back, "Basta!", puts his hair right | `o_arr` |
| 0:07.6 | picks the lock, "Perfetto.", pushes, falls in | `o_ext`, `o_lock`, `o_perf`, `o_push` (`duru_v6.py`) |
| 0:11.0 | the casino, Dad blinks, the smile dies, "Ciao! Are you open?" "No." | `o_front` to `o_no1` |
| 0:16.6 | the window, "And now?" "No." | `o_win`, `o_no2` |
| 0:19.9 | the rope, he slips, stops over the table | `o_rope`, `o_top`, `o_fav` |

The film is drawn on the old time line (the door first) and rolled: `START` is ten frames before the shot, picture and sound alike.

## Rebuild

    bash build.sh We_Closed_1080.mp4      # about 5 min; OW=540 CRF=17 for a draft
    python3 film_v13.py sheet.png 0,60,186                              # single frames, after setup.sh
    python3 cover_v1.py                                                 # covers A, B, C and the checks sheet

**Proven (1 Jan):** built from a clean checkout of this branch, picture and sound are byte for byte the delivered film.

| In `takes/` | What | md5 |
|---|---|---|
| `v3.mp4` | the street, running, first person (a copy: `clips/street_run.webm`) | 3d3e50cac7769909351e3f0f62c04efc |
| `v6_ieina.mp4` | he opens a door and walks in | 118803aeeb8f1dcd49b25ca2d466cc81 |
| `v8_house_b.mp4` | HOUSE Always WINS | e953adc3f899b336ea0dd913e7d8b0d5 |
| `v9_zenklas.mp4` | the flip sign | c146d826e3b34d4c56fa7bae1caa9b74 |
| `v11_dad_casino.mp4` | Dad shoots, the table panics, with sound | ce7c5a51ab37f8384b0e14f24842738e |
| `dad_shot.mp4` | Dad's shot from the side | 17c141bfc9af2dad08aa6240cd93d0d8 |

## Files
`film_v13.py` the film and its sound; `duru_v6.py` the door in perspective; `f6.py`, `sheets.py`, `window_split.py`, `run_v1.py` cut the pose sheets; the other modules are earlier steps the film still imports. `lapai/`, `begimas/` the sheets; `sveciai/` the guests in full pictures (lossless); `voices/`: Filipe is Domenico (Runway), the guests' screams are Runway (1 Jan), the music is the bolero of *The Terrace*'s bank (Tomas: it stays). `gemini-orders/` what was ordered, with the example pictures. `takes/` all of Tomas's clips, also the unused ones; `boards/` the boards and club sheets he was shown; `sources/` the Dad, noir guest, prop, set and first-person source pictures and the first concept papers. The room, sign, neon, props and guests as a kit: [`location-pack/club/`](../../../../location-pack/club/README.md).

## Known
- The general check (`animation_check`, F2) lists sudden pose changes as jumps: they are the style.
- The second "No." is nearly the same picture as the first; cold viewers took it as a running gag.
- Sound was measured by Claude and listened to only by Tomas.
