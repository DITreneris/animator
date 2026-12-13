# Office Noir v10 (13 Dec 2026)

Reopened by Tomas after an outside audit (title spoils the twist, slow first second, smirk before "I was framed!").
Every change sits behind `V10` / `T["v10"]`; with it off, `on_anim.py` and `on_film.py` rebuild v9.

| Change | His pick | Where |
|---|---|---|
| Caption from frame 0; the cold open starts 0.28 s in (the cat already walking) | tier 1 | `on_anim.COLD_SHIFT`, `on_film.beat` |
| Don's smirk before "I was framed!" cut (beat 25 = 0 s); shorter silent holds; 43.0 s -> 40.0 s | tier 1 | `on_anim.retime` |
| The empty sticker on his lapel in red dashes | A | `don_on.OUTLINE_STYLE` |
| ONE DRINK: a tumbler with the milk carton's bendy straw | B | `props_on.tumbler`, `on_sb.V10_DRINK` |
| ONE BOSS: the lamp lights the wall so the curlers read | yes | `on_set_sheet.V10_BOSS` |
| Shot 9: the heart back on his lapel (Pam gave it back) | yes | `on_sb.k9` |
| Pam's press: two fingertips on the heart (the old capsules read "sticks" 2/2) | 2 | `on10_press.py`; canon row pending |
| His recorded rain and thunder (rec67/68/69), rain only by the window, 3 dB down, the rain read circularly over the loop | A, "pertraukomis" | `sound_on.rain_at`, `thunder_rec`, `office-noir/sound_v10/` |
| Camera lift off the TikTok/Shorts bottom zone: opening and bedroom +180, shot 9 +80 | +180 LOCK | `on_film.LIFT_V10`, `on_sb.LIFT` |
| The slats 18 % softer on Don's face | polish 01 | `on_set.BLINDS_SCALE` |
| The lift's side effects: the blanket in 10A runs to the frame edge; Don's own arm rises from the fold to the brim (two bones, canon arm_ik/arm_check) | yes, "1" | `on_set_sheet.BLANKET_EXTRA`, `on10_brim.py` |

Known and accepted with the +180 lock: the DON door sign and the top of Mom's curlers run under the top bar.
Still open: the heart in the CCTV exit wide (19.9-20.3 s) sits in the bottom zone; the YouTube title (a spoiler) is
changed on YouTube, not here.
