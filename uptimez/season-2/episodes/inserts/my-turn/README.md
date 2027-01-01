# *My Turn*: Ruby has Don on her show, and Mr. Vale wants a star of his own

Vale, jealous in front of the TV, charges Dad per tap of his finger. Dad pays for Sofía and gets Don: with every payment Don grows on the screen, until he comes out of it and the film starts again. 54 beats of 94 BPM, 1034 frames, 34.47 s, 1080x1920, 30 fps, a seamless loop.

**State, 1 Jan 2027:** `My_Turn_FINAL_1080.mp4` is made (not in git). Cover C, MY TURN, picked by Tomas on 31 Dec. Waiting for him: a listen with the sound on, the texts in [`my-turn-release.md`](my-turn-release.md), a private YouTube test for a claim on the song.

Lessons: [338](../../../../../docs/lessons.md).

| s | Shot | Code in `film_v1.py` |
|---|---|---|
| 0:00 | Don sings, Ruby sways | `s_open`, `opening` |
| 0:02.6 | Vale in front of the TV | `s_vale` |
| 0:03.8 | "What's your secret, Don?" "I sing." "People sign and get mentioned." | `s_asks`, `s_don` |
| 0:08.9 | "Mr. Vale, this one's for you."; the two dance | `s_foryou`, `s_duo` |
| 0:14 | Vale's finger finds the beat; Sofía; Dad with his cash | `vale_taps` (canon), `s_sofia`, `s_money` |
| 0:16 | "That's supposed to be me." "Stars are expensive, Sofía." "My turn." | `s_two`, `s_turn` |
| 0:21.7 | "How much for Sofía?" "You pay per tap." | `s_dad`, `s_pay` |
| 0:25.5 | tap, pay; tap, pay; Don grows on the TV | `s_pile`, `don_width` |
| 0:28 | Dad's smoke: Vale coughs, his hand hits the table, Dad pays the most | `s_cough`, `s_slam`, `bank` |
| 0:30.6 | "I said Sofía."; one more tap; Don out of the TV = 0:00 | `s_end`, `pull_out` |

## Rebuild

    export UPTIMEZ_CANON=<uptimez checkout> BUGS_FILM=<bugs-baby/film with mz/> SONG=<Bugs.mp3> DUO=.. CASH=.. GROW=.. CIGAR=..
    mkdir -p /tmp/mt/f
    python3 film_v1.py film out.mp4              # all shots, one at a time; add shot names to redraw only those, "none" for sound only
    python3 film_v1.py sheet check.png 0 15 28   # single frames
    python3 cover_v1.py C

`MUTE=1` draws without words, for a mute test. **Not proven:** a build from a clean folder. The defaults still point into the session (`/tmp/mt`, `/mnt/user-data/uploads`), so set every variable.

| Not in git | What | md5 |
|---|---|---|
| `SONG` | Bugs.mp3 | ab6b1d3e47ff499dec2bcc51dc1c4545 |
| `DUO` | Don sings, Ruby sways, on green | 5b6aef51dee82a97b2352c66f1079857 |
| `CASH` | Dad_Cash_Perziura.mp4: Dad presses the cash | c4383e101d1c64b3833bdcbab4fd110e |
| `GROW` | Dad_Cash_Growth.mp4: the stack grows, 1, 4, 7, 13 bundles | 8e1557b75dbc26df30fb8497205a3c42 |
| `CIGAR` | Dad counts and smokes | d004c0af95b2ee4fb2e8a79a3611adde |
| `BUGS_FILM/mz/` | 108 pictures of Don's face, from `Don_Mirror_Zoom_Bugs_Bugs_Baybe.mp4` | e05d7a5ca9a0d13650eb8782dfb4e10b |

## Files

`film_v1.py` the film · `ending_v2.py`, `flow3_stills_v1.py`, `stills_v1.py`, `don_sings.py`, `voices_v1.py` are loaded by it or made its voices · `cover_v1.py` covers A, B, C · `voices/` the ten lines of the film and a few unused takes · `gemini-orders/` what Tomas was asked to generate. Older steps, kept as history: `opening_stills_v1.py`, `key_v1.py`, `key_v2.py`, `green_*_v1.py`, `ending_v1.py`, `art/`, `stills/`.

## Could be reused (not in REUSABLES.md: Tomas has not said yes)

His clips of Dad (cash, growing stack, cigar) and of Don with Ruby; `bank(n)` a stack of 1 to 29 bundles; `fumes(k)` smoke alone; `tv(im, t, cx, cy, k)` Don who grows on a TV; `pull_out(t)` the loop through a face; `badge` the FIND sticker on Ruby.

## Rules Tomas set here

- Don and Ruby open the film: they are the stars. No big finger at the start.
- No wine glass gag. Dad and Vale are the same scale in one frame.
- Don's line: "I sing." (pause) "People sign and get mentioned." Ruby wears the FIND sticker.
