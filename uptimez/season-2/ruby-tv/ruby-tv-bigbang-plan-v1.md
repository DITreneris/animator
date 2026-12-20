# GOOD MORNING, RUBY! — BREAKING: the Big Bang (TV cut plan v1, 19 Dec)

Ruby's news report on the explosion (concept v3, D20: E01 opens on her report; E17's blast is her footage). Built from
Tomas's four rough clips (19 Dec) and the Ruby library. Rough cut: `ruby_tv_bigbang_v1.py` → `ruby_tv_bigbang_v1.mp4`
(1080x1920, 30 fps, 14.8 s, no sound; not committed, rebuilt by the script).

## The rough clips

| Clip | Format | What is in it | Best part | Keep? |
|---|---|---|---|---|
| v1 | 9:16, 4.0 s | the coffee machine steams, then blows (at 2.0 s); smoke fills | 1.5–3.2 s: the blast lands half a second in | **yes: the 0:01 joke** |
| v2 | 9:16, 4.0 s | Pam with an extinguisher by the throne (REVIEW TOMORROW), soot on the wall, OUR FIRST CLIENT | 0.2–2.6 s | **yes** |
| v3 | 9:16, 5.0 s | Father and the Client by the blown-out window, soot; they walk out, smoke wipes from the right | 0.8–4.7 s: the stare, the walk, the wipe | **yes: the wipe into Ruby** |
| v4 | 16:9, 4.0 s | the wide office: the blast (0.8 s), papers, the portrait tilts, smoke rolls in | 0.5–3.1 s | **yes, as broadcast footage** (cropped to throne, desk, smoke) |

## The cut (v1)

| # | Time | Shot | Strap |
|---|---|---|---|
| A | 0.0–1.7 | v1: the coffee machine blows (the physical joke, 0:00.5) | UPTIMEZ HQ · 6TH FLOOR |
| B | 1.7–4.3 | v4: the wide, as footage in a gold-ruled frame on Ruby red; smoke fills | THE MOMENT OF THE BLAST |
| C | 4.3–6.7 | v2: Pam puts out the throne | STAFF RESPONDS |
| D | 6.7–10.6 | v3: Father and the Client; the smoke wipes | THE INVESTOR AND THE CLIENT LEAVE |
| E | 10.6–12.4 | Ruby, R05 (BREAKING face, finger up), WIDE, slow push | — (the set says it) |
| F | 12.4–14.8 | Ruby, R06 (ON AIR smile, OK sign), WIDE: chaos under a perfect smile | — |

Graphics, one layer under the platforms' top bar (y 196–420 of 1920; the bottom quarter stays clear): the red BREAKING
NEWS band with the sunrise symbol, LIVE and 06:59, a white crawl ("EXPLOSION AT UPTIMEZ HQ · COFFEE MACHINE: NO
COMMENT · THRONE UNHARMED · REVIEW STILL TOMORROW"), and a cream strap per shot.

## For the next version

| What | Why |
|---|---|
| Ruby on location at the building's door with the Client (D20) | the report is hers; now she only appears in the studio at the end |
| "Don is dead" on air, the restored Don waving behind (D20) | E01's ending; it needs a shot of Don |
| Sound: Ruby's voice (a voice to audition), the news sting, the blast | the cut is silent |
| Check the hands in v2 and v3 against the canon | AI-made hands (the extinguisher, the cigar, the glove) |
| v4's throne tag reads garbled while it flies | fine in motion; check on a still if it is held |
| The 16:9 wide crop | throne, desk and smoke are in; the door and the plant on the left are out |

## v2 (19 Dec, Tomas: check the dead zones; Ruby too big)

- **Dead zones** (top bar y < 192, right rail x > 940 between y 760–1720, captions y > 1440, at 1080x1920): every face and
  story prop of A–D is clear; in v1 Ruby's face sat under the band and was too big.
- **Ruby is now a WIDE** (z 1.0): our rig in the same pose, face and studio, with the library's Gemini picture scaled 1/1.6
  laid over its own region (feathered). Her face sits at y ≈ 840, her hands clear of the rail.
- On Ruby's shots the set's own news screen and clock are off (`studio_ruby2(screens=False)`, default unchanged), so the
  broadcast band does not cut them; no strap there (the set's header says GOOD MORNING, RUBY!).
