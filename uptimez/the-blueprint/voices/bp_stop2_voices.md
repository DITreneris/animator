# The Blueprint — Stop 2: voices (26 Nov 2026)

Tomas's stop for the voices, held before the rough with sound goes past the no-night cut.

- Audition: `voices/bp_night_takes_v1.wav`, the six night lines 0.6 s apart (9.6 s).
- All takes: `src/bp_voices/` (43 WAVs and `takes.json`), built by `src/bp_voices.py`.

## What was checked

| Gate | Result | Proven on a known wrong take |
|---|---|---|
| Each inherited take is byte-identical to its shipped source | 37 of 37 | One Star 6.5 a semitone up: caught |
| Whisper hears the line in at least 2 of 3 windows, key word exact | 42 of 42 ("Oh..." is a vowel and is not scored) | "Zero results." filed as "Ask the machine.": caught, 0 of 3 |
| A second build is byte-identical | identical | "I won't draw one." at speed 0.80: caught |

The 37 inherited lines are the shipped takes, copied rather than regenerated. Kokoro on this machine does not reproduce them: "Approved." comes out 0.783 s against the shipped 0.718 s, and First Search 4.1 rebuilt is heard as "make the zero grain". Pam is one voice in all three films (f0 184, 185, 178), so her night lines use the same voice A.

## The 43 lines

| Key | Who | Line | Source | Length | f0 | Whisper |
|---|---|---|---|---:|---:|---|
| ob_3.1 | CLIENT | Ten garages. And I keep losing this. | ob_voices/film_v10 3.1 | 2.523 s | 109 | 2 of 3 |
| ob_3.2 | SOFIA | Does your missus love your garages? | ob_voices/film_v10 3.2 | 1.850 s | 200 | 3 of 3 |
| ob_3.3 | CLIENT | I live alone. | ob_voices/film_v10 3.3 | 0.934 s | 129 | 3 of 3 |
| ob_3.7 | SOFIA | Oh... | ob_voices/film_v10 3.7 | 0.492 s | 199 | a vowel, not scored |
| ob_3.12 | CLIENT | Can it find this when I lose it? | ob_voices/film_v10 3.12 | 1.704 s | 104 | 3 of 3 |
| ob_4.1 | DON | Here, you will never lose anything again. | ob_voices/film_v10 4.1 | 2.287 s | 89 | 3 of 3 |
| ob_4.3 | DON | We'll take care of it. | ob_voices/film_v10 4.3 | 1.158 s | 92 | 3 of 3 |
| ob_5.4 | CLIENT | One month. I ask, you find it. | ob_voices/film_v10 5.4 | 1.941 s | 111 | 3 of 3 |
| ob_5.5 | DON | Approved. | ob_voices/film_v10 5.5 | 0.718 s | 93 | 3 of 3 |
| ob_8.1 | ROBOT | FIRST CUSTOMER. CELEBRATION REQUIRED. | ob_voices/film_v10 8.1 | 1.999 s | 141 | 3 of 3 |
| ob_8.3 | DON | SOFÍA! WE HAVE A CUSTOMER! | ob_voices/film_v10 8.3 | 1.800 s | 91 | 3 of 3 |
| ob_9.1 | PAM | Some shit, others scoop. | ob_voices/film_v10 9.1 | 1.482 s | 184 | 3 of 3 |
| ob_10.4 | ROBOT | ONBOARDING COMPLETE. | ob_voices/film_v10 10.4 | 1.216 s | 151 | 3 of 3 |
| fs_1.2 | CLIENT | Friday, the bank. I need my blueprint. | fs_voices/film_v13 1.2 | 2.492 s | 114 | 3 of 3 |
| fs_2.2 | DON | Garage eleven. Guaranteed by Friday. | fs_voices/film_v13 2.2 | 2.544 s | 91 | 3 of 3 |
| fs_t1 | CLIENT | Friday. Or I sue. | fs_voices/film_v13 t1 | 1.586 s | 116 | 3 of 3 |
| fs_3.3 | SOFIA | It found nothing. | fs_voices/film_v13 3.3 | 0.852 s | 210 | 3 of 3 |
| fs_4.1 | DON | Can you make the zero green? | fs_voices/film_v13 4.1 | 1.766 s | 93 | 3 of 3 |
| fs_4.2 | ROBOT | Interface change. Human approval required. | fs_voices/film_v13 4.2 | 2.296 s | 145 | 3 of 3 |
| fs_4.3 | DON | Approved. | fs_voices/film_v13 4.3 | 0.718 s | 93 | 3 of 3 |
| fs_5.2 | CLIENT | Where's my blueprint? | fs_voices/film_v13 5.2 | 1.390 s | 121 | 3 of 3 |
| fs_x1 | DON | Where is his blueprint? | fs_voices/film_v13 x1 | 1.276 s | 99 | 3 of 3 |
| fs_x2 | SOFIA | Ask the machine. | fs_voices/film_v13 x2 | 0.868 s | 207 | 3 of 3 |
| fs_x3 | ROBOT | Zero results. | fs_voices/film_v13 x3 | 1.042 s | 152 | 2 of 3 |
| fs_7.1 | MOM | Young man. | fs_voices/film_v13 7.1 | 1.295 s | 181 | 3 of 3 |
| fs_t2 | CLIENT | See you in court. | fs_voices/film_v13 t2 | 1.107 s | 129 | 3 of 3 |
| cs_1.2 | CLIENT | Paid $999. They lost my blueprint. My lawyer will call. | cs_voices/film_v10 1.2 | 4.816 s | 109 | 3 of 3 |
| cs_1.4r | ROBOT | Reply drafted. Human approval required. | cs_voices/film_v10 1.4r | 2.368 s | 141 | 3 of 3 |
| cs_1.4d | DON | Approved. | cs_voices/film_v10 1.4d | 0.718 s | 93 | 3 of 3 |
| cs_1.4b | DON | Stupid human. | cs_voices/film_v10 1.4b | 1.169 s | 99 | 3 of 3 |
| cs_3.5 | CLIENT | Is this a joke? | cs_voices/film_v10 3.5 | 1.074 s | 129 | 2 of 3 |
| cs_4.2p | PAM | Check your pocket. | cs_voices/film_v10 4.2p | 1.080 s | 185 | 3 of 3 |
| cs_4.4 | ROBOT | The result was obtained by a h-human. | cs_voices/film_v10 4.4 | 2.180 s | 153 | 3 of 3 |
| cs_5.1 | CLIENT | Your number. | cs_voices/film_v10 5.1 | 0.813 s | 142 | 3 of 3 |
| cs_5.4d | DON | Customer success. | cs_voices/film_v10 5.4d | 1.357 s | 101 | 2 of 3 |
| cs_6.3p | PAM | Some post. Others find. | cs_voices/film_v10 6.3p | 1.687 s | 178 | 3 of 3 |
| cs_6.5 | SOFIA | Still one star. | cs_voices/film_v10 6.5 | 0.875 s | 198 | 3 of 3 |
| n1 | SOFIA | Put recovered on it. | new | 1.039 s | 186 | 3 of 3 |
| n2 | PAM | Recovered from what? | new, given `/ɹɪkˈʌvəd fɹɒm wˈɒt/` | 1.238 s | 185 | 3 of 3 |
| n3 | SOFIA | He needs a page by Friday. | new | 1.454 s | 207 | 3 of 3 |
| n4 | PAM | He needs the bays. | new, given `He needs the bays!` | 1.289 s | 187 | 3 of 3 |
| n5 | SOFIA | I won't draw one. | new | 0.912 s | 202 | 3 of 3 |
| n6 | PAM | I'm matching them. | new | 1.248 s | 188 | 3 of 3 |

## Decided, 26 Nov 2026

1. **The night lines stay** in the local rough, including the two that Kokoro is given differently from the written line ("Recovered from what?" without the "?", "He needs the bays!").
2. **They may ship.** On 26 Nov they stayed local because the Kokoro licence was open. Decided 28 Nov 2026: Kokoro-82M v1.0 is Apache-2.0 (`docs/licenses/kokoro.md`). A public master is still unmade.
3. **"Paid $999" stays.** It is the shipped take. "A thousand dollars" and "1K" were not used.
4. **Shot 10's off-screen speakers are accepted on `bp_sound_v1` only.** COUNTER shows world x 426 to 1034. "Paid $999…" is the Client, head at (132, 388); "Reply drafted…" is the robot, head at (248, 388). The picture pass put this shot on PUSH in `bp_pic_v2` and `bp_sound_v2`. `bp_draw_audit.py --lines` still lists the two as OPEN, because that check reads `SHOTS`, which stays COUNTER so rough v5 can be rebuilt. `--lines --picture` exits 0.
