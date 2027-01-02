# The money heist, films 2 to 5: working folder (2 Jan 2027)

All five films are finished. Film 1, *We're Closed*: [`../01-were-closed/`](../01-were-closed/README.md). The night club as a kit: [`location-pack/club/`](../../../../location-pack/club/README.md).

**Read first:** `doc/procesas.md` (log of every step, rules, lessons; Lithuanian). The full story with all of Tomas's decisions is in the claude.ai project "Visualizer", doc `claude/pinigu-vagyste-brief-v1.md`; it is not copied here.

## State
| Film | Length | Picture | Sound | Cover, texts |
|---|---|---|---|---|
| 2 *Going Up* | 20.3 s, 609 frames | `serijos/patikra_2/v17/film17.py` | `garsas17.py` | texts are drafts, `serijos/bendri/tekstai_2-5.md` |
| 3 *One Sip* | 17.2 s, 515 frames | `serijos/s3/v15/os15_film.py` | `os15_garsas.py` | `serijos/virseliai/One_Sip_A.png`, `one_sip_release.md` |
| 4 *Going Down* | 19.6 s, 588 frames | `serijos/patikra_4/v14/gd14_film.py` | `gd14_garsas.py` | drafts |
| 5 *Not Mine* | 21.9 s, 658 frames | `serijos/s5/v16/nm16_film.py` | `garsas.sh` -> `nm16.wav` | drafts |

Each film file imports its earlier versions, so the older `v*` folders here are part of the build. Folders and files no finished film reads were left out. The mp4s are not in git.

**Checked:** `tools/animation_check.py` gives no FAIL on any of the four (real cuts, `--loop`, a voice box per line). The snip (*One Sip*, *Going Down*) and the landing on the car are declared as impacts in `planai_smugis.json`; without them F2 names exactly those places. Two cold viewers each told back 7 to 8 beats of 7 to 8 (before the two last fixes in *One Sip* 7.3-8.0 s and the club television in *Not Mine* 17.7 s).
**Not checked by Claude:** the sound was measured, never heard.
**Known, drawings are missing:** Cain letting go of Filipe's hand, Otto lowering the drill, Cain in three-quarter view, Ruby lowering the lipstick.

## Rebuild
    bash setup.sh                                  # links /home/claude/ag/heist and /home/claude/animator to this checkout
    cd serijos/vartai
    bash film.sh gu /tmp/gu.mp4                    # gu, os, gd or nm: sound, picture in two halves, mux; 2 to 4 minutes, about 7 GB of memory
    bash ../s5/v16/garsas.sh                       # only if the sound of Not Mine changes
    python3 render.py os /tmp/a.mkv 218-240        # a span of frames

**Proven (2 Jan):** built from this checkout alone, *One Sip*, *Going Down* and *Not Mine* have the same picture and sound, bit for bit, as the delivered files; *Going Up* has the same sound, its picture differs by at most 52 dB PSNR, which is not visible.

## Where things are
| Path | What |
|---|---|
| `serijos/vartai` | build (`film.sh`, `render.py`, `po.py`) and checks (`suoliai.py` jumps, `balsai.py` every line through Whisper, `gu_check.sh`; *Not Mine*: `s5/v16/patikra.sh`) |
| `serijos/nauji`, `nauji/src` | the drawings Tomas ordered on 2 Jan, and the sheets they are cut from (`iskirpti*.py`) |
| `garsai`, `serijos/bendri/misa.py` | bought voices and effects, the bolero theme, the shared mix |
| `serijos/s2`, `serijos/s4` | the first drafts of films 2 and 4, which the finished ones still import |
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
