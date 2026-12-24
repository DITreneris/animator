# Ruby TV 2: *How to Be a Politician's Wife*, the film
Approved by Tomas ("Tinka"), 24 Dec 2026 10:20. 29.8 s, 1080x1920, 30 fps, a seamless loop.
After that word two technical fixes only: loudness (-18.6 -> -15.6 LUFS, G5) and Mike's shirt in rule two (its lower part was pink, now white).

    sh build.sh <uptimez repo> [work dir]        # -> Ruby_TV_2_Suzan.mp4 (not committed)

| s | Shot | Line |
|---|---|---|
| 0.0 | Suzan tired, LIVE dark | |
| 0.6 | click: the smile | |
| 1.5 | the sofa | How do you become a politician's wife? |
| 3.9 | sly | Slowly. Then it's too late. |
| 6.5 | teeth | Rule one. Smile. |
| 8.1 | LIVE off | Until the red light goes off. |
| 10.2 | a finger on Mike's hair, plaster falls | Rule two. Never touch his hair. |
| 13.2 | she walks out with the suitcase | Rule three. Pack a suitcase. |
| 15.5 | joy | My husband wants a world record! |
| 17.7 | Ruby | In marriage? |
| 18.9 | the record montage, 4,812 -> 5,000, the last hand is the viewer's | In shaking hands. |
| 26.7 | smile, click, tired -> frame 0 | He never shakes mine. |

- **The last line:** "Never mine." was his pick; the voice was heard as "Never mind." every time, so it became "He never shakes mine." (Tomas: "good").
- **Voices:** Suzan Kokoro `ef_dora`, Ruby `af_sarah`; `voices.py`, checked by Whisper alone and in the mix.
- **Lips:** her own drawn mouths (`wom_cain_suzan_lips.py`, and `Mouth` in `film.py` for the open ones).
- **Captions:** the LIVE strap, 52 instead of 44 (his go-ahead, this film).
- **Pictures:** `gemini/`, orders 44 and 45 in `orders/`. National flags painted out; Mike's eyes brown; one Mike on the stage picture.
- **Walk:** `../../../runway/reusable/suzan-walk/`.
- **Movement:** pose to pose, no endless swaying; only a small breath in the tired shots.
- `ruby_tv_*_boards_v*.py` hold the drawing helpers and the boards of Ruby TV 1, 3, 4, 5 too.

## Cover
`python3 cover_suzan_v1.py <season-2> <uptimez repo> <work dir>` -> `../covers/cover_suzan_A_v2.png`. Tomas picked A, *SMILE!*, 24 Dec (B *DON'T TOUCH.* and C *NEVER MINE.* stay in the script as `b()` and `c()`).
Outside audit, 9.2/10. Done: the right half 13 % lighter, the split line 30 % thinner, the show's name 21 % bigger. Not done: OFF AIR on the right lamp; at 120 px it is a smudge, and in the film the same LIVE lamp goes dark.
Our own check: the title moved down, the profile grid (y 240-1680) was cutting its top.
