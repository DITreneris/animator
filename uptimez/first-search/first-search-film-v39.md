# UptimeZ Inc. — Episode 10: *First Search* — the film as built (v39)

UptimeZ Inc. · episode 10 · reopened 20 Dec. v39 is v38 (25 Nov, the cold open: the gag first) with the MUST and SHOULD fixes of `first-search-v39-plan.md`, each one approved by Tomas on stills before it went in. For what is on screen, this file is current; `first-search-film-v35.md` is kept for v35.

- **Builder:** `src/fs_film39.py` (a copy of `fs_film38.py` with asserted patches; v38 is kept). `cd src && python3 fs_film39.py ../first-search 1080`; `FS_ONLY=CC,U` renders only those shots.
- **Film:** `fs_film39_540.mp4`, 64.6 s, 39 shots, 540×960 (the 1080 is rebuilt, not committed; no .mp4 is committed).
- **Voices:** `src/fs_voices/film_v13` (unchanged). **Timing:** `fs_timing_film39.json`.
- **QA (v39, 20 Dec):** −15.2 LUFS, LRA 5.2, peak −2.8 dBFS. Speech check (G5, Whisper base.en, 3 windows): PASS, every line 3/3. The loop: the last frame against frame 0 differs only where v38 did (the calendar MON 1 / MON 8 and the same few pixels of line).
- **Cold test:** see the end.

## What changed from v38

| # | What | Shot |
|---|---|---|
| M1 | "Approved." and Don's face were cut by the edge: F framed wider (2.16, was 2.67), its push-in at the end removed; the shredder taken out of "It found nothing." (it was cut at the right edge; as v36 did in 1.2) | F, E |
| M2 | "Young man.": the bubble below the phone, the tail up to the side of her mouth (it crossed the phone) | N3 |
| M3 | Don's bump shows in the opening once we cut back to him (2.12 s); frame 0 stays without it | A |
| M4 | LAST WEEK drops the plan's own five strips (episode 9's plan, untaped) into an emptied bin, not episode 9's confetti. Pam's hands on the plan stay as they are (his pick) | J |
| M5 | Mom's stretch 14.1 → 13.1 s: the wide lick out (round already licks), the travel kept (his pick: the gross-out builds on the wet thumb); zoom 0.6, round 0.6, scrub 1.0 | N3, O… |
| M6 | The glance 1.0 s (was 0.5: he freezes); LAST WEEK 2.0 s (was 1.4) with Don's navy vest in frame; the glance's shredder raised into frame and its bin empty (Pam has the strips) | I, J |
| M7 | **The ending (his pick A):** after the slam, the robot hits ENTER; UptimeZ Find reports CUSTOMER SATISFACTION 100% (the series' green); after 0.5 s a red CASE CLOSED stamp comes down over the search (140% → 95% in 3 frames, 100% in 2), wiping "blueprint" clean; a short dry thunk. 1.75 s | CC (new) |
| S1 | Comments: the shot to Pam's line (2.03 s, was 2.4); Sofía's comment from 0.85 s (1.2 s on screen, was 0.5), on one line, sliding up in 0.13 s | M |
| S2 | The full green zero held ~0.8 s (G 1.6 s); the green check 20% bigger | G |
| S3 | The taped plan close-up 1.6 s (was 0.9); its look stays v38's (two tries at a clearer plan did not read better; locked) | R1 |

Not done, and why: S4 (the wide shots are full width: 12% closer cuts people at the edges, and the set may not move); S5 (every bubble is the same 30 px; the small look was the thumbnail); S6 (Sofía walking into the opening needs the canon walk cycle, not reachable from this session). Still in the film from v38: the Client cut at the left edge in B and H, Pam's hand at the right edge in R2; the room shredder's narrow confetti at frame 0 and the end (changing it means changing both loop frames).

## After the cold test and the dead-zone check (20 Dec)

- **The huddle:** both viewers swapped its speakers. Sofía's mouth is now shut (side-eye at him) while Don asks "Where is his blueprint?"; his line has its own bubble on the left.
- **Dead zones** (TikTok / YouTube Shorts, the series' own SAFE (18, 96, 522, 820) and RAIL (470, 380, 540, 860) from `src/speech_gate.py`), checked on one frame per shot:
  - fixed: Pam's face in the button rail in the plan shots (R, R2: 14% wider); the post's headline in the top bar and Sofía's "!!" in the rail (M: no drift, 50 px down); "Where is his blueprint?" ending in the rail (X);
  - left, minor (props and symbols, no line or face): the plaque's "CLIENT" and Don's headset at the rail's edge in E; the WORLD'S BEST MOM mug in L and L2; the green check in G; the robot's head in the top bar in T2.
- No face and no line is in the bottom bar anywhere in the film.
- Speech check after the fixes: PASS, every line 3/3; −15.2 LUFS.

## The grill (20 Dec)

| Decision | Pick | What it changes |
|---|---|---|
| Length | 64.6 s stays (canon 60–90 s) | — |
| The bonk's white flash | stays | — |
| Sofía's plaster | stays (the end closes it) | — |
| Frame 0's shredder confetti | stays | — |
| Mom's mug | B: Office Noir's #1 MOM, MOM in red, moved left off the button rail, its base on the desk | L, L2 |
| Mom's acting | "Machines." eyes shut; "That…" eyes open; "…hussy." the glare; her pressed lips held 0.3 s after | L, L2 (1.55 s) |
| STUPID's robot | stays | — |

After it: speech PASS (every line 3/3), −15.2 LUFS, peak −2.5 dBFS.

## Shot by shot

| Time | Shot | What we see | Line |
|---|---|---|---|
| 0:00.0 | A open | MON 1. The loop's slam runs along the wall, the portrait falls on Don's head (BONK!) by 0.6 s; cut to the door: the Client comes in and slams it; back: the slam knocks the portrait off Don's head onto its nail, crooked; Don has a bump | — |
| 0:03.0 | S flirt | Sofía's heart-eyes for the Client | — |
| 0:03.6 | B | The Client | CLIENT: Friday, the bank. I need my blueprint. |
| 0:06.4 | C | Don holds PREMIUM · GUARANTEED BY FRIDAY | DON: Garage eleven. Guaranteed by Friday. |
| 0:09.8 | D0 · D1 | The card terminal; $999, approved | — |
| 0:11.2 | PH · M1 | The robot photographs them; the post OUR FIRST CLIENT · PAID · $999 | — |
| 0:14.0 | D | The Client | CLIENT: Friday. Or I sue. |
| 0:15.9 | E0 | "blueprint" into UptimeZ Find: 0 RESULTS, red | — |
| 0:17.2 | E | The cracked portrait | SOFIA: It found nothing. |
| 0:18.9 | F | Don and the robot | DON: Can you make the zero green? · ROBOT: Interface change. Human approval required. · DON: Approved. |
| 0:24.6 | G | The green sweeps over the zero; held | — |
| 0:26.2 | L | Mom at her desk | MOM: Machines. |
| 0:27.5 | E2 | Sofía plasters the crack | — |
| 0:28.4 | N · M | Mom hearts the post; the comments: Pam's, Sofía's slides in | PAM: Some post. Others tape. |
| 0:31.1 | L2 | Mom | MOM: That hussy. |
| 0:32.3 | N3 | She pinches the photo up to the bump | MOM: Young man. |
| 0:34.5 | O · O3 · O4 · O5 | She licks her thumb (close-up), it travels wet, she scrubs the bump | — |
| 0:37.6 | P | Pam and Sofía | PAM+SOFIA: Eww. |
| 0:38.9 | T · T2 · RET | RETRY UNTIL FRIDAY; Pam writes STUPID on the robot; the calendar runs to FRI | — |
| 0:43.2 | H | Friday, the Client is back | CLIENT: Where's my blueprint? |
| 0:45.3 | I · J | Don freezes on the shredder; LAST WEEK: his hand feeds the plan in, its five strips fall | — |
| 0:48.3 | X · X3 | The huddle | DON: Where is his blueprint? · SOFIA: Ask the machine. · ROBOT: Zero results. |
| 0:52.4 | Q | Mom arm in arm with Pam | MOM: Pam has a plan. |
| 0:54.1 | R · R1 | Pam shows the taped plan; close-up, bay 7 a hole | — |
| 0:56.5 | R2 | The Client, red | CLIENT: See you in court. |
| 0:57.9 | OUT | He walks out, the door slams | — |
| 0:59.8 | CC | CUSTOMER SATISFACTION 100%; CASE CLOSED | — |
| 1:01.6 | U | The crack heals, the plaster falls; pull back to frame 0's shot: MON 8 | — |

## Cold test (v39)

Two fresh viewers (20 Dec), mute, frame grids only (4 fps in four sheets, the first 3 s at 8 fps, one sheet at phone size; bubbles are in the picture, no sound), the generic prompt plus: the first seconds, the blue strips, the green screen with the stamp, the loop.

| Beat (intended) | Viewer A | Viewer B | Verdict |
|---|---|---|---|
| 1. The portrait falls on Don as the Client walks in; he needs his blueprint by Friday | read (unsure if one bonk or two; whether he came in before or after) | read | read |
| 2. The guarantee, the $999, the post; 0 results, made green | read | read | read |
| 3. Everyone fixes the surface: the plaster, Mom's thumb, STUPID; the week | read (the plaster read as fixing up his picture) | read (the plaster read as a crush) | read |
| 4. Friday: Don shredded it last week; Pam's taped strips; "See you in court." | read ("Don's own finger") | read | read |
| 5. 100%, CASE CLOSED; the heal; Monday again | read (spin; loops) | read (spin; loops) | read |

**Pass: 5 of 5 for both.** The new ending reads the same way to both ("failure relabelled as success"); LAST WEEK reads as Don's own hand.

Shared misreads (staging, for Tomas to pick; not fixed):
1. **The huddle's speakers swapped:** both gave "Where is his blueprint?" to Sofía and "Ask the machine." to Don (it is the other way round). X.
2. **The taped plan close-up** is noisy; both got it from the shot before (S3, look locked by Tomas).
3. **The thumb-lick close-up** takes a beat to read (both got it: the gross-out, as meant).
4. **The plaster's why** (fixing the surface) is not read; the action is.

Single-viewer notes: the white flash frames (the bonk, the photo) read as fades; STUPID's robot read as a different, bigger robot; the tiny APPROVED sign; Mom known only by her mug and nameplate.

What this cannot tell: whether it is funny, the voices' timing, the mix. That needs people with sound on.
