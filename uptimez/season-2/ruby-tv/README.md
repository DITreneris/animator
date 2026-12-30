# Ruby TV: *Good Morning, Ruby!* as its own shorts

Tomas, 23 Dec 19:42: "now we separate Ruby TV into a new path, two episodes: one where she advertises Otto, one where she interviews Suzan." Branch `uptimez-s2-ruby-tv`, cut from `uptimez-s2-wom-00` (it needs Suzan, the Cain ad and the kiosk work from there).

**What makes it Ruby TV, not Word of Mouth:** we never leave the broadcast. No phone calls, no Vale, no bubbles: the show's header, the LIVE lamp, captions. Word of Mouth shows how an ad is made; Ruby TV is what goes on air. A Word of Mouth film may show a second of it on a TV.

| Folder | Film | State |
|---|---|---|
| `01-otto/` | Dr. Otto's commercial, a pharma-ad satire, 23.9 s | **film approved 25 Dec** (`film/`, `build.sh`); cover A *HELP.* (`covers/cover_otto_A_v2.png`); text `otto-release.md` |
| `02-suzan/` | *How to Be a Politician's Wife*, 29.8 s | **film approved 24 Dec** (`film/`, `build.sh`); cover A *SMILE!* (`covers/cover_suzan_A_v2.png`) |
| `03-dad/` | *LOST COUNT*: Ruby interviews Dad in the Golden Lion, 19.5 s, a seamless loop | **film approved 26 Dec, v2 27 Dec** (one hand on the microphone, `build.sh`); cover C *WHOSE MONEY?* (`covers/cover_dad_C_v2.png`); text `lost-count-release.md` |
| `04-door/` | *WHAT DOOR?*: Ruby's live ad for the Golden Lion, with Benny, 20.7 s | **film approved 27 Dec** (`build.sh`); cover B *NOT MY BIRTHDAY* (`covers/cover_door_B_v1.png`); text `what-door-release.md` |
| `05-alpha/` | *Every Alpha Male Has a Mom*: Ruby interviews Mom, 20.5 s | **film approved 27 Dec** (`film/build.sh`); cover *ALPHA MAN* (`covers/cover_alpha_v2.png`); text `alpha-release.md` |
| `06-debate/` | *The Debate*: politician Mike Cain says yes to everything, his wig jumps when he lies, 28.9 s, a loop | **final sent 27 Dec** (`draft.py`); cover *LOWER TAXES? YES.* (`covers/cover_debate_v2.png`); plays after *Follow the Money* |
| `07-mom-leaving/` | *Mom Is Leaving*: guards carry Mom out of the show, she is back every time, 24.1 s, a loop | **film approved 30 Dec** (`build.sh`); cover A *I'M NOT LEAVING!* (`covers/cover_mom_leaving_A.png`); text `mom-leaving-release.md` |
| `ruby_tv_hero_*`, `ruby_tv_bigbang_*` | the older Ruby TV: the Big Bang, *Hero Saves Two* | unchanged |

**Reusable:** the shelf is [`../runway/reusable/README.md`](../runway/reusable/README.md): look there before drawing or ordering anything.

**Release texts:** `01-otto/otto-release.md`, `03-dad/lost-count-release.md`, `04-door/what-door-release.md`, `05-alpha/alpha-release.md`, `06-debate/the-debate-release.md`, `07-mom-leaving/mom-leaving-release.md`.

**Next:** *Now the Weather*, *Nothing*.

`tv_kit.py`: the shared frame (header, LIVE, Ruby with her studio, captions, name strip, board sheet).

**Captions:** not `tv_kit.cap`. The approved films use `02-suzan/film/ruby_tv_1_2_boards_v4.py` `cap` (cream card, red bar, Inter bold 52, foot at y 1436); the host never has a name, the guest has one in film 2 and none in film 3. App zones: `src/speech_gate.py` (`SAFE`, `RAIL`) and `CLAUDE.md` G3 (lesson 315); ready to call from [`live-captions`](../runway/reusable/live-captions/).
