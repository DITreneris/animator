# Season 2, *On the House*: start here

What each film's state is, what goes out before what, which page to trust, what is on branches. Checked 2 Jan 2027, afternoon, against `main` (`b7b00759`), every pushed branch, the films' own pages and Tomas's picks (five read-only audits). Before that: 30 Dec (`62713dd0`). It decides nothing: *proposal* = not picked by him.

**States:** *closed* = he approved the finished film · *in work* = a draft or board exists · *concept* = paper, latest version named · *idea*. Closed says nothing about posting. Nothing of season 2 was public on 30 Dec (Tomas); only the New Year greeting was up. Films (.mp4) are never in git.

Before any work: [`../CLAUDE.md`](../CLAUDE.md), the film's own folder, [`secrets-ledger-v1.md`](secrets-ledger-v1.md). One film, one branch.

## 1. The films

### Episodes (`episodes/<nn>-<name>/`)
| Ep | Title | State | Newest page / where |
|---|---|---|---|
| 01 | *Breaking* | **closed**, frozen | `01-breaking/e01-breaking-production-v1.md` |
| 02 | *Risen* | **closed** | `02-risen/e02-risen-release-v1.md` |
| 03 | *The Terrace* | **closed** (27 Dec, 34 s) | `03-the-terrace/`: `e03-the-terrace-as-built-v1.md`, `e03-the-terrace-release-v1.md` |
| 04 | *The First Contract* | **closed** (31 Dec, film v2, 42.5 s loop, cover B) | `04-first-contract/e04-first-contract-release-v1.md` |
| 05 | *Mentioned* | **closed** (master v12) | `05-mentioned/e05-mentioned-release-v1.md` |
| 06 | *Same Again* | **closed** (2 Jan, 29.3 s loop, cover A); on branch `uptimez-s2-e06-board` until Tomas says merge | `06-same-again/e06-same-again-release-v1.md`, code in `06-same-again/film/`; the concepts v1–v4 are not the film (v3 was rejected 28 Dec); why it took four days: lesson 343 |
| 07 | *The Counter* | **closed** (27 Dec, 24.6 s loop) | `07-the-counter/e07-the-counter-release-v1.md`; Father's spoon-flick is not in it, it is a short of its own |
| 08 | *Good Judgement* | **closed** (1 Jan, 22 s loop, cover C) | `08-good-judgement/e08-good-judgement-release-v1.md`; the concepts v1–v3 are not the film |
| 09 | *Popular* | **closed** (2 Jan, 40 s loop, cover B) | `09-popular/e09-popular-release-v1.md`; the concepts v1–v4 are not the film |
| 10 | *Pity* | **a film exists outside git**: Tomas approved it on 2 Jan 12:44 and reopened it at 13:02 for ten changes (its own chat). Commit the approved cut to a branch before changing it | `10-pity/e10-cold-open-v1.md` is the 22 Dec bagel cold open and is older than the film; the newer concept is in the Project doc `claude/e10-pity-concept-v1.md`, not in the repo |
| 11–18 | *The Best Candidate, Again* · *Pam-Cat* · *Fight Night* · *Replaced* · *Signed* · *All In* · *The House Loses* · *Approved* | sheet rows, no folder | [`season-2-sheet-v2.md`](season-2-sheet-v2.md) |

### Word of Mouth, Ruby and Mr. Vale (`episodes/inserts/word-of-mouth/`)
| Film | State | Where |
|---|---|---|
| *Get Me This Client* (#0) · *Vote for Cain* · *A Star for You* · *Be My Guest* · *Dr. Otto* (#1) | **closed**, all five | its `README.md` and `scripts/` |
| *Toothgate* (#2) | **closed** | its `README.md` |
| *Good Investment* (Dad and his marionettes, 18.5 s loop; after DJ Jay 2, *proposal*) | **closed** (30 Dec, cover A) | `good-investment-release.md` |
| *Vote for Her* (Dad pays, the people vote; after *Good Investment*, *proposal*) | **closed** (1 Jan, 41.0 s loop, cover A) | `vote-for-her-release.md` |
| *Crisis Management* (#3) · *Anonymous* · *The Official Photo* (#4) | **closed** (30 Dec; the last one with cover A2) | its `README.md` |
| *The Fifth Floor* · *The Wrong Floor* | plans, *proposals* | `next/` |
| *BAGELS* | script v1 | `scripts/wom-03-bagels-script-v1.md` |
| *Flora* · *Golden Lion* · *Found.* · *Lucky Cat* | script v1, **no place** in the new order | `scripts/wom-02-flora…`, `-04-…`, `-05-…`, `-06-…` |

### Ruby TV (`ruby-tv/`)
| Film | State | Where |
|---|---|---|
| *Hero Saves Two* (the prequel to E01) | **closed** | `ruby-tv/ruby-tv-hero-plan-v1.md` |
| 1 *Dr. Otto's commercial* · 2 *How to Be a Politician's Wife* · 3 *LOST COUNT* (v2) · 4 *WHAT DOOR?* · 5 *Every Alpha Male Has a Mom* | **closed**, all five | `ruby-tv/README.md`, `01-otto/` … `05-alpha/` |
| *Her Version* and *Good Aim* (the terrace, Ruby's version), two loops of 23.5 s and 20.2 s | **closed**, both (30 Dec, covers I STAYED CALM. and I FORGIVE HER.) | `episodes/inserts/her-version/README.md` |
| 6 *The Debate* | **closed** (27 Dec, 28.9 s loop) | `ruby-tv/06-debate/the-debate-release.md` |
| 7 *Mom Is Leaving* | **closed** (30 Dec, 24.1 s loop, cover A) | `ruby-tv/07-mom-leaving/mom-leaving-release.md` |
| Election night (working title *One Vote*) | idea, his picks written down | `ruby-tv/election-night-notes-v1.md` |
| *Now the Weather* · *Nothing* | idea | one line in `ruby-tv/README.md` |

### Other shorts
| Film | State | Where |
|---|---|---|
| *Follow the Money* | **closed** (v7, 27 Dec, 37.9 s; Tomas 30 Dec) | `episodes/inserts/follow-the-money/follow-the-money-release-v1.md` |
| The money recording (own short after E05) | **in work** (14 s draft, waits for his notes) | code: `episodes/inserts/money-recording/` (`money_film_v1.py`); frames and voices: `reusable/e05-cut-shots/` |
| *The Next Table* (Suzan and Cain on the terrace) | **closed** (29 Dec, 29.9 s loop, cover A); out after *Follow the Money*, before *The Debate* | `episodes/inserts/next-table/next-table-release-v1.md` |
| DJ Jay 1, *Corporate Paradise* | **closed** | `dj-jay/01-corporate-paradise/` |
| DJ Jay 2, Flora is jealous | **closed** (27 Dec, v7, 40.4 s loop, cover A v2) | `dj-jay/02-bug-in-my-sobriety/`, text `dj-jay-release.md` there |
| DJ Jay 3, *Bugs, Baby* (Father watches) | **closed** (31 Dec, v9, 29.4 s loop, cover A) | `dj-jay/03-bugs-baby/`, text `dj-jay-release.md` there |
| Sofía's clip, *Bug in My Sobriety* | **closed** (27 Dec, 25.25 s loop, cover A v2); no release text yet | `dj-jay/sofia-bug-in-my-sobriety/README.md` |
| Ruby and Mom: four gags, blooper reel | made; for the season's second half | `runway/reusable/ruby-mom/` |
| *My Turn* (Ruby has Don on her show; Vale charges Dad per tap) | **closed** (1 Jan, 34.5 s loop, cover C); place in the order not picked; the song's rights are open | `episodes/inserts/my-turn/README.md`, text `my-turn-release.md` there |
| The money heist 1, *We're Closed* (a thief breaks into the same casino three times) | **closed** (1 Jan, 24 s loop, cover A); 2 and 4 moving drafts, 3 and 5 old boards, all in `work/`; place: before E10 | `episodes/inserts/money-heist/README.md` |
| *The spoon flick* (Sofía, Father; after E07) | **made** (28 Dec, 22.1 s); title not confirmed | `episodes/inserts/spoon-flick/spoon-flick-release-v1.md` |
| *Don Sells* #1–#3 · *Make it pop.* + *The Ad* #1–#3 · *Sofía Sells* #1–#3 · the AI bagel | concept | concept v4 D86–D96; `gags/g8-ai-bagel-chain-v1.md` |
| *Don Sells: Open.* (Don in Dr. Otto's chair) | paper, older than the finished E05 and *Dr. Otto* | `inserts/don-sells-open-v1.md` |
| *Stuck at 99.9%* (New Year 2027 greeting, not season story) | **closed** and posted (v15, 28 Dec) | `episodes/inserts/new-year-2027/` (`ny_film_v15.py`, `ny_sound_v15.py`, `covers/`); no release page |
| Four season teasers | **closed** (30 Dec, 16–22 s); known gate faults are in its README | [`../bloopers/s2-teasers/`](../bloopers/s2-teasers/) |
| 14 February at Flora's (R1) | stills, board v4 | `episodes/inserts/r1-roses/` |
| *Payday* (two versions) and *Payday POV* | *Payday POV* **closed**; *Payday* films and covers made | [`../payday/`](../payday/). **Not season story**: its README calls the POV an insert outside the canon; *Payday*'s slot between E01 and E02 was only a draft |

## 2. The order

| Slot | Films | Fixed by |
|---|---|---|
| before E01 | *Hero Saves Two* | Tomas |
| before E03 | *Get Me This Client* | Tomas |
| E03, then | the terrace on Ruby TV, *Follow the Money*, then *The Next Table* | Tomas (E03 first; the first two are not ordered between themselves) |
| E04, then | *Be My Guest*, *Dr. Otto* | *Dr. Otto* E04–E05: Tomas; *Be My Guest*: plan |
| E05, then | the money recording, *Toothgate* | recording: Tomas; *Toothgate*: plan |
| E06, then | *Don Sells #1*, *Crisis Management* | plan |
| E07, then | the spoon flick (made), *Don Sells #2* | plan |
| E08, then | *BAGELS*, *Don Sells #3* | Tomas (*BAGELS* after E08, D100) / plan |
| E09, then | *Make it pop.*, *The Ad*, *The Official Photo* | D89, D95 / plan |
| E10, then | the AI bagel (AI-2, AI-3), *Sofía Sells* | D87, D96 |
| not placed yet | *My Turn*, *We're Closed* (money heist 1) and heist 2–5, the money recording. E09's release page puts *Bugs, Baby* and *My Turn* before E09 and *Pity* after; memory puts the heist before E10 | Tomas |
| E14–E15 | *The Fifth Floor*, then election night on Ruby TV | Tomas (D107) |
| after E18 | *The Wrong Floor* | plan |

**Must be out first:**
- *Dr. Otto* before E05. "Sell him." is said only there; it was taken out of E04 (25 Dec).
- E04 before *Be My Guest*, where Benny has already paid Don.
- *Vote for Cain* and Ruby TV 2 before *Follow the Money*, which shows both on a TV.
- *Follow the Money* before *Crisis Management* (the open bag), *The Next Table* and *The Official Photo*.
- *The Next Table* before *The Debate*: Ruby invites Mike to her show there (Tomas, 27 Dec).
- *Dr. Otto* before *Toothgate* (the tooth); *The Official Photo* before *The Fifth Floor*; that before *The Wrong Floor*.
- *Hero Saves Two* before DJ Jay 1 (its blast is on his TV); Sofía's clip before DJ Jay 2, which reviews it; *Good Investment* and *Bugs Baby* before DJ Jay 3 (the black eye, the song).
- *LOST COUNT* and *WHAT DOOR?* before E12, while the club is still the Golden Lion (plan).

Finished order is not release order.

## 3. Which page to trust

A later pick by Tomas beats every page here. After that:

| Question | Current | Superseded, kept as history |
|---|---|---|
| What a decision says (D numbers) | [`season-2-concept-v4.md`](season-2-concept-v4.md) §0, D31–D108 | concept v1, v2. **v3: only its D1–D28 still stand** |
| One episode in one row | [`season-2-sheet-v2.md`](season-2-sheet-v2.md) for E11–E18 only; for E01–E09 the film's release page wins (rows 03, 06, 08, 09 and 10 describe earlier concepts) | sheet v1 |
| E03–E09 at a glance | §1 of this page | [`episodes/act-1-concepts-index-v2.md`](episodes/act-1-concepts-index-v2.md) (22 Dec, history), index v1 |
| Who knows what | [`secrets-ledger-v1.md`](secrets-ledger-v1.md) | none |
| How the season is run | [`FILM-PROCESS.md`](FILM-PROCESS.md) (from 2 Jan with lesson 343: motion source per shot, prop table, cover picked at the script, one render per round) | [`season-2-plan-v4.md`](season-2-plan-v4.md) (22 Dec, history) + plan v3 §1, plan v2, audit-and-plan v1 |
| Bible | [`../STORYLINE.md`](../STORYLINE.md) v4.1; DITreneris/uptimez holds a copy | v4.0 and older |
| Line bank, voices of the cast | [`dialogue/dialogue-matrix-v2.md`](dialogue/dialogue-matrix-v2.md) | matrix v1 |
| *Word of Mouth*: order and story | `concepts/wom-series-arc-concept-v2.md`, `next/README.md` | STORYLINE's six-short table, `wom-process-v1.md` "where it stands", `wom-house-arc-concept-v1.md` |
| Sets | `split/`, `location-pack/`; map in [`season-2-locations.md`](season-2-locations.md) | `location-kit/` (geometry only) |
| What we already have | [`REUSABLES.md`](REUSABLES.md) | none |
| How a film is made, step by step | [`FILM-PROCESS.md`](FILM-PROCESS.md) | none |
| What is prepared next | [`ruby-tv/ruby-tv-next-v1.md`](ruby-tv/ruby-tv-next-v1.md) (*proposals*) | [`episodes/e06-e09-ready-v1.md`](episodes/e06-e09-ready-v1.md) (30 Dec, history: E06–E09 closed with other films) |

**Known differences:** the tag `uptimez-s2e01-v1` that E01's production page §9 and plan v4 name does not exist on GitHub · E05's process page still describes draft v3; the released film is master v12 · E04's checks ran on the 30 Dec 43.5 s cut, not the released 42.5 s · concept v4 D66 (the spoon flick in E04) is amended by D109: it is a short of its own after E07 · E03 now ends on the hug for the camera, not the wrung napkin · pages written before 30 Dec may use old numbers from `uptimez-s2-act-1`: its lessons 307–311 are now 328–332, its D94 is D109.

## 4. Branches

Compared by content, not by commit count: a squash merge leaves an old branch looking ahead.

**Holds work main lacks (2 Jan):** `uptimez-s2-e06-board` (E06 film code, release page, cover A, lesson 343, the FILM-PROCESS rules from it), merge on Tomas's word · `uptimez-remix` (season 1 remixes, 6 commits, last 9 Dec), Tomas to decide. The other 72 season 2 branches are fully in main and can be deleted on his word.

**Look ahead, already contained** (nothing to take): `uptimez-s2-e05`, `uptimez-s2-ruby-tv-otto`, `uptimez-s2-ruby-tv-suzan`, `lesson-313-ruby-tv-otto`, and the season 2 files on `uptimez-daddys-home-docs`, `uptimez-daddys-home-two-loops`, `uptimez-one-star-v32`. Do not merge them: they only bring older README and lesson text back.
Every other `uptimez-s2-*` and `uptimez-season-2*` branch, and `uptimez-payday*`, is fully in main.

**Local only, not on GitHub:** E10 *Pity*'s approved film (its own chat) · E06's clip frame sequences (620 MB, listed in `06-same-again/film/SEQUENCES-NOT-IN-GIT.sha1`).

**Keep this page true:** when a film closes or a branch merges, change its row here in the same commit.
