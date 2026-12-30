# Season 2 music bank

Music beds kept for reuse across season 2, like the voice bank (`../voice-bank`): ask the bank before making a new
bed. `index.json` holds each bed's source, loudness, peak and **body** (the span without the fade-in and fade-out).

- **None of the E17 beds loops as it is**: each fades to silence in its last 0.7-1.9 s. Loop or cut inside `body`, with a
  crossfade at the join; check the join by ear and in the film's own mix.
- Levels differ (-19.5 to -14.0 LUFS): match them in the mix, not here. The files stay as uploaded.
- The mix rules hold (CLAUDE.md): the bed ducks under speech, the final AAC at -14 to -16 LUFS, true peak at most
  -1 dBTP.
- `use` in `index.json` is empty until Tomas picks a bed for a film or a moment.

| Bed | From | Length | LUFS | Character (measured, not heard) |
|---|---|---|---|---|
| e17-bed-1 | Runway, E17 | 45 s | -19.5 | quietest, most dynamic: sinks, then rises slowly |
| e17-bed-2 | Runway, E17 | 45 s | -16.3 | loudest, one level throughout |
| e17-bed-3 | Runway, E17 | 45 s | -17.5 | steady after a sinking opening |
| ruby-theme-a | Runway, 19 Dec | 24 s | -14.0 | Ruby's show theme: an opening hit, then a 120 BPM groove (4.0-12.0 s loops on the bar), then softer. Peaks at +0.6 dBTP: turn it down before mixing |
| terrace-romance-b | Runway, 27 Dec | 16 s | -13.8 | E03's love theme (Tomas's pick): over-sweet strings and Spanish guitar, 120 BPM, loops at 16.0 s |
| terrace-romance-a | Runway, 27 Dec | 16 s | -13.8 | reusable, not used yet: accordion waltz, 90 BPM in 3/4, 8 bars, the last bar quieter |
| s2-teaser-theme | Runway, 30 Dec | 24 s | -13.5 | the season 2 teasers: 120 BPM; sly groove 0-16 s, full band 16-22 s, a rise 22-24 s with no last hit. Cut it on the bars: `C/src/trailer_sounds.py` `bars` |
