# Season 2 · Episode 01 · *Breaking* — concept v1 (20 Dec 2026)

Paper only, nothing drawn. Built from `season-2-concept-v3.md` (D16–D20, the row for 01, §3 the engine), the prequel
*HERO SAVES TWO* (`season-2/ruby-tv/`, approved v2.8), the locked split sets (`season-2/split/`), STORYLINE §"Season 2
opens", and `uptimez/CLAUDE.md` (G0–G2). **Decided** rows quote Tomas's picks; everything else is a **draft** for the
grill.

## 0. What is already decided

| Source | Decision |
|---|---|
| D20 | At the building's door Ruby reports the explosion (E17's blast as her footage) and interviews the Client; their romance starts. At the end she says on air that Don died, while the restored Don walks in behind them and waves |
| D16 | Ruby's love for the Client is for the ratings; she is drawn to **men who repair cars** (he owns ten garages); Don fascinates her like a rare insect |
| D17 | GOOD MORNING, RUBY!; the LIVE light is a comic switch (ON AIR smile / OFF AIR face) |
| D19 | Recaps are her broadcasts, 2–3 s, after the 0:01 joke |
| STORYLINE | Season 2 opens: the Client runs the office; the robot restores Don **from backup** (*Saved to Cloud*); Don comes back at the bottom. *How* he was restored is shown in E02 (RISEN, RESTORED on the robot's screen), not here |
| Prequel | *HERO SAVES TWO* ends on Don's portrait with MISSING and Ruby's "Now the weather". E01 is the next morning |
| Gates | First joke physical by 0:01; works on mute; status moves; the image loops while the story advances; Ruby in the episode (season gate) |

## 1. In one line (draft)

Live at the blown-up building, Ruby turns the Client's rescue into a love story and the missing CEO into a tragedy — and
the tragedy walks out of the door behind her, clean, and waves at the camera.

## 2. G0 · series check (draft)

| | |
|---|---|
| Two wants that collide | **Ruby** wants a tragedy for the ratings (a dead CEO, a heroic survivor); **Don** wants to be seen (he is back, and nobody is looking) |
| One comic mechanism | **The live shot cannot stop.** Ruby keeps the ON AIR smile and her script while the picture behind her contradicts it. The viewer sees what she doesn't |
| The iconic image | Ruby, mic up, sad face for "our CEO is dead" — and over her shoulder Don, spotless in the sooty doorway, waving at the lens |
| The loop | Ends on Don waving; a second sooty blind comes down from the 6th floor onto him; cut to frame 0, the blind falling into Ruby's shot |
| Status moves | The Client: survivor → hero on air → Ruby's date. Ruby: reporter → in love (for ratings). Don: dead on air → alive, unseen. Pam (if in): hero of the prequel → nobody asks her |
| 0:01, physical | (draft, from the season row) a sooty window blind drops from the 6th floor; Ruby, still smiling, catches it on her mic without looking up |

## 3. Beats (draft, about 40–45 s, 9:16)

| # | Time | What we see | Line (draft) |
|---|---|---|---|
| 1 | 0:00–0:02 | **0:01 joke.** Street at the building's door, morning. A sooty blind drops into frame; Ruby catches it on her mic, smile unbroken, flicks it away. LIVE on | — |
| 2 | 0:02–0:05 | **Recap (D19)**: her inset, the E17 blast footage, the 6th-floor window black with soot | Ruby: "Good morning! Yesterday, UptimeZ… exploded." |
| 3 | 0:05–0:12 | **The survivor.** The Client, bandage on one finger, tries to slip past; she plants herself in his way with the mic | Ruby: "You walked out of the smoke!" · Client: "Pam walked me out." |
| 4 | 0:12–0:20 | **The spark.** Her mic dies (soot in it). The Client takes it, unscrews it, blows the soot out, clicks it shut: works. She sees **a man who repairs things** — her OFF AIR face melts for a beat, then ON AIR again, closer to him | Ruby (to camera): "A hero. *And* handy." |
| 5 | 0:20–0:28 | **The tragedy.** She turns to the camera, SADLY face (library R05). On her inset, Don's portrait with MISSING → DECEASED | Ruby: "Sadly, the man who led UptimeZ… is no longer with us." |
| 6 | 0:28–0:36 | **The reveal.** Behind them the building's door opens. Don steps out, clean, new suit, not a speck of soot, a coffee in hand. He sees the camera, smiles, **waves**. Ruby and the Client do not turn | Ruby: "We will never see him again." |
| 7 | 0:36–0:42 | **The loop.** Don keeps waving, looks up: a second blind drops onto him. Cut to frame 0 | — |

Draft optional cut-in (if the split asset is used, O-E1-4): 2 s of the hall split, staff watching; **Pam** in front of
the TV sees Don wave behind Ruby; her mug drops. The first use of the locked split D in the season.

## 4. G1 · protect list (draft)

1. The 0:01 blind on the mic, smile unbroken.
2. The Client fixes her mic: the romance starts on a repair, not a look (D16).
3. Ruby's sad face for "he's dead" — the same SADLY beat the prequel built.
4. Don clean and waving in the sooty doorway, unseen by both.
5. The second blind on Don closes the loop.

## 5. Cast, sets, props (reuse first)

| Need | Reuse | State |
|---|---|---|
| Ruby | `src/host_s2.py` v2, `characters/ruby_library/` (R01 smile, R05 SADLY, mic hand R09/R16), BLINK/TALK opt-in | built |
| The Client | canon rig; hands **Gemini** K1 (`ctm_big_hands`), a new paint for "fixes the mic" | the repair needs a new Gemini pose (row to add) |
| Don | canon rig; the wave is a hand job (row in `rules-hands-and-phones.md` to check or add) | check canon |
| Pam (optional) | split hall D, her mark | built (split) |
| The street door | *Coming to the Meeting* building set (street S3, the door) | built; soot on the 6th-floor window = E17's look |
| The blind | the canon Venetian blind (`ps_set._cord`, The Double Agent's office) as a falling, sooty prop | **new prop state: prop sheet first** |
| Her inset | the hero film's screen layer (`ruby_tv_hero_lib.screen_layer`), MISSING → DECEASED band | built (MISSING); DECEASED is one word |
| E17 footage | *The Big Bang*'s blast frames | blocked: E17's last frame not locked (concept v3 §6) |

## 6. Open, for the grill (in order: what others depend on first)

| # | Question | Options (draft) |
|---|---|---|
| E1-1 | **How is the episode shot?** | A · all of it is Ruby's live broadcast (LIVE band, her camera) · B · a film camera on the street with her broadcast in inserts · C · her broadcast, with one cut to the hall split (Pam sees Don) |
| E1-2 | **Who sees Don at the end?** | A · nobody: the viewer alone (the mechanism stays clean) · B · Pam, on the office TV (C above) · C · the cameraman: the shot drifts to Don, Ruby drags it back |
| E1-3 | **The romance spark** | A · he fixes her dead mic · B · he wipes soot off her lens · C · he catches the second blind for her |
| E1-4 | **The 0:01 joke** | A · the blind on her mic (season draft) · B · the blind lands on the Client's head, she keeps interviewing · C · something else |
| E1-5 | **How is Don's return read on mute?** | A · clean against everything sooty, coffee in hand · B · plus a small "loading" spinner / RESTORED tag on his badge (E02 explains) · C · plus the Cloud's sneeze off-screen (*Saved to Cloud*) |
| E1-6 | **Length** | about 40–45 s / up to 60 s |
| E1-7 | **The Client's state** | a bandage on one finger and soot / spotless (Pam saved him) / his garage overalls |

## 7. Next

1. `/grill-me` on §6, one question at a time.
2. Then G2: the shot list (action + reaction per beat, size, eyeline) on the building set, and the prop sheet of the
   sooty blind.
3. Stills (PNG) before any render.
