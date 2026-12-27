# *Crisis Management* · plan v2 (26 Dec 2026)

Paper only. Replaces `3-crisis-management-v1.md` if picked. **His** = Tomas said it, with the date. Everything else, every line included, is a **proposal**. Paths are from `uptimez/season-2/`; **WoM** = `episodes/inserts/word-of-mouth/`.

## 1. One line, and why now
**Mr. Vale teaches how to stay calm in a crisis while his own ceiling comes down on him, and he answers it with his own clichés.**

- **Slot:** between E06 and E07, after *Toothgate*, before *BAGELS*.
- **Left open before:** *Dr. Otto* ends with plaster on Vale's shoulder; he looks at the ad, pleased, and does not know that the house is falling. *Toothgate* leaves Benny without customers and Vale on the phone to him.
- **Handed on:** Cain's answer "Yes!" to "Did anyone see him?". *The Official Photo* opens on what they saw.
- **His arc (23 Dec):** scandal, a crisis podcast full of clichés, a politician sees it and hires him. **His (24 Dec):** Cain comes back as an old client with a worse problem.

## 2. What the finished films already did: not to be repeated

| Film | What it shows | So here |
|---|---|---|
| *Be My Guest* | "Tell me everything.", the meter at $100 a word, the red button, the guest talking on with an **empty bubble** after the button, a giant mouth on the studio screen, the greeting "Hello. This is Mr. Vale.", the loop through the studio screen | No button, no meter, no muted guest, no greeting, no mouth screen. **v1's step two (the button mutes Benny, he talks with no bubble) was that film's ending: dropped** |
| *A Star for You* | the editing machine, CUT, the falling film, a split-screen call, the loop through a screen | No machine. Cain's call is cut face to face, never split |
| *Get Me This Client*, *Dr. Otto* | the wall cracks and a lump lands on Vale's shoulder (#0); a lump on his shoulder again, a piece bounces off the Client's head, a lump hits the TV (*Dr. Otto*) | **No single lump on anybody.** The first damage is already different (a hill on his hair), the last is the whole ceiling |
| *Ruby TV 1* | the ceiling **lands on** Otto and his grin holds (16.3 s, `ruby-tv/01-otto/film/README.md`) | The ceiling goes **round** Vale. It never touches him: that is the joke |

## 3. The engine
- **Wants:** Vale wants a clean lesson. Benny wants to be forgiven, by everybody. The house wants attention.
- **Mechanism:** the good pupil brings the house down. Benny does step one so well that his forehead shakes the ceiling loose. Each cliché meets a bigger piece of the crisis.
- **Ladder:** a trickle, the neon sign, the microphone, the whole ceiling.
- **Status:** Vale: teacher, then a head in a hole, then hired. Benny: guest, then a cap. Cain: client, then pupil.

**Protect list:** 1. the white hill on black hair by 0:01 · 2. Benny's bow is what brings it down · 3. Vale never looks up until the banknote · 4. the ceiling with a hole exactly his shape · 5. "Did anyone see him?" / "Yes!".

## 4. Shots (about 29.5 s)

| # | s | Size, picture, action | Line | Who sees what | Asset |
|---|---|---|---|---|---|
| 1 | 0-3.2 | **Medium close, Vale alone.** A thin stream of plaster runs from the top edge onto his hair. **By 0:00.8 a white hill stands on it.** At 2.0 it slides forward and stops as a wave over his forehead | VALE "In a crisis..." (pause, it slides) "...stay calm." | He sees us. We see the hill | `location-pack/vale/vale_people_v1.py` (`vale`, `vale_mid`, `vale_open`); hill: code |
| 2 | 3.2-6.4 | **Two-shot.** The screen: **1**. Benny, the proud new pupil (he left *Toothgate* overjoyed), eyes wet with zeal, looks at the hill, then at Vale | VALE "Step one. Be sorry." / BENNY "I'm SO sorry!" | Benny sees the hill. Vale does not | room `location-pack/vale/gemini/30b_podcast_two.jpg`; Benny **40b**, 1 and 3 |
| 3 | 6.4-9.2 | The same. **He bows: forehead on the table, THUD.** The table jumps. Behind them the neon WORD OF MOUTH loses one hook and swings down slanted. Vale's eyes slide to Benny | VALE "Not *that* sorry." | Vale blames Benny, not the ceiling | **40b**, 2; neon: `podcast_back()` in `vale_set_v2.py`, turned by code |
| 4 | 9.2-12.6 | The screen: **2**. Benny comes up, cap crooked, eyes on the ceiling. A lump flattens **his microphone**; the arm droops. Vale to us | BENNY "Your ceiling..." / VALE "Step two." (pause) "No comment." | Benny sees all of it | **40b**, 4; microphone `location-pack/vale/gemini/people/31e_props_A.jpg`; lump `bits()` in `WoM/wom_00_cut_v5.py` |
| 5 | 12.6-16.0 | The screen: **3**. A crack runs down the wall. **A square shadow grows over both.** Benny bows again. Vale straightens for the camera. The ceiling: white | VALE "Step three. Every crisis is..." | Benny sees the shadow and ducks. Vale sees only us | crack `crackle()`, same file; shadow, slab: code, from `ruby-tv/01-otto/film/otto_props.py` (`slab2`, `hole`) |
| 6 | 16.0-19.2 | Dust sinks. **The ceiling lies across the table in one piece. Vale stands up out of a hole that is exactly his shape,** untouched, the white wave still on his head. Beside him only the top of Benny's cap, which moves. Held 0.8 s before the line | VALE "...an opportunity." / BENNY (from the cap) "Still sorry!" | Everybody sees it but Vale | as 5; the cap cut from **40b**, 2 |
| 7 | 19.2-21.2 | Closer. **A hundred floats down** and lands in front of him, on a phone that lights: **5**. He looks at the note. For the first time he looks up | none | He sees money, not damage | the note `bundle()` / the "jammed" note in `props/bag_sheet_v3.py`; `pupils()` in `WoM/wom_01_alive.py`; phone: code |
| 8 | 21.2-23.4 | **The flat, 5th floor. Match cut: the white wave on Vale's head becomes Cain's silver one.** Cain at his table, the phone lying there, beside him an open bag, plaster among the notes. The smile stays, the eyes go up | CAIN "A friend of mine..." (pause) "...took a bag." | Cain sees the ceiling | heads 1 and 2 of `characters/politician/SOT_politician_v2.png` on `turn_03.png`, cut at the table; bag `bag(state="open")`, **its lion turned away**; flat **42a** |
| 9 | 23.4-27.2 | Vale in the hole / Cain / Vale / Cain. The same smile both times. After the second "Yes!" Vale's lids come down | VALE "Is he sorry?" / CAIN "Yes!" / VALE "Did anyone see him?" / CAIN "Yes!" | Vale understands. Cain does not | `WoM/voices_cain/yes1.wav` (0.77 s), `yes2.wav` (0.73 s) |
| 10 | 27.2-29.5 | Vale. Then Cain obeys at once: **he bows, the table jumps, notes and dust fly.** The dust falls out of the bottom of his picture and into the top of the next | VALE "Step one." | | Cain's figure sunk behind the table line by code; dust `dust()` in `WoM/wom_01_board_v4.py` |

**If it runs long:** "Still sorry!" goes first, then the look at the note.

## 5. Frame 0, last frame, loop
- **Frame 0:** Vale from the chest up, hair perfect, eyes on us; the first thread of plaster hangs in the air above him. No ceiling and no sign in the frame. Held 0.4 s.
- **Last frame:** a curtain of white dust, falling, thinning to one thread in the middle.
- **Loop (recommended): the pupil upstairs.** Cain bows on the 5th floor, so plaster falls on the 2nd. The falling dust covers the change of picture. It goes forward: a new pupil, the same lesson. Not a rewind, not a screen.
- **Alternative: the wave.** Cain's silver wave drops out of the picture; hard cut on the same shape: the white hill lands on Vale. Shorter by 0.4 s, but the clean room is then a jump.

## 6. Two openings
- **A (recommended): the hill** (above). It starts on Vale's own crisis, one man, one shape, black and white; it reads at phone size. The table bow is kept for 0:06, where it has a cause.
- **B: the forehead** (from v1). Two-shot; at 0:00.9 Benny apologises so deeply that his forehead hits the table and the first dust falls on Vale. Louder, but it starts on Benny, whose crisis was the film before, and it spends the bow before "Be sorry." explains it. The loop then needs Cain and Benny in the same bow.

## 7. Lines to pick

| Place | A (recommended) | B | C | Why A |
|---|---|---|---|---|
| 6, step three | "Every crisis is..." / "...an opportunity." | "...a door." | "...good for business." | It is the cliché everybody knows; the pause carries the ceiling |
| 8, Cain | "A friend of mine..." / "...took a bag." | "I have a small problem." | "Hypothetically..." / "...I took a bag." | On mute the bag stands beside him, so the lie is visible |
| 9, Vale | "Did anyone see him?" | "Is there a photo?" | "Who knows?" | Cain can only say yes, so *The Official Photo* is already there. B gives the next film away |

"Not *that* sorry." and the three steps come from script v1; he has not marked them. Bubbles in Cain's flat; in the studio the show's caption (**his** rule: LIVE in captions, rooms in bubbles).

**Voices:** Vale `bm_george`, Benny `im_nicola`, Cain `am_michael` (**his**). New takes: Vale 11, Benny 3, Cain 1; code, free.

## 8. Sound
The podcast theme (`location-pack/vale/music/vale_podcast_theme.mp3`) loses a layer with each blow and dies with the ceiling. Trickle, thud, neon buzz, one second of nothing before "...an opportunity.". Every blow is also seen, so nothing depends on it.

## 9. Dead zones
The table line comes up to y 1300 (the plate has it lower, so crop in): slab, note and phone lie at y 1180-1420. Benny's face stays left of x 940. The number card is whole, y 300-620. The phone's 5 left of x 940. Captions y 1310-1400 cover no hand and no note: shot 7 has no line.

## 10. Reuse
**Takes:** Vale's cells, the studio plate, theme, lumps, crack, the slab and hole of Ruby TV 1, the bag, Cain's heads and his two "Yes!".
**Gives back:** a ceiling slab with a cut-out for any figure; the plaster hill (Cain's wave eats it in *The Fifth Floor*); Benny at a table, four states; the flat for *The Fifth Floor* and the finale; three step pictures.

## 11. Missing

| What | Who | Cost |
|---|---|---|
| **40b, changed:** Benny four times at the table, both hands on its edge: 1 proud and eager, wet eyes, mouth closed; 2 forehead on the table, cap towards us; 3 mouth wide open; 4 cap crooked, eyes up. The old wave goes | Gemini, Tomas; attach only `gemini-orders/s2-wom02/40_benny_table.png` | one picture, no credits |
| **42a:** the flat, as written; no picked result in the repo, only `gemini-orders/s2-wom03/42_flat.png` | Gemini, Tomas; one attachment | one picture |
| hill, neon hook, bent microphone, shadow, slab with Vale's outline, falling note, phone | code | free |

**Runway: none.** Fallback without 40b: the table sheet's body with heads from `characters/new_faces_library/benny/`, and the bow drops below the table edge.

## 12. Clashes
| Found | Fix |
|---|---|
| `wom-03-crisis-management-script-v1.md` puts this film after E07 | E06 to E07, as in `next/README.md` |
| The bag has the club's lion on its front | Turn it to a plain side here too. Vale must not learn whose money it is |
| A bag with Cain's face | First allowed after *Follow the Money* and *The Next Table*. If they are not out: soup, as in script v1, and Cain's line becomes B |
| Benny under a ceiling, *BAGELS* later | The cap moves and speaks: he is fine. *BAGELS* keeps its hand |
| E05 drops Otto's ceiling again | That is the ground floor; this is the 2nd. Nobody says why the house falls (S14); a "5" is allowed |
| New ledger row needed | "Cain took a bag": Vale from this film; not whose, not from whom |

## 13. How it sets up *The Official Photo*
1. "Did anyone see him?" "Yes!" The next film's first picture answers it.
2. The lonely hundred is the same note that sticks out of the bag in the photo.
3. **The hole in the shape of Vale** returns as **the hole in the shape of a bag**. Here he escapes through it; there it convicts.
4. Vale's three steps are used on the photo, in the same order, and all three fail.

## 14. Risks, with a test
1. **The hole reads as "he was hit".** Test: still 6 to three cold viewers: "What happened to him?" Pass: "it fell round him", 2 of 3. Else: show the slab with the hole in the air for 0.3 s.
2. **The clean room after the loop reads as a jump.** Test: shots 10 and 1 as 4 s, twice. Else the alternative loop.
3. **A note through three floors.** It is a cartoon of "money leaks". If a viewer asks "from where?", cut shot 7 to the lit 5.

## 15. Picks for Tomas
1. **Opening:** A the hill / B the forehead. **A**: his ceiling, his crisis, at once.
2. **The big blow:** A the ceiling falls round him, a hole his shape / B a second, bigger lump on the table (v1). **A**: B is the third lump in the series.
3. **The last question:** A "Did anyone see him?" / B "Is there a photo?" **A**: it opens the next film without telling it.
