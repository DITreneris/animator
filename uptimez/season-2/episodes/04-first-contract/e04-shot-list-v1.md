# E04 *The First Contract*: shot list v1 (G2), 22 Dec 2026

> **Changed 22 Dec (Tomas, "A"): in 2.1 DON holds the phone up to Benny (FIND, the bagel, 0 RESULTS), from behind, setup IC; passer-by #1 is cut from beat 2.** Painted frame: `set/set_gemini/ic/30a_ic_don_picked.jpg`. The "Invisible Customer" look-through (2.2) goes with him: rework beat 2 around Don's demonstration before the board.
> **Beat 2 regrilled 23 Dec (Tomas):** (1) the Invisible Customer stays, in the BACKGROUND of 2.1: while Don shows
> Benny the phone, the Gen Z waitress walks past, eyes on her phone; Benny waves; she never looks. The stopping wave
> returns in beat 9. (2) "Want to be found?" moves to 2.2: the wave drops, Don turns the phone to Benny and asks; 3.1
> (Don steps into the gap) is cut and its ~1.8 s goes to the Sales Bubble. (3) The queue bubble "Did you hear about
> UptimeZ?" moves into the Sales Bubble's imagined queue (3, 0.9–1.55 s). (4) The passer-by comes from a reusable NPC
> walk sheet (order 31: the Gen Z waitress of the vegan café Downtimes, a nervous yoga teacher of 35, a quiet man in a
> mustard jacket). Closed 23 Dec: beat 10 is the same waitress coming back; names are working names in the docs only (Zoe, Mira, Mr. Mustard).

> **Opening rebuilt 23 Dec (Tomas):** the film opens in ZOE'S POV. She photographs the BAGELS kiosk with FIND's photo search, uploads it, gets **0 RESULTS** and walks past while Benny waves straight at her (at us). Don sees it all and that is why he sells. Screens are code on the POV take (`e04_pov_screens_v1.py`): 1.1 camera mode, 1.2 her photo as the query + 0 RESULTS. The END mirrors it: Benny's POV from behind the counter, his own phone in the same place (order 38), 0 RESULTS, Zoe walking away in the street. Don's phone close-up (36a) is no longer frame 0.
> **Opening and loop changed 23 Dec (Tomas, after the A/B cold test `cold-tests/opening-ab-v1.md`, 3/3 viewers for B):** the film OPENS on Don's phone in close-up (FIND, the bagel, 0 RESULTS) and ENDS on Benny's phone in close-up: the same screen at the same place, size and angle (`e04_phone_cu_v1.py`, order 36), only the hand changes. The shoe wrap moves after the Sales Bubble (the contract POPs into Don's hand, unrolls and wraps his shoes, then the pen). Frame 0 is no longer the thumbnail: a separate cover (the wrapped shoes) is made with `/cover`. Net +1.0 s against the 32 s plan, to be absorbed at the board.

Source of truth: `e04-first-contract-concept-v2.md` (10 beats, protect list). Sets: `set/kiosk-staging-v1.md` (v2
marks), `split/ceo-office-set-v1.md` (locked V1), `split/split-hall-set-v1.md` (locked D), the twist cut from
`split/eyes-plan-v1.md` §9–10 (v5, PASS 3/3). Canon: D66, D68, D81 (no badges), D85, D86, D88 (1, 5), D90 (1, 2, 6).
A draft for Tomas: nothing here is decided beyond the concept; the open questions at the end are not answered.

**Guarantee seal on every contract (Tomas 23 Dec, picked "Garantijos antspaudas"):** the red seal of `split/s2_guarantee_seal.py` with the client's picture (flowers / bagel / dentist / downtime) and a FOUND magnifier with a tick: the Client signs every guarantee unread, FIND always returns 0, so every client can sue him later. E04: bagel, on 5.1 and 7.2 (`e04_sign_insert_v1.overlay(seal=...)`, at (400, 548) r 36). Sheet: `split/s2_guarantee_seals_v1.png`.

## Conventions

- Coordinates are the 540×960 frame. Dead zones: top bar y < 96; button rail x > 470 for y 380–860; captions y > 720.
  "Props clear" lists what `of_set.protect()` must declare for that shot, measured where the rig draws it.
- Kiosk setups: **A** counter (baker x 326, Q1 x 169, v2 marks); **IC** = A with the passer-by's phone held up in the
  foreground (phone, sign and baker in one frame, concept change 2); **INS** close insert with the owner's sleeve;
  **Q** queue (plate not made, order 17); **EST** street push-in. Line of action = the queue line: every kiosk camera
  is street-side, the queue/customer screen-left, the baker screen-right. All kiosk shots stay in the README's
  street-side group (`3q/ front/ front_solo/ top/`); no `back_*` plate is used, so no `close/` buffer is needed.
- Office: **OFF** = the locked CEO office setup (inside, looking at the glass, TV hung in front of it; marks 1 the
  Client, 2 Father, 3 a visitor). Hall: **HALL-W** = the twist's wide (v5 camera), **GLASS-C** = Father's close-up
  through the office glass from the hall, **GLASS-E** = his eyeline through the window.
- Twist screen direction (eyes plan §2): the action is screen-left of the glass; Father's ON looks left and a little
  down, TO looks down-left.
- Eyeline arrows: "→ X" = looks at X. Sizes: ECU, CU, MCU, MS, MWS, WS.

## Beat 1 · 0:00–0:02 · Zoe's POV: the photo search (protect 1) · rebuilt 23 Dec

| # | Set / setup | Size | In frame | Eyeline | Action | Answered by | s | Props clear |
|---|---|---|---|---|---|---|---|---|
| 1.1 | kiosk, POV (order 37, `set/set_gemini/pov/pov_1_1_camera.png`) | MS POV | the kiosk, Benny waving straight at us, her hand with the phone in CAMERA mode (the live kiosk in it) | Benny → us; she → her screen | frame 0 complete, held 0.4 s; the shutter: the screen flashes white for 2 frames | 1.2 | 0.7 | phone at 540 x 86–242, y 464–708; Benny's wave hand x < 470 |
| 1.2 | kiosk, POV (`pov_1_2_result.png`) | MS POV | the same, the screen now FIND with her photo of the kiosk as the query card → **0 RESULTS** | Benny → us, still waving | the result lands while the man in her photo waves at her for real | 1.3 | 1.0 | 0 RESULTS readable at 270 |
| 1.3 | kiosk, IC (`set/set_gemini/ic/30a4_ic_don_tilt.jpg` + `e04_ic_walkby_v1`) | MS | Don from behind at the counter, Benny, Zoe walking screen-left between them, eyes on her phone | Benny → Zoe (screen-left), waving; Don → Zoe, then → Benny | she walks past without looking up; Benny's wave slows and stops; Don has seen it all | 2.1 | 1.6 | Don's phone not shown; the wave hand x < 470 |

## Beat 2 · 0:03–0:05 · "Want to be found?" (protect 5) · rebuilt 23 Dec

| # | Set / setup | Size | In frame | Eyeline | Action | Answered by | s | Props clear |
|---|---|---|---|---|---|---|---|---|
| 2.1 | kiosk, IC (order 39, `set/set_gemini/ic/39_take2.jpg`: Don has lowered his phone; `e04_want_found_v1.py`) | MS | Don from behind, Benny | Benny → the street (left), then → Don; Don → Benny | the wave hand drops; Don leans in and asks **"Want to be found?"**; Benny turns from the street to him | the hook taken: Benny's look, same frame | 1.8 | place `overhead`: box (58, 410, 226, 497) in two rows (MAX_W 200 for this line, type 30 unchanged), tail tip on the scalp (142, 512); speech_gate.check passes |

## Beat 3 · cut 23 Dec

3.1 (Don steps into the gap) and 3.2 (the wave drops, Benny turns to Don) are folded into 2.2: Don is already at the
counter from 2.1, and "Want to be found?" is asked there. Beats 2–3 took 6.0 s and now take 4.0 s; the 2.0 s freed go
to the Sales Bubble (beat 4), which also takes the queue bubble.

## Beat 4 · 0:05–0:09 · the Sales Bubble (protect 5) · 4.0 s, grilled 23 Dec (A: bubble + reaction cut)

| # | Set / setup | Size | In frame | Eyeline | Action | Answered by | s | Props clear |
|---|---|---|---|---|---|---|---|---|
| 4.1 | kiosk, IC (the 2.1 plate, `e04_sales_bubble_v1.py`; module `split/s2_sales_bubble.py`, row `pitch`) | MS | Don from behind, Benny, the Sales Bubble over Don's scalp | Don → Benny; Benny → the bubble | box (42, 347, 242, 497) held still, tail on the scalp: empty 0–0.6 · the magnifier finds the kiosk 0.6–1.3 · the queue pops in 1.3–1.75 · word of mouth 1.75–2.47: the UPTIMEZ letters (Tomas's own, `split/s2_letters/`) hop from the queue's mouths into the word over them (Tomas 23 Dec, replaces the painted line "Did you hear about UptimeZ?", unreadable at 270) · POP 2.6. SOUND (▸ proposal, 23 Dec): the line is heard, not painted: "Did you hear…" / "…about UptimeZ?" passed down the queue as a murmur in two or three small voices, 1.3–2.6 s, each word on a letter's hop; dry, quiet under Don | 4.2 | 3.2 | speech_gate.check passes on every state; the word readable at 270 |
| 4.2 | kiosk, A (closer) or `front/` plate | MCU | Benny | Benny → where the bubble was (up-left), then → Don | his eyes widen and stay wide (Gemini face, the cast's face library) | — (the hook taken: beat 5's signature) | 0.8 | his face x < 470, above y 720 |

## Beat 4b · 0:09–0:12 · the contract wraps his shoes (moved from beat 1, 23 Dec)

| # | Set / setup | Size | In frame | Eyeline | Action | Answered by | s | Props clear |
|---|---|---|---|---|---|---|---|---|
| 4.3 | kiosk, A low (Don on Q1) | CU (feet) | Don's shoes, the paper | — | the contract from the POP unrolls to the floor: one shoe wrapped, paper heaped; then it curls over the second shoe | 4.4 | 1.6 | both shoes and the wrap at y 380–700, x < 470 (frame the floor high: shoes in the caption zone is the main risk) |
| 4.4 | kiosk, A | MS two-shot | Don (Q1), the baker | Don → baker (screen-right), unblinking; baker → the paper at Don's feet (down-left) | Don offers the pen across the counter, forearm visibly into the hand (lesson 1162) | the baker's stare down at the paper, same frame | 1.4 | the pen, the tiny card, Don's face, the paper's edge; baker's face x < 470 |

## Beat 5 · 0:11–0:14 · the signature and the trailing exit (N20)

| # | Set / setup | Size | In frame | Eyeline | Action | Answered by | s | Props clear |
|---|---|---|---|---|---|---|---|---|
| 5.1 | kiosk, INS (order 41, `set/set_gemini/insert/41_take1.jpg` picked by Tomas 23 Dec; `e04_sign_insert_v1.py`: title block (bars, no letters), X, ruled body from `s2_contract`; frame warped sideways so the palm clears the rail, edge at x 468) | CU | the baker's hand (his sleeve), the series pen, the contract's signing section | — | the baker signs | 5.2 | 1.0 | signature line and title readable at 270; pen; whole hand x < 470, y < 720 |
| 5.2 | kiosk, A (order 42, `set/set_gemini/ic/42_take2.jpg` picked by Tomas 23 Dec; take 1 gave Benny a bow tie, take 3 the card lower; exit screen-left; `e04_strip_exit_v1.py` lifts every kiosk plate of 5.2-5.3 by 80 px (sign top 100, card above 720). Tail: Gemini's ribbon (order 44 take 2, Tomas's pick over a code strip) cut out as 44 minus 43 and slid screen-left over 43; the ribbon itself lies in the caption zone (y 760-800)) | MWS | Don, the baker, the strip | Don → ahead (exit direction); baker → Don going | Don walks out of frame, the contract trailing; it keeps sliding after he has gone | 5.3 | 1.3 | the strip's moving end in frame until the cut |
| 5.3 | kiosk, A (order 43, `set/set_gemini/ic/43_take2.jpg` picked by Tomas 23 Dec: registers to 42_take2 at ECC 0.9997, same sharpness; also the plate for 5.2's tail; take 3 looks further down but is 37 % softer) | MS | the baker alone | baker → the sliding paper (exit side) | he watches the last of it slide away | — | 0.7 | baker's face |

## Beat 6 · 0:14–0:17 · the end arrives at the CEO office

| # | Set / setup | Size | In frame | Eyeline | Action | Answered by | s | Props clear |
|---|---|---|---|---|---|---|---|---|
| 6.1 | hall, low on the CEO door (not the locked D framing: D is centred at world x 165, the door is at 888) | MWS low (Gemini order 45 take 1 over the code door frame, empty plate order 46 take 1, both picked 23 Dec; `e04_door_strip_v1.py`: Gemini's tail past the roll erased so the roll is the end, the roll travels the ribbon's own track to the gap, the paper behind it replaced by the empty plate; the sign stays above the frame) | the CEO door, the strip's end | — | the strip's end slides in under the door | 6.2 | 1.4 | strip end and door gap at y 380–700 (floor level again: frame low and high) |
| 6.2 | CEO office, OFF (Gemini order 47 over `e04_office_work_v1.py`; `set/set_gemini/office/47_take2.jpg` picked by Tomas 23 Dec; `e04_office_tv_v1.py` lays `location-pack/dentist/tv/tv_ruby_don.png` on the found screen quad; the Client turned over his shoulder to the TV, Don clear of the rail; take 1's Don touched the rail; TV blank, Ruby laid on in code) | WS | the Client (mark 1), Don (mark 3), Ruby on the TV; Father on mark 2 (see open Q) | the Client → the TV; Don → the Client | Ruby teases Don's segment (LIVE: caption, lesson 303); the strip arrives across the floor into Don's hand | 7.1 | 1.6 | TV y 126–355 (already clear of the bar); faces y 430–670; Don at mark 3 clear of the rail (the lock moved the three 10 units left for this) |

## Beat 7 · 0:17–0:21 · G5 and G4 plants (protect 3)

| # | Set / setup | Size | In frame | Eyeline | Action | Answered by | s | Props clear |
|---|---|---|---|---|---|---|---|---|
| 7.1 | CEO office, OFF closer (Gemini order 48 over a crop of 47_take2; `set/set_gemini/office/48_take1.jpg` picked by Tomas 23 Dec; `e04_client_mcu_v1.py` pushes 1.32x so Don's face leaves the rail (his sleeve and hand stay) and the handover sits above y 720; the TV edge leaves the frame, his look up carries it; motion from the reusable Runway take P10 (`runway/reusable/sign-and-pen`), cut by `e04_client_take_cut_v1.py`: 0.3–2.5 s of the take at real speed, same push, 2.2 s; Tomas 23 Dec "taip darom reusable") | MCU | the Client, the TV edge | the Client → Ruby on the TV (eyes open, away from the page; lesson 1144) | he takes the pen without looking down | 7.2 | 1.0 | his eyes (open, readable), pen |
| 7.2 | CEO office, INS | CU | the Client's hand, his cuff and ring (lesson 58), contract | — | **G5:** one flourish signature, unread | 7.3 | 1.0 | signature section and flourish readable at 270, x < 470 |
| 7.3 | CEO office, INS | CU | Don's fingertip, his vest sleeve, the APPROVE control | — | **G4:** a fingertip press (`point`, not a thumb: lesson 842) | 7.4 | 1.0 | APPROVE label whole, at 270 px |
| 7.4 | CEO office, OFF closer | MCU | the Client | the Client → still the TV | his eyes never left Ruby; he hands the page back blind | — | 1.0 | face, the page |

## Beat 8 · 0:21–0:23 · SALES 0 → 1, MENTIONS stay 0 (D90 1)

| # | Set / setup | Size | In frame | Eyeline | Action | Answered by | s | Props clear |
|---|---|---|---|---|---|---|---|---|
| 8.1 | kiosk, INS on the sign | CU | the sign (bagel icon), a hand slapping the FIND sticker (whose: open Q) | — | the sticker goes on | 8.2 | 0.8 | the sign and sticker whole, under y 96 |
| 8.2 | CEO office, INS | CU | Don's sales sheet, his hand (vest) | — | the first gold mark, 0 → 1 | 8.3 | 0.7 | the sheet's column and mark readable at 270 |
| 8.3 | hall, INS (still) | CU | the office laptop, MENTIONS 0 | — | nothing moves: it stays 0 | — (the joke is the stillness) | 0.5 | the count readable at 270; the laptop x < 470 |

## Beat 9 · 0:23–0:28 · ~~the twist, the four-shot device (D66)~~ → **moved to E07 (D109, Tomas 23 Dec)**; here: **"Sell him."** The Client, eyes still on the office TV, sees Ruby air Dr. Otto's ad, hands Don the signed page and points at the screen; Don leaves with a new strip (protect 4; Word of Mouth #1 ends on this shot). The rows below are kept for E07.

| # | Set / setup | Size | In frame | Eyeline | Action | Answered by | s | Props clear |
|---|---|---|---|---|---|---|---|---|
| 9.1 ACTION | hall, HALL-W (v5 camera) | WS | Sofía alone, screen-left of the office glass; Father small behind the glass | Sofía → her cup (she smiles) | she rehearses the E03 flick: forearm enters from the elbow, the spoon visibly hits the rim (same angle, path, contact sound as E03), the splash lands; her wine-stained cuff shows | 9.2 | 1.4 | cup, spoon, cuff, splash: the floor splash must sit above y 720 (reframe low) |
| 9.2 NOTICE | hall, GLASS-C (TV's back hangs inside the glass, D90 6) | CU | Father through the glass | Father ON → Sofía (left, a little down), pupils drop to the splash in 4 frames, held | his eyes only (variant b, gain 6.5, lid raised) | 9.3 | 1.0 | Father's eyes; the TV's back must not cover his face |
| 9.3 EVIDENCE | hall, GLASS-E (framed by the window, from where he stands) | MS | the splash plus her forearm and shoulder and the spoon (no face: he can't see it); the cuff | his eyeline (down-left) | the consequence centred, a piece of her on purpose (§9; v5 note 2: more arm) | 9.4 | 0.9 | splash, spoon, cuff above y 720, x < 470 |
| 9.4 JUDGMENT | hall, GLASS-C | CU | Father | Father TO → still down, pupils back to her in 4 frames, then upper lids 12 % lower, held | lids only (brows, mouth still: D66); not a copy of 9.2 | the hard cut to 10.1 | 1.7 | eyes |

Silence after the splash; no sound effect on his reaction (§10).

## Beat 10 · 0:28–0:32 · the Invisible Customer comes back (grilled 23 Dec: the same waitress, back the other way), the stopping hand (protect 1), the loop

| # | Set / setup | Size | In frame | Eyeline | Action | Answered by | s | Props clear |
|---|---|---|---|---|---|---|---|---|
| 10.1 | kiosk, A | MS | the waitress again (Zoe), now walking screen-RIGHT, back the way she came, a takeaway cup in her other hand, eyes on her phone; the baker; the sign with the FIND sticker | Zoe → phone; baker → her (right), waving hopefully | hard cut; she is caught mid-step (walk_R + cup, new sheet), the search sound | 10.2 | 1.3 | sticker and sign whole; the waving hand x < 470; her cup and phone out of the rail |
| 10.2 | kiosk, A (the plate without Don: `set/set_gemini/bagel_kiosk_gemini_picked.jpg`) | MS | Benny behind the counter, the sign with the FIND sticker above him, Zoe leaving | Benny → her leaving (right), then → his own phone | she walks off screen-right without looking up; his wave slows and stops; he takes out his own phone and searches for his own shop: the bagel icon → **0 RESULTS**. then the camera pushes in on his phone until it fills the frame exactly as in 1.1 (order 36b): the last image is his hand with 0 RESULTS, the same screen as frame 0 (grilled 23 Dec: "Benny searches for himself") | the loop: cut to frame 0, Don's hand on the same screen (the match cut) | 2.7 | phone screen readable at 270 and x < 470, y < 720; sign and sticker whole |

> **Closed (Tomas, 23 Dec):** the last image is Benny searching for himself on his own phone, 0 RESULTS under his own FIND sticker. Needs one Gemini frame (order 35: Benny holding his phone, `find_screen` in code).

## Timing

| Beat | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| s | 3.0 | 3.0 | 3.0 | 2.0 | 3.0 | 3.0 | 4.0 | 2.0 | 5.0 | 4.0 | **32.0** |

29 shots. Cast across cuts: the baker in every kiosk shot; Don leaves the kiosk in 5.2 and is in the office from 6.2;
Sofía appears only in 9.1/9.3; Father must be placed in 6.2–7.4 if he is in the office in 9 (open Q 6).

## Open questions (not decided)

1. **Frame 0's place in time.** Don is wrapped with the contract out at 0:00, but the pitch (3–4) and the signature
   (5) come later. Is beat 1 a cold open (a flash-forward to beat 5), or continuous? If continuous, where is Don in
   beat 2 (A can't hold a second customer: v2 config 2 fails)? If he waits in the queue, setup Q is needed and its
   plate (order 17) does not exist.
2. **Frame 0 content:** "tight on the shoes" vs "a tiny card in Don's hand" in the same frame: the hand is far above
   the shoes; one frame can't hold both at a readable size without a tall, loose crop.
3. **Floor-level props vs the caption zone:** the shoes (1.1), the strip under the door (6.1) and the splash (9.1, 9.3)
   are floor events; every one needs a low camera with the floor framed above y 720. The locked hall D puts faces at
   y 480–720, so its floor is in the caption zone: HALL-W must be the v5 camera, not D.
4. **The IC frame** (phone, sign and baker together, readable at 270 px) is a new composition on plate A; untested
   (it is the 6 s kiosk motion proof). Is the bagel icon on the existing BAGELS sign, or a Gemini edit of the plate?
5. **Exit direction.** In 5.2 Don leaves the kiosk; screen-left (back along the queue) keeps the line, screen-right
   crosses in front of the baker. In 6.1 the strip moves toward the CEO door; whichever side, the paper's screen
   direction should match across 5.2 → 6.1. Not staged yet.
6. **Who is in the CEO office in beats 6–7?** Father's default is mark 2. If he is there, he is in 6.2 and 7.1's
   wide; then he must be behind the glass alone in beat 9 (did the Client and Don leave?). If not, when does he arrive?
7. **The Client "signs looking at Ruby" on the locked office set:** the TV hangs in front of the glass, behind the
   chair, and the marks face the camera. Looking at the TV means turning his back to the camera or a reverse angle.
   D90 (6) puts the TV's back in the hall reaction shot, which assumes he faces the glass. Needs a staging pick.
8. **The APPROVE control:** on what (a tablet, the laptop, a button on the contract)? Lessons line 842: "Don's thumb"
   must be drawn as a fingertip; already flagged "Ask Tomas".
9. **Who slaps the FIND sticker, and when?** D88 (1) says Don slaps it; by beat 8 Don has left the kiosk. Either it
   happens in 5.2 on his way out (a physical action, lost from beat 8) or someone else puts it on. Beat 8's three
   places in 2 s (kiosk, office, hall) also break lesson 1227 (two spaces joined through glass or TV).
10. **The laptop's place** (concept open 3: Pam's desk in the hall recommended): if it is in the hall, 8.3 could sit
    in 9.1's background instead of its own 0.5 s insert. Pick needed.
11. **The baker's name and look:** concept open 2, but the kiosk library already paints a baker called **Benny** at
    this kiosk (`kiosk-pay-library/`, with Father, Vale and Flora). Is the E04 baker Benny?
12. ~~Beat 4 has no reaction cut~~ (closed 23 Dec: 4.0 s gives 4.2, Benny's reaction CU).
    Accept, or take time from another beat?
13. **The link shot** (eyes plan §4: over-the-shoulder, both in one frame) is not in v5's four-shot canon and has no
    time here; confirm it stays out.
14. **The shoe wrap in beat 5:** does Don step out of the wrapped paper when he exits (continuity with frame 0)?
15. **EST push-in** (P1, 1 s) has no slot in 32 s; the kiosk is first located by the sign in 2.1. Confirm it stays out.
16. **The Ruby LIVE caption in 6.2:** captions go at the top under the bar, but the TV fills y 126–355 there; where
    does the caption sit?
