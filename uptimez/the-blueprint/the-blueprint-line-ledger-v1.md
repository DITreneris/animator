# The Blueprint — line ledger v1

Three buckets. Inherit means the words match a kept take and the mouth will be refit because the hold is longer than the take. The mix of episodes 9–11 is not reused.

## WAVs (26 Nov 2026)

An earlier version of this page said no WAVs were kept beside the JSON takes. That was wrong: the shipped takes are in git. `src/bp_voices.py` copies all 37 inherited lines byte for byte into `src/bp_voices/` from `ob_voices/film_v10`, `fs_voices/film_v13` and `cs_voices/film_v10`, and its gate checks each copy's md5 against the source. The takes are copied, not regenerated, because this machine's Kokoro does not reproduce them (Don's "Approved." comes out 0.783 s against the shipped 0.718 s, and First Search 4.1 rebuilt is heard "make the zero grain").

- The Onboarding: `film_v10` holds every line, including the scoop (9.1). "Oh..." is `film_v10` 3.7, the cleaned take the film shipped (0.492 s). The 0.658 s in the table below is the uncleaned take in `ob_voices/film/`.
- One Star: `film_v10`. Every length equals `film_v9`; 6.5 is the v9 take raised by 3 dB.
- Pam is one voice throughout: the scoop measures f0 184, "Check your pocket." 185, "Some post. Others find." 178.
- Whisper hears every line in at least 2 of 3 windows with its key word (`bp_voices.py table` prints the 43 rows).

## Inherit

| Line | Who | Take | Take length |
|---|---|---|---:|
| Ten garages. And I keep losing this. | CLIENT | `src/ob_voices/film/takes.json` key 3.1 | 2.523 s |
| Does your missus love your garages? | SOFIA | same, 3.2 | 1.850 s |
| I live alone. | CLIENT | same, 3.3 | 0.934 s |
| Oh... | SOFIA | same, 3.7 | 0.658 s |
| Can it find this when I lose it? | CLIENT | same, 3.12 | 1.704 s |
| Here, you will never lose anything again. | DON | same, 4.1 | 2.287 s |
| We'll take care of it. | DON | same, 4.3 | 1.158 s |
| One month. I ask, you find it. | CLIENT | same, 5.4 | 1.941 s |
| Approved. | DON | same, 5.5 | 0.718 s |
| FIRST CUSTOMER. CELEBRATION REQUIRED. | ROBOT | same, 8.1 | 1.999 s |
| SOFÍA! WE HAVE A CUSTOMER! | DON | same, 8.3 | 1.800 s |
| Some shit, others scoop. | PAM | `src/ob_voices/film_v10/takes.json` key 9.1 | 1.482 s |
| ONBOARDING COMPLETE. | ROBOT | `src/ob_voices/film/takes.json` key 10.4 | 1.216 s |
| Friday, the bank. I need my blueprint. | CLIENT | `src/fs_voices/film_v13/takes.json` key 1.2 | 2.492 s |
| Garage eleven. Guaranteed by Friday. | DON | same, 2.2 | 2.544 s |
| Friday. Or I sue. | CLIENT | same, t1 | 1.586 s |
| It found nothing. | SOFIA | same, 3.3 | 0.852 s |
| Can you make the zero green? | DON | same, 4.1 | 1.766 s |
| Interface change. Human approval required. | ROBOT | same, 4.2 | 2.296 s |
| Approved. | DON | same, 4.3 | 0.718 s |
| Where's my blueprint? | CLIENT | same, 5.2 | 1.390 s |
| Where is his blueprint? | DON | same, x1 | 1.276 s |
| Ask the machine. | SOFIA | same, x2 | 0.868 s |
| Zero results. | ROBOT | same, x3 | 1.042 s |
| Young man. | MOM | same, 7.1 | 1.295 s |
| See you in court. | CLIENT | same, t2 | 1.107 s |
| Paid $999. They lost my blueprint. My lawyer will call. | CLIENT | `src/cs_voices/film_v9/takes.json` key 1.2 | 4.816 s |
| Reply drafted. Human approval required. | ROBOT | same, 1.4r | 2.368 s |
| Approved. | DON | same, 1.4d | 0.718 s |
| Stupid human. | DON | same, 1.4b | 1.169 s |
| Is this a joke? | CLIENT | same, 3.5 | 1.074 s |
| Check your pocket. | PAM | same, 4.2p | 1.080 s |
| The result was obtained by a h-human. | ROBOT | same, 4.4 | 2.180 s |
| Your number. | CLIENT | same, 5.1 | 0.813 s |
| Customer success. | DON | same, 5.4d | 1.357 s |
| Some post. Others find. | PAM | same, 6.3p | 1.687 s |
| Still one star. | SOFIA | same, 6.5 | 0.875 s |

`ob_voices/film/takes.json` has no Pam line. The scoop that shipped is key 9.1 in `film_v10` and in `ob_anim_timing_v19.json`. That is the take to inherit.

Friday-or-I-sue and the First Search "Approved." share files with other lines. The ledger matches on the text above, not on a guessed duplicate key. `bp_scenes.py` records the same paths.

## New — night scene only

Recorded 26 Nov 2026 with Kokoro for the local rough with sound only (`local_only` in `src/bp_voices/takes.json`). Decided 28 Nov 2026: Kokoro-82M v1.0 is Apache-2.0 (`docs/licenses/kokoro.md`), so these takes may go into a public master. The master is still unmade. Sofía is `sound_bc.sofia`, Pam is voice A (`sound_xmas.PAMS["A"]`, bf_emma). Two lines are given to Kokoro differently from how they are written, because Whisper misheard the written form in 3 of 3 windows.

| Line | Who | Take | Given as |
|---|---|---:|---|
| Put recovered on it. | SOFIA | 1.039 s | written |
| Recovered from what? | PAM | 1.238 s | phonemes without the "?" (with it, the rise is heard "from water") |
| He needs a page by Friday. | SOFIA | 1.454 s | written |
| He needs the bays. | PAM | 1.289 s | "He needs the bays!" (with a full stop, heard "the baeza") |
| I won't draw one. | SOFIA | 0.912 s | written |
| I'm matching them. | PAM | 1.248 s | written |

## Silent

The week (retries, lipstick, calendar, deleted message). Sofía's closed mouth when the zero turns green. The look from Sofía to Pam after "Still one star." The CUSTOMER SUCCESS stamp.

## Cut

Listed in `the-blueprint-shot-list-v1.md`. Those takes stay in their episode files and are not called.
