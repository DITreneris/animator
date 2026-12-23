# E02 *Risen* · the handoff from E01 *Breaking* (21 Dec 2026)

Plan v3 §3 / plan v4 step 2. E01 is released and frozen (tag `uptimez-s2e01-v1`): E02 takes these **as built**, from
`episodes/01-breaking/e01-breaking-production-v1.md` (§8 the locked assets, §9 the release), not from the plans.

| Item | E02 takes | From (E01, as built) | Note for E02 |
|---|---|---|---|
| **Don** (restored) | his look and three poses STAND, WAVE, OPEN | `e01_office_don.py`, `split/gemini/e01_don_*` | Gemini keys on our frames; a code rig does not exist yet (plan v4 step 4) |
| **Sofía S2** | her S2 look (D30) | `split/gemini/e01_hall_sofia_s2_gemini_v1.png`, `e01_hall.py` | a Gemini still only; her smirk was pasted on our frame (4a). Open: the SOFÍA badge letters (code) |
| **Ruby** | **the P5 Ruby on every screen**; P3a-c kept for E02 on | script v2 decision D; `characters/ruby_library*` | her real smile (8e) is a Gemini face colour-matched with `split/gemini_match.py` |
| **The studio** | DOWNTIME re-dress, the P5 master | E01 beats 1-3, `runway/e01_*_key_gemini_v1.png` | foam states 1-3 exist (E01's opening) |
| **Ruby's studio screen** | the broadcast graphics: BREAKING NEWS, MISSING → DECEASED, DON · CEO | `e01_screen.py` | E02's interview runs on the same screen kit; one picture depth: TVs carry a broadcast cut (`e01_board.broadcast`) |
| **The CEO office** | Don left, **the Client centre in the brown chair**, Father right; the CEO card, the call cam | `e01_office_props.py` (sheet v2), `e01_office_don.py` | the state E02 opens in. Father looks up at the TV with `dh_cast.FATHER_LID` (opt-in) + `FATHER_LOOK` |
| **The hall** | split D with the robot's heart screen and the mug | `e01_hall.py` | open: the "RUBY LOOKS AMAZING TODAY" strip on the TVs (replaced when screens are composited) |
| **Lines** | L3 "You're welcome." (Don, picked in E01) | script v2 line 7 | E02 uses the bank lines; L6, L13 not used by E01: still free |
| **Voices** | three kept takes: Father "Not now.", "Better."; the Client "Keep it there." | `voice-bank/` | ask the bank before voicing; speech is judged in E02's own mix |
| **Music** | E01 ran under "Good Morning Ruby" news theme A (Tomas's pick, 20 Dec) | `e01_sound.py` `MUSIC` | **the file is not in the repo**: `e01_sound.py` reads it from an old upload path. Upload it again and it goes into `music-bank/` (also keeps E01 rebuildable) |
| **Bubbles** | live lines in the show's caption; video lines `below` | rules-bubbles, lesson 303 | E02's interview is live: the caption rule applies |
| **Cover** | the template | `cover_e01_v2.py` | open in E01: Dad's half face in the button rail |
| **Gates** | the scenes gate, the motion gate, speech in the final mix, 3 cold viewers | E01 §9 | the E01 cold test was ~3.5/5 with sound carrying the hall cutaways: E02's board should carry more on mute |

**What E02 adds (concept v4, sheet v2):** A = the interview, with the Perfect Interview inside it (D69); 0:01 the halo
slips and he shifts the chair under it; B = Mom in the hall sees Don alive on the TV: "DONNIE!" (D43, D78). Ruby asks,
never listens (D46).
