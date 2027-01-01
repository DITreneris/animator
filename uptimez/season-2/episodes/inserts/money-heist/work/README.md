# Handover: the money heist, films 2 to 5 (1 Jan 2027, 21:30)

Film 1, *We're Closed*, is finished: [`../01-were-closed/`](../01-were-closed/README.md). The night club as a kit: [`location-pack/club/`](../../../../location-pack/club/README.md). This folder is the working folder of films 2 to 5.

**Read first:** `doc/procesas.md` (matrix: what is done, rules, state of every prop) and `doc/kadrai.md` (stills, decisions, audits), both Lithuanian. The full story with all of Tomas's decisions is in the claude.ai project "Visualizer", doc `claude/pinigu-vagyste-brief-v1.md`; it is not copied here. Newest text wins; the table in `../README.md` is the current order.

## State
| Film | Folder | State | Next |
|---|---|---|---|
| 2 *Going Up* | `serijos/s2` | moving draft v5, 27.6 s, 540, sound: `serijos/siusti/Going_Up_juodrastis_v5.mp4` | Tomas has not commented yet; then the mute test, motion gate, 1080, cover, texts |
| 4 *Going Down* | `serijos/s4` | stills v4 accepted (audit 8.6, GREENLIGHT: do not redraw them); moving draft v1, 23.1 s, 540, sound: `serijos/siusti/Going_Down_juodrastis_v1.mp4` | Tomas's notes in one wave; then the same |
| 3 *One Sip* | `serijos/s3` | old board v1 only (`build.py`, `kadrai.png`, `lentele.md`); older stills in `ep4/` | stills v2. Must end with the bag on Cain's sill and the rope in Pam's fist, scissors in the same hand as in film 4 |
| 5 *Not Mine* | `serijos/s5` | old board v1 only | stills v2. Opens with Mr. Mustard cleaning his pistol; a shot goes off into a street lamp, his cap jumps, all empty windows go dark, nobody is hurt; "Who saw this?" / Filipe "Me." Street lamp still to be drawn |

Shown 1, 2, 3, 4, 5; made 2, 4, 3, 5.

**Open with Tomas**
- Filipe's "Safe?" in film 4 is a stand-in voice. Runway, same voice as "Perfetto." (Domenico), about 1 credit: asked, not answered.
- "Me." for film 5, about 1 credit: agreed, not recorded.
- Nobody but Tomas can judge the sound; Claude only measured it (both drafts about -16.5 LUFS).

**Not done on films 2 and 4:** cold mute test, `tools/motion_gate.py`, 1080 render.

## Rebuild
    bash setup.sh                                   # links /home/claude/ag/heist and /home/claude/animator to this checkout
    cd serijos/s4
    python3 gd_film.py /tmp/sheet.png 0.9,2.6,14.95   # single moments
    OW=540 python3 gd_film.py /tmp/a.mkv 0-346        # picture, frames a to b (693 in all); OW=1080 for the final
    python3 gd_garsas.py /tmp/g.wav                   # sound
    cd ../s2
    OW=540 python3 film.py /tmp/b.mkv 0-414           # 828 frames in all
    python3 garsas.py /tmp/g2.wav
Render in two halves (about 7 GB of memory). `gd_garsas.py` and both sound scripts take their music and effects from `uptimez/src` and load Kokoro from `KOKORO_DIR`.

**Proven (1 Jan):** both drafts built from a clean checkout of this branch are frame for frame and sample for sample the same as the working folder's. `PYTHONDONTWRITEBYTECODE=1` keeps the tree clean. The separate stills `st*/`, scratch and the unused frames of the clips were left out on purpose; the clips are all here.

## Where things are
| Path | What |
|---|---|
| `serijos/s2/film.py`, `laikas.py`, `garsas.py` | film 2: picture, timing, sound. `film_v1` to `film_v7`, `laikas_v*`, `garsas_v*` are earlier versions |
| `serijos/s4/gd_film.py`, `gd_garsas.py` | film 4: picture (times in `T`, lines in `LINES`), sound. `gd_v2` to `gd_v4` are the stills it imports |
| `serijos/s2/lapas`, `serijos/s4/lapas` | cut pose cells `fk_*`: Filipe, Cain, Otto, Mr. Mustard (201 to 218) |
| `serijos/s2/rankos`, `serijos/s2/ieina`, `serijos/s4/mustard` | Tomas's clips and the keyed frames the films use |
| `namas/H` | the house with 15 windows and the lift (`going_up.py`), empty sets, Cain, Pam, Suzan poses |
| `namas/G/kambariai` | 25 empty rooms; `namas/B/picks` characters for the windows |
| `ep4` | Pam, Ruby, bag, Don's car, rope helpers (`lib4.py`), older *One Sip* stills |
| `ep1` | film 1's modules and sheets that the house code imports; the film itself is built in `../01-were-closed/` |

## Rules Tomas repeated
- Short Lithuanian answers. Stills before motion. 1080, commit, push and merge only on his word. No Runway credits without his yes and the price.
- Look for what we already have before drawing. Rope poses only from the sheets `virve`, `virve_sonas`, `krenta`.
- One thing moves at a time, only the active window is bright. A new drawing every second frame; code never bends a figure. No camera shake, no swaying, no arm waving.
- Ruby only for her own joke, and she never notices. Nobody says "Dad" or "club". Dad never smiles, Pam never gets to drink, nobody is hurt. No open lion badge before film 5.
- Every object: where is it, who holds it, what moves it, where does it end. One cut = two ends. Who landed on the bonnet stays there.
- Phone zones at 1080x1920: nothing that matters above 190, below 1440, or at x over 940 between 760 and 1720. Bubbles at least 43 px.
